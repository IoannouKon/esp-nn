# Reproduce the four original sweeps

The untouched original serial files are in the sibling `raw` directory. This is the five-dispatcher harness used for those runs. Use the same board, ESP-IDF and compiler as described in the experiment README. Start from the baseline revisions in that document. The baseline bundle retains the previous follow-up and approved commit after the PR branch is rewritten.

Copy this reproduction directory to a writable working directory. Run the following in that copy, after sourcing the pinned ESP-IDF export script. Set `source_repo` to an absolute path for an ESP-NN repository holding all three pinned revisions. Set `board_defaults` and `plan` to absolute paths for the experiment's `config/board.defaults` and `historical/benchmark_plan.csv`.

```bash
legacy=$PWD
git -C "$source_repo" worktree add --detach "$legacy/master/esp-nn" 8ffbc88d61f62e741ad18c2e84f2634d7ef16a59
git -C "$source_repo" worktree add --detach "$legacy/approved/esp-nn" d73a9c475fac0e4ae3a412c4772ad5edb59f94b7
git -C "$source_repo" worktree add --detach "$legacy/proposed/esp-nn" 655478b0973074df995dc6781a28ce120a1a009a
cp "$plan" results/benchmark_plan.csv
mkdir -p results/logs
python results/scripts/prepare_bench.py
(
    cd bench_policy
    idf.py --ccache -B "$legacy/build" -DIDF_TARGET=esp32s3 \
        '-DCOMPONENTS=main;esp_psram' -DPROJECT_VER=pr68-bench-32 \
        "-DSDKCONFIG=$legacy/build/sdkconfig" \
        "-DSDKCONFIG_DEFAULTS=sdkconfig.defaults;$legacy/results/cache-32.defaults;$board_defaults" build
)
port=${ESP_NN_SERIAL_PORT:-/dev/ttyACM0}
(cd build && python -m esptool --chip esp32s3 -p "$port" -b 460800 \
    --before default-reset --after hard-reset write-flash @flash_args)
collect() {
    python results/scripts/collect.py "$@" --port "$port" \
        --cache 32 --lines 32 --elf "$legacy/build/bench_policy.elf"
}
collect cache32-final-output-first original sweep
collect cache32-final-holdout holdout --ids results/holdout-output-ids.txt
collect cache32-final-fresh fresh
collect cache32-final-input-first original sweep --inputs-first --ids results/validate-input-first-ids.txt
```

The generated config should select 32 KiB and 32-byte lines, matching `../configs/bench-32.sdkconfig` in the archive.
