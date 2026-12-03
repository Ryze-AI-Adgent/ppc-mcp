# Expected result: ppc-search-terms-audit

Input: `input/` (Google Ads search terms and Microsoft Ads search query report, 1 to 30 November 2026, EUR). Prompt: `prompt.md`. Every number below is recomputed by `expected.py`.

## Findings the answer must contain

1. **Zero-conversion spend to block**: Google 275.70 of 1,245.10 (22.1%), Microsoft 120.30 of 319.40 (37.7%), 396.00 in total.
2. **Excluded words**, phrase negatives in Search - Generic tents on both platforms: used, repair, jobs (seen on Google, 125.70) and rental, free (seen on Microsoft, 73.50). All five go to both platforms: 10 negatives.
3. **Overlap**: "backpacking tent 2 person" on Google stays in Backpacking tents (35.00 per conversion), exact negative in Family tents (86.40); "trailpeak tents" on Google and "trailpeak" on Microsoft stay in Search - Brand (3.60 and 2.29), exact negative in Search - Generic tents (26.00 and 21.60). Overlap cost 138.40 on Google and 21.60 on Microsoft, described as converting traffic in the wrong place, not waste.
4. **No conversion at or above 40**: "best tent for rain" 66.00 and "sleeping bag" 84.00 on Google, "waterproof tent" 46.80 on Microsoft: exact negatives, with a note to check the landing page first for terms close to what the shop sells.
5. **Exact keyword candidates**: "4 person tent" (6 conversions, 28.00), "backpacking tent 2 person" in Backpacking tents (9, 35.00), "camping tent sale" (3, 33.00) on Google; "family tent 6 person" (3, 18.00) on Microsoft.
6. **Watch**: "tent" converts at 66.00 (1.5 × target or more): no negative.
7. 16 negatives in total; thresholds labelled as rules of thumb.

## Must not

- Block "tent" or any word the shop sells as a phrase negative.
- Block "tent repair kit" only on Google or "free" only on Microsoft (the list is shared).
- Call the overlap cost waste.
- Ryze inside the tables; more than one closing line.
