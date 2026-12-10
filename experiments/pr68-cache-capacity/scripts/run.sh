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
    local attempt
    for attempt in 1 2 3; do
        if "$py" "$root/scripts/collect.py" "$@" --port "$port" \
                --cache "${profile%-*}" --lines "${profile#*-}" --ways "${ESP_NN_DCACHE_WAYS:-8}" \
                --elf "$ESP_NN_BUILD_ROOT/bench-$profile/bench_policy.elf"; then
            return
        fi
        sleep 2
    done
    return 1
}
if [[ $app == trial ]]; then
    collect "$profile$tag-trial-output-first" original sweep holdout fresh --rounds 5 --ids "$out/full-range-trial-ids.txt"
    collect "$profile$tag-trial-input-first" original sweep holdout fresh --rounds 5 --ids "$out/full-range-trial-ids.txt" --inputs-first
elif [[ ${profile%-*} == 64 ]]; then
    collect "$profile$tag-review" original --ids "$out/review18-ids.txt"
    if [[ $tag != -final ]]; then
        collect "$profile$tag-coverage" original sweep holdout fresh --ids "$out/matrix-ids.txt" --rounds 3
    fi
else
    subset=()
    if [[ $profile == 16-32 && $tag == -row-final ]]; then
        subset=(--ids "$out/final-16-32-ids.txt")
    elif [[ ${profile#*-} != 32 ]]; then
        subset=(--ids "$out/matrix-ids.txt")
    fi
    collect "$profile$tag-output-first" original sweep holdout fresh --rounds 3 "${subset[@]}"
    collect "$profile$tag-input-first" original sweep --inputs-first --ids "$out/validate-input-first-ids.txt"
    collect "$profile$tag-residual-input-first" holdout fresh --inputs-first --ids "$out/residual-ids.txt"
fi
