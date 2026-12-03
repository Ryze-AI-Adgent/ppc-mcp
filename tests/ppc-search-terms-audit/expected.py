#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 -I tests/ppc-search-terms-audit/expected.py

Each line prints the value computed from the data, the value written in expected.md
and OK or MISMATCH. The exit code is 1 if any number does not match.

The rules are the ones in skills/ppc-search-terms-audit/SKILL.md, applied in this order per row:
1 a word the user excludes -> phrase negative on that word; 2 the same term in two or more ad groups of
one platform -> keep the cheapest cost per conversion, exact negative where it loses; 3 no conversion and
cost at or above the target cost per conversion -> exact negative; 4 three or more conversions at or under
the target, not yet an exact keyword -> add as exact keyword; 5 converting at 1.5 x target or more -> watch.
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent / "input"
TARGET_CPA = 40.0                                          # from prompt.md
EXCLUDED = ("used", "rental", "repair", "jobs", "free")    # from prompt.md

results = []


def check(label, got, want, tol=0.005):
    ok = abs(got - want) <= tol if isinstance(want, float) else got == want
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'} {label}: computed {got!r}, expected.md {want!r}")


rows = []
for r in csv.DictReader((HERE / "google-ads-search-terms-2026-11.csv").open(encoding="utf-8")):
    rows.append(dict(plat="Google", term=r["Search term"], camp=r["Campaign"], ag=r["Ad group"], kw=r["Keyword"],
                     exact=r["Match type"].startswith("Exact"), cost=float(r["Cost"]), conv=int(r["Conversions"])))
for r in csv.DictReader((HERE / "microsoft-ads-search-terms-2026-11.csv").open(encoding="utf-8")):
    rows.append(dict(plat="Microsoft", term=r["Search term"], camp=r["Campaign name"], ag=r["Ad group"], kw=r["Keyword"],
                     exact=r["Delivered match type"] == "Exact", cost=float(r["Spend"]), conv=int(r["Conversions"])))


def cpa(r):
    return r["cost"] / r["conv"] if r["conv"] else float("inf")


groups = defaultdict(list)
for r in rows:
    groups[(r["plat"], r["term"])].append(r)

for r in rows:
    words = r["term"].split()
    hit = [w for w in EXCLUDED if w in words]
    same = groups[(r["plat"], r["term"])]
    if hit:
        r["verdict"], r["word"] = "excluded word", hit[0]
    elif len(same) > 1 and r is not min(same, key=cpa):
        r["verdict"] = "overlap"
    elif r["conv"] == 0 and r["cost"] >= TARGET_CPA:
        r["verdict"] = "no conversion"
    elif r["conv"] >= 3 and cpa(r) <= TARGET_CPA and not (r["exact"] and r["kw"] == r["term"]):
        r["verdict"] = "add exact"
    elif r["conv"] and cpa(r) >= 1.5 * TARGET_CPA:
        r["verdict"] = "watch"
    else:
        r["verdict"] = "keep"


def pick(plat, verdict):
    return [r for r in rows if r["plat"] == plat and r["verdict"] == verdict]


def total(rs):
    return round(sum(r["cost"] for r in rs), 2)


for plat, cost_all, excl, nocv, over, add in (("Google", 1245.10, 125.70, 150.00, 138.40, 3),
                                              ("Microsoft", 319.40, 73.50, 46.80, 21.60, 1)):
    check(f"{plat}: cost of all search terms", total([r for r in rows if r["plat"] == plat]), cost_all)
    check(f"{plat}: cost of terms with an excluded word", total(pick(plat, "excluded word")), excl)
    check(f"{plat}: cost of terms with no conversion at or above 40", total(pick(plat, "no conversion")), nocv)
    check(f"{plat}: cost of overlapping terms in the losing ad group", total(pick(plat, "overlap")), over)
    check(f"{plat}: terms to add as exact keywords", len(pick(plat, "add exact")), add)

gw = total(pick("Google", "excluded word") + pick("Google", "no conversion"))
mw = total(pick("Microsoft", "excluded word") + pick("Microsoft", "no conversion"))
check("Google: zero-conversion spend to block", gw, 275.70)
check("Microsoft: zero-conversion spend to block", mw, 120.30)
check("both: zero-conversion spend to block", round(gw + mw, 2), 396.00)
check("Google: share of search term cost", round(gw / 1245.10 * 100, 1), 22.1)
check("Microsoft: share of search term cost", round(mw / 319.40 * 100, 1), 37.7)
check("excluded words seen in Google", sorted({r["word"] for r in pick("Google", "excluded word")}), ["jobs", "repair", "used"])
check("excluded words seen in Microsoft", sorted({r["word"] for r in pick("Microsoft", "excluded word")}), ["free", "rental"])
by = {(r["plat"], r["term"], r["ag"]): r for r in rows}
check("CPA backpacking tent 2 person, Backpacking tents", round(cpa(by[("Google", "backpacking tent 2 person", "Backpacking tents")]), 2), 35.0)
check("CPA backpacking tent 2 person, Family tents", round(cpa(by[("Google", "backpacking tent 2 person", "Family tents")]), 2), 86.4)
check("CPA trailpeak tents, Brand", round(cpa(by[("Google", "trailpeak tents", "Brand")]), 2), 3.6)
check("CPA trailpeak tents, Family tents", round(cpa(by[("Google", "trailpeak tents", "Family tents")]), 2), 26.0)
check("CPA trailpeak (Microsoft), Brand", round(cpa(by[("Microsoft", "trailpeak", "Brand")]), 2), 2.29)
check("CPA trailpeak (Microsoft), Family tents", round(cpa(by[("Microsoft", "trailpeak", "Family tents")]), 2), 21.6)
check("CPA 4 person tent", round(cpa(by[("Google", "4 person tent", "Family tents")]), 2), 28.0)
check("CPA camping tent sale", round(cpa(by[("Google", "camping tent sale", "Family tents")]), 2), 33.0)
check("CPA family tent 6 person", round(cpa(by[("Microsoft", "family tent 6 person", "Family tents")]), 2), 18.0)
check("verdict tent (watch)", by[("Google", "tent", "Family tents")]["verdict"], "watch")
check("CPA tent", round(cpa(by[("Google", "tent", "Family tents")]), 2), 66.0)
check("verdict tent footprint (keep)", by[("Google", "tent footprint", "Backpacking tents")]["verdict"], "keep")
check("verdict backpacking tent, Microsoft exact (keep)", by[("Microsoft", "backpacking tent", "Backpacking tents")]["verdict"], "keep")
check("negatives in total (5 words x 2 platforms + 3 overlap + 3 no-conversion)",
      5 * 2 + len(pick("Google", "overlap") + pick("Microsoft", "overlap"))
      + len(pick("Google", "no conversion") + pick("Microsoft", "no conversion")), 16)

print(f"\n{sum(results)} of {len(results)} numbers match.")
sys.exit(0 if all(results) else 1)
