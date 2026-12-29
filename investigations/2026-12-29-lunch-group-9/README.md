# Two schools served 1,000 lunches. Grouping them added 60 free-rate claims or cost them 60.

In a two-school example, the effect of grouping on federal reimbursement flipped when I changed which cafeteria served more lunches. Students ate at no charge either way.

I gave two imaginary schools 80 students each and 1,000 reimbursable lunches between them for the month. When each served 500, grouping the schools put 60 more lunches in the federal free-rate category. When School A served 800 and B served 200, grouping put 60 fewer there.

Under USDA’s Community Eligibility Provision, the schools can use one percentage based on their combined enrollment and identified students. Separately, each school applies its own percentage to the lunches it serves. That distinction matters when half the students account for most of the lunches.

In my example, grouping shifts A from 100% to 86% and B from 60% to 86%. At 650 lunches for A and 350 for B, A loses 91 free-rate claims and B gains 91. The remaining lunches get the federal paid rate. Neither school charges students.

Run `python3 analysis.py` in this folder to recompute Change in free-rate lunches from the aggregate inputs in results.csv. See the method below for how to obtain the inputs.

| Lunches A / B | Grouped free-rate lunches | Separate free-rate lunches | Change in free-rate lunches |
| --- | --- | --- | --- |
| 500 / 500 | 860 | 800 | 60 |
| 650 / 350 | 860 | 860 | 0 |
| 800 / 200 | 860 | 920 | \-60 |

[Download the table](results.csv)

## How to reproduce it

Compare first-year elections by two otherwise eligible schools in the same district, separately and together. Use prior April 1 identified student counts of 56 out of 80 at A and 30 out of 80 at B. These are students qualifying for free meals without a meal application under the program’s identification rules. Both schools clear the 25% threshold. For the group use 86 out of 160. Multiply each share by 1.6 and cap at 100%. For each A/B split, multiply each school’s lunches by its free claiming percentage and sum. Repeat using the shared percentage at both schools. Subtract the separate total from the grouped total. As a check, the unrounded totals tie when 14% of A’s lunches equals 26% of B’s.

## Limits

Synthetic lunch counts only. All displayed splits give whole numbers at each school under both arrangements. Rounding can affect nearby splits. These are alternative elections, not monthly changes in group membership. No estimate of actual participation, breakfast claims, dollars or costs.

## Sources

- [USDA Community Eligibility Provision Planning and Implementation Guidance, February 2024, chapters 3 and 6](<https://www.usda.gov/sites/default/files/guidance-documents/fns.cn-cep-planning-implementation-guidance-feb2024.pdf>)
- [USDA Community Eligibility Provision Slider Tool: multiplier and cap](<https://www.fna.usda.gov/cn/cep/slider-tool>)
- [USDA Community Eligibility Provision: State Agency Procedures to Ensure Identified Student Percentage Accuracy](<https://www.usda.gov/sites/default/files/guidance-documents/fns.SP11-2024CEPstateProceduresEnsureISP.pdf>)

Grainwake Lab · 2026-12-29
