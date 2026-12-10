"""Freeze representative alternate-line coverage from the original timing plan."""
import csv
import random
from collections import defaultdict
from pathlib import Path

root = Path(__file__).resolve().parents[1]
plan = list(csv.DictReader((root / "results/benchmark_plan.csv").open()))
prior = {"cache32-final-output-first", "cache32-final-holdout", "cache32-final-fresh",
         "cache32-final-input-first", "cache32-final-residual-holdout"}
geometry = ("height", "width", "channels", "filter")
fields = ("bytes", "channels", "filter")


def simple_fallback(row):
    ext = int(row["placement"]) != 0
    size, channels, width = (int(row[key]) for key in fields)
    if width == 3:
        return channels >= 64 and size >= 8192 or ext and channels >= 32 and size >= 16384
    return ext and channels >= 64 and size >= 24576


groups = defaultdict(list)
for row in plan:
    key = tuple(row[name] for name in geometry)
    groups[key].append(row)

selected = {int(row["id"]) for row in plan if row["group"] == "original"}
wins = defaultdict(list)
with (root / "historical/case_medians.csv").open(newline="") as src:
    for row in csv.DictReader(src):
        if row["suite"] not in prior:
            continue
        base, approved, candidate = [int(row[name]) for name in ("base", "a", "candidate")]
        if max(approved, candidate) * 100 > base * 105:
            selected.add(int(row["id"]))
        if simple_fallback(row) and approved * 100 < base * 90:
            wins[row["filter"], row["clamp"], row["placement"]].append((approved / base, row))

chosen = set()
for examples in wins.values():
    _, row = min(examples, key=lambda pair: pair[0])
    chosen.add(tuple(row[name] for name in geometry))

rng = random.Random(68)
for source, count in (("sweep", 4), ("holdout", 8), ("fresh", 4)):
    candidates = [key for key, rows in groups.items() if rows[0]["group"] == source and key not in chosen]
    chosen.update(rng.sample(candidates, count))

selected.update(int(row["id"]) for key in chosen for row in groups[key])
(root / "results/matrix-ids.txt").write_text("".join(f"{n}\n" for n in sorted(selected)))
print(f"{len(selected)} cases, including all historically regressing case IDs")
