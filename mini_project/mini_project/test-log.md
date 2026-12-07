# Test log — AI-26 Real Estate Listing Assistant

**Status:** Test cases prepared; execution results are intentionally left pending. Run each test in the local app and replace Pending with Pass/Fail and observations. Do not report tests as passed before running them.

| # | Input / action | Expected result | Actual result | Notes |
|---|---|---|---|---|
| 1 | Search 2 BHK in Velachery under 85 lakhs | Extraction editable; Pandas filters rows within budget, locality and BHK | Pending | Normal |
| 2 | Search full-furnished homes with lift | Furnishing and amenity filters applied | Pending | Normal |
| 3 | Browse all 3 BHK listings | Only 3 BHK cards appear | Pending | Normal |
| 4 | Compare a listing with its locality average | Correct signed difference based on Pandas average | Pending | Normal |
| 5 | Generate description for a listing with amenities | Description references only source-row facts | Pending | Normal |
| 6 | Budget below every listing | Empty-state warning; no fabricated recommendations | Pending | Edge |
| 7 | Must-have amenity absent from all results | Zero matches with helpful message | Pending | Edge |
| 8 | Select listing with blank amenities (RE017) | Displays no amenities; description must not invent them | Pending | Edge |
| 9 | Buyer request is vague: “Find me a nice home” | Missing preferences remain null; user can edit filters | Pending | Vague |
| 10 | Upload CSV missing `price_lakhs` | Clear missing-column error; app stops safely | Pending | Invalid file |

## One prompt improvement and re-test
**Improvement:** Description prompt explicitly says exactly 70 words and prohibits claims not present in the row; application includes a conservative unsupported-claim check.
**Re-test result:** Pending — generate descriptions for a populated and blank-amenities row, compare every claim against the source row, and record whether the change improved results.
