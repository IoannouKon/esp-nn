# Fallback selection

The existing adaptive rule and the sliding-window eligibility checks remain the starting point. The small-cache addition is one extra test before the existing filter rules. It selects the pixel-major dispatcher when the output is in PSRAM, the input tensor is at least 36 KiB, and either the activation is clamped with at least 32 channels or it is full-range with internal input and at least 128 channels. On 16 KiB the extra test also covers 5×5 pools with both buffers in PSRAM when one row is at least 4,608 bytes.

ESP-IDF v6.1 reports both the 16 KiB and 32 KiB choices as `0x8000`. The IDF startup path for 16 KiB additionally occupies 16 KiB of the physical 32 KiB cache. The profiling firmware checked the hardware line width and the capacity register and reported the selected 16 KiB profile separately. Both sizes ran 16-, 32- and 64-byte lines. The production dispatcher uses the configured capacity and checks buffer placement with `esp_ptr_external_ram()`.

## Clamped cutoff

The 36 KiB cutoff was selected on the earlier default-cache study and examined again with the 16 KiB timings. The lower clamped cutoffs would route additional cases to pixel-major. Screening those cutoffs with the observed forced pixel measurements identified speedups they would discard on the 16 KiB and 32 KiB configurations. The 40 KiB cutoff kept some borderline wins and exposed additional slower cases. The readout is [threshold screening](results/threshold-screening.txt). It substitutes the measured leaf cycles and is a policy estimate. The real compiled versions appear in [the paired timing data](results/case-medians.csv).

The simplified policy was compiled and timed directly. It reduces some regressions and removes existing wins across filters, activation modes and buffer placements. See [the complete lost-speedup configurations](results/simplified-lost-speedups.md) and [exact cycles](results/simplified-lost-speedups.csv).

## Full-range placement

The full-range trial tested a 128-channel threshold with PSRAM output in either input placement. The final gate retains the DRAM-to-PSRAM arm. The PSRAM-to-PSRAM arm removed measured wins in the allocation-order repeat.

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`. Input-first repeat, full-range 5×5 pooling.

| Cache | Cache line | Shape H×W×C | Input → Output | Master (cycles) | Capacity-only (cycles) | Broad trial (cycles) |
| --- | --- | --- | --- | ---: | ---: | ---: |
| 32 KiB | 32 B | 12×25×128 | PSRAM → PSRAM | 492,604 | 467,095 | 492,736 |
| 32 KiB | 32 B | 25×12×128 | PSRAM → PSRAM | 473,362 | 447,984 | 473,596 |
| 32 KiB | 32 B | 25×12×128 | DRAM → PSRAM | 190,962 | 232,518 | 191,046 |

## 16 KiB with wide 5×5 rows

The 16 KiB/64-byte input-first measurements reproduced a 3.04× slowdown on full-range 5×5 7×45×128 from PSRAM to PSRAM. The initial candidate took 2,065,207 cycles against 680,476 for master. The corresponding forced pixel-major measurements were around 680,600 cycles. The 7×51×96 clamped case in the same placement also exceeded 2× and used the same slow sliding path.

The row-size check addresses those shapes on the 16 KiB option. It uses the two PSRAM placements and the already computed row size. The placement restriction preserves the measured gains of PSRAM-to-DRAM pools. The 4,608-byte threshold avoids the 4,096-byte rows in 8×64×64, a measured win on 16 KiB with 16-byte and 32-byte lines. [Row cutoff screening](results/row-cutoff-screening.txt) gives the measured-path estimates. The final normal dispatcher was retimed on all three 16 KiB line sizes. The 32 KiB and 64 KiB dispatcher machine code was identical before and after the row-size check.

## Residual behavior

The final result for the historical 21.9% full-range case is recorded with its original measurement in [the dedicated case table](results/historical-full-range-case.md).

Some residual cases change direction when buffer addresses change. On 32 KiB/32-byte cache, clamped 3×3 9×53×32 with both buffers in PSRAM measured 97,938 versus master’s 84,597 cycles with output-first allocations and 72,540 versus 78,867 with input-first allocations. Lowering the full-range channel cutoff also has a cost. On that cache, full-range 5×5 29×16×96 from DRAM to PSRAM remains slower at 338,974 versus 294,964 cycles, while 12×32×96 with the same placement saves cycles at 180,842 versus 197,465. The full evidence is in [the final regression tables](results/regressions-over-5pct.md) and [the paired per-case data](results/case-medians.csv).
