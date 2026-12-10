"""Select a final 16 KiB/32-byte audit using the completed discovery run."""
import csv
from pathlib import Path

results = Path(__file__).resolve().parents[1] / "results"
ids = {int(case) for case in (results / "matrix-ids.txt").read_text().split()}
with (results / "case-medians.csv").open(newline="") as src:
    for row in csv.DictReader(src):
        if row["suite"] != "16-32-output-first":
            continue
        base = int(row["base"])
        near_regression = any(int(row[mode]) / base > 1.045
                              for mode in ("a", "current", "simple", "candidate", "trial") if row[mode])
        changed_full_range = (row["placement"] == "2" and row["clamp"] == "0" and
                              int(row["channels"]) >= 128 and int(row["bytes"]) >= 36 * 1024)
        changed_wide = (row["placement"] == "3" and row["filter"] == "5" and
                        int(row["width"]) * int(row["channels"]) >= 4608)
        if near_regression or changed_full_range or changed_wide:
            ids.add(int(row["id"]))
(results / "final-16-32-ids.txt").write_text("".join(f"{case}\n" for case in sorted(ids)))
print(f"{len(ids)} cases in 16 KiB/32-byte final output-first audit")
