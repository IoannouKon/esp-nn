"""Use measured paths to screen a few thresholds before building a changed dispatcher."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("medians", type=Path)
parser.add_argument("--historical", action="store_true")
args = parser.parse_args()
prior = {"cache32-final-output-first", "cache32-final-holdout", "cache32-final-fresh",
         "cache32-final-input-first", "cache32-final-residual-holdout"}

policies = {
    # Clamped threshold in bytes, full-range minimum channel count if enabled.
    "capacity": (36 * 1024, None),
    "clamp-24": (24 * 1024, None),
    "clamp-28": (28 * 1024, None),
    "clamp-32": (32 * 1024, None),
    "clamp-40": (40 * 1024, None),
    "large-full": (36 * 1024, 128),
}
groups = defaultdict(list)
with args.medians.open() as src:
    for row in csv.DictReader(src):
        suite = row["suite"]
        if args.historical:
            if suite not in prior:
                continue
            profile = "historical 32-32"
        else:
            if "-final-" in suite or "-trial-" in suite:
                continue
            profile = "-".join(suite.split("-")[:2])
            if not profile.startswith(("16-", "32-")):
                continue
        groups[profile].append(row)

print("Profile; rule; >5% slower than master; >5% slower than approved; worst newly lost win; case IDs of lost wins")
for profile, rows in sorted(groups.items()):
    for rule, (threshold, minimum_full_channels) in policies.items():
        regressions, losses, lost_wins = 0, 0, []
        for r in rows:
            size, channels, placement, clamp = (int(r[k]) for k in ("bytes", "channels", "placement", "clamp"))
            base, approved, candidate, pixel = (int(r[k]) for k in ("base", "a", "candidate", "pixel"))
            targeted = (placement & 2) and (
                clamp and channels >= 32 and size >= threshold or
                not clamp and minimum_full_channels is not None and channels >= minimum_full_channels and size >= 36 * 1024)
            # Approximate a new fallback by the measured forced pixel path from the same
            # buffers. Use the actual general dispatch for the unchanged capacity rule.
            result = candidate if rule == "capacity" else pixel if targeted else approved
            regressions += result * 100 > base * 105
            losses += result * 100 > approved * 105
            if result * 100 > approved * 105 and approved * 100 < base * 95:
                lost_wins.append((result / approved - 1, r["id"]))
        worst = f"{max(v for v, _ in lost_wins):+.2%}" if lost_wins else "–"
        ids = " ".join(sorted({case for _, case in lost_wins}, key=int))
        print(f"{profile}; {rule}; {regressions}; {losses}; {worst}; {ids}")
