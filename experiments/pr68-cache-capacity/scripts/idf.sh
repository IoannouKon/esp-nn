#!/usr/bin/env bash
set -eo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
: "${ESP_NN_SOURCE:?Set ESP_NN_SOURCE to the candidate ESP-NN checkout}"
: "${ESP_NN_BUILD_ROOT:?Set ESP_NN_BUILD_ROOT to a directory outside the experiment}"
: "${IDF_PATH:?Set IDF_PATH to the ESP-IDF checkout}"
: "${IDF_PYTHON_ENV_PATH:?Set IDF_PYTHON_ENV_PATH to the ESP-IDF Python environment}"
action=$1
app=$2
profile=$3
size=${profile%-*}
lines=${profile#*-}
build="$ESP_NN_BUILD_ROOT/$app-$profile"
port=${ESP_NN_SERIAL_PORT:-/dev/ttyACM0}
ways=${ESP_NN_DCACHE_WAYS:-8}
case "$app" in
    bench) project="$root/bench" ;;
    tests) project="$ESP_NN_SOURCE/test_app" ;;
    *) exit 2 ;;
esac
source "$IDF_PATH/export.sh" >&2
export IDF_PY_BUILD_JOBS=${IDF_PY_BUILD_JOBS:-4}
if [[ $action == build ]]; then
    mkdir -p "$build"
    cat > "$build/cache.defaults" <<CONFIG
CONFIG_ESP32S3_DEFAULT_CPU_FREQ_240=y
CONFIG_ESP32S3_DATA_CACHE_${size}KB=y
CONFIG_ESP32S3_DATA_CACHE_${ways}WAYS=y
CONFIG_ESP32S3_DATA_CACHE_LINE_${lines}B=y
CONFIG_SPIRAM=y
CONFIG_SPIRAM_MODE_OCT=y
CONFIG_SPIRAM_SPEED_80M=y
CONFIG_SPIRAM_USE_CAPS_ALLOC=y
CONFIG
    options=()
    if [[ $app == bench ]]; then
        python "$root/scripts/prepare.py" "$ESP_NN_SOURCE" "$build/dispatchers"
        options+=("-DESP_NN_SOURCE=$ESP_NN_SOURCE" "-DDISPATCHER_DIR=$build/dispatchers" "-DBENCH_FINAL_ONLY=${ESP_NN_FINAL_ONLY:-OFF}")
    fi
    cd "$project"
    idf.py --ccache -B "$build" -DIDF_TARGET=esp32s3 \
        "-DCOMPONENTS=main;esp_psram" "-DPROJECT_VER=pr68-$app-$profile" \
        "-DSDKCONFIG=$build/sdkconfig" \
        "-DSDKCONFIG_DEFAULTS=sdkconfig.defaults;$build/cache.defaults;$root/config/board.defaults" \
        "${options[@]}" build
    grep -Fx "CONFIG_ESP32S3_DATA_CACHE_${size}KB=y" "$build/sdkconfig"
    grep -Fx "CONFIG_ESP32S3_DATA_CACHE_LINE_${lines}B=y" "$build/sdkconfig"
    grep -Fx "CONFIG_ESP32S3_DCACHE_ASSOCIATED_WAYS=$ways" "$build/sdkconfig"
elif [[ $action == flash ]]; then
    cd "$build"
    python -m esptool --chip esp32s3 -p "$port" -b 460800 \
        --before default-reset --after hard-reset write-flash @flash_args
else
    exit 2
fi
