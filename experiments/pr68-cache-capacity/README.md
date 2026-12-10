# ESP-NN PR 68 cache-capacity experiment

This study compares upstream master, the approved PR, the previous 32 KiB/32-byte follow-up, the capacity-based follow-up, and the proposed half-threshold rule on an ESP32-S3-EYE. The benchmark artifacts live on this experimental branch. The production changes are in PR 68.

## Source and device

- Upstream ESP-NN master `8ffbc88d61f62e741ad18c2e84f2634d7ef16a59`.
- Approved PR `d73a9c475fac0e4ae3a412c4772ad5edb59f94b7`.
- Previous follow-up `655478b0973074df995dc6781a28ce120a1a009a`, including new tests from `941545d7d886f23fea33416b830af5d96e97016b`.
- The capacity-only discovery revision is recorded in [candidate-revision.txt](results/candidate-revision.txt). The selected production revision is in [production-revision.txt](results/production-revision.txt).
- ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`, with Xtensa GCC 15.2.0 from Espressif crosstool-NG `esp-15.2.0_20251204`.
- ESP32-S3-EYE, ESP32-S3 revision v0.2, 240 MHz, 8 MiB flash (DIO, 80 MHz), 8 MiB octal PSRAM at 80 MHz, dual core, USB Serial/JTAG. All measured cache-line and capacity combinations use 8-way DCache associativity. ESP-IDF also exposes 4-way associativity.
- ESP-IDF provides 16 KiB, 32 KiB and 64 KiB DCache choices. The first two support 16-, 32- and 64-byte lines. The 64 KiB option supports 32- and 64-byte lines. The configured byte value is 0x8000 for both smaller profiles and 0x10000 for 64 KiB. For the 16 KiB profile, ESP-IDF configures 32 KiB physically and occupies 16 KiB at startup. The firmware reports the selected 16 KiB profile and the physical 32 KiB capacity. The 16 KiB build contains the startup call to `Cache_Occupy_Addr(SOC_DROM_LOW, 0x4000)`. The PSRAM-enabled 16 KiB and 32 KiB/32-byte builds both reported 407,180 bytes of internal heap. With PSRAM enabled, IDF reserves the external virtual range that contains the reclaimed address before registering its memory regions. See `components/esp_system/port/soc/esp32s3/Kconfig.cache`, `components/esp_system/port/cpu_start.c`, and `components/heap/port/esp32s3/memory_layout.c` at the pinned ESP-IDF revision.

## Benchmark protocol

The original 18 reviewer cases are included in [benchmark_plan.csv](results/benchmark_plan.csv), beside the larger sweep, independent holdout, and fresh boundary cases. The 16 and 32 KiB profiles with 32-byte lines run the full 880-case output-first plan. Alternate small-cache lines use the frozen 224-case subset, which includes all previously regressing case IDs. Both allocation orders are checked on the retained repeat cases. The 64 KiB profiles run the original reviewer set and the representative subset. Placement values 0–3 are DRAM→DRAM, PSRAM→DRAM, DRAM→PSRAM and PSRAM→PSRAM. Shape is H×W×C. All benchmark shapes use stride 1, SAME padding and disjoint 16-byte-aligned buffers. Full-range activation is [−128, 127] and clamped is [0, 96]. The production tests additionally exercise [−20, 120] and [0, 6]. The placement check recognizes reclaimed internal DRAM at 0x3c000000–0x3c003fff if an IDF build exposes it. The measured PSRAM-enabled setup allocated its DRAM tensors from the normal internal heap.

The harness retains the previous benchmark's deterministic tensors, output poisoning, 64-byte guards at each end, eight timed repeats after one discarded repeat, cycle counter readings with local interrupts masked, and rotated dispatcher order. It reports the median of per-round minima. Capacity discovery uses three rounds output first and five rounds for the allocation-order repeats and the 64 KiB reviewer cases. The benchmark compares each output byte to ANSI and checks both guards after every call, before accepting any timing. The collector records each buffer address, checks placement and alignment, and resumes only with the same ELF hash. Results characterize repeated, warm-cache operator calls on one board. Changing the allocation order can affect shape-level results. The study does not measure cold-cache inference or cache-counter events.

The generated copies keep the original dispatcher entry body and share the production assembly. `base` is upstream, `a` is approved, `current` is the prior follow-up, `simple` is the half-threshold rule, `candidate` calls the actual component entry point, and `pixel` and `sliding` force the policy branch after the existing eligibility checks. Eight-mode discovery firmware adds `trial` for the targeted full-range extension using the generalized dispatcher with a 128-channel minimum for full-range inputs. The revision before the 16 KiB row guard is in [narrow-revision.txt](results/narrow-revision.txt). Its 16 KiB runs have the `-final-` suite tag in the paired CSV. The selected 16 KiB runs have `-row-final-`. The 32 and 64 KiB compiled dispatchers match across the two revisions. The first 32 KiB discovery at experiment commit `83c2f8e` used seven modes. The five-mode final firmware times master and all four policies through the selected production dispatcher and the renamed baseline copies. The earlier 16 KiB/32-byte run without the row guard was stopped once superseded. Its partial serial transcript is retained alongside the completed discovery run and selected final audit. The simplified rule replaces 16/32/48 KiB with 8/16/24 KiB and expands the two PSRAM-qualified branches to either buffer. The original unconditional 3×3/64-channel branch keeps applying to internal-only buffers. The experiment preserves the full-range and clamped leaf choices under each policy.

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
git -C "$ESP_NN_SOURCE" fetch "$experiment/historical/generalized.bundle" \
  refs/heads/experiment/pr68-capacity-candidate:refs/heads/reproduction/pr68-capacity-candidate
git -C "$ESP_NN_SOURCE" fetch "$experiment/historical/narrow.bundle" \
  refs/heads/experiment/pr68-capacity-narrow:refs/heads/reproduction/pr68-capacity-narrow

# Use an isolated checkout for the following commands.
git -C "$ESP_NN_SOURCE" switch --detach "$(cat results/candidate-revision.txt)"
while read -r profile; do
  scripts/idf.sh build bench "$profile"
  scripts/run.sh "$profile" bench -reproduction
done < config/run-order.txt
scripts/run.sh 32-32 trial -reproduction

git -C "$ESP_NN_SOURCE" switch --detach "$(cat results/production-revision.txt)"
export ESP_NN_FINAL_ONLY=ON
# Copy the scripts and recorded results to a scratch directory if you want to keep
# the published filenames untouched. Use -row-final for the 16 KiB row guard or -final for the other capacities.
while read -r profile; do
  scripts/idf.sh build bench "$profile"
  tag=-final
  if [[ ${profile%-*} == 16 ]]; then tag=-row-final; fi
  scripts/run.sh "$profile" bench "$tag"
  scripts/idf.sh build tests "$profile"
  scripts/run.sh "$profile" tests "$tag"
done < config/run-order.txt
python scripts/report.py
python scripts/reviewer_cases.py
scripts/snapshot.sh
```

