import argparse
import re
import time
from pathlib import Path

import serial

parser = argparse.ArgumentParser()
parser.add_argument("log", type=Path)
parser.add_argument("--port", default="/dev/ttyACM0")
parser.add_argument("--expect-fail", action="store_true")
args = parser.parse_args()
deadline = time.monotonic() + 180
summary = None
with serial.Serial(args.port, 115200, timeout=1, exclusive=True) as port, args.log.open("wb") as out:
    while time.monotonic() < deadline:
        line = port.readline()
        out.write(line)
        out.flush()
        line = re.sub(rb"\x1b\[[0-9;]*m", b"", line)
        if line.startswith(b"TEST: max_pool_s8") or line.startswith(b"DUAL_CORE: "):
            print(line.decode().strip(), flush=True)
        if line.startswith(b"TEST_SUMMARY:"):
            summary = re.search(rb"passed=(\d+), failed=(\d+), skipped=(\d+)", line)
            print(line.decode().strip(), flush=True)
        if line.startswith(b"TEST_RESULT:"):
            print(line.decode().strip(), flush=True)
            if not summary or (int(summary[2]) != 0) != args.expect_fail:
                raise SystemExit(1)
            break
    else:
        raise SystemExit("Timed out before TEST_RESULT")
