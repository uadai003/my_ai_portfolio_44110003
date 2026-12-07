# EstateWise — Real Estate Listing Assistant (AI-26)

A polished Streamlit mini-project for searching property listings, calculating price-per-square-foot and locality averages with Pandas, extracting buyer filters with Groq, and drafting fact-grounded listing descriptions.

## Problem & Dataset Source
The AI-26 assignment requires an agent-uploaded CSV, buyer filters, listing descriptions based only on row facts, and locality-price comparisons. `data/property_listings.csv` is a **synthetic sample dataset** with 100 records, based on the required seven columns. Run `python generate_data.py` to regenerate it. Replace it with an appropriately sourced dataset if your submission requires a public dataset citation.

## AI Workflow
1. Buyer describes requirements in natural language.
2. Groq extracts strict JSON preferences.
3. User reviews/edits filters.
4. Pandas filters listings and computes metrics.
5. Groq description writer receives only the selected listing row.
6. Python validates the generated content conservatively; listing data and metrics remain the source of truth.

## Model Used
`openai/gpt-oss-20b` via the Groq API.

## Run locally in VS Code
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate
pip install -r requirements.txt
```
Add your key to `.streamlit/secrets.toml`:
```toml
GROQ_API_KEY = "your_real_groq_key"
```
Then run:
```bash
streamlit run app.py
```
The dashboard opens at `http://localhost:8501`. Core CSV browsing and Pandas calculations work without the key; AI actions require it.

## Testing
Ten test scenarios are recorded in `test-log.md`. Results are marked Pending until you execute them; fill in the actual Pass/Fail status.

## Prompt Improvement & Re-test
Description prompt tightened to enforce a 70-word target and listing-row-only facts. Re-test status is pending and must be completed honestly.

## Responsible AI Checks
- No price-growth or investment-return claims.
- No discriminatory buyer language.
- Descriptions should use only listing facts and amenities.
- Do not upload personal or confidential data.
- Never commit API credentials.

## Deployment
Push the project to GitHub without `.streamlit/secrets.toml`; configure `GROQ_API_KEY` in Streamlit Community Cloud → App settings → Secrets. Deploy `app.py`.
**Live App Link:** Add your deployed `[https://....streamlit.app](https://myaiportfolio44110003-3tnbvvdztiymhah8cxnmmc.streamlit.app/)` URL after deployment.
