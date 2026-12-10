# Previously reported 21.9% full-range case

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.

| Cache | Cache line | Shape | Input → Output | Activation | Master (cycles) | PR (cycles) | PR / Master | Measurement |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | --- |
| 32 KiB | 32 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 191,499 | 233,373 | 1.2187× | Historical previous follow-up |
| 16 KiB | 16 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 415,381 | 415,683 | 1.0007× | Before 16 KiB row guard |
| 16 KiB | 16 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 415,477 | 414,618 | 0.9979× | Capacity candidate, same run as trial |
| 16 KiB | 16 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 415,477 | 415,540 | 1.0002× | High-channel full-range trial |
| 16 KiB | 16 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 415,381 | 415,698 | 1.0008× | Final implementation |
| 16 KiB | 32 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 299,338 | 293,013 | 0.9789× | Capacity candidate, same run as trial |
| 16 KiB | 32 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 299,338 | 299,413 | 1.0003× | High-channel full-range trial |
| 16 KiB | 32 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 299,338 | 299,694 | 1.0012× | Final implementation |
| 16 KiB | 64 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 203,242 | 203,667 | 1.0021× | Before 16 KiB row guard |
| 16 KiB | 64 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 203,323 | 231,814 | 1.1401× | Capacity candidate, same run as trial |
| 16 KiB | 64 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 203,323 | 203,389 | 1.0003× | High-channel full-range trial |
| 16 KiB | 64 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 203,242 | 203,682 | 1.0022× | Final implementation |
| 32 KiB | 16 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 239,799 | 240,043 | 1.0010× | Final implementation |
| 32 KiB | 16 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 239,898 | 323,517 | 1.3486× | Capacity candidate, same run as trial |
| 32 KiB | 16 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 239,898 | 239,964 | 1.0003× | High-channel full-range trial |
| 32 KiB | 32 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 191,202 | 191,416 | 1.0011× | Final implementation |
| 32 KiB | 32 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 191,379 | 233,085 | 1.2179× | Capacity candidate |
| 32 KiB | 32 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 190,962 | 232,518 | 1.2176× | Capacity candidate, same run as trial |
| 32 KiB | 32 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 190,962 | 191,046 | 1.0004× | High-channel full-range trial |
| 32 KiB | 32 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 191,475 | 233,136 | 1.2176× | Capacity candidate, same run as trial |
| 32 KiB | 32 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 191,475 | 191,553 | 1.0004× | High-channel full-range trial |
| 32 KiB | 64 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 151,875 | 152,068 | 1.0013× | Final implementation |
| 32 KiB | 64 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 151,875 | 187,984 | 1.2378× | Capacity candidate, same run as trial |
| 32 KiB | 64 B | 5×5, 25×12×128 | DRAM → PSRAM | Full range | 151,875 | 151,896 | 1.0001× | High-channel full-range trial |
