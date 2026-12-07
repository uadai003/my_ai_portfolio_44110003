"""Create a deterministic 100-row synthetic property CSV for AI-26."""
import csv, random
from pathlib import Path
OUT = Path(__file__).parent / "data" / "property_listings.csv"
OUT.parent.mkdir(parents=True, exist_ok=True)
areas = ["Adyar","Anna Nagar","Velachery","Tambaram","OMR","Porur","T. Nagar","Medavakkam","Sholinganallur","Perungudi"]
amenities = ["Covered parking","Lift","Power backup","24/7 security","Gym","Swimming pool","Balcony","Modular kitchen","Children's play area","CCTV","Rainwater harvesting","Clubhouse","Garden","Water supply"]
furnishing = ["Unfurnished","Semi","Full"]
with OUT.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["listing_id","locality","bhk","area_sqft","price_lakhs","furnishing","amenities"])
    writer.writeheader()
    for i in range(1,101):
        rng=random.Random(i)
        locality=areas[(i*7+i//9)%len(areas)]
        bhk=[1,2,2,3,3,4][(i*3)%6]
        sqft=550+(i*137)%1850
        price=round((sqft/1000)*(5.2+(areas.index(locality)%5)*1.35+bhk*.65)+(i%7)*2.3,1)
        amen="" if i==17 else "; ".join(rng.sample(amenities,k=3+i%5))
        writer.writerow({"listing_id":f"RE{i:03d}","locality":locality,"bhk":bhk,"area_sqft":sqft,"price_lakhs":price,"furnishing":furnishing[i%3],"amenities":amen})
print(f"Created 100 synthetic listings: {OUT}")
