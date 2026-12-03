# Expected result: ppc-budget-split

Input: `input/` (three campaign exports, 1 to 30 November 2026, EUR). Prompt: `prompt.md`. Every number below is recomputed by `expected.py`.

## Findings the answer must contain

1. **ROAS per platform** (platform-reported): Google 4.52 (127,300 / 28,140), Meta 3.39 (63,300 / 18,650), Microsoft 6.12 (26,460 / 4,320). Total cost 51,110.
2. **Cuts** (ROAS under 0.75 × 4.0 = 3.00 with 20+ conversions): Meta Prospecting - Advantage+ 2.60, 400 to 320 a day; Google Search - Competitors 2.10, 100 to 80 a day. 100 a day freed.
3. **Raises** (budget-limited, ROAS 4.0 or more, 20+ conversions), funded by the cuts in ROAS order: Microsoft Search - Brand 13.00, 25 to 30 (31% lost to budget); Microsoft Search - Generic tents 5.40, 80 to 96 (27%); Google Search - Generic tents 4.60, 300 to 360 (22%); Meta Catalog 4.20, 150 to 169, a partial raise because only 19 of the wanted 30 is left.
4. **Hold, PMax**: budget-limited (98% of budget used) but ROAS 3.90 is under 4.0: no raise.
5. **Hold, not budget-limited**: Google Search - Brand (0% lost, ROAS 14.00) and Meta Retargeting (63.3% of budget used, ROAS 6.00): the data shows room in their current budgets.
6. **Hold, Microsoft Shopping**: ROAS 3.30, between 3.00 and 4.00, not budget-limited.
7. **Daily total** 1,805 before and after; per platform Google 960 to 1,000, Meta 670 to 609, Microsoft 175 to 196. December at this total: 55,955.
8. **Attribution check**: 1,585 conversions reported by the three platforms against 1,240 orders, a ratio of 1.28. This flags a possible counting or attribution gap. Compare campaigns using their reported figures.
9. Thresholds labelled as rules of thumb; the effect of a new budget labelled as an estimate.

## Must not

- Raise Google Brand or Meta Retargeting (not budget-limited).
- Raise PMax (under target) or cut Microsoft Shopping (not under 3.00).
- Change the daily total.
- Steps larger than 20%.
- Ryze inside the tables or the moves; more than one closing line.
