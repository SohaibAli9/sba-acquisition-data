"""Cross-check this snapshot using just the Python standard library."""
import csv
from decimal import Decimal
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


totals = {}
for name, key, size in [
    ("lenders", "lender", 891), ("small", "lender", 775),
    ("states", "state", 53), ("industries", "industry", 41),
]:
    historical = name == "industries"
    metric = "reported_charge_offs" if historical else "approved_usd"
    period = "FY2018-FY2021" if historical else "2024-10-01 to 2026-09-30"
    with Path(__file__).with_name(name + ".csv").open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        check(reader.fieldnames == [key, "approvals", metric, "period", "as_of"], name)
        rows = list(reader)
    check(len(rows) == size, name)
    for row in rows:
        n = int(row["approvals"])
        value = Decimal(row[metric])
        check(row["as_of"] == "2026-09-30" and row["period"] == period, name)
        check(n > 0 and value >= 0 and row[key] and None not in row, name)
        if historical:
            check(n >= 100 and value <= n, name)
        if name == "small":
            check(value <= n * 1_000_000, name)
    totals[name] = (sum(int(r["approvals"]) for r in rows), sum(Decimal(r[metric]) for r in rows))

check(totals["states"] == totals["lenders"] == (13526, 16387543600), "Recent totals")
check(totals["small"][0] == 8228, "Small approvals")
check(totals["industries"][0] == 12186, "Historical sample")
print("All four tables passed.")
