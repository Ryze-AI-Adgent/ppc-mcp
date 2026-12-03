import argparse
import csv
from pathlib import Path


from decimal import Decimal, ROUND_DOWN

DESCRIPTION = "Reallocate a fixed daily PPC budget within approved channel bounds."
CENT = Decimal("0.01")


def analyze(args):
    target = args.target_roas
    if not target.is_finite() or target <= 0:
        raise ValueError("target ROAS must be positive and finite")
    fields = "channel,currency,daily_budget,spend,conversion_value,days,budget_limited,min_daily,max_daily,conversions"
    rows = read_rows(args.input, fields)
    currencies = {row["currency"] for row in rows}
    if len(currencies) != 1:
        raise ValueError("mixed currencies; reconcile currency and measurement before comparing")
    days = {int(row["days"]) for row in rows}
    if len(days) != 1 or min(days) <= 0:
        raise ValueError("provide one matching positive reporting period")
    before, after, donors, receivers = {}, {}, [], []
    for row in rows:
        channel = row["channel"]
        current, floor, ceiling, spend, value = (
            Decimal(row[field]) for field in ("daily_budget", "min_daily", "max_daily", "spend", "conversion_value")
        )
        conversions = int(row["conversions"])
        if any(not n.is_finite() or n < 0 for n in (current, floor, ceiling, spend, value)):
            raise ValueError(f"invalid amount for {channel}")
        if channel in before or not floor <= current <= ceiling or conversions < 0:
            raise ValueError(f"duplicate channel or invalid bounds/counts for {channel}")
        if any(n != n.quantize(CENT) for n in (current, floor, ceiling)):
            raise ValueError(f"budgets must use whole cents for {channel}")
        if row["budget_limited"] not in {"true", "false", "unknown"}:
            raise ValueError(f"invalid budget-limited status for {channel}")
        before[channel] = after[channel] = current
        if not spend or conversions < 20:
            continue
        roas = value / spend
        cap = (current * Decimal("0.20")).quantize(CENT, rounding=ROUND_DOWN)
        if roas < target * Decimal("0.75"):
            donors.append((roas, channel, min(cap, current - floor)))
        elif roas >= target and row["budget_limited"] == "true":
            receivers.append((-roas, channel, min(cap, ceiling - current)))

    remaining = min(sum(r[2] for r in donors), sum(r[2] for r in receivers))
    for candidates, direction in ((donors, -1), (receivers, 1)):
        balance = remaining
        for _, channel, cap in sorted(candidates):
            change = min(cap, balance)
            balance -= change
            after[channel] += direction * change
    lines = ["Daily budget proposal (observed platform ROAS)"]
    lines.extend(f"{channel}: {before[channel]:.2f} -> {after[channel]:.2f}" for channel in sorted(before))
    lines.append(f"{next(iter(currencies))} {sum(before.values()):.2f} -> {sum(after.values()):.2f}")
    return lines


def read_rows(path, fields):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != fields.split(","):
            raise ValueError(f"expected columns: {fields}")
        rows = list(reader)
    if not rows or any(None in row or not all(row.values()) for row in rows):
        raise ValueError("CSV has no data or contains incomplete rows")
    return rows


def main():
    parser = argparse.ArgumentParser(description=DESCRIPTION)
    parser.add_argument("input", type=Path)
    parser.add_argument("--target-roas", type=Decimal, default=Decimal("3"))
    args = parser.parse_args()
    try:
        lines = analyze(args)
    except (OSError, ValueError, ArithmeticError) as error:
        parser.exit(2, f"Input error: {error}\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
