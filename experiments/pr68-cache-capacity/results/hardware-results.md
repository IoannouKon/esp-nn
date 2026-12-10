# Hardware results

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.

## Timing coverage

| Configuration and suite | Successes | Batches | ANSI / guard checks | Allocation skips | Correctness failures | Other failures |
| --- | --- | --- | ---: | --- | --- | --- |
| 16-16-final-input-first | 44 | 1100 | 9900 | 0 | 0 | 0 |
| 16-16-final-output-first | 224 | 3360 | 30240 | 0 | 0 | 0 |
| 16-16-final-residual-input-first | 32 | 800 | 7200 | 0 | 0 | 0 |
| 16-16-input-first | 44 | 1760 | 15840 | 0 | 0 | 0 |
| 16-16-output-first | 224 | 5376 | 48384 | 0 | 0 | 0 |
| 16-16-residual-input-first | 32 | 1280 | 11520 | 0 | 0 | 0 |
| 16-16-row-final-input-first | 44 | 1100 | 9900 | 0 | 0 | 0 |
| 16-16-row-final-output-first | 224 | 3360 | 30240 | 0 | 0 | 0 |
| 16-16-row-final-residual-input-first | 32 | 800 | 7200 | 0 | 0 | 0 |
| 16-32-final-output-first | 178 | 2670 | 24030 | 0 | 0 | 0 |
| 16-32-input-first | 44 | 1760 | 15840 | 0 | 0 | 0 |
| 16-32-output-first | 880 | 21120 | 190080 | 0 | 0 | 0 |
| 16-32-residual-input-first | 32 | 1280 | 11520 | 0 | 0 | 0 |
| 16-32-row-final-input-first | 44 | 1100 | 9900 | 0 | 0 | 0 |
| 16-32-row-final-output-first | 289 | 4335 | 39015 | 0 | 0 | 0 |
| 16-32-row-final-residual-input-first | 32 | 800 | 7200 | 0 | 0 | 0 |
| 16-64-final-input-first | 44 | 1100 | 9900 | 0 | 0 | 0 |
| 16-64-final-output-first | 224 | 3360 | 30240 | 0 | 0 | 0 |
| 16-64-final-residual-input-first | 32 | 800 | 7200 | 0 | 0 | 0 |
| 16-64-input-first | 44 | 1760 | 15840 | 0 | 0 | 0 |
| 16-64-output-first | 224 | 5376 | 48384 | 0 | 0 | 0 |
| 16-64-residual-input-first | 32 | 1280 | 11520 | 0 | 0 | 0 |
| 16-64-row-final-input-first | 44 | 1100 | 9900 | 0 | 0 | 0 |
| 16-64-row-final-output-first | 224 | 3360 | 30240 | 0 | 0 | 0 |
| 16-64-row-final-residual-input-first | 32 | 800 | 7200 | 0 | 0 | 0 |
| 32-16-final-input-first | 44 | 1100 | 9900 | 0 | 0 | 0 |
| 32-16-final-output-first | 224 | 3360 | 30240 | 0 | 0 | 0 |
| 32-16-final-residual-input-first | 32 | 800 | 7200 | 0 | 0 | 0 |
| 32-16-input-first | 44 | 1760 | 15840 | 0 | 0 | 0 |
| 32-16-output-first | 224 | 5376 | 48384 | 0 | 0 | 0 |
| 32-16-residual-input-first | 32 | 1280 | 11520 | 0 | 0 | 0 |
| 32-32-final-input-first | 44 | 1100 | 9900 | 0 | 0 | 0 |
| 32-32-final-output-first | 880 | 13200 | 118800 | 0 | 0 | 0 |
| 32-32-final-residual-input-first | 32 | 800 | 7200 | 0 | 0 | 0 |
| 32-32-input-first | 44 | 1540 | 13860 | 0 | 0 | 0 |
| 32-32-output-first | 880 | 18480 | 166320 | 0 | 0 | 0 |
| 32-32-residual-input-first | 32 | 1120 | 10080 | 0 | 0 | 0 |
| 32-32-trial-input-first | 91 | 3640 | 32760 | 0 | 0 | 0 |
| 32-32-trial-output-first | 91 | 3640 | 32760 | 0 | 0 | 0 |
| 32-64-final-input-first | 44 | 1100 | 9900 | 0 | 0 | 0 |
| 32-64-final-output-first | 224 | 3360 | 30240 | 0 | 0 | 0 |
| 32-64-final-residual-input-first | 32 | 800 | 7200 | 0 | 0 | 0 |
| 32-64-input-first | 44 | 1760 | 15840 | 0 | 0 | 0 |
| 32-64-output-first | 224 | 5376 | 48384 | 0 | 0 | 0 |
| 32-64-residual-input-first | 32 | 1280 | 11520 | 0 | 0 | 0 |
| 64-32-coverage | 224 | 5376 | 48384 | 0 | 0 | 0 |
| 64-32-final-review | 18 | 450 | 4050 | 0 | 0 | 0 |
| 64-32-review | 18 | 720 | 6480 | 0 | 0 | 0 |
| 64-64-coverage | 224 | 5376 | 48384 | 0 | 0 | 0 |
| 64-64-final-review | 18 | 450 | 4050 | 0 | 0 | 0 |
| 64-64-review | 18 | 720 | 6480 | 0 | 0 | 0 |

