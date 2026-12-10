"""Freeze the profile coverage from the original plan and prior measurements."""
import csv
import random
from collections import defaultdict
from pathlib import Path

root = Path(__file__).resolve().parents[1]
plan = list(csv.DictReader((root / "results/benchmark_plan.csv").open()))
prior = {"cache32-final-output-first", "cache32-final-holdout", "cache32-final-fresh",
         "cache32-final-input-first", "cache32-final-residual-holdout"}


def simple_fallback(row):
    ext = int(row["placement"]) != 0
    size, channels, width = (int(row[key]) for key in ("bytes", "channels", "filter"))
    if width == 3:
        return channels >= 64 and size >= 8192 or ext and channels >= 32 and size >= 16384
    return ext and channels >= 64 and size >= 24576


groups = defaultdict(list)
for row in plan:
    key = tuple(row[name] for name in ("height", "width", "channels", "filter"))
    groups[key].append(row)

chosen = {key for key, rows in groups.items() if any(r["group"] == "original" for r in rows)}
for row in csv.DictReader((root / "historical/case_medians.csv").open()):
    if row["suite"] not in prior:
        continue
    base, approved, candidate = [int(row[name]) for name in ("base", "a", "candidate")]
    worse = max(approved, candidate) * 100 > base * 105
    loss = simple_fallback(row) and approved * 100 < base * 90
    if worse or loss:
        chosen.add(tuple(row[name] for name in ("height", "width", "channels", "filter")))

rng = random.Random(68)
for source in ("sweep", "holdout", "fresh"):
    candidates = [key for key, rows in groups.items() if rows[0]["group"] == source and key not in chosen]
    chosen.update(rng.sample(candidates, 8))
selected = {int(row["id"]) for key in chosen for row in groups[key]}
(root / "results/matrix-ids.txt").write_text("".join(f"{n}\n" for n in sorted(selected)))
print(f"{len(selected)} cases across {len(chosen)} filter/shape combinations")
