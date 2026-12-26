import csv
from statistics import median
from decimal import Decimal

with open("data.csv") as file:
    rows = {(int(r["year"]), int(r["month"])): r for r in csv.DictReader(file)}

deltas = []
for year in range(1981, 2026):
    options = [(rows[year,s], rows[year,a]) for s in (3,4,5) for a in (9,10,11)]
    def air_gap(pair):
        return abs(Decimal(pair[0]["coast_air_c"]) - Decimal(pair[1]["coast_air_c"]))
    pair = min(options, key=air_gap)
    if air_gap(pair) <= 1:
        deltas.append(Decimal(pair[1]["sea_c"]) - Decimal(pair[0]["sea_c"]))
assert len(deltas) == 37 and min(deltas) > 0 and median(deltas) == Decimal("3.60")
print("Within 1 °C in coastal air", len(deltas), "years")
print("Autumn sea advantage in °C", min(deltas), median(deltas), max(deltas))
