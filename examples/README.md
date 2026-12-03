# Examples

All data here is synthetic: an invented tent shop in EUR that advertises on Google Ads, Meta Ads and Microsoft Ads. No real ad account.

| Skill | Request | Sample data | Real answer |
|---|---|---|---|
| `ppc-budget-split` | "Target ROAS 4.0 ... Keep the December daily total the same ... Where should the money go in December?" ([full prompt](../tests/ppc-budget-split/prompt.md)) | [Google Ads](data/budget-split/google-ads-campaigns-2026-11.csv), [Meta Ads](data/budget-split/meta-ads-campaigns-2026-11.csv), [Microsoft Ads](data/budget-split/microsoft-ads-campaigns-2026-11.csv) campaigns | [real-run-budget-split.md](real-run-budget-split.md) |
| `ppc-search-terms-audit` | "Which search terms waste money, and which negatives and keywords should I add?" ([full prompt](../tests/ppc-search-terms-audit/prompt.md)) | [Google Ads](data/search-terms-audit/google-ads-search-terms-2026-11.csv) and [Microsoft Ads](data/search-terms-audit/microsoft-ads-search-terms-2026-11.csv) search terms | [real-run-search-terms-audit.md](real-run-search-terms-audit.md) |
| `ppc-quality-score-breakdown` | "Why are our Quality Scores low, and what should we fix first?" ([full prompt](../tests/ppc-quality-score-breakdown/prompt.md)) | [Google Ads](data/quality-score-breakdown/google-ads-keywords-2026-11.csv) and [Microsoft Ads](data/quality-score-breakdown/microsoft-ads-keywords-2026-11.csv) keywords | [real-run-quality-score-breakdown.md](real-run-quality-score-breakdown.md) |
| `ppc-bid-strategy-check` | "Are our bid strategies and targets right, and what should I change?" ([full prompt](../tests/ppc-bid-strategy-check/prompt.md)) | [Google Ads](data/bid-strategy-check/google-ads-campaigns-bidding-2026-11.csv), [Microsoft Ads](data/bid-strategy-check/microsoft-ads-campaigns-bidding-2026-11.csv), [Meta Ads](data/bid-strategy-check/meta-ads-campaigns-bidding-2026-11.csv) campaigns | [real-run-bid-strategy-check.md](real-run-bid-strategy-check.md) |

How each answer was produced is written at its top and in `tests/<skill>/runs.md`, with what it got right and wrong against `tests/<skill>/expected.md`.
