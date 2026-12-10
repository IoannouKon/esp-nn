from pathlib import Path
import argparse
import csv
import hashlib
import json
import os
import time
from collections import Counter

import serial

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
MODES = ("base", "pixel", "sliding", "a", "current", "simple", "candidate", "trial")
FINAL_MODES = ("base", "a", "current", "simple", "candidate")
COLUMNS = ("id", "group", "suite", "round", "mode", "cycles", "bytes", "n_inputs",
           "gold_external", "input0", "input1", "output", "firmware_sha256")
FAIL_COLUMNS = ("id", "group", "suite", "reason", "details", "firmware_sha256")

def read_plan():
    result = []
    with (RESULTS / "benchmark_plan.csv").open() as handle:
        for row in csv.DictReader(handle):
            result.append({k: v if k in ("group", "geometry") else int(v) for k, v in row.items()})
    return result

def store(path, obj):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj) + "\n")
    tmp.replace(path)

def append_csv(path, rows, columns):
    fresh = not path.exists()
    with path.open("a", newline="") as handle:
        writer = csv.DictWriter(handle, columns)
        if fresh:
            writer.writeheader()
        writer.writerows(rows)

def port_line(port, trace):
    line = port.readline().decode("ascii", errors="replace").strip()
    if line:
        trace.write(line + "\n")
        trace.flush()
    return line

def identify(port, trace, fingerprint):
    for _ in range(6):
        port.write(b"ENV\n")
        deadline = time.monotonic() + 1
        while time.monotonic() < deadline:
            line = port_line(port, trace)
            if line.startswith("ENV,"):
                fields = line.split(",")
                if len(fields) != 19 or not fingerprint.startswith(fields[1]):
                    raise ValueError(f"Unexpected firmware environment: {line}")
                return fields
    raise TimeoutError("No ENV response")

def execute(port, trace, case, count, fingerprint, suite):
    keys = ("id", "height", "width", "channels", "filter", "placement", "clamp", "rounds")
    cmd = " ".join(str(case[key]) for key in keys) + (" 1" if case.get("inputs_first") else " 0") + "\n"
    trace.write("> " + cmd)
    trace.flush()
    port.write(cmd.encode())
    end = time.monotonic() + 25
    rows = {}
    while time.monotonic() < end:
        line = port_line(port, trace)
        if "Guru Meditation" in line or "watchdog" in line:
            raise RuntimeError(f"Firmware fault on {case['id']}: {line}")
        cells = line.split(",")
        if len(cells) < 2 or not cells[1].isdigit() or int(cells[1]) != case["id"]:
            continue
        if cells[0] == "FAIL":
            return {"failure": dict(id=case["id"], group=case["group"], suite=suite,
                                    reason=cells[2], details=" ".join(cells[3:]),
                                    firmware_sha256=fingerprint)}
        if cells[0] == "RUN" and len(cells) == 11:
            _, _, round_, mode, cycles, size, n_inputs, gold_ext, in0, in1, out = cells
            nums = [int(p, 16) for p in (in0, in1, out)]
            assert int(cycles) > 0 and int(size) == case["bytes"]
            assert int(n_inputs) in (1, 2) and nums[0] and nums[2]
            assert bool(nums[1]) == (n_inputs == "2")
            assert all(p % 16 == 0 for p in nums)
            for address in nums[:int(n_inputs)]:
                assert (case["psram_low"] <= address < 0x3E000000) == bool(case["placement"] & 1)
            assert (case["psram_low"] <= nums[2] < 0x3E000000) == bool(case["placement"] & 2)
            assert all(abs(p - nums[2]) >= int(size) for p in nums[:int(n_inputs)])
            rows[(int(round_), mode)] = dict(zip(COLUMNS, (
                case["id"], case["group"], suite, int(round_), mode, int(cycles), int(size),
                int(n_inputs), int(gold_ext), in0, in1, out, fingerprint,
            )))
        if cells[0] == "DONE":
            expected = {(r, mode) for r in range(1, case["rounds"]+1) for mode in (FINAL_MODES if count == len(FINAL_MODES) else MODES[:count])}
            if rows.keys() != expected:
                raise ValueError(f"Truncated measurement for case {case['id']}: got {len(rows)} of {len(expected)}")
            return {"rows": list(rows.values())}
    raise TimeoutError(f"Timed out waiting for {case['id']}")

