"""
Practice: Electricity Bill Generator
------------------------------------
Calculate slab-based bills for several customers and write them to
data/output/electricity_bills.txt.

Slab rates (per unit):
    First 100 units   -> Rs 3.00
    Next 100 (101-200)-> Rs 5.00
    Next 100 (201-300)-> Rs 7.00
    Above 300         -> Rs 9.00
Fixed charge: Rs 50.  Tax: 5% on (energy charge + fixed charge).
"""

from pathlib import Path

OUT = Path(__file__).parent.parent / "data" / "output"
OUT.mkdir(parents=True, exist_ok=True)
BILL_FILE = OUT / "electricity_bills.txt"

SLABS = [(100, 3.0), (100, 5.0), (100, 7.0), (float("inf"), 9.0)]   # (units in slab, rate)
FIXED_CHARGE = 50
TAX_RATE = 0.05

customers = [
    {"id": "C101", "name": "Yogesh", "units": 85},
    {"id": "C102", "name": "Amit", "units": 180},
    {"id": "C103", "name": "Priya", "units": 320},
]


def energy_charge(units):
    """Apply each slab rate to the units that fall inside that slab."""
    total, remaining = 0.0, units
    for slab_units, rate in SLABS:
        used = min(remaining, slab_units)
        total += used * rate
        remaining -= used
        if remaining <= 0:
            break
    return total


with open(BILL_FILE, "w", encoding="utf-8") as f:
    f.write("ELECTRICITY BILLS\n" + "=" * 40 + "\n")
    for c in customers:
        energy = energy_charge(c["units"])
        tax = (energy + FIXED_CHARGE) * TAX_RATE
        total = energy + FIXED_CHARGE + tax
        f.write(
            f"Customer : {c['name']} ({c['id']})\n"
            f"Units    : {c['units']}\n"
            f"Energy   : Rs {energy:8.2f}\n"
            f"Fixed    : Rs {FIXED_CHARGE:8.2f}\n"
            f"Tax (5%) : Rs {tax:8.2f}\n"
            f"TOTAL    : Rs {total:8.2f}\n" + "-" * 40 + "\n"
        )
        print(f"{c['name']:<6} {c['units']:>4} units -> Rs {total:.2f}")
# Yogesh   85 units -> Rs 320.25
# Amit    180 units -> Rs 787.50
# Priya   320 units -> Rs 1816.50

print("Bills saved to", BILL_FILE.name)
