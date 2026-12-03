#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 -I tests/ppc-quality-score-breakdown/expected.py

Each line prints the value computed from the data, the value written in expected.md
and OK or MISMATCH. The exit code is 1 if any number does not match.

The rules are the ones in skills/ppc-quality-score-breakdown/SKILL.md: Quality Score weighted by cost
(keywords with no score are left out and counted); share of cost on keywords scored 5 or lower; share of
cost where each part (expected CTR, ad relevance, landing page) is "Below average"; per ad group, the part
that is below average on the most cost is the first fix; pause candidates = score 3 or lower, cost at or
above the target cost per conversion and no conversion.
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent / "input"
TARGET_CPA = 40.0   # from prompt.md
BA = "Below average"

results = []


def check(label, got, want, tol=0.005):
    ok = abs(got - want) <= tol if isinstance(want, float) else got == want
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'} {label}: computed {got!r}, expected.md {want!r}")


rows = []
for r in csv.DictReader((HERE / "google-ads-keywords-2026-11.csv").open(encoding="utf-8")):
    rows.append(dict(plat="Google", kw=r["Keyword"], ag=r["Ad group"], qs=r["Quality Score"], ctr=r["Exp. CTR"],
                     rel=r["Ad relevance"], lp=r["Landing page exp."], cost=float(r["Cost"]), conv=int(r["Conversions"])))
for r in csv.DictReader((HERE / "microsoft-ads-keywords-2026-11.csv").open(encoding="utf-8")):
    rows.append(dict(plat="Microsoft", kw=r["Keyword"], ag=r["Ad group"], qs=r["Quality score"], ctr=r["Expected CTR"],
                     rel=r["Ad relevance"], lp=r["Landing page experience"], cost=float(r["Spend"]),
                     conv=int(r["Conversions"])))

scored = [r for r in rows if r["qs"] not in ("", "--")]
for r in scored:
    r["qs"] = int(r["qs"])

for plat, wqs, low, ctr, rel, lp, cost in (("Google", 6.31, 40.8, 39.4, 4.6, 37.2, 3228.0),
                                           ("Microsoft", 5.93, 37.3, 37.3, 7.8, 59.4, 610.0)):
    rs = [r for r in scored if r["plat"] == plat]
    c = sum(r["cost"] for r in rs)
    check(f"{plat}: cost of scored keywords", round(c, 2), cost)
    check(f"{plat}: Quality Score weighted by cost", round(sum(r["qs"] * r["cost"] for r in rs) / c, 2), wqs)
    check(f"{plat}: % of cost on score 5 or lower", round(sum(r["cost"] for r in rs if r["qs"] <= 5) / c * 100, 1), low)
    check(f"{plat}: % of cost, expected CTR below average", round(sum(r["cost"] for r in rs if r["ctr"] == BA) / c * 100, 1), ctr)
    check(f"{plat}: % of cost, ad relevance below average", round(sum(r["cost"] for r in rs if r["rel"] == BA) / c * 100, 1), rel)
    check(f"{plat}: % of cost, landing page below average", round(sum(r["cost"] for r in rs if r["lp"] == BA) / c * 100, 1), lp)

unscored = [r for r in rows if r not in scored]
check("keywords with no score (left out)", len(unscored), 1)
check("cost of keywords with no score", round(sum(r["cost"] for r in unscored), 2), 8.10)

ag = defaultdict(list)
for r in scored:
    ag[r["ag"]].append(r)
fam = ag["Family tents"]
fc = sum(r["cost"] for r in fam)
check("Family tents, both platforms: cost", round(fc, 2), 2061.0)
check("Family tents: % of cost, landing page below average", round(sum(r["cost"] for r in fam if r["lp"] == BA) / fc * 100, 1), 72.1)
check("Family tents: % of cost, expected CTR below average", round(sum(r["cost"] for r in fam if r["ctr"] == BA) / fc * 100, 1), 65.5)
check("Family tents: % of cost, ad relevance below average", round(sum(r["cost"] for r in fam if r["rel"] == BA) / fc * 100, 1), 0.0)
acc = [r for r in ag["Accessories"] if r["plat"] == "Google"]
ac = sum(r["cost"] for r in acc)
check("Accessories (Google): cost", round(ac, 2), 147.0)
check("Accessories (Google): % of cost, ad relevance below average", round(sum(r["cost"] for r in acc if r["rel"] == BA) / ac * 100, 1), 100.0)
check("Accessories (Google): % of cost, expected CTR below average", round(sum(r["cost"] for r in acc if r["ctr"] == BA) / ac * 100, 1), 69.4)

pause = [r for r in scored if r["qs"] <= 3 and r["cost"] >= TARGET_CPA and r["conv"] == 0]
check("pause candidates", sorted((r["plat"], r["kw"]) for r in pause), [("Google", "tent stakes"), ("Microsoft", "tent stakes")])
check("cost of pause candidates", round(sum(r["cost"] for r in pause), 2), 119.5)
watch = [r for r in scored if r["qs"] <= 3 and r not in pause]
check("score 3 or lower but under 40 spent (watch)", [(r["plat"], r["kw"]) for r in watch], [("Google", "camping lantern")])

print(f"\n{sum(results)} of {len(results)} numbers match.")
sys.exit(0 if all(results) else 1)
