"""Compare job offers on a like-for-like, year-by-year basis. Standard library only.

Equity is the part people misjudge, so it is explicit: you set a *haircut* (the share of
the grant's stated value you actually trust), and a vesting schedule. Nothing here is advice.
"""

import argparse
import json
import sys


def yearly_equity(grant_value, vest_years=4, cliff_years=1.0, years=4, front_load=None):
    """Equity vesting per year. front_load: optional list of fractions per year (must sum to 1)."""
    if front_load:
        if abs(sum(front_load) - 1) > 1e-9:
            raise ValueError("front_load must sum to 1")
        sched = list(front_load) + [0.0] * max(0, years - len(front_load))
        return [grant_value * f for f in sched[:years]]
    out = []
    for y in range(1, years + 1):
        # monthly vesting after the cliff; nothing before the cliff date
        vested_by = min(y, vest_years) / vest_years if y >= cliff_years else 0.0
        vested_prev = min(y - 1, vest_years) / vest_years if (y - 1) >= cliff_years else 0.0
        if y - 1 < cliff_years <= y:  # cliff lands inside this year: catch up
            vested_prev = 0.0
        out.append(grant_value * (vested_by - vested_prev))
    return out


def offer_by_year(o, years=4):
    """o: dict with base, bonus_pct, equity_grant, equity_haircut, sign_on, vest_years, cliff_years."""
    base = o["base"]
    bonus = base * o.get("bonus_pct", 0) / 100
    equity = yearly_equity(o.get("equity_grant", 0) * o.get("equity_haircut", 1.0),
                           o.get("vest_years", 4), o.get("cliff_years", 1.0), years, o.get("front_load"))
    sign_on = o.get("sign_on", 0)
    rows = []
    for i in range(years):
        total = base + bonus + equity[i] + (sign_on if i == 0 else 0)
        rows.append({"year": i + 1, "base": base, "bonus": bonus, "equity": equity[i],
                     "sign_on": sign_on if i == 0 else 0, "total": total})
    return rows


def summarize(offers, years=4):
    out = []
    for o in offers:
        rows = offer_by_year(o, years)
        out.append({"name": o["name"], "rows": rows,
                    "average": sum(r["total"] for r in rows) / years,
                    "first_year": rows[0]["total"]})
    return sorted(out, key=lambda s: -s["average"])


def main(argv=None):
    p = argparse.ArgumentParser(prog="offer_compare", description=__doc__.split("\n")[0])
    p.add_argument("offers", help="JSON file: a list of offers (see examples/offers.json)")
    p.add_argument("--years", type=int, default=4)
    a = p.parse_args(argv)
    try:
        with open(a.offers, encoding="utf-8") as fh:
            offers = json.load(fh)
        res = summarize(offers, a.years)
    except (OSError, ValueError, KeyError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    print(f"{'offer':<18}" + "".join(f"{'year ' + str(i):>12}" for i in range(1, a.years + 1)) + f"{'average':>12}")
    for s in res:
        print(f"{s['name']:<18}" + "".join(f"{r['total']:>12,.0f}" for r in s["rows"]) + f"{s['average']:>12,.0f}")
    print("\nAll figures use YOUR haircut on equity. Compare currency, taxes, cost of living and benefits separately.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