## Output-first discovery comparison

The four policy columns count cases more than 5% slower than master. The last column counts cases with an approved speedup greater than 5% where the simplified dispatcher takes more than 5% additional cycles relative to approved.

| DCache / line | Cases | Approved PR | Previous follow-up | Capacity follow-up | Simplified | Speedups reduced by simplified |
| ---: | --- | --- | --- | --- | --- | --- |
| 16 KiB / 16 B | 224 | 3 | 3 | 2 | 0 | 29 |
| 16 KiB / 32 B | 880 | 57 | 58 | 41 | 8 | 104 |
| 16 KiB / 64 B | 224 | 76 | 76 | 44 | 4 | 23 |
| 32 KiB / 16 B | 224 | 36 | 36 | 16 | 0 | 46 |
| 32 KiB / 32 B | 880 | 57 | 27 | 27 | 5 | 149 |
| 32 KiB / 64 B | 224 | 63 | 64 | 27 | 4 | 39 |

## Output-first final comparison

| DCache / line | Cases | Approved PR | Previous follow-up | Final PR | Simplified | Speedups reduced by simplified |
| ---: | --- | --- | --- | --- | --- | --- |
| 16 KiB / 16 B | 224 | 3 | 3 | 2 | 0 | 29 |
| 16 KiB / 32 B | 289 | 58 | 56 | 39 | 8 | 36 |
| 16 KiB / 64 B | 224 | 77 | 77 | 36 | 4 | 23 |
| 32 KiB / 16 B | 224 | 36 | 36 | 11 | 0 | 47 |
| 32 KiB / 32 B | 880 | 58 | 28 | 22 | 5 | 149 |
| 32 KiB / 64 B | 224 | 63 | 63 | 20 | 4 | 39 |

## Full regression suite

| DCache / line | Pass | Fail | Skip | Max pool pass | Fail | Skip | Dual core pass | Fail | Skip |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 16-16-final | 1114 | 0 | 9 | 74 | 0 | 0 | 395 | 0 | 6 |
| 16-16-row-final | 1114 | 0 | 9 | 74 | 0 | 0 | 395 | 0 | 6 |
| 16-32-final | 1114 | 0 | 9 | 74 | 0 | 0 | 395 | 0 | 6 |
| 16-32-row-final | 1114 | 0 | 9 | 74 | 0 | 0 | 395 | 0 | 6 |
| 16-32 | 1114 | 0 | 9 | 74 | 0 | 0 | 395 | 0 | 6 |
| 16-64-final | 1114 | 0 | 9 | 74 | 0 | 0 | 395 | 0 | 6 |
| 32-16-final | 1114 | 0 | 9 | 74 | 0 | 0 | 395 | 0 | 6 |
| 32-16 | 1114 | 0 | 9 | 74 | 0 | 0 | 395 | 0 | 6 |
| 32-32-final | 1114 | 0 | 9 | 74 | 0 | 0 | 395 | 0 | 6 |
| 32-32 | 1114 | 0 | 9 | 74 | 0 | 0 | 395 | 0 | 6 |
| 32-64-final | 1114 | 0 | 9 | 74 | 0 | 0 | 395 | 0 | 6 |
| 32-64 | 1114 | 0 | 9 | 74 | 0 | 0 | 395 | 0 | 6 |
| 64-32-final | 1114 | 0 | 9 | 74 | 0 | 0 | 395 | 0 | 6 |
| 64-64-final | 1114 | 0 | 9 | 74 | 0 | 0 | 395 | 0 | 6 |
| 64-64 | 1114 | 0 | 9 | 74 | 0 | 0 | 395 | 0 | 6 |
