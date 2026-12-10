"""Screen one-row cutoffs against paired forced-path timings before choosing the 16 KiB guard."""
import csv
from pathlib import Path

root = Path(__file__).resolve().parents[1]
with (root / "results/case-medians.csv").open(newline="") as src:
    measurements = list(csv.DictReader(src))

print("ESP32-S3-EYE rev v0.2, 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, "
      "ESP-IDF v6.1 (fff9895c82d744c7237be8847347bdd1b07c6643).")
print("16 KiB profile, 5x5, PSRAM input and output, both activation modes and allocation orders.")
print("These counts substitute the forced pixel-major measurements and screen the rule in advance.")
print("Line bytes | Minimum row bytes | Cases sent to pixel-major | >5% regression cases addressed | "
      "Approved wins with >5% cost from the change")
for lines in (16, 32, 64):
    suites = {f"16-{lines}-{order}" for order in ("output-first", "input-first", "residual-input-first")}
    rows = [r for r in measurements if r["suite"] in suites and r["filter"] == "5" and r["placement"] == "3"]
    for cutoff in (4096, 4608, 5120):
        chosen = [r for r in rows if int(r["width"]) * int(r["channels"]) >= cutoff]
        regressions = [r for r in chosen if int(r["candidate"]) * 100 > int(r["base"]) * 105
                       and int(r["pixel"]) * 100 <= int(r["base"]) * 105]
        lost = [r for r in chosen if int(r["candidate"]) * 100 < int(r["base"]) * 95
                and int(r["pixel"]) * 100 > int(r["candidate"]) * 105]
        print(f"{lines} | {cutoff} | {len(chosen)} | {len(regressions)} | {len(lost)}")
