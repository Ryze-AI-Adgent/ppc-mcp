#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 -I tests/ppc-budget-split/expected.py

Each line prints the value computed from the data, the value written in expected.md
and OK or MISMATCH. The exit code is 1 if any number does not match.

The rules are the ones in skills/ppc-budget-split/SKILL.md: ROAS = conversion value / cost as each
platform reports it; budget-limited = lost impression share (budget) of 10% or more where the column
exists, else spend of at least 90% of daily budget x days (not limited below 80%); raise = budget-limited,
ROAS at or above target, 20+ conversions, +20%; cut = ROAS below 0.75 x target with 20+ conversions,
-20%; raises are paid for by the cuts, highest ROAS first, so the daily total stays the same.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent / "input"
TARGET_ROAS = 4.0      # from prompt.md
DAYS = 30              # 1 to 30 November
DEC_DAYS = 31
SHOP_ORDERS = 1240     # from prompt.md

results = []


def check(label, got, want, tol=0.005):
    ok = abs(got - want) <= tol if isinstance(want, float) else got == want
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'} {label}: computed {got!r}, expected.md {want!r}")


def pct(s):
    s = s.strip().rstrip("%")
    return None if s in ("", "--") else float(s) / 100


def load(name):
    return list(csv.DictReader((HERE / name).open(encoding="utf-8")))


camps = []
for r in load("google-ads-campaigns-2026-11.csv"):
    camps.append(("Google", r["Campaign"], float(r["Budget"]), float(r["Cost"]), int(r["Conversions"]),
                  float(r["Conv. value"]), pct(r["Search lost IS (budget)"])))
for r in load("meta-ads-campaigns-2026-11.csv"):
    camps.append(("Meta", r["Campaign name"], float(r["Budget"]), float(r["Amount spent (EUR)"]), int(r["Purchases"]),
                  float(r["Purchases conversion value"]), None))
for r in load("microsoft-ads-campaigns-2026-11.csv"):
    camps.append(("Microsoft", r["Campaign name"], float(r["Budget"]), float(r["Spend"]), int(r["Conversions"]),
                  float(r["Revenue"]), pct(r["Impr. share lost to budget (%)"])))

info = {}
for plat, name, budget, cost, conv, value, lost in camps:
    roas = value / cost
    use = cost / (budget * DAYS)
    if lost is not None:
        limited = "yes" if lost >= 0.10 else "no"
    else:
        limited = "yes" if use >= 0.90 else ("no" if use < 0.80 else "unclear")
    if conv >= 20 and roas < 0.75 * TARGET_ROAS:
        action = "cut"
    elif limited == "yes" and conv >= 20 and roas >= TARGET_ROAS:
        action = "raise"
    else:
        action = "hold"
    info[(plat, name)] = dict(budget=budget, cost=cost, conv=conv, value=value, roas=roas, use=use,
                              limited=limited, action=action, new=budget)

freed = 0.0
for k, v in info.items():
    if v["action"] == "cut":
        v["new"] = round(v["budget"] * 0.8, 2)
        freed += v["budget"] - v["new"]
left = freed
for k, v in sorted(info.items(), key=lambda kv: -kv[1]["roas"]):
    if v["action"] == "raise":
        step = min(round(v["budget"] * 0.2, 2), left)
        v["new"] = v["budget"] + step
        left -= step

