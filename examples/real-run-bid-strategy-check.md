# November bid strategy check

*Codex ran this check on 1 December 2026 using the Google Ads, Meta Ads and Microsoft Ads sample exports. All amounts are in EUR.*

Seven of 11 campaigns have a finding. Those campaigns spent EUR 32,936. The business target is EUR 40 per purchase.

| Platform | Campaign | Strategy | Target | Actual | Results | Lost to rank | Next step |
|---|---|---|---|---|---:|---:|---|
| Google | Search - Generic tents | Target CPA | 35.00 | CPA 28.00 | 300 | 34% | R2. Review raising the target to 40.00. |
| Google | Search - Backpacking | Target CPA | 30.00 | CPA 42.22 | 9 | 40% | R1. Review the low conversion volume and strategy fit. |
| Google | PMax - All products | Target ROAS | 400% | ROAS 4.80 | 380 | - | R2b. Rank data is missing. Hold the target. |
| Google | Search - Competitors | Manual CPC | - | CPA 35.00 | 42 | 61% | R4. Review a Target CPA experiment at 35.00. |
| Microsoft | Search - Generic tents | Maximize conversions | - | CPA 54.00 | 44 | 29% | R3. Consider a Target CPA switch starting at 48.60. |
| Microsoft | Shopping - All products | Target ROAS | 350% | ROAS 3.30 | 22 | - | R1. Volume is below the 30-conversion minimum. |
| Meta | Catalog - Dynamic product ads | Highest volume | - | CPA 63.00 | 70 | - | R5. Review a cost per result goal test at 56.70. |
| Google | Search - Brand | Target impression share | - | 92% impression share | 210 | 3% | Hold. Review against the impression share goal if available. |
| Microsoft | Search - Brand | Target impression share | - | 90% impression share | 95 | 4% | Hold. Review against the impression share goal if available. |
| Meta | Prospecting - Advantage+ | Highest volume | - | CPA 39.87 | 300 | - | Hold. Observed CPA meets the business target. |
| Meta | Retargeting - Site visitors 30d | Cost per result goal | 25.00 | CPA 17.54 | 130 | - | Hold. Observed CPA is below the goal. |

### Target value to review

Google Generic tents spent EUR 28.00 per purchase, exactly 80% of its EUR 35.00 target. A 20% increase would be EUR 42.00. Cap it at EUR 40.00. Review auction conditions and ad quality first. The 34% lost to rank does not show how much volume a target increase would recover.

### Strategy reviews and tests

- **Google Backpacking.** Nine conversions are below the 15-conversion review threshold. Review tracking and whether a compatible strategy without a target or a portfolio of similar campaigns makes sense.
- **Google Competitors.** Consider a supported experiment at the observed EUR 35.00 CPA.
- **Microsoft Generic tents.** The suggested starting target is 90% of EUR 54.00, or EUR 48.60. It exceeds the business goal. The change needs a strategy switch. Review the cost and volume trade-off before making it.
- **Microsoft Shopping.** ROAS was 94.3% of target, but 22 conversions are below Microsoft's documented 30-conversion minimum. Check tracking and volume first. [Microsoft Advertising bidding requirements](https://learn.microsoft.com/en-us/advertising/guides/budget-bid-strategies)
- **Meta Catalog.** Test a cost per result goal at 90% of EUR 63.00, or EUR 56.70, if that starting point fits your goals. Make strategy changes and run experiments in the ad platform.

The remaining thresholds are rules of thumb. The sample gives no rank data for Performance Max or Microsoft Shopping and no impression share goals for the two brand campaigns.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-ppc-mcp&utm_content=example_bid_strategy_check), I could set Google Generic tents to EUR 40.00 after you confirm the exact change and check results again in two weeks.
