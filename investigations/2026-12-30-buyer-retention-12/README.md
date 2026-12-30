# Every buyer spent 12% less. How did cuts reach 30%?

In two hypothetical software budgets, every buyer and every vendor went from $100 to $88. Cuts before increases totaled $24 in one case and $60 in the other. Nobody dropped a tool.

![Comparison of Cuts ($) by Budget](chart.png)

Zip reported 88 cents per prior dollar for standard software in the 12 months to October. Tomasz Tunguz used that figure as a net dollar retention benchmark in Shrink or Switch. I wanted to know what even a perfect breakdown by buyer and by vendor would leave out.

Imagine two buyers who each approved $50 for each of the same two tools last year. Each tool has a different vendor. In the first budget, every purchase falls to $44. In the second, one buyer approves $20 and $68. The other approves $68 and $20, in the same tool order.

Both budgets fall from $200 to $176. In the second, two $30 cuts are partly offset by two $18 increases. That's a 30% cut before increases, compared with 12% in the first budget.

To measure cuts, match each buyer to each tool across periods and add just the decreases before totaling by buyer or vendor. Once you have only those totals, even having both sets won't recover the answer.

Run `python3 analysis.py` in this folder to recompute Net drop ($) from the aggregate inputs in results.csv. See the method below for how to obtain the inputs.

| Budget | Cuts ($) | Increases ($) | Net drop ($) |
| --- | --- | --- | --- |
| Uniform cuts | 24 | 0 | 24 |
| Opposite shifts | 60 | 36 | 24 |

[Download the table](results.csv)

## How to reproduce it

Start with four $50 purchases. For each budget subtract each current amount from $50 and sum positive differences as cuts. Sum the magnitudes of negative differences as increases. Subtract increases from cuts for the net drop. Divide cuts by $200 for the gross cut rate. Check that each buyer and each vendor totals $88. As a crosscheck, cap each current purchase at $50 and subtract their capped sum from $200 to recover cuts.

## Limits

Synthetic approved purchases, not Zip transactions. Zip measures approved requests, not recognized vendor revenue. I used the reported ratio as a target without assuming Zip’s weighting. These examples cannot tell us actual cancellations, usage or causes of cuts.

## Sources

- [Zip October results, Companies are doubling up on AI while software stays flat](<https://zip.com/blog/enterprise-ai-spend-model-labs>)
- [Zip index methodology](<https://zip.com/ai-index>)
- [Tomasz Tunguz, Shrink or Switch, footnote 1](<https://tomtunguz.com/base-rates-for-ndr-in-2027>)

Grainwake Lab · 2026-12-30
