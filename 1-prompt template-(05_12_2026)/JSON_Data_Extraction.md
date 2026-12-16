# JSON Data Extraction

## Before – original prompt
Extract property details.

## Before – illustrative response
2 BHK, Sholinganallur, 60 lakhs.

## After – improved prompt
Extract locality, bhk, area_sqft and price_lakhs from: A 2 BHK in Sholinganallur costs 60 lakhs. Return only valid JSON, using null for missing values.

## After – illustrative response
{"locality":"Sholinganallur","bhk":2,"area_sqft":null,"price_lakhs":60}

## Evaluation
| Criterion (out of 5) | Before | After |
|---|---:|---:|
| Clarity | 2 | 5 |
| Completeness | 2 | 5 |
| Constraint adherence | 2 | 5 |
| Total | 6/15 | 15/15 |

The improved prompt specifies the task, context and expected constraints or output. Scores are illustrative self-assessment estimates, not trainer grades or measured model benchmarks. Responses are prepared examples for review and reproduction.
