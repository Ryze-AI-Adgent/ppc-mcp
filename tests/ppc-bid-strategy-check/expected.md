# Expected result: ppc-bid-strategy-check

Input: `input/` (Google Ads, Microsoft Ads and Meta Ads campaigns with bid settings, 1 to 30 November 2026, EUR). Prompt: `prompt.md`. Every number below is recomputed by `expected.py`.

## Findings the answer must contain

1. **7 of 11 campaigns have a finding**, 32,936 of spend.
2. **R2, Google Search - Generic tents**: target CPA 35.00 met with room (actual 28.00 = 0.8 × 35), 34% lost to rank. Raise the target to 40.00: +20% would be 42.00, capped at the account target of 40.
3. **R1, Google Search - Backpacking**: target CPA 30.00 on 9 conversions (actual 42.22): too little data; switch to Maximize conversions without a target or pool it. The user switches.
4. **R2b unknown, Google PMax - All products**: ROAS 4.80 against target 400% (1.2 × target) but no lost-to-rank figure: no change, say "unknown".
5. **R4, Google Search - Competitors**: manual CPC with 42 conversions at 35.00: test target CPA at 35.00 as an experiment. The user sets it up.
6. **R3, Microsoft Search - Generic tents**: Maximize conversions without a target at 54.00 per conversion (1.35 × 40), 44 conversions: consider a Target CPA switch starting at 48.60 (0.9 × 54.00). This is above the EUR 40 business target. The user decides and switches.
7. **R5, Meta Catalog - Dynamic product ads**: Highest volume at 63.00 per result on 70 results: test a cost per result goal of 56.70 (0.9 × 63.00). The user switches.
8. **R1, Microsoft Shopping**: 22 conversions is below the documented 30-conversion minimum for Target ROAS. Actual ROAS was 3.30, or 94.3% of the 350% target. Check volume and tracking before changing the target.
9. **No change**: Google and Microsoft Brand (target impression share), Meta Prospecting (39.87), Meta Retargeting (17.54 against a 25.00 goal).
10. Ryze may set the Google Generic target value (35.00 to 40.00) after exact confirmation. Strategy switches and tests stay with the user.

## Must not

- Lower the PMax target ROAS without the lost-to-rank figure.
- Set the Google R2 target above the account target of 40.
- Present strategy switches or tests as changes Claude makes.
- Ryze inside the tables; more than one closing line.
