#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 -I tests/ppc-bid-strategy-check/expected.py

Each line prints the value computed from the data, the value written in expected.md
and OK or MISMATCH. The exit code is 1 if any number does not match.

The rules are in skills/ppc-bid-strategy-check/SKILL.md.
R1 Google target strategy with fewer than 15 conversions is a review threshold. Microsoft uses
its documented 30-conversion minimum for the strategies below. Target ROAS also needs revenue.
R2 target CPA met with room (cost per conversion at most 0.8 x target) and 20%+ impression share lost to
rank -> raise the target up to 20%, never above the account target; R2b the same for target ROAS
(ROAS at least 1.2 x target), which needs the lost-to-rank figure;
R3 Maximize conversions without a target, cost per conversion at least 1.25 x the account target and 30+
conversions -> review a target at 0.9 x the current cost per conversion. Microsoft Search requires a switch.
R4 manual CPC with 30+ conversions -> test a target CPA at the current cost per conversion;
R5 Meta "Highest volume" with cost per result at least 1.25 x the account target and 50+ results -> test a
cost per result goal at 0.9 x the current cost per result.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent / "input"
ACCOUNT_CPA = 40.0   # from prompt.md

results = []


def check(label, got, want, tol=0.005):
    ok = abs(got - want) <= tol if isinstance(want, float) else got == want
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'} {label}: computed {got!r}, expected.md {want!r}")


def num(s):
    s = s.strip().rstrip("%")
    return None if s in ("", "--") else float(s)


camps = {}
for r in csv.DictReader((HERE / "google-ads-campaigns-bidding-2026-11.csv").open(encoding="utf-8")):
    camps[("Google", r["Campaign"])] = dict(strategy=r["Bid strategy type"], tcpa=num(r["Target CPA"]),
                                            troas=num(r["Target ROAS"]), cost=float(r["Cost"]), conv=int(r["Conversions"]),
                                            value=float(r["Conv. value"]), lost=num(r["Search lost IS (rank)"]))
for r in csv.DictReader((HERE / "microsoft-ads-campaigns-bidding-2026-11.csv").open(encoding="utf-8")):
    camps[("Microsoft", r["Campaign name"])] = dict(strategy=r["Bid strategy type"], tcpa=num(r["Target CPA"]),
                                                    troas=num(r["Target ROAS"]), cost=float(r["Spend"]),
                                                    conv=int(r["Conversions"]), value=float(r["Revenue"]),
                                                    lost=num(r["Impr. share lost to rank (%)"]))
for r in csv.DictReader((HERE / "meta-ads-campaigns-bidding-2026-11.csv").open(encoding="utf-8")):
    camps[("Meta", r["Campaign name"])] = dict(strategy=r["Bid strategy"], tcpa=num(r["Cost per result goal"]), troas=None,
                                               cost=float(r["Amount spent (EUR)"]), conv=int(r["Results"]), value=None,
                                               lost=None)

for k, c in camps.items():
    c["cpa"] = c["cost"] / c["conv"]
    c["roas"] = c["value"] / c["cost"] if c["value"] is not None else None
    s = c["strategy"]
    c["rule"], c["new"] = "no change", None
    platform, _ = k
    if platform == "Microsoft" and s in ("Maximize conversions", "Target CPA", "Target ROAS") and (
        c["conv"] < 30 or (s == "Target ROAS" and not c["value"])
    ):
        c["rule"] = "R1 Microsoft minimum"
    elif platform == "Google" and s in ("Target CPA", "Target ROAS") and c["conv"] < 15:
        c["rule"] = "R1 too little data"
    elif s == "Target CPA" and c["cpa"] <= 0.8 * c["tcpa"] and c["lost"] is not None and c["lost"] >= 20:
        c["rule"], c["new"] = "R2 raise target CPA", min(round(c["tcpa"] * 1.2, 2), ACCOUNT_CPA)
    elif s == "Target ROAS" and c["roas"] >= 1.2 * c["troas"] / 100:
        if c["lost"] is None:
            c["rule"] = "R2b room, lost to rank needed"
        elif c["lost"] >= 20:
            c["rule"] = "R2b lower target ROAS"
    elif s == "Maximize conversions" and c["cpa"] >= 1.25 * ACCOUNT_CPA and c["conv"] >= 30:
        c["rule"] = "R3 user switch" if platform == "Microsoft" else "R3 review target CPA"
        c["new"] = round(c["cpa"] * 0.9, 2)
    elif s == "Manual CPC" and c["conv"] >= 30:
        c["rule"], c["new"] = "R4 test target CPA", round(c["cpa"], 2)
    elif s == "Highest volume" and c["cpa"] >= 1.25 * ACCOUNT_CPA and c["conv"] >= 50:
        c["rule"], c["new"] = "R5 test cost per result goal", round(c["cpa"] * 0.9, 2)

