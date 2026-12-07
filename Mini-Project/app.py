import json
import os
import re
from pathlib import Path

import pandas as pd
import streamlit as st
from groq import Groq

# -------------------- Page configuration & styling --------------------
st.set_page_config(page_title="EstateWise | Listing Assistant", page_icon="🏡", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.block-container {padding-top:1.8rem; max-width:1400px;}
.hero {padding:2rem 2.2rem; border-radius:22px; background:linear-gradient(120deg,#102a43 0%,#176b67 58%,#68a691 100%); color:white; margin-bottom:1.4rem;}
.hero h1 {font-family:Manrope,sans-serif; font-size:2.65rem; margin:0 0 .4rem; color:white;}
.hero p {font-size:1.04rem; opacity:.92; margin:0;}
.eyebrow {letter-spacing:.16em;text-transform:uppercase;font-size:.72rem;font-weight:700;color:#b9e4d5;}
.metric {background:#f3f7f6;border:1px solid #dce9e5;border-radius:15px;padding:1rem 1.2rem;}
.metric-label {color:#58706c;font-size:.82rem;font-weight:600;}
.metric-value {font-family:Manrope,sans-serif;font-size:1.65rem;font-weight:800;color:#163e3a;}
.listing {border:1px solid #e1eae7;border-radius:17px;padding:1.1rem 1.2rem;background:white;margin:.35rem 0 .8rem;box-shadow:0 5px 18px rgba(17,55,49,.04);}
.listing h3 {margin:0;color:#173f3a;font-family:Manrope,sans-serif;}
.tag {display:inline-block;background:#e9f4f0;color:#28665c;border-radius:20px;padding:4px 10px;font-size:.76rem;margin:4px 4px 0 0;}
.small-muted {color:#6b817c;font-size:.85rem;}
div[data-testid="stTabs"] button {font-weight:600;}
</style>
""", unsafe_allow_html=True)

REQUIRED = ["listing_id", "locality", "bhk", "area_sqft", "price_lakhs", "furnishing", "amenities"]
DEFAULT_PATH = Path(__file__).parent / "data" / "property_listings.csv"
MODEL = "openai/gpt-oss-20b"

def get_api_key():
    try:
        key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        key = ""
    return key or os.getenv("GROQ_API_KEY", "")

def groq_client():
    key = get_api_key()
    if not key:
        return None
    return Groq(api_key=key)

def read_csv(uploaded):
    try:
        if uploaded is not None:
            frame = pd.read_csv(uploaded)
        elif DEFAULT_PATH.exists():
            frame = pd.read_csv(DEFAULT_PATH)
        else:
            return None, "No sample dataset found. Upload property_listings.csv."
        if frame.empty:
            return None, "The CSV is empty. Please upload a file containing property records."
        missing = [c for c in REQUIRED if c not in frame.columns]
        if missing:
            return None, "Missing required columns: " + ", ".join(missing)
        frame = frame.copy()
        for col in ["bhk", "area_sqft", "price_lakhs"]:
            frame[col] = pd.to_numeric(frame[col], errors="coerce")
        frame = frame.dropna(subset=["listing_id","locality","bhk","area_sqft","price_lakhs"])
        frame = frame[(frame.area_sqft > 0) & (frame.price_lakhs >= 0)]
        frame["price_per_sqft"] = (frame.price_lakhs * 100000 / frame.area_sqft).round(0)
        frame["amenities"] = frame["amenities"].fillna("").astype(str)
        return frame, None
    except Exception as e:
        return None, f"Could not read this CSV: {e}"

def call_json(prompt, system):
    client = groq_client()
    if client is None:
        raise RuntimeError("Groq API key not found. Add GROQ_API_KEY to .streamlit/secrets.toml or your environment.")
    response = client.chat.completions.create(
        model=MODEL,
        temperature=0.15,
        response_format={"type":"json_object"},
        messages=[{"role":"system","content":system},{"role":"user","content":prompt}]
    )
    return json.loads(response.choices[0].message.content)

def extract_preferences(text, localities):
    schema = {"budget_lakhs": None, "min_bhk": None, "max_bhk": None,
              "locality": None, "furnishing": None, "must_have_amenities": [],
              "exclude_amenities": []}
    prompt = f"""Convert the buyer sentence into JSON matching exactly these fields:
{json.dumps(schema)}
Rules: budget_lakhs is numeric in lakhs; bhk fields are integers; locality must be one of {localities} or null; furnishing one of Unfurnished/Semi/Full or null; amenity lists are strings. Do not invent unspecified preferences. Return JSON only.
Buyer: {text}"""
    data=call_json(prompt,"You extract property search preferences accurately. Return valid JSON only.")
    return {**schema, **{k:data.get(k,schema[k]) for k in schema}}

def generate_description(row):
    facts={k: str(row[k]) for k in REQUIRED}
    prompt=f"""Write an attractive, natural property listing description of EXACTLY 70 words.
Use only facts in this one property record. Mention amenities only if listed in its amenities field.
Do not invent nearby places, views, connectivity, investment returns, future appreciation, facilities, or claims.
Property record: {json.dumps(facts,ensure_ascii=False)}
Return JSON: {{ "description": "..." }}"""
    result=call_json(prompt,"You are a careful real-estate copywriter. Never add unsupported facts. Return JSON only.")
    description=str(result.get("description","")).strip()
    # A conservative factuality guard: any amenity mentioned must appear in source text.
    source=(facts["amenities"]+" "+json.dumps(facts)).lower()
    risky=["metro","school","hospital","beach","park","investment","appreciation","luxury view","nearby"]
    if any(word in description.lower() and word not in source for word in risky):
        raise ValueError("The generated text included a claim not supported by the listing. Please regenerate.")
    return description

def money(value):
    return f"₹{value:,.1f} L"

st.markdown("""<div class="hero"><div class="eyebrow">AI-26 · PROPERTY DISCOVERY</div>
<h1>Find a place that feels like home.</h1>
<p>Explore verified listing facts, compare local prices, and turn property details into polished descriptions.</p></div>""",unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### 🏡 EstateWise")
    st.caption("Real Estate Listing Assistant")
    uploaded=st.file_uploader("Upload property listings (CSV)",type=["csv"])
    st.divider()
    st.caption("Assignment dataset: property_listings.csv · minimum 80 rows")
    st.caption("AI model: "+MODEL)

df,error=read_csv(uploaded)
if error:
    st.error(error)
    st.stop()

# pandas is the source of truth for every metric and filter.
locality_avg=df.groupby("locality",dropna=True)["price_per_sqft"].mean()
c1,c2,c3,c4=st.columns(4)
for col,label,value in [
    (c1,"LISTINGS",f"{len(df):,}"),
    (c2,"LOCALITIES",f"{df.locality.nunique():,}"),
    (c3,"AVERAGE PRICE",money(df.price_lakhs.mean())),
    (c4,"MEDIAN AREA",f"{df.area_sqft.median():,.0f} sqft")]:
    col.markdown(f'<div class="metric"><div class="metric-label">{label}</div><div class="metric-value">{value}</div></div>',unsafe_allow_html=True)
st.write("")

tab_search,tab_browse,tab_writer,tab_insights=st.tabs(["✨ Smart search","🔎 Browse listings","✍️ Description studio","📊 Locality insights"])

with tab_search:
    st.subheader("Tell us what you're looking for")
    st.write("Describe your requirements naturally. AI converts them to editable filters; Pandas applies the filters before any listing is sent to AI.")
    buyer=st.text_input("Buyer request",placeholder="2 BHK in Velachery under 85 lakhs, semi-furnished, with lift")
    if st.button("Understand my preferences",type="primary",disabled=not buyer.strip()):
        try:
            prefs=extract_preferences(buyer,sorted(df.locality.astype(str).unique().tolist()))
            st.session_state["prefs"]=prefs
            st.success("Preferences extracted. Review and adjust them below.")
        except Exception as e:
            st.error(f"Could not extract preferences: {e}")

    prefs=st.session_state.get("prefs",{})
    with st.expander("Edit search filters",expanded=bool(prefs)):
        a,b,c=st.columns(3)
        budget=a.number_input("Maximum budget (₹ lakhs)",min_value=0.0,value=float(prefs.get("budget_lakhs") or 0),step=5.0)
        min_bhk=b.selectbox("Minimum BHK",[0,1,2,3,4],index=int(prefs.get("min_bhk") or 0))
        max_bhk=c.selectbox("Maximum BHK",[0,1,2,3,4],index=int(prefs.get("max_bhk") or 0))
        loc=st.selectbox("Locality",["Any"]+sorted(df.locality.astype(str).unique()),index=(["Any"]+sorted(df.locality.astype(str).unique())).index(prefs.get("locality")) if prefs.get("locality") in df.locality.astype(str).unique().tolist() else 0)
        furnishing=st.selectbox("Furnishing",["Any","Unfurnished","Semi","Full"],index=(["Any","Unfurnished","Semi","Full"]).index(prefs.get("furnishing")) if prefs.get("furnishing") in ["Unfurnished","Semi","Full"] else 0)
        must=st.text_input("Must-have amenities (comma separated)",value=", ".join(prefs.get("must_have_amenities") or []))
        exclude=st.text_input("Exclude amenities (comma separated)",value=", ".join(prefs.get("exclude_amenities") or []))
    filtered=df.copy()
    if budget>0: filtered=filtered[filtered.price_lakhs<=budget]
    if min_bhk: filtered=filtered[filtered.bhk>=min_bhk]
    if max_bhk: filtered=filtered[filtered.bhk<=max_bhk]
    if loc!="Any": filtered=filtered[filtered.locality==loc]
    if furnishing!="Any": filtered=filtered[filtered.furnishing.str.lower()==furnishing.lower()]
    for term in [x.strip().lower() for x in must.split(",") if x.strip()]:
        filtered=filtered[filtered.amenities.str.lower().str.contains(re.escape(term),regex=True)]
    for term in [x.strip().lower() for x in exclude.split(",") if x.strip()]:
        filtered=filtered[~filtered.amenities.str.lower().str.contains(re.escape(term),regex=True)]
    st.markdown(f"**{len(filtered)} matching homes**")
    if filtered.empty:
        st.warning("No listings match those filters. Try increasing the budget or relaxing a requirement.")
    else:
        st.dataframe(filtered[REQUIRED+["price_per_sqft"]].rename(columns={"price_per_sqft":"price_per_sqft (₹)"}),use_container_width=True,hide_index=True)
        st.caption("All filters and listing counts are calculated with Pandas. AI does not determine prices or totals.")

with tab_browse:
    st.subheader("Browse the catalogue")
    f1,f2,f3=st.columns(3)
    chosen_loc=f1.selectbox("Area",["All"]+sorted(df.locality.astype(str).unique()),key="browse_loc")
    chosen_bhk=f2.multiselect("Bedrooms",sorted(df.bhk.dropna().astype(int).unique()),default=[])
    maxprice=f3.slider("Price ceiling (₹ lakhs)",0.0,float(max(10,df.price_lakhs.max())),float(df.price_lakhs.max()),step=5.0)
    view=df[df.price_lakhs<=maxprice]
    if chosen_loc!="All": view=view[view.locality==chosen_loc]
    if chosen_bhk: view=view[view.bhk.isin(chosen_bhk)]
    st.caption(f"{len(view)} listings · sorted by price")
    view=view.sort_values("price_lakhs")
    for _,r in view.head(30).iterrows():
        st.markdown(f"""<div class="listing"><h3>{int(r.bhk)} BHK · {r.locality}</h3>
        <div class="small-muted">Listing {r.listing_id} · {int(r.area_sqft):,} sqft · {r.furnishing}</div>
        <div style="font-size:1.3rem;font-weight:800;color:#176b67;margin:.45rem 0">{money(r.price_lakhs)} <span class="small-muted">· ₹{r.price_per_sqft:,.0f}/sqft</span></div>
        <div>{"".join(f'<span class="tag">{x.strip()}</span>' for x in str(r.amenities).split(";") if x.strip()) or '<span class="small-muted">No amenities specified</span>'}</div></div>""",unsafe_allow_html=True)
    if len(view)>30: st.info("Showing the first 30 listings. Use filters to narrow the results.")

with tab_writer:
    st.subheader("Create a fact-grounded listing description")
    ids=df.listing_id.astype(str).tolist()
    selected=st.selectbox("Choose a property",ids)
    row=df[df.listing_id.astype(str)==selected].iloc[0]
    st.info(f"{row.bhk} BHK · {row.locality} · {int(row.area_sqft):,} sqft · {money(row.price_lakhs)}")
    st.write("**Source amenities:**",row.amenities if row.amenities.strip() else "No amenities provided")
    if st.button("Generate 70-word description",type="primary"):
        try:
            desc=generate_description(row)
            st.session_state["description"]=desc
            st.session_state["description_id"]=selected
        except Exception as e: st.error(f"Description could not be safely generated: {e}")
    if st.session_state.get("description_id")==selected:
        desc=st.session_state.get("description","")
        st.text_area("Generated description",desc,height=180)
        st.caption(f"Word count: {len(desc.split())} · Please verify the copy against the source row before publishing.")
        st.code(desc,language=None)
        st.button("Copy-ready text is shown above",disabled=True)
    st.caption("AI descriptions must use only facts and amenities in the selected row. No future price-growth or return claims.")

with tab_insights:
    st.subheader("Locality price intelligence")
    locality=st.selectbox("Select locality",sorted(df.locality.astype(str).unique()),key="insight_loc")
    subset=df[df.locality==locality]
    avg=float(subset.price_per_sqft.mean())
    st.metric(f"Average price per sqft · {locality}",f"₹{avg:,.0f}")
    st.dataframe(subset[["listing_id","bhk","area_sqft","price_lakhs","price_per_sqft"]].sort_values("price_per_sqft"),use_container_width=True,hide_index=True)
    listing=st.selectbox("Compare a listing",subset.listing_id.astype(str).tolist())
    chosen=subset[subset.listing_id.astype(str)==listing].iloc[0]
    difference=float(chosen.price_per_sqft-avg)
    pct=(difference/avg*100) if avg else 0
    direction="above" if difference>0 else "below" if difference<0 else "at"
    st.markdown(f"**{listing} is {direction} the locality average** by ₹{abs(difference):,.0f}/sqft ({abs(pct):.1f}%).")
    st.caption("This comparison is calculated directly from Pandas data; it is descriptive, not an investment recommendation.")

st.divider()
st.markdown("**Responsible AI** · Listings are synthetic/sample data. Descriptions use listing facts only. No discriminatory targeting, confidential personal data, or investment-return promises.")
