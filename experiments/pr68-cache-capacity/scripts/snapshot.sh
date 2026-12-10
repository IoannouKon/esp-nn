#!/usr/bin/env bash
set -euo pipefail
out=$(cd "$(dirname "$0")/../results" && pwd)
: "${ESP_NN_BUILD_ROOT:?Set ESP_NN_BUILD_ROOT}"
: "${ESP_NN_SOURCE:?Set ESP_NN_SOURCE}"
: "${IDF_PATH:?Set IDF_PATH}"
: "${IDF_PYTHON_ENV_PATH:?Set IDF_PYTHON_ENV_PATH}"
mkdir -p "$out/configs"
tmp=$(mktemp "$out/firmware.XXXXXX")
for build in "$ESP_NN_BUILD_ROOT"/{bench,tests}-*-*; do
    case "${build##*/}" in
        bench-*) app=bench_policy ;;
        tests-*) app=test_app ;;
    esac
    [[ -s $build/$app.elf && -s $build/$app.bin ]] || continue
    cp "$build/sdkconfig" "$out/configs/${build##*/}.sdkconfig"
    (cd "$ESP_NN_BUILD_ROOT" && sha256sum "${build##*/}/$app."{elf,bin}) >> "$tmp"
done
mv "$tmp" "$out/firmware.sha256"
{
    printf 'ESP-NN: '
    git -C "$ESP_NN_SOURCE" rev-parse HEAD
    printf 'ESP-IDF: '
    git -C "$IDF_PATH" rev-parse HEAD
} > "$out/build-revisions.txt"
"$IDF_PYTHON_ENV_PATH/bin/python" "$(dirname "$0")/size.py" "$ESP_NN_BUILD_ROOT" "$@" > "$out/footprint.csv"
