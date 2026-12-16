# Real Estate Price Analysis

## Before – original prompt
Calculate property prices.

## Before – illustrative response
Divide price by area.

## After – improved prompt
Explain how to calculate price per square foot from price_lakhs and area_sqft in Python. Include the conversion factor, zero-area validation and an example for 60 lakhs and 1200 sqft.

## After – illustrative response
Convert lakhs to rupees using 100000. Reject nonpositive area. Price per sqft = 60 × 100000 / 1200 = INR 5000.

## Evaluation
| Criterion (out of 5) | Before | After |
|---|---:|---:|
| Clarity | 2 | 5 |
| Completeness | 2 | 5 |
| Constraint adherence | 2 | 5 |
| Total | 6/15 | 15/15 |

The improved prompt specifies the task, context and expected constraints or output. Scores are illustrative self-assessment estimates, not trainer grades or measured model benchmarks. Responses are prepared examples for review and reproduction.