For a fresh run, keep the published results directory as a reference and use a scratch copy of the experiment folder with an empty `results/records/` directory and no previous serial transcripts. The final 16 KiB/32-byte audit includes 289 output-first configurations. It covers the alternate-line subset, every discovery configuration above 1.045× master in any policy, every changed full-range DRAM-to-PSRAM configuration, and the 5×5 PSRAM-to-PSRAM cases that meet the 16 KiB row-size guard. The final 32 KiB/32-byte audit repeats all 880 output-first cases. The remaining small-cache final profiles repeat the alternate-line subset, and the 64 KiB final runs repeat the 18 reviewer cases. The full regression test logs give top-level results and max-pool counts. The report script also reads dual-core results from the full transcript. Capture files record the firmware identity and the precise profile. `results/configs/` stores the generated sdkconfig files.

## Original logs

The previous four sweeps ran on the same ESP32-S3-EYE with ESP-IDF v6.1, the 32 KiB DCache, 32-byte lines and 8-way associativity. Their original serial logs are preserved as captured.

- [328-case wider sweep](historical/raw/cache32-final-output-first.serial.log)
- [220-case independent holdout](historical/raw/cache32-final-holdout.serial.log)
- [112-case fresh boundary sweep](historical/raw/cache32-final-fresh.serial.log)
- [44-case input-first repeat](historical/raw/cache32-final-input-first.serial.log)

The original five-mode harness and commands are in the [historical reproduction guide](historical/reproduction/README.md). The historical directory also includes the previous secondary allocation check, the 64 KiB/64-byte reviewer rerun, the two full correctness transcripts, prior case medians, cache configurations and firmware hashes.

## Analysis and results

- [Policy selection and trade-offs](policy-notes.md)
- [Final validation, code size and overhead](results/validation.md)
- [All original reviewer cases by cache profile](results/reviewer-cases.md)
- [All final small-cache measurements over 5% slower than master](results/regressions-over-5pct.md)
- [Speedups lost to the simplified rule](results/simplified-lost-speedups.md)
- [Historical 21.9% full-range case](results/historical-full-range-case.md)
- [Paired per-case cycles](results/case-medians.csv)
- [Raw timing batches](results/raw_measurements.csv) and [timing firmware SHA-256 by suite](results/timing-firmware.csv)