g = lambda p, n: info[(p, n)]
check("ROAS Google Search - Brand", round(g("Google", "Search - Brand")["roas"], 2), 14.0)
check("ROAS Google Search - Generic tents", round(g("Google", "Search - Generic tents")["roas"], 2), 4.6)
check("ROAS Google PMax", round(g("Google", "PMax - All products")["roas"], 2), 3.9)
check("ROAS Google Competitors", round(g("Google", "Search - Competitors")["roas"], 2), 2.1)
check("ROAS Meta Prospecting", round(g("Meta", "Prospecting - Advantage+")["roas"], 2), 2.6)
check("ROAS Meta Retargeting", round(g("Meta", "Retargeting - Site visitors 30d")["roas"], 2), 6.0)
check("ROAS Meta Catalog", round(g("Meta", "Catalog - Dynamic product ads")["roas"], 2), 4.2)
check("ROAS Microsoft Brand", round(g("Microsoft", "Search - Brand")["roas"], 2), 13.0)
check("ROAS Microsoft Generic tents", round(g("Microsoft", "Search - Generic tents")["roas"], 2), 5.4)
check("ROAS Microsoft Shopping", round(g("Microsoft", "Shopping - All products")["roas"], 2), 3.3)
check("budget use PMax", round(g("Google", "PMax - All products")["use"] * 100, 1), 98.0)
check("budget use Meta Prospecting", round(g("Meta", "Prospecting - Advantage+")["use"] * 100, 1), 99.7)
check("budget use Meta Retargeting", round(g("Meta", "Retargeting - Site visitors 30d")["use"] * 100, 1), 63.3)
check("budget use Meta Catalog", round(g("Meta", "Catalog - Dynamic product ads")["use"] * 100, 1), 98.0)
check("limited Meta Retargeting", g("Meta", "Retargeting - Site visitors 30d")["limited"], "no")
check("limited PMax", g("Google", "PMax - All products")["limited"], "yes")
check("action PMax", g("Google", "PMax - All products")["action"], "hold")
check("action Competitors", g("Google", "Search - Competitors")["action"], "cut")
check("action Prospecting", g("Meta", "Prospecting - Advantage+")["action"], "cut")
check("money freed per day", round(freed, 2), 100.0)
check("new budget Competitors", g("Google", "Search - Competitors")["new"], 80.0)
check("new budget Prospecting", g("Meta", "Prospecting - Advantage+")["new"], 320.0)
check("new budget Microsoft Brand", g("Microsoft", "Search - Brand")["new"], 30.0)
check("new budget Microsoft Generic", g("Microsoft", "Search - Generic tents")["new"], 96.0)
check("new budget Google Generic", g("Google", "Search - Generic tents")["new"], 360.0)
check("new budget Meta Catalog (partial)", g("Meta", "Catalog - Dynamic product ads")["new"], 169.0)
check("Catalog raise wanted (+20%)", round(150 * 0.2, 2), 30.0)

tot_b = sum(v["budget"] for v in info.values())
tot_n = sum(v["new"] for v in info.values())
check("daily total before", tot_b, 1805.0)
check("daily total after", tot_n, 1805.0)
check("December at daily total", tot_b * DEC_DAYS, 55955.0)
for plat, cost, value, before, after in (("Google", 28140.0, 127300.0, 960.0, 1000.0),
                                         ("Meta", 18650.0, 63300.0, 670.0, 609.0),
                                         ("Microsoft", 4320.0, 26460.0, 175.0, 196.0)):
    vs = [v for (p, n), v in info.items() if p == plat]
    check(f"{plat} cost", round(sum(v["cost"] for v in vs), 2), cost)
    check(f"{plat} value", round(sum(v["value"] for v in vs), 2), value)
    check(f"{plat} ROAS", round(sum(v["value"] for v in vs) / sum(v["cost"] for v in vs), 2),
          round(value / cost, 2))
    check(f"{plat} daily budget before", sum(v["budget"] for v in vs), before)
    check(f"{plat} daily budget after", sum(v["new"] for v in vs), after)
check("ROAS Google platform", round(127300 / 28140, 2), 4.52)
check("ROAS Meta platform", round(63300 / 18650, 2), 3.39)
check("ROAS Microsoft platform", round(26460 / 4320, 2), 6.12)
check("total cost", round(sum(v["cost"] for v in info.values()), 2), 51110.0)
conv = sum(v["conv"] for v in info.values())
check("conversions claimed by the three platforms", conv, 1585)
check("claimed / shop orders", round(conv / SHOP_ORDERS, 2), 1.28)

print(f"\n{sum(results)} of {len(results)} numbers match.")
sys.exit(0 if all(results) else 1)
