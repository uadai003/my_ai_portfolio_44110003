import unittest
from corrected_code import price_per_sqft

class PriceTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(price_per_sqft(60, 1200), 5000)
    def test_zero_area(self):
        with self.assertRaises(ValueError): price_per_sqft(60, 0)
    def test_negative_area(self):
        with self.assertRaises(ValueError): price_per_sqft(60, -10)
    def test_negative_price(self):
        with self.assertRaises(ValueError): price_per_sqft(-1, 1200)
    def test_nonfinite(self):
        with self.assertRaises(ValueError): price_per_sqft(float('nan'), 1200)

if __name__ == '__main__': unittest.main()
