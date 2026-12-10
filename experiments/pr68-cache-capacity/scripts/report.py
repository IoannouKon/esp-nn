"""Generate paired cycle and correctness reports from recorded device data."""
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

root = Path(__file__).resolve().parents[1]
results = root / "results"
environment = ("ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at "
               "80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.")
placements = ("DRAM → DRAM", "PSRAM → DRAM", "DRAM → PSRAM", "PSRAM → PSRAM")
variants = ("base", "a", "current", "simple", "candidate", "pixel", "sliding", "trial")


def read_csv(path):
    with path.open(newline="") as src:
        return list(csv.DictReader(src))


def write_csv(name, fields, rows):
    with (results / name).open("w", newline="") as dst:
        writer = csv.DictWriter(dst, fields)
        writer.writeheader()
        writer.writerows(rows)


def table(headers, rows):
    align = ["---:" if h.endswith("(cycles)") or "/" in h else "---" for h in headers]
    return "\n".join("| " + " | ".join(map(str, row)) + " |" for row in [headers, align, *rows])


def profile(suite):
    return tuple(map(int, suite.split("-")[:2]))


def shape(row):
    return f"{row['filter']}×{row['filter']}, " + "×".join(row[k] for k in ("height", "width", "channels"))


def settings(row):
    return shape(row), placements[int(row["placement"])], "Clamped" if int(row["clamp"]) else "Full range"


def ratio(a, b):
    return f"{a / b:.4f}×"


def cycles(n):
    return f"{n:,}"


def grouped_report(title, headers, rows, columns, explain):
    sections = [f"# {title}", environment, explain]
    by_profile = defaultdict(list)
    for row in rows:
        by_profile[profile(row["suite"])].append(row)
    for cache, line in sorted(by_profile):
        section = by_profile[cache, line]
        sections.extend([f"## {cache} KiB profile, {line}-byte cache lines", environment,
                         table(headers, [columns(r, cache, line) for r in section])])
    if not rows:
        sections.append("No rows in the completed measurements met the reporting criterion.")
    return "\n\n".join(sections) + "\n"


plan = {int(r["id"]): r for r in read_csv(results / "benchmark_plan.csv")}
medians, failures = [], []
counts = defaultdict(Counter)


def records():
    paths = sorted((results / "records").glob("*/*.json"))
    if paths:
        for record in paths:
            yield json.loads(record.read_text())
        return
    batches = defaultdict(list)
    for row in read_csv(results / "raw_measurements.csv"):
        for key in ("id", "cycles"):
            row[key] = int(row[key])
        batches[row["suite"], row["id"]].append(row)
    for batch in batches.values():
        yield {"rows": batch}
    for path in results.glob("*_failures.csv"):
        for row in read_csv(path):
            yield {"failure": row}


for data in records():
    if "failure" in data:
        failure = data["failure"]
        suite = failure["suite"]
        if not re.match(r"^\d+-\d+-", suite):
            continue
        failures.append(failure)
        counts[suite][failure["reason"]] += 1
        continue
    batch = data["rows"]
    suite = batch[0]["suite"]
    if not re.match(r"^\d+-\d+-", suite):
        continue
    timings = defaultdict(list)
    for r in batch:
        timings[r["mode"]].append(r["cycles"])
    assert set(timings) in (set(variants), set(variants[:-1]), set(variants[:5])), (suite, batch[0]["id"])
    assert len({len(v) for v in timings.values()}) == 1, (suite, batch[0]["id"])
    row = dict(plan[batch[0]["id"]], suite=suite)
    row.update({mode: int(median(values)) for mode, values in timings.items()})
    row["rounds"] = len(timings["base"])
    row["firmware_sha256"] = batch[0]["firmware_sha256"]
    medians.append(row)
    counts[suite]["success"] += 1
    counts[suite]["batches"] += len(batch)
    counts[suite]["checked_calls"] += len(batch) * 9

columns = ["id", "group", "height", "width", "channels", "filter", "placement", "clamp",
           "bytes", "rounds", "suite", *variants, "firmware_sha256"]
write_csv("case-medians.csv", columns, medians)
write_csv("timing-failures.csv", ["id", "group", "suite", "reason", "details", "firmware_sha256"], failures)

def selected_final(suite):
    return "-row-final-" in suite if suite.startswith("16-") else "-final-" in suite


final = [r for r in medians if selected_final(r["suite"])]
small = [r for r in (final or medians) if profile(r["suite"])[0] < 64]
regressions = sorted((r for r in small if r["candidate"] * 100 > r["base"] * 105),
                     key=lambda r: (profile(r["suite"]), -r["candidate"]/r["base"], r["suite"], int(r["id"])))
