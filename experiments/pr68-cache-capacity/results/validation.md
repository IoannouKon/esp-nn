# Final hardware validation

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.

| Cache | Cache line | Timing runs | Tests passed | Failed | Skipped | Small-cache runs >5% | Worst PR / master |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 16 KiB | 16 B | 300 | 1114 | 0 | 9 | 2 | 1.0795× |
| 16 KiB | 32 B | 365 | 1114 | 0 | 9 | 46 | 1.6355× |
| 16 KiB | 64 B | 300 | 1114 | 0 | 9 | 60 | 1.7554× |
| 32 KiB | 16 B | 300 | 1114 | 0 | 9 | 12 | 1.2301× |
| 32 KiB | 32 B | 956 | 1114 | 0 | 9 | 26 | 1.1657× |
| 32 KiB | 64 B | 300 | 1114 | 0 | 9 | 37 | 1.2286× |
| 64 KiB | 32 B | 18 | 1114 | 0 | 9 | — | — |
| 64 KiB | 64 B | 18 | 1114 | 0 | 9 | — | — |

The full suite recorded 8,912 passes, 0 failures and 72 skips across the eight final boots. Each boot passed 74 max-pool cases and 395 dual-core cases. Three convolution and six dual-core cases skipped per boot.

The final firmware recorded 2,557 timing runs, 43,275 batches and 389,475 bit-exact and guard checks. Discovery and final firmware together recorded 7,113 runs, 154,901 batches and 1,394,109 checks. No case reported a bit mismatch, guard write, incorrect placement or allocation failure.

On the 64 KiB cache, the largest absolute cycle difference from the approved dispatcher in the original 18 cases was 0.061% with 32-byte lines and 0.167% with 64-byte lines. The compiled dispatcher instructions, literals and normalized relocations matched approved in both 64 KiB profiles.

The simplified dispatcher took more than 5% additional cycles in 323 output-first runs where the approved PR saved more than 5% of master cycles.

The compiled ESP32-S3 pooling objects contain 2,822 bytes of text and literals on master, 3,772 on the approved PR, 4,001 on final 16 KiB builds, 3,921 on final 32 KiB builds, and 3,772 on final 64 KiB builds. The final C dispatcher adds 229 bytes on 16 KiB and 149 bytes on 32 KiB over approved. The assembly is the same as approved.

The selected fallback adds no scratch allocation. The Xtensa wrapper uses a fixed 240-byte frame. The static ESP-NN stack check passed on the final builds.

For the final high-channel full-range DRAM-to-PSRAM cases that met the extra fallback rule, the median measured final-minus-master difference was +299 cycles. This includes instruction layout and repeat-run effects.

The benchmark tested warm repeated calls on one board. Four-way cache associativity and PSRAM-disabled builds were outside this hardware matrix.
