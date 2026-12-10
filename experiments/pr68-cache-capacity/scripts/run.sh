#!/usr/bin/env bash
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
: "${ESP_NN_BUILD_ROOT:?Set ESP_NN_BUILD_ROOT}"
: "${IDF_PYTHON_ENV_PATH:?Set IDF_PYTHON_ENV_PATH}"
profile=$1
app=$2
tag=${3:-}
port=${ESP_NN_SERIAL_PORT:-/dev/ttyACM0}
py=$IDF_PYTHON_ENV_PATH/bin/python
out=$root/results
log=$out/logs
mkdir -p "$log"
exec 9>"${ESP_NN_BOARD_LOCK:-$ESP_NN_BUILD_ROOT/board.lock}"
flock 9

if [[ $app == tests ]]; then
    "$root/scripts/idf.sh" flash tests "$profile" > "$log/flash-tests-$profile${tag}.log" 2>&1
    "$py" "$root/scripts/capture_test.py" "$log/test-$profile${tag}.serial.log" --port "$port"
    exit
fi
"$root/scripts/idf.sh" flash bench "$profile" > "$log/flash-bench-$profile${tag}.log" 2>&1
collect() {
    "$py" "$root/scripts/collect.py" "$@" --port "$port" \
        --cache "${profile%-*}" --lines "${profile#*-}" --ways "${ESP_NN_DCACHE_WAYS:-8}" \
        --elf "$ESP_NN_BUILD_ROOT/bench-$profile/bench_policy.elf"
}
if [[ ${profile%-*} == 64 ]]; then
    collect "$profile$tag-review" original --ids "$out/review18-ids.txt"
    collect "$profile$tag-coverage" original sweep holdout fresh --ids "$out/matrix-ids.txt" --rounds 3
else
    collect "$profile$tag-output-first" original sweep holdout fresh --rounds 3
    collect "$profile$tag-input-first" original sweep --inputs-first --ids "$out/validate-input-first-ids.txt"
    collect "$profile$tag-residual-input-first" holdout fresh --inputs-first --ids "$out/residual-ids.txt"
fi
