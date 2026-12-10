"""Generate the original 18-case tables and the historical full-range follow-up row."""
import csv
from collections import defaultdict
from pathlib import Path

root = Path(__file__).resolve().parents[1]
results = root / "results"
ids = set((results / "review18-ids.txt").read_text().split())
environment = ("ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at "
               "80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.")


def read(path):
    with path.open(newline="") as src:
        return list(csv.DictReader(src))


def cells(row):
    return "| " + " | ".join(str(value) for value in row) + " |"


headers = ("Case", "Shape (filter, H×W×C)", "Input → output", "Activation",
           "Master (cycles)", "Approved (cycles)", "Previous follow-up (cycles)",
           "Simplified (cycles)", "Capacity (cycles)", "Capacity / master")
memory = ("DRAM → DRAM", "PSRAM → DRAM", "DRAM → PSRAM", "PSRAM → PSRAM")
by_profile = defaultdict(list)
medians = read(results / "case-medians.csv")
for row in medians:
    if (row["id"] in ids and "-trial-" not in row["suite"] and
            row["suite"].endswith(("-review", "-output-first"))):
        selected = "-row-final-" in row["suite"] if row["suite"].startswith("16-") else "-final-" in row["suite"]
        if not selected and "-final-" in row["suite"]:
            continue
        by_profile[(*map(int, row["suite"].split("-")[:2]), selected)].append(row)

text = ["# Original 18 reviewer cases", "", environment, ""]
for (cache, line, final), rows in sorted(by_profile.items()):
    phase = "Final implementation" if final else "Capacity-only discovery"
    text += [f"## {cache} KiB profile, {line}-byte cache lines ({phase})", "", environment, "",
             cells(headers[:8] + ("PR (cycles)", "PR / master")), cells(["---"] * 4 + ["---:"] * 6)]
    for row in sorted(rows, key=lambda x: int(x["id"])):
        shape = "×".join(row[k] for k in ("height", "width", "channels"))
        f = row["filter"]
        text.append(cells([row["id"], f"{f}×{f}, {shape}", memory[int(row["placement"])],
                           "Clamped" if int(row["clamp"]) else "Full range",
                           *(f"{int(row[k]):,}" for k in ("base", "a", "current", "simple", "candidate")),
                           f"{int(row['candidate'])/int(row['base']):.4f}×"]))
    text.append("")
(results / "reviewer-cases.md").write_text("\n".join(text))

historical = next(r for r in read(root / "historical/case_medians.csv")
                  if r["id"] == "845" and r["suite"] == "cache32-final-fresh")
shape = "5×5, 25×12×128"
tested = [r for r in medians if r["id"] == "845" and not r["suite"].startswith("64-")]
header = ("Cache", "Cache line", "Shape", "Input → Output", "Activation",
          "Master (cycles)", "PR (cycles)", "PR / Master", "Measurement")
text = ["# Previously reported 21.9% full-range case", "", environment, "",
        cells(header), cells(["---"] * 5 + ["---:"] * 3 + ["---"])]
text.append(cells(["32 KiB", "32 B", shape, memory[2], "Full range",
                   f"{int(historical['base']):,}", f"{int(historical['candidate']):,}",
                   f"{int(historical['candidate'])/int(historical['base']):.4f}×",
                   "Historical previous follow-up"]))

for row in sorted(tested, key=lambda r: (tuple(map(int, r["suite"].split("-")[:2])), r["suite"])):
    cache, line = row["suite"].split("-")[:2]
    selected = "-row-final-" in row["suite"] if row["suite"].startswith("16-") else "-final-" in row["suite"]
    if selected:
        measurement = "Final implementation"
    elif "-final-" in row["suite"]:
        measurement = "Before 16 KiB row guard"
    else:
        measurement = "Capacity candidate" if not row.get("trial") else "Capacity candidate, same run as trial"
    for variant, desc in (("candidate", measurement), ("trial", "High-channel full-range trial")):
        if not row.get(variant):
            continue
        text.append(cells([f"{cache} KiB", f"{line} B", shape, memory[2], "Full range",
                           f"{int(row['base']):,}", f"{int(row[variant]):,}",
                           f"{int(row[variant])/int(row['base']):.4f}×", desc]))
(results / "historical-full-range-case.md").write_text("\n".join(text) + "\n")