g = lambda p, n: camps[(p, n)]
check("Google Generic: cost per conversion", round(g("Google", "Search - Generic tents")["cpa"], 2), 28.0)
check("Google Generic: rule", g("Google", "Search - Generic tents")["rule"], "R2 raise target CPA")
check("Google Generic: new target CPA (capped at 40)", g("Google", "Search - Generic tents")["new"], 40.0)
check("Google Backpacking: conversions", g("Google", "Search - Backpacking")["conv"], 9)
check("Google Backpacking: cost per conversion", round(g("Google", "Search - Backpacking")["cpa"], 2), 42.22)
check("Google Backpacking: rule", g("Google", "Search - Backpacking")["rule"], "R1 too little data")
check("Google PMax: ROAS", round(g("Google", "PMax - All products")["roas"], 2), 4.8)
check("Google PMax: rule", g("Google", "PMax - All products")["rule"], "R2b room, lost to rank needed")
check("Google Competitors: cost per conversion", round(g("Google", "Search - Competitors")["cpa"], 2), 35.0)
check("Google Competitors: rule", g("Google", "Search - Competitors")["rule"], "R4 test target CPA")
check("Google Brand: rule", g("Google", "Search - Brand")["rule"], "no change")
check("Microsoft Generic: cost per conversion", round(g("Microsoft", "Search - Generic tents")["cpa"], 2), 54.0)
check("Microsoft Generic: rule", g("Microsoft", "Search - Generic tents")["rule"], "R3 user switch")
check("Microsoft Generic: starting target CPA to consider", g("Microsoft", "Search - Generic tents")["new"], 48.6)
check("Microsoft Shopping: ROAS", round(g("Microsoft", "Shopping - All products")["roas"], 2), 3.3)
check("Microsoft Shopping: ROAS as % of target", round(g("Microsoft", "Shopping - All products")["roas"] / 3.5 * 100, 1), 94.3)
check("Microsoft Shopping: conversions", g("Microsoft", "Shopping - All products")["conv"], 22)
check("Microsoft Shopping: rule", g("Microsoft", "Shopping - All products")["rule"], "R1 Microsoft minimum")
check("Meta Catalog: cost per result", round(g("Meta", "Catalog - Dynamic product ads")["cpa"], 2), 63.0)
check("Meta Catalog: rule", g("Meta", "Catalog - Dynamic product ads")["rule"], "R5 test cost per result goal")
check("Meta Catalog: goal to test", g("Meta", "Catalog - Dynamic product ads")["new"], 56.7)
check("Meta Prospecting: cost per result", round(g("Meta", "Prospecting - Advantage+")["cpa"], 2), 39.87)
check("Meta Prospecting: rule", g("Meta", "Prospecting - Advantage+")["rule"], "no change")
check("Meta Retargeting: cost per result", round(g("Meta", "Retargeting - Site visitors 30d")["cpa"], 2), 17.54)
check("Meta Retargeting: rule", g("Meta", "Retargeting - Site visitors 30d")["rule"], "no change")
flagged = [k for k, c in camps.items() if c["rule"] != "no change"]
check("campaigns with a finding", len(flagged), 7)
check("spend in campaigns with a finding", round(sum(camps[k]["cost"] for k in flagged), 2), 32936.0)

print(f"\n{sum(results)} of {len(results)} numbers match.")
sys.exit(0 if all(results) else 1)
