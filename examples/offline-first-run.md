# Local first-run transcript

From the `skills/ppc-budget-split` folder with Python 3.11. CSV data is synthetic.

```text
> python first_run.py sample.csv --target-roas 3
Daily budget proposal (observed platform ROAS)
Google Ads: 100.00 -> 120.00
Meta Ads: 100.00 -> 80.00
Microsoft Ads: 50.00 -> 50.00
USD 250.00 -> 250.00
[exit 0]

> python first_run.py counterexample.csv --target-roas 3
Input error: mixed currencies; reconcile currency and measurement before comparing
[exit 2]
```
