# ESP-NN PR 68 cache-capacity experiment

This study compares upstream master, the approved PR, the previous 32 KiB/32-byte follow-up, the capacity-based follow-up, and the proposed half-threshold rule on an ESP32-S3-EYE. The benchmark artifacts live on this experimental branch. The production changes are in PR 68.

## Source and device

- Upstream ESP-NN master `8ffbc88d61f62e741ad18c2e84f2634d7ef16a59`.
- Approved PR `d73a9c475fac0e4ae3a412c4772ad5edb59f94b7`.
- Previous follow-up `655478b0973074df995dc6781a28ce120a1a009a`, including new tests from `941545d7d886f23fea33416b830af5d96e97016b`.
- The capacity-based candidate revision is recorded in [candidate-revision.txt](results/candidate-revision.txt).
- ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`, with Xtensa GCC 15.2.0 from Espressif crosstool-NG `esp-15.2.0_20251204`.
- ESP32-S3-EYE, ESP32-S3 revision v0.2, 240 MHz, 8 MiB flash (DIO, 80 MHz), 8 MiB octal PSRAM at 80 MHz, dual core, USB Serial/JTAG. All measured cache-line and capacity combinations use 8-way DCache associativity. ESP-IDF also exposes 4-way associativity.
- ESP-IDF provides 16 KiB, 32 KiB and 64 KiB DCache choices. The first two support 16-, 32- and 64-byte lines. The 64 KiB option supports 32- and 64-byte lines. The configured byte value is 0x8000 for both smaller profiles and 0x10000 for 64 KiB. For the 16 KiB profile, ESP-IDF configures 32 KiB physically and occupies 16 KiB for the internal heap. The firmware reports both values. See `components/esp_system/port/soc/esp32s3/Kconfig.cache`, `components/esp_system/port/cpu_start.c`, and `components/heap/port/esp32s3/memory_layout.c` at the pinned ESP-IDF revision.

## Benchmark protocol

The original 18 reviewer cases are included in [benchmark_plan.csv](results/benchmark_plan.csv), beside the larger sweep, independent holdout, and fresh boundary cases. Placement values 0–3 are DRAM→DRAM, PSRAM→DRAM, DRAM→PSRAM and PSRAM→PSRAM. Shape is H×W×C. All benchmark shapes use stride 1, SAME padding and disjoint 16-byte-aligned buffers. Full-range activation is [−128, 127] and clamped is [0, 96]. The production tests additionally exercise [−20, 120] and [0, 6]. The selected allocations can use reclaimed DRAM at addresses 0x3c000000–0x3c003fff on 16 KiB IDF builds.

The harness retains the previous benchmark's deterministic tensors, output poisoning, 64-byte guards at each end, eight timed repeats after one discarded repeat, cycle counter readings with local interrupts masked, and rotated dispatcher order. It reports the median of per-round minima. Capacity discovery uses three rounds output first and five rounds for the allocation-order repeats and the 64 KiB reviewer cases. The benchmark compares each output byte to ANSI and checks both guards after every call, before accepting any timing. The collector records each buffer address, checks placement and alignment, and resumes only with the same ELF hash. Results characterize repeated, warm-cache operator calls on one board. Changing the allocation order can affect shape-level results. The study does not measure cold-cache inference or cache-counter events.

The generated copies keep the original dispatcher entry body and share the production assembly. `base` is upstream, `a` is approved, `current` is the prior follow-up, `simple` is the half-threshold rule, `candidate` calls the actual component entry point, and `pixel` and `sliding` force the policy branch after the existing eligibility checks. The simplified rule replaces 16/32/48 KiB with 8/16/24 KiB and expands the two PSRAM-qualified branches to either buffer. The original unconditional 3×3/64-channel branch keeps applying to internal-only buffers. The experiment preserves the full-range and clamped leaf choices under each policy.

## Reproduction

Use an ESP32-S3-EYE and the ESP-IDF installation from the revision above. A checkout of the production tree should have basename `esp-nn` because the ESP-IDF test app resolves it by component name. The previous PR source is bundled for use after the approved branch is rewritten.

```bash
experiment=$(pwd)  # Run from experiments/pr68-cache-capacity.
export ESP_NN_SOURCE=/absolute/path/to/production/esp-nn
export ESP_NN_BUILD_ROOT=/absolute/path/to/build
export IDF_PATH=/absolute/path/to/esp-idf
export IDF_PYTHON_ENV_PATH=/absolute/path/to/esp-idf-python-env
export ESP_NN_SERIAL_PORT=/dev/ttyACM0

git -C "$ESP_NN_SOURCE" fetch "$experiment/historical/baselines.bundle" \
  refs/heads/review/pr68-clamped-cache:refs/heads/reproduction/pr68-previous-followup

while read -r profile; do
  scripts/idf.sh build bench "$profile"
  scripts/run.sh "$profile" bench -reproduction
  scripts/idf.sh build tests "$profile"
  scripts/run.sh "$profile" tests -reproduction
done < config/run-order.txt
python scripts/report.py
```

The suffix passed to `run.sh` preserves the recorded serial logs. For a fresh repeat of the same suite, give it a different suffix. The full regression test logs give top-level results and max-pool counts. The report script also reads dual-core results from the full transcript. Capture files record the firmware identity and the precise profile. `results/configs/` stores the generated sdkconfig files.

## Original logs

The previous four sweeps ran on the same ESP32-S3-EYE with ESP-IDF v6.1, the 32 KiB DCache, 32-byte lines and 8-way associativity. Their original serial logs are preserved as captured.

- [328-case wider sweep](historical/raw/cache32-final-output-first.serial.log)
- [220-case independent holdout](historical/raw/cache32-final-holdout.serial.log)
- [112-case fresh boundary sweep](historical/raw/cache32-final-fresh.serial.log)
- [44-case input-first repeat](historical/raw/cache32-final-input-first.serial.log)

The historical directory also includes the previous secondary allocation check, the 64 KiB/64-byte reviewer rerun, the two full correctness transcripts, prior case medians, cache configurations and firmware hashes.