reg_headers = ["Cache", "Cache line", "Shape", "Input → Output", "Activation",
               "Master (cycles)", "PR (cycles)", "PR / Master", "Case / allocation order"]
(results / "regressions-over-5pct.md").write_text(grouped_report(
    "Small-cache runs more than 5% slower than master", reg_headers, regressions,
    lambda r, cache, line: (f"{cache} KiB", f"{line} B", *settings(r), cycles(r["base"]),
                            cycles(r["candidate"]), ratio(r["candidate"], r["base"]),
                            f"{r['id']} / {'input first' if 'input-first' in r['suite'] else 'output first'}"),
    "Shape lists the filter followed by H×W×C. Each row is a completed allocation and timing run. "
    "Full range is [−128, 127] and clamped is [0, 96]. Lower cycle ratios are better."))

losses = sorted((r for r in small if r["a"] * 100 < r["base"] * 95 and r["simple"] * 100 > 105 * r["a"]),
                key=lambda r: (profile(r["suite"]), -r["simple"]/r["a"], r["suite"], int(r["id"])))
compare_headers = ["Cache", "Shape", "Input → Output", "Activation", "Master (cycles)",
                   "Approved PR / Master", "Simplified / Master", "Final PR / Master"]


def comparison(r, cache, line):
    return (f"{cache} KiB / {line} B", *settings(r), cycles(r["base"]),
            *(ratio(r[k], r["base"]) for k in ("a", "simple", "candidate")))


(results / "simplified-lost-speedups.md").write_text(grouped_report(
    "Measured speedups reduced by the halved-threshold policy", compare_headers, losses, comparison,
    "The approved PR saves more than 5% of master cycles in every row. The simplified policy "
    "takes more than 5% additional cycles relative to the approved PR. Both allocation orders "
    "are included. Exact cycle counts, case IDs and allocation orders are in the CSV."))
write_csv("simplified-lost-speedups.csv", columns, losses)
write_csv("regressions-over-5pct.csv", columns, regressions)

correctness = []
for log in sorted((results / "logs").glob("test-*.serial.log")):
    text = log.read_text(errors="replace")
    matches = [
        re.search(prefix + r"passed=(\d+), failed=(\d+), skipped=(\d+)", text)
        for prefix in ("TEST_SUMMARY: ", "TEST: max_pool_s8, ", "TEST: dual_core, ")
    ]
    if matches[0]:
        correctness.append((log.name.removeprefix("test-").removesuffix(".serial.log"), *(value for m in matches for value in (m.groups() if m else ("", "", "")))))
counts_header = ["Configuration and suite", "Successes", "Batches", "ANSI / guard checks",
                 "Allocation skips", "Correctness failures", "Other failures"]
counts_table = [(suite, c["success"], c["batches"], c["checked_calls"], c["allocation"],
                 sum(c[k] for k in ("mismatch", "guard", "placement")),
                 sum(c[k] for k in c.keys() - {"success", "batches", "checked_calls", "allocation",
                                             "mismatch", "guard", "placement"}))
                for suite, c in sorted(counts.items())]
def policy_counts(runs):
    per_profile = []
    for cache, line in sorted({profile(r["suite"]) for r in runs}):
        subset = [r for r in runs if profile(r["suite"]) == (cache, line) and r["suite"].endswith("-output-first")]
        if not subset:
            continue
        per_profile.append([f"{cache} KiB / {line} B", len(subset), *(
            sum(r[v] * 100 > r["base"] * 105 for r in subset) for v in ("a", "current", "candidate", "simple")),
            sum(r["a"] * 100 < r["base"] * 95 and r["simple"] * 100 > 105 * r["a"] for r in subset)])
    return per_profile


overview = [
    "# Hardware results", environment,
    "## Timing coverage", table(counts_header, counts_table),
    "## Output-first discovery comparison",
    "The four policy columns count cases more than 5% slower than master. The last column counts "
    "cases with an approved speedup greater than 5% where the simplified dispatcher takes more "
    "than 5% additional cycles relative to approved.",
    table(["DCache / line", "Cases", "Approved PR", "Previous follow-up", "Capacity follow-up",
                      "Simplified", "Speedups reduced by simplified"], policy_counts([r for r in medians if "-final-" not in r["suite"]
                                                                            and "-trial-" not in r["suite"]])),
    "## Output-first final comparison",
    table(["DCache / line", "Cases", "Approved PR", "Previous follow-up", "Final PR",
           "Simplified", "Speedups reduced by simplified"], policy_counts(final)),
    "## Full regression suite",
    table(["DCache / line", "Pass", "Fail", "Skip", "Max pool pass", "Fail", "Skip",
           "Dual core pass", "Fail", "Skip"], correctness),
]
(results / "hardware-results.md").write_text("\n\n".join(overview) + "\n")
