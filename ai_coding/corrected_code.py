import math

def price_per_sqft(price_lakhs, area_sqft):
    if not math.isfinite(price_lakhs) or not math.isfinite(area_sqft):
        raise ValueError("Inputs must be finite")
    if price_lakhs < 0 or area_sqft <= 0:
        raise ValueError("Price must be nonnegative and area must be positive")
    return price_lakhs * 100000 / area_sqft

if __name__ == "__main__":
    print(price_per_sqft(60, 1200))
