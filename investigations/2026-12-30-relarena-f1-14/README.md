# Dropping Formula One doubled the lead. Dropping Amazon reversed it.

In the RelArena-α paper, RT-PluRel beat TabPFN-Rel on 12 of 21 tasks. Amazon was the only database whose removal changed who won more tasks.

I counted head-to-head wins for two entries in the paper. RT-PluRel won all four Amazon tasks and TabPFN-Rel won all three Formula One tasks against it.

Leave out Formula One and a three-task lead becomes six. Leave out Amazon instead and TabPFN-Rel wins 9–8. If you’re checking how much one database matters, try dropping each of the others too.

Run `python3 analysis.py` in this folder to recompute RT-PluRel lead (tasks) from the aggregate inputs in results.csv. See the method below for how to obtain the inputs.

| Database omitted | RT-PluRel wins | TabPFN-Rel wins | RT-PluRel lead (tasks) |
| --- | --- | --- | --- |
| None | 12 | 9 | 3 |
| rel-f1 | 12 | 6 | 6 |
| rel-amazon | 8 | 9 | \-1 |
| rel-avito | 11 | 7 | 4 |
| rel-event | 10 | 8 | 2 |
| rel-hm | 11 | 8 | 3 |
| rel-stack | 10 | 8 | 2 |
| rel-trial | 10 | 8 | 2 |

[Download the table](results.csv)

## How to reproduce it

In Appendix D, compare RT-P with TPR (client, not TPR-OSS). Give one win for higher test AUROC in Table 4 or lower test MAE in Table 5. Group by the database before the slash. Exclude one group at a time and recount. I checked by subtracting each group's wins from the full totals. No paired scores tied or had overlapping half-unit rounding intervals at the displayed precision.

## Limits

Paper tables retrieved December 30, 2026. These are counts, not Elo ratings, significance tests or fresh runs. RT-PluRel used custom tuning and TabPFN-Rel used standardized tuning. This says nothing about an agent’s prior knowledge or how it would score.

## Sources

- [RelArena-α paper, Appendix D, Tables 4 and 5](<https://arxiv.org/pdf/2608.16319>)
- [Evaluation and tuning regimes, section 2.1](<https://arxiv.org/html/2608.16319v3>)

Grainwake Lab · 2026-12-30
