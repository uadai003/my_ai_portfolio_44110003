# AI-assisted coding and debugging

## Task
Calculate property price per square foot in rupees.

## AI debugging prompt
Review the Python function `return price_lakhs / area_sqft`. Identify unit conversion and invalid-input bugs, correct them and write tests.

## Bugs found
- Missing lakh-to-rupee conversion: 60 / 1200 returns 0.05 instead of 5000 rupees per sqft.
- Zero area causes division by zero; negative and nonfinite values also need validation.

## Fix
Multiply price by 100000 and validate inputs before division. See [original code](buggy_code.py) and [corrected code](corrected_code.py).

## Verification
Run `python -m unittest -v test_code` inside this folder. See [test code](test_code.py) and [actual test output](Test_Results.txt). This is a standalone AI-assisted demonstration, not a claim that the deployed mini-project contained these bugs.
