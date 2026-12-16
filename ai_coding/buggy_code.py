def price_per_sqft(price_lakhs, area_sqft):
    return price_lakhs / area_sqft

if __name__ == "__main__":
    print(price_per_sqft(60, 1200))
