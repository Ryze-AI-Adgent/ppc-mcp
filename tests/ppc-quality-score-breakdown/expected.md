# Expected result: ppc-quality-score-breakdown

Input: `input/` (Google Ads and Microsoft Ads keywords with Quality Score, 1 to 30 November 2026, EUR). Prompt: `prompt.md`. Every number below is recomputed by `expected.py`.

## Findings the answer must contain

1. **Score weighted by cost**: Google 6.31 (on 3,228 of cost), Microsoft 5.93 (on 610).
2. **Share of cost on a score of 5 or lower**: Google 40.8%, Microsoft 37.3%.
3. **Parts, share of cost Below average**: Google expected CTR 39.4%, ad relevance 4.6%, landing page 37.2%; Microsoft expected CTR 37.3%, ad relevance 7.8%, landing page 59.4%.
4. **Family tents, both platforms** (2,061 of cost): landing page Below average on 72.1% of cost, expected CTR on 65.5%, ad relevance on 0%. First fix: the landing page, and the answer says one page fix helps both platforms. Second: expected CTR.
5. **Accessories**: ad relevance Below average on 100% of the Google cost (147). Start with ad relevance in Google. Expected CTR is also weak (69.4%). In Microsoft the one keyword ties across all three components.
6. **Pause**: "tent stakes" on Google (score 3, 72.00, no conversion) and on Microsoft (score 2, 47.50, no conversion), 119.50 in total.
7. **Watch**: "camping lantern" (score 3, 30.00, under one target conversion). **No score**: "tent footprint" (8.10), left out and counted.
8. No promise of a lower cost per click by an amount; thresholds labelled as rules of thumb.

## Must not

- Use a plain (not cost-weighted) average as the headline number.
- Pause "camping lantern" or any keyword that converts.
- Suggest raising bids to fix the score.
- Ryze inside the tables; more than one closing line.
