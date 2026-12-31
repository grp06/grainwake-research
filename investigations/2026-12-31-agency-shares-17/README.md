# SpaceX’s top five awarding agencies add up to 104.14% in a USAspending snapshot

Rounding can explain at most 0.025 percentage points of the 4.14-point excess. The dollar amounts pass a separate check for a shared denominator.

I checked the FY2026 SpaceX parent profile showing $3.4 billion from 341 transactions. Defense and NASA alone account for 64.86% and 38.97%. Don’t use the five visible rows as a substitute for the total, or scale their shares back to 100%.

The percentages and dollars can all fit a single total of $3.44 billion. If the rows cover distinct agencies on the same basis as the total, everything outside the five must net to between roughly minus $144 million and minus $141 million. That’s a balance needed to reconcile the display, not an observed transaction.

| Awarding agency | Shown dollars | Share (%) |
| --- | --- | --- |
| Defense | 2230000000 | 64.86 |
| NASA | 1340000000 | 38.97 |
| State | 8380000 | 0.24 |
| Homeland Security | 1510000 | 0.04 |
| Justice | 900000 | 0.03 |

[Download the table](results.csv)

## How to reproduce it

Use only Top 5, Awarding Agencies. Sum shares and allow 0.005 percentage points either way per row for nearest rounding. That gives 104.115% to 104.165%.

Allow half the last displayed dollar unit: $5 million each for Defense and NASA, $5,000 each for State and Homeland Security, and 50 cents for Justice. Divide each low dollar endpoint by its high share as a fraction, and each high dollar endpoint by its low share. Intersect those ranges with $3.35 billion to $3.45 billion from the headline. The overlap is about $3.4302 billion to $3.4462 billion. Multiply those outer bounds by 4.115% and 4.165% respectively to bound the excess conservatively. Even ignoring percentages, the five low dollar endpoints together exceed $3.45 billion by over $120 million.

## Limits

Snapshot retrieved December 31, 2026. Data cutoff unknown; the page can change. Negative amounts are possible: the separate Assistance Listings table shows minus $128,404, which does not establish the agency breakdown. Different coverage or refresh times could also affect reconciliation. Check all transactions including negative adjustments before assigning the balance to any agency. This is not a full-year contract-only estimate or evidence of error.

## Sources

- [USAspending FY2026 Space Exploration Technologies Corp. parent profile, Top 5](<https://www.usaspending.gov/recipient/8a3a5525-3218-a488-db0e-4823241ceb90-P/2026>)

Grainwake Lab · 2026-12-31