def export_csv():
    raw = RESULTS / "raw_measurements.csv"
    fails = {"allocation": [], "correctness": [], "other": []}
    with raw.with_suffix(".tmp").open("w", newline="") as output:
        writer = csv.DictWriter(output, COLUMNS)
        writer.writeheader()
        for path in sorted((RESULTS / "records").glob("*/*.json")):
            obj = json.loads(path.read_text())
            if "rows" in obj:
                writer.writerows(obj["rows"])
            else:
                row = obj["failure"]
                kind = row["reason"]
                bucket = kind if kind == "allocation" else "correctness" if kind in ("mismatch", "guard", "placement") else "other"
                fails[bucket].append(row)
    raw.with_suffix(".tmp").replace(raw)
    for bucket, failures in fails.items():
        with (RESULTS / f"{bucket}_failures.csv").open("w", newline="") as output:
            writer = csv.DictWriter(output, FAIL_COLUMNS)
            writer.writeheader()
            writer.writerows(failures)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("suite")
    parser.add_argument("groups", nargs="+")
    parser.add_argument("--port", default="/dev/ttyACM0")
    parser.add_argument("--cache", type=int, required=True)
    parser.add_argument("--lines", type=int, required=True)
    parser.add_argument("--ways", type=int, choices=(4, 8), default=8)
    parser.add_argument("--rounds", type=int, choices=range(1,6))
    parser.add_argument("--ids", type=Path)
    parser.add_argument("--inputs-first", action="store_true")
    parser.add_argument("--elf", type=Path, default=ROOT / "build/bench/bench_policy.elf")
    args = parser.parse_args()
    trace_path = RESULTS / "logs" / f"{args.suite}.serial.log"
    records = RESULTS / "records" / args.suite
    records.mkdir(parents=True, exist_ok=True)
    fingerprint = hashlib.sha256(args.elf.read_bytes()).hexdigest()
    ids = {int(s) for s in args.ids.read_text().split()} if args.ids else None
    cases = [row for row in read_plan() if row["group"] in args.groups and
             (ids is None or row["id"] in ids)]
    if not cases:
        raise SystemExit("No cases selected")
    already = set()
    for path in records.glob("*.json"):
        obj = json.loads(path.read_text())
        previous = obj["rows"][0] if "rows" in obj else obj["failure"]
        if previous["firmware_sha256"] != fingerprint:
            raise ValueError(f"{path} belongs to a different firmware image")
        already.add(int(path.stem))
    counts = Counter()
    with trace_path.open("a", buffering=1) as trace, serial.Serial(
            args.port, 115200, timeout=.35, write_timeout=2, exclusive=True) as port:
        env = identify(port, trace, fingerprint)
        print(",".join(env), flush=True)
        if (int(env[3]), int(env[7]), int(env[8]), int(env[9]), int(env[10])) != (
                240, args.cache, args.ways, args.lines, 80):
            raise ValueError(f"Unexpected CPU, cache or PSRAM config: {env}")
        if int(env[-2]) != max(32, args.cache):
            raise ValueError(f"Unexpected physical cache: {env}")
        count = int(env[-1])
        assert count in (len(FINAL_MODES), len(MODES) - 1, len(MODES))
        for i, case in enumerate(cases, 1):
            if case["id"] in already:
                continue
            if args.rounds is not None:
                case["rounds"] = args.rounds
            case["inputs_first"] = args.inputs_first
            case["psram_low"] = 0x3C004000 if args.cache == 16 else 0x3C000000
            for attempt in range(2):
                try:
                    obj = execute(port, trace, case, count, fingerprint, args.suite)
                    break
                except (TimeoutError, ValueError) as exc:
                    trace.write(f"RETRY,{case['id']},{exc}\n")
                    if attempt:
                        raise
                    time.sleep(.15)
                    identify(port, trace, fingerprint)
            store(records / f"{case['id']:04}.json", obj)
            if "rows" in obj:
                append_csv(RESULTS / "raw_measurements.csv", obj["rows"], COLUMNS)
                counts["ok"] += 1
            else:
                reason = obj["failure"]["reason"]
                counts[reason] += 1
                print(f"Case {case['id']}: {reason}", flush=True)
            if i % 20 == 0:
                print(f"{i}/{len(cases)} {dict(counts)}", flush=True)
    export_csv()
    print(f"{args.suite}: {len(cases)} planned, {len(already)} resumed, {dict(counts)}", flush=True)

if __name__ == "__main__":
    main()
