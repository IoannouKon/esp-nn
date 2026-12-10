# Measured speedups reduced by the halved-threshold policy

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.

The approved PR saves more than 5% of master cycles in every row. The simplified policy takes more than 5% additional cycles relative to the approved PR. Both allocation orders are included. Exact cycle counts, case IDs and allocation orders are in the CSV.

## 16 KiB profile, 16-byte cache lines

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.

| Cache | Shape | Input → Output | Activation | Master (cycles) | Approved PR / Master | Simplified / Master | Final PR / Master |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 16 KiB / 16 B | 5×5, 8×64×64 | PSRAM → DRAM | Full range | 1,484,031 | 0.1683× | 1.0002× | 0.1682× |
| 16 KiB / 16 B | 5×5, 8×64×64 | PSRAM → DRAM | Clamped | 1,484,034 | 0.1796× | 1.0002× | 0.1796× |
| 16 KiB / 16 B | 5×5, 8×64×64 | PSRAM → PSRAM | Full range | 2,103,097 | 0.4351× | 1.0001× | 0.4351× |
| 16 KiB / 16 B | 5×5, 8×64×64 | PSRAM → PSRAM | Clamped | 2,103,100 | 0.4358× | 1.0001× | 0.4357× |
| 16 KiB / 16 B | 3×3, 16×32×32 | DRAM → PSRAM | Full range | 31,321 | 0.6831× | 1.0104× | 0.6807× |
| 16 KiB / 16 B | 5×5, 16×32×64 | PSRAM → PSRAM | Full range | 825,820 | 0.7371× | 1.0004× | 0.7370× |
| 16 KiB / 16 B | 5×5, 16×32×64 | PSRAM → PSRAM | Clamped | 825,823 | 0.7380× | 1.0004× | 0.7379× |
| 16 KiB / 16 B | 5×5, 16×16×128 | PSRAM → PSRAM | Full range | 826,114 | 0.7380× | 1.0004× | 0.7379× |
| 16 KiB / 16 B | 5×5, 16×16×128 | PSRAM → PSRAM | Clamped | 826,117 | 0.7397× | 1.0004× | 0.7396× |
| 16 KiB / 16 B | 5×5, 16×32×64 | PSRAM → PSRAM | Full range | 816,931 | 0.7453× | 1.0004× | 0.7452× |
| 16 KiB / 16 B | 5×5, 16×32×64 | PSRAM → PSRAM | Clamped | 816,934 | 0.7461× | 1.0004× | 0.7460× |
| 16 KiB / 16 B | 3×3, 12×16×64 | DRAM → DRAM | Full range | 19,707 | 0.7864× | 1.0062× | 0.7862× |
| 16 KiB / 16 B | 3×3, 12×16×64 | DRAM → PSRAM | Full range | 20,033 | 0.7951× | 1.0102× | 0.7902× |
| 16 KiB / 16 B | 5×5, 20×20×96 | PSRAM → DRAM | Full range | 366,242 | 0.8179× | 1.0015× | 0.8170× |
| 16 KiB / 16 B | 5×5, 64×8×64 | PSRAM → DRAM | Full range | 321,846 | 0.8227× | 1.0032× | 0.8208× |
| 16 KiB / 16 B | 5×5, 16×32×64 | PSRAM → DRAM | Full range | 306,822 | 0.8263× | 1.0014× | 0.8257× |
| 16 KiB / 16 B | 5×5, 16×16×128 | PSRAM → DRAM | Full range | 299,101 | 0.8572× | 1.0016× | 0.8561× |
| 16 KiB / 16 B | 5×5, 20×20×96 | PSRAM → DRAM | Clamped | 366,245 | 0.8741× | 1.0015× | 0.8734× |
| 16 KiB / 16 B | 5×5, 64×8×64 | PSRAM → DRAM | Clamped | 321,849 | 0.8772× | 1.0032× | 0.8752× |
| 16 KiB / 16 B | 5×5, 13×13×256 | PSRAM → DRAM | Full range | 385,095 | 0.8809× | 1.0011× | 0.8796× |
| 16 KiB / 16 B | 5×5, 16×32×64 | PSRAM → DRAM | Clamped | 306,825 | 0.8834× | 1.0014× | 0.8827× |
| 16 KiB / 16 B | 3×3, 55×11×32 | PSRAM → DRAM | Full range | 166,565 | 0.8874× | 1.0045× | 0.8860× |
| 16 KiB / 16 B | 3×3, 16×32×32 | DRAM → PSRAM | Clamped | 31,324 | 0.8971× | 1.0103× | 0.8950× |
| 16 KiB / 16 B | 5×5, 16×16×128 | PSRAM → DRAM | Clamped | 299,104 | 0.9153× | 1.0016× | 0.9141× |
| 16 KiB / 16 B | 3×3, 16×32×32 | PSRAM → DRAM | Full range | 132,317 | 0.9201× | 1.0030× | 0.9193× |
| 16 KiB / 16 B | 3×3, 24×42×32 | PSRAM → DRAM | Full range | 257,210 | 0.9274× | 1.0018× | 0.9269× |
| 16 KiB / 16 B | 3×3, 55×11×32 | PSRAM → DRAM | Clamped | 166,565 | 0.9308× | 1.0045× | 0.9313× |
| 16 KiB / 16 B | 5×5, 13×13×256 | PSRAM → PSRAM | Full range | 1,257,295 | 0.9296× | 1.0002× | 0.9295× |
| 16 KiB / 16 B | 5×5, 64×8×64 | DRAM → PSRAM | Full range | 382,036 | 0.9315× | 1.0009× | 0.9318× |
| 16 KiB / 16 B | 3×3, 26×26×48 | PSRAM → DRAM | Full range | 258,155 | 0.9346× | 1.0016× | 0.9338× |
| 16 KiB / 16 B | 5×5, 13×13×256 | PSRAM → PSRAM | Clamped | 1,257,298 | 0.9361× | 1.0002× | 1.0002× |
| 16 KiB / 16 B | 5×5, 13×13×256 | PSRAM → DRAM | Clamped | 385,097 | 0.9397× | 1.0011× | 0.9385× |
| 16 KiB / 16 B | 5×5, 64×8×64 | DRAM → PSRAM | Clamped | 382,039 | 0.9454× | 1.0009× | 0.9458× |

## 16 KiB profile, 32-byte cache lines

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.

| Cache | Shape | Input → Output | Activation | Master (cycles) | Approved PR / Master | Simplified / Master | Final PR / Master |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 16 KiB / 32 B | 5×5, 8×64×64 | PSRAM → DRAM | Full range | 946,818 | 0.3643× | 1.0002× | 0.3642× |
| 16 KiB / 32 B | 5×5, 8×64×64 | PSRAM → DRAM | Clamped | 946,821 | 0.3793× | 1.0002× | 0.3792× |
| 16 KiB / 32 B | 5×5, 8×64×64 | PSRAM → PSRAM | Full range | 1,335,388 | 0.5897× | 1.0001× | 0.5897× |
| 16 KiB / 32 B | 5×5, 8×64×64 | PSRAM → PSRAM | Clamped | 1,335,391 | 0.5946× | 1.0001× | 0.5945× |
| 16 KiB / 32 B | 5×5, 20×20×96 | PSRAM → DRAM | Full range | 273,943 | 0.6700× | 1.0012× | 0.6693× |
| 16 KiB / 32 B | 5×5, 64×8×64 | PSRAM → DRAM | Full range | 243,633 | 0.6724× | 1.0034× | 0.6713× |
| 16 KiB / 32 B | 5×5, 16×32×64 | PSRAM → DRAM | Full range | 228,609 | 0.6794× | 1.0011× | 0.6789× |
| 16 KiB / 32 B | 3×3, 16×32×32 | DRAM → PSRAM | Full range | 30,705 | 0.6876× | 1.0043× | 0.6851× |
| 16 KiB / 32 B | 5×5, 16×16×128 | PSRAM → DRAM | Full range | 220,819 | 0.7163× | 1.0013× | 0.7154× |
| 16 KiB / 32 B | 5×5, 64×8×64 | PSRAM → DRAM | Clamped | 243,636 | 0.7436× | 1.0034× | 0.7426× |
| 16 KiB / 32 B | 5×5, 20×20×96 | PSRAM → DRAM | Clamped | 273,946 | 0.7432× | 1.0012× | 0.7428× |
| 16 KiB / 32 B | 5×5, 16×32×64 | PSRAM → DRAM | Clamped | 228,612 | 0.7535× | 1.0011× | 0.7530× |
| 16 KiB / 32 B | 3×3, 12×16×64 | DRAM → DRAM | Full range | 19,707 | 0.7864× | 1.0062× | 0.7862× |
| 16 KiB / 32 B | 5×5, 16×16×128 | PSRAM → DRAM | Clamped | 220,822 | 0.7923× | 1.0013× | 0.7914× |
| 16 KiB / 32 B | 3×3, 12×16×64 | DRAM → PSRAM | Full range | 20,234 | 0.7966× | 1.0004× | 0.7918× |
| 16 KiB / 32 B | 3×3, 55×11×32 | PSRAM → DRAM | Full range | 110,987 | 0.8201× | 1.0050× | 0.8195× |
| 16 KiB / 32 B | 5×5, 13×13×256 | PSRAM → DRAM | Full range | 281,583 | 0.8426× | 1.0008× | 0.8416× |
| 16 KiB / 32 B | 3×3, 55×11×32 | PSRAM → DRAM | Clamped | 110,987 | 0.8644× | 1.0050× | 0.8637× |
| 16 KiB / 32 B | 3×3, 16×32×32 | PSRAM → DRAM | Full range | 85,019 | 0.8760× | 1.0024× | 0.8751× |
| 16 KiB / 32 B | 3×3, 24×42×32 | PSRAM → DRAM | Full range | 162,944 | 0.8890× | 1.0017× | 0.8886× |
| 16 KiB / 32 B | 5×5, 7×51×96 | PSRAM → DRAM | Full range | 465,969 | 0.8946× | 1.0003× | 0.8945× |
| 16 KiB / 32 B | 5×5, 16×32×64 | PSRAM → PSRAM | Full range | 556,816 | 0.9004× | 1.0004× | 0.9001× |
| 16 KiB / 32 B | 3×3, 16×32×32 | DRAM → PSRAM | Clamped | 30,708 | 0.9075× | 1.0042× | 0.9052× |
| 16 KiB / 32 B | 5×5, 16×16×128 | PSRAM → PSRAM | Full range | 553,529 | 0.9057× | 1.0005× | 0.9053× |
| 16 KiB / 32 B | 5×5, 16×32×64 | PSRAM → PSRAM | Clamped | 556,819 | 0.9089× | 1.0004× | 0.9087× |
| 16 KiB / 32 B | 3×3, 12×16×64 | PSRAM → DRAM | Full range | 61,637 | 0.9149× | 1.0033× | 0.9152× |
| 16 KiB / 32 B | 5×5, 16×32×64 | PSRAM → PSRAM | Full range | 550,021 | 0.9134× | 1.0004× | 0.9132× |
| 16 KiB / 32 B | 5×5, 16×40×64 | PSRAM → PSRAM | Full range | 665,668 | 0.9143× | 1.0004× | 0.9142× |
| 16 KiB / 32 B | 5×5, 16×16×128 | PSRAM → PSRAM | Clamped | 553,532 | 0.9146× | 1.0005× | 0.9145× |
| 16 KiB / 32 B | 5×5, 7×51×96 | PSRAM → DRAM | Clamped | 465,972 | 0.9162× | 1.0003× | 0.9161× |
| 16 KiB / 32 B | 3×3, 16×32×32 | PSRAM → DRAM | Clamped | 85,019 | 0.9196× | 1.0024× | 0.9188× |
| 16 KiB / 32 B | 5×5, 13×13×256 | PSRAM → DRAM | Clamped | 281,586 | 0.9197× | 1.0008× | 0.9188× |
| 16 KiB / 32 B | 5×5, 64×8×64 | DRAM → PSRAM | Full range | 273,697 | 0.9221× | 1.0009× | 0.9218× |
| 16 KiB / 32 B | 5×5, 16×32×64 | PSRAM → PSRAM | Clamped | 550,024 | 0.9220× | 1.0004× | 0.9219× |
| 16 KiB / 32 B | 5×5, 64×8×64 | PSRAM → PSRAM | Full range | 428,323 | 0.9238× | 1.0022× | 0.9233× |
| 16 KiB / 32 B | 5×5, 16×33×64 | PSRAM → PSRAM | Full range | 569,422 | 0.9320× | 1.0004× | 0.9319× |
| 16 KiB / 32 B | 3×3, 24×42×32 | PSRAM → DRAM | Clamped | 162,944 | 0.9335× | 1.0017× | 0.9331× |
| 16 KiB / 32 B | 5×5, 16×16×160 | PSRAM → PSRAM | Full range | 660,235 | 0.9335× | 1.0004× | 0.9332× |
| 16 KiB / 32 B | 3×3, 26×26×48 | PSRAM → DRAM | Full range | 161,627 | 0.9350× | 1.0009× | 0.9345× |
| 16 KiB / 32 B | 5×5, 45×13×64 | PSRAM → PSRAM | Full range | 479,500 | 0.9381× | 1.0013× | 0.9377× |
| 16 KiB / 32 B | 5×5, 16×33×64 | PSRAM → PSRAM | Full range | 556,930 | 0.9383× | 1.0004× | 0.9381× |
| 16 KiB / 32 B | 5×5, 16×32×64 | DRAM → PSRAM | Full range | 264,862 | 0.9391× | 1.0010× | 0.9387× |
| 16 KiB / 32 B | 5×5, 16×48×64 | DRAM → PSRAM | Full range | 396,094 | 0.9397× | 1.0007× | 0.9395× |
| 16 KiB / 32 B | 5×5, 16×47×64 | DRAM → PSRAM | Full range | 387,262 | 0.9413× | 1.0007× | 0.9411× |
| 16 KiB / 32 B | 5×5, 16×49×64 | DRAM → PSRAM | Full range | 403,666 | 0.9413× | 1.0006× | 0.9411× |
| 16 KiB / 32 B | 5×5, 12×32×96 | PSRAM → PSRAM | Clamped | 612,670 | 0.9425× | 1.0003× | 1.0004× |
| 16 KiB / 32 B | 5×5, 64×8×64 | PSRAM → PSRAM | Clamped | 428,326 | 0.9489× | 1.0022× | 0.9483× |
| 16 KiB / 32 B | 5×5, 16×33×64 | PSRAM → PSRAM | Clamped | 569,425 | 0.9478× | 1.0004× | 0.9477× |
| 16 KiB / 32 B | 5×5, 7×51×96 | PSRAM → PSRAM | Full range | 812,257 | 0.9492× | 1.0001× | 1.0003× |

## 16 KiB profile, 64-byte cache lines

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.

| Cache | Shape | Input → Output | Activation | Master (cycles) | Approved PR / Master | Simplified / Master | Final PR / Master |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 16 KiB / 64 B | 3×3, 16×32×32 | DRAM → PSRAM | Full range | 30,624 | 0.6763× | 1.0089× | 0.6808× |
| 16 KiB / 64 B | 5×5, 20×20×96 | PSRAM → DRAM | Full range | 213,638 | 0.6852× | 1.0027× | 0.6858× |
| 16 KiB / 64 B | 5×5, 64×8×64 | PSRAM → DRAM | Full range | 188,181 | 0.7121× | 1.0059× | 0.7123× |
| 16 KiB / 64 B | 5×5, 8×64×64 | PSRAM → DRAM | Full range | 683,515 | 0.7427× | 1.0006× | 0.7430× |
| 16 KiB / 64 B | 5×5, 16×32×64 | PSRAM → DRAM | Full range | 169,845 | 0.7446× | 1.0031× | 0.7457× |
| 16 KiB / 64 B | 5×5, 8×64×64 | PSRAM → DRAM | Clamped | 683,514 | 0.7549× | 1.0006× | 0.7552× |
| 16 KiB / 64 B | 5×5, 20×20×96 | PSRAM → DRAM | Clamped | 213,638 | 0.7607× | 1.0027× | 0.7616× |
| 16 KiB / 64 B | 3×3, 12×16×64 | DRAM → PSRAM | Full range | 20,234 | 0.7966× | 1.0203× | 0.8109× |
| 16 KiB / 64 B | 5×5, 16×16×128 | PSRAM → DRAM | Full range | 164,278 | 0.7837× | 1.0030× | 0.7843× |
| 16 KiB / 64 B | 3×3, 12×16×64 | DRAM → DRAM | Full range | 19,707 | 0.7864× | 1.0062× | 0.7862× |
| 16 KiB / 64 B | 5×5, 64×8×64 | PSRAM → DRAM | Clamped | 188,181 | 0.7864× | 1.0059× | 0.7866× |
| 16 KiB / 64 B | 5×5, 16×32×64 | PSRAM → DRAM | Clamped | 169,845 | 0.8256× | 1.0031× | 0.8268× |
| 16 KiB / 64 B | 3×3, 55×11×32 | PSRAM → DRAM | Full range | 80,930 | 0.8361× | 1.0090× | 0.8390× |
| 16 KiB / 64 B | 5×5, 16×16×128 | PSRAM → DRAM | Clamped | 164,278 | 0.8677× | 1.0030× | 0.8683× |
| 16 KiB / 64 B | 3×3, 16×32×32 | DRAM → PSRAM | Clamped | 30,624 | 0.8963× | 1.0089× | 0.9011× |
| 16 KiB / 64 B | 3×3, 55×11×32 | PSRAM → DRAM | Clamped | 80,930 | 0.8978× | 1.0090× | 0.9007× |
| 16 KiB / 64 B | 3×3, 55×11×32 | DRAM → PSRAM | Full range | 70,527 | 0.9029× | 1.0039× | 0.9049× |
| 16 KiB / 64 B | 5×5, 16×16×128 | PSRAM → PSRAM | Full range | 402,643 | 0.9186× | 1.0009× | 0.9186× |
| 16 KiB / 64 B | 3×3, 16×32×32 | PSRAM → DRAM | Full range | 59,432 | 0.9263× | 1.0076× | 0.9303× |
| 16 KiB / 64 B | 5×5, 16×40×64 | PSRAM → PSRAM | Full range | 488,728 | 0.9267× | 1.0008× | 0.9269× |
| 16 KiB / 64 B | 5×5, 57×9×96 | DRAM → PSRAM | Full range | 306,592 | 0.9275× | 1.0011× | 0.9269× |
| 16 KiB / 64 B | 5×5, 16×16×128 | PSRAM → PSRAM | Clamped | 402,643 | 0.9383× | 1.0009× | 0.9384× |
| 16 KiB / 64 B | 5×5, 16×32×64 | PSRAM → PSRAM | Full range | 404,891 | 0.9429× | 1.0008× | 0.9430× |
| 16 KiB / 64 B | 3×3, 24×42×32 | PSRAM → DRAM | Full range | 112,530 | 0.9472× | 1.0046× | 0.9494× |
| 16 KiB / 64 B | 5×5, 16×16×160 | PSRAM → PSRAM | Full range | 465,697 | 0.9463× | 1.0007× | 0.9462× |
| 16 KiB / 64 B | 5×5, 13×13×256 | PSRAM → DRAM | Full range | 230,960 | 0.9489× | 1.0021× | 0.9494× |

## 32 KiB profile, 16-byte cache lines

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.

| Cache | Shape | Input → Output | Activation | Master (cycles) | Approved PR / Master | Simplified / Master | Final PR / Master |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 32 KiB / 16 B | 5×5, 16×32×64 | DRAM → PSRAM | Full range | 108,070 | 0.4803× | 1.0033× | 0.4791× |
| 32 KiB / 16 B | 5×5, 8×64×64 | DRAM → PSRAM | Full range | 100,978 | 0.4824× | 1.0035× | 0.4813× |
| 32 KiB / 16 B | 5×5, 64×8×64 | DRAM → PSRAM | Full range | 117,094 | 0.5392× | 1.0031× | 0.5372× |
| 32 KiB / 16 B | 5×5, 16×16×128 | DRAM → PSRAM | Full range | 100,039 | 0.5491× | 1.0037× | 0.5473× |
| 32 KiB / 16 B | 3×3, 16×32×32 | PSRAM → DRAM | Full range | 30,588 | 0.6296× | 1.0087× | 0.6300× |
| 32 KiB / 16 B | 5×5, 16×32×64 | DRAM → PSRAM | Clamped | 108,073 | 0.6391× | 1.0033× | 0.6380× |
| 32 KiB / 16 B | 3×3, 55×11×32 | DRAM → PSRAM | Full range | 41,512 | 0.6421× | 1.0056× | 0.6424× |
| 32 KiB / 16 B | 5×5, 8×64×64 | DRAM → PSRAM | Clamped | 100,981 | 0.6457× | 1.0035× | 0.6448× |
| 32 KiB / 16 B | 3×3, 16×32×32 | DRAM → PSRAM | Full range | 29,455 | 0.6543× | 1.0079× | 0.6548× |
| 32 KiB / 16 B | 3×3, 24×42×32 | DRAM → PSRAM | Full range | 55,683 | 0.6729× | 1.0058× | 0.6714× |
| 32 KiB / 16 B | 3×3, 55×11×32 | PSRAM → DRAM | Full range | 60,716 | 0.6779× | 1.0107× | 0.6763× |
| 32 KiB / 16 B | 5×5, 64×8×64 | DRAM → PSRAM | Clamped | 117,097 | 0.6857× | 1.0031× | 0.6838× |
| 32 KiB / 16 B | 5×5, 7×51×96 | DRAM → PSRAM | Full range | 145,574 | 0.7029× | 1.0003× | 0.6990× |
| 32 KiB / 16 B | 3×3, 26×26×48 | DRAM → PSRAM | Full range | 54,785 | 0.7118× | 1.0064× | 0.7096× |
| 32 KiB / 16 B | 5×5, 8×64×64 | PSRAM → PSRAM | Full range | 642,457 | 0.7155× | 1.0005× | 0.7158× |
| 32 KiB / 16 B | 5×5, 8×64×64 | PSRAM → PSRAM | Clamped | 642,460 | 0.7160× | 1.0005× | 0.7164× |
| 32 KiB / 16 B | 3×3, 64×12×48 | DRAM → PSRAM | Full range | 141,120 | 0.7142× | 0.9975× | 0.7130× |
| 32 KiB / 16 B | 5×5, 16×16×128 | DRAM → PSRAM | Clamped | 100,042 | 0.7191× | 1.0037× | 0.7176× |
| 32 KiB / 16 B | 3×3, 12×16×64 | PSRAM → DRAM | Full range | 20,456 | 0.7569× | 1.0090× | 0.7565× |
| 32 KiB / 16 B | 3×3, 12×16×64 | DRAM → DRAM | Full range | 19,707 | 0.7864× | 1.0062× | 0.7860× |
| 32 KiB / 16 B | 3×3, 12×16×64 | DRAM → PSRAM | Full range | 19,707 | 0.7864× | 1.0062× | 0.7860× |
| 32 KiB / 16 B | 3×3, 64×12×48 | DRAM → PSRAM | Clamped | 141,726 | 0.8015× | 0.9975× | 0.9969× |
| 32 KiB / 16 B | 5×5, 7×51×96 | DRAM → PSRAM | Clamped | 164,812 | 0.8134× | 1.0021× | 0.8127× |
| 32 KiB / 16 B | 5×5, 20×20×96 | PSRAM → DRAM | Full range | 366,194 | 0.8179× | 1.0015× | 0.8170× |
| 32 KiB / 16 B | 5×5, 64×8×64 | PSRAM → DRAM | Full range | 321,798 | 0.8227× | 1.0032× | 0.8207× |
| 32 KiB / 16 B | 5×5, 16×32×64 | PSRAM → DRAM | Full range | 306,774 | 0.8262× | 1.0014× | 0.8256× |
| 32 KiB / 16 B | 5×5, 7×51×96 | PSRAM → DRAM | Full range | 314,819 | 0.8285× | 1.0011× | 0.8280× |
| 32 KiB / 16 B | 5×5, 8×64×64 | PSRAM → DRAM | Full range | 299,006 | 0.8351× | 1.0012× | 0.8346× |
| 32 KiB / 16 B | 5×5, 64×8×64 | PSRAM → PSRAM | Full range | 486,415 | 0.8422× | 1.0017× | 0.8421× |
| 32 KiB / 16 B | 3×3, 55×11×32 | DRAM → PSRAM | Clamped | 41,514 | 0.8456× | 1.0056× | 0.8461× |
| 32 KiB / 16 B | 3×3, 16×32×32 | PSRAM → DRAM | Clamped | 30,590 | 0.8525× | 1.0087× | 0.8531× |
| 32 KiB / 16 B | 5×5, 64×8×64 | PSRAM → PSRAM | Clamped | 486,418 | 0.8472× | 1.0017× | 0.8468× |
| 32 KiB / 16 B | 5×5, 16×16×128 | PSRAM → DRAM | Full range | 299,053 | 0.8572× | 1.0016× | 0.8560× |
| 32 KiB / 16 B | 3×3, 12×16×64 | PSRAM → PSRAM | Full range | 35,516 | 0.8647× | 1.0081× | 0.8615× |
| 32 KiB / 16 B | 5×5, 20×20×96 | PSRAM → DRAM | Clamped | 366,197 | 0.8741× | 1.0015× | 0.8734× |
| 32 KiB / 16 B | 5×5, 16×32×64 | PSRAM → PSRAM | Full range | 465,511 | 0.8749× | 1.0008× | 0.8747× |
| 32 KiB / 16 B | 5×5, 64×8×64 | PSRAM → DRAM | Clamped | 321,801 | 0.8771× | 1.0032× | 0.8752× |
| 32 KiB / 16 B | 5×5, 16×32×64 | PSRAM → PSRAM | Full range | 465,997 | 0.8754× | 1.0011× | 0.8756× |
| 32 KiB / 16 B | 5×5, 16×32×64 | PSRAM → PSRAM | Clamped | 465,514 | 0.8762× | 1.0008× | 0.8760× |
| 32 KiB / 16 B | 5×5, 16×32×64 | PSRAM → PSRAM | Clamped | 466,000 | 0.8768× | 1.0011× | 0.8769× |
| 32 KiB / 16 B | 3×3, 16×32×32 | DRAM → PSRAM | Clamped | 29,457 | 0.8858× | 1.0079× | 0.8864× |
| 32 KiB / 16 B | 5×5, 13×13×256 | PSRAM → DRAM | Full range | 385,046 | 0.8809× | 1.0011× | 0.8796× |
| 32 KiB / 16 B | 5×5, 16×32×64 | PSRAM → DRAM | Clamped | 306,777 | 0.8833× | 1.0014× | 0.8827× |
| 32 KiB / 16 B | 5×5, 7×51×96 | PSRAM → DRAM | Clamped | 314,822 | 0.8837× | 1.0011× | 0.8832× |
| 32 KiB / 16 B | 5×5, 16×16×128 | PSRAM → PSRAM | Full range | 460,495 | 0.8869× | 1.0008× | 0.8867× |
| 32 KiB / 16 B | 5×5, 16×16×128 | PSRAM → PSRAM | Clamped | 460,498 | 0.8894× | 1.0008× | 0.8892× |
| 32 KiB / 16 B | 5×5, 8×64×64 | PSRAM → DRAM | Clamped | 299,009 | 0.8914× | 1.0012× | 0.8909× |
| 32 KiB / 16 B | 5×5, 16×33×64 | PSRAM → PSRAM | Full range | 501,277 | 0.8957× | 1.0007× | 0.8955× |
| 32 KiB / 16 B | 5×5, 16×33×64 | PSRAM → PSRAM | Full range | 510,424 | 0.8967× | 1.0009× | 0.8965× |
| 32 KiB / 16 B | 5×5, 16×33×64 | PSRAM → PSRAM | Clamped | 501,280 | 0.8985× | 1.0007× | 0.8983× |
| 32 KiB / 16 B | 5×5, 16×33×64 | PSRAM → PSRAM | Clamped | 510,427 | 0.8997× | 1.0009× | 0.8995× |
| 32 KiB / 16 B | 3×3, 55×11×32 | PSRAM → PSRAM | Full range | 187,906 | 0.9081× | 1.0030× | 0.9071× |
| 32 KiB / 16 B | 3×3, 24×42×32 | DRAM → PSRAM | Clamped | 55,686 | 0.9171× | 1.0057× | 0.9157× |
| 32 KiB / 16 B | 3×3, 55×11×32 | PSRAM → DRAM | Clamped | 137,570 | 0.9168× | 1.0052× | 0.9170× |
| 32 KiB / 16 B | 5×5, 16×16×128 | PSRAM → DRAM | Clamped | 299,056 | 0.9153× | 1.0016× | 0.9140× |
| 32 KiB / 16 B | 3×3, 16×32×32 | PSRAM → PSRAM | Full range | 133,183 | 0.9217× | 1.0036× | 0.9208× |
| 32 KiB / 16 B | 3×3, 24×42×32 | PSRAM → DRAM | Full range | 257,162 | 0.9274× | 1.0018× | 0.9269× |
| 32 KiB / 16 B | 3×3, 55×11×32 | PSRAM → PSRAM | Clamped | 184,381 | 0.9316× | 1.0031× | 0.9318× |
| 32 KiB / 16 B | 3×3, 26×26×48 | PSRAM → DRAM | Full range | 258,107 | 0.9346× | 1.0016× | 0.9337× |
| 32 KiB / 16 B | 5×5, 7×51×96 | PSRAM → PSRAM | Full range | 747,193 | 0.9383× | 1.0004× | 0.9381× |
| 32 KiB / 16 B | 5×5, 13×13×256 | PSRAM → DRAM | Clamped | 385,049 | 0.9397× | 1.0011× | 0.9385× |
| 32 KiB / 16 B | 5×5, 7×51×96 | PSRAM → PSRAM | Clamped | 747,196 | 0.9403× | 1.0004× | 0.9402× |

## 32 KiB profile, 32-byte cache lines

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.

| Cache | Shape | Input → Output | Activation | Master (cycles) | Approved PR / Master | Simplified / Master | Final PR / Master |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 32 KiB / 32 B | 5×5, 16×32×64 | DRAM → PSRAM | Full range | 106,300 | 0.4789× | 1.0051× | 0.4783× |
| 32 KiB / 32 B | 5×5, 16×31×64 | DRAM → PSRAM | Full range | 100,741 | 0.4793× | 1.0055× | 0.4780× |
| 32 KiB / 32 B | 5×5, 8×64×64 | DRAM → PSRAM | Full range | 99,424 | 0.4798× | 1.0054× | 0.4793× |
| 32 KiB / 32 B | 5×5, 16×24×64 | DRAM → PSRAM | Full range | 78,283 | 0.4829× | 1.0034× | 0.4825× |
| 32 KiB / 32 B | 5×5, 22×22×64 | DRAM → PSRAM | Full range | 100,513 | 0.4862× | 1.0055× | 0.4848× |
| 32 KiB / 32 B | 5×5, 21×21×64 | DRAM → PSRAM | Full range | 91,869 | 0.4868× | 1.0061× | 0.4853× |
| 32 KiB / 32 B | 5×5, 64×8×64 | DRAM → PSRAM | Full range | 115,327 | 0.5388× | 1.0047× | 0.5373× |
| 32 KiB / 32 B | 5×5, 16×16×128 | DRAM → PSRAM | Full range | 98,521 | 0.5476× | 1.0056× | 0.5462× |
| 32 KiB / 32 B | 5×5, 14×16×128 | DRAM → PSRAM | Full range | 83,675 | 0.5501× | 1.0067× | 0.5480× |
| 32 KiB / 32 B | 5×5, 15×15×128 | DRAM → PSRAM | Full range | 84,398 | 0.5531× | 1.0066× | 0.5509× |
| 32 KiB / 32 B | 3×3, 16×32×32 | PSRAM → DRAM | Full range | 30,588 | 0.6296× | 1.0087× | 0.6300× |
| 32 KiB / 32 B | 3×3, 16×33×32 | PSRAM → DRAM | Full range | 31,797 | 0.6419× | 1.0149× | 0.6423× |
| 32 KiB / 32 B | 5×5, 16×32×64 | DRAM → PSRAM | Clamped | 106,300 | 0.6416× | 1.0051× | 0.6408× |
| 32 KiB / 32 B | 3×3, 55×11×32 | DRAM → PSRAM | Full range | 41,512 | 0.6421× | 1.0056× | 0.6424× |
| 32 KiB / 32 B | 3×3, 55×11×32 | PSRAM → DRAM | Full range | 58,647 | 0.6303× | 0.9809× | 0.6629× |
| 32 KiB / 32 B | 5×5, 16×31×64 | DRAM → PSRAM | Clamped | 100,744 | 0.6470× | 1.0055× | 0.6458× |
| 32 KiB / 32 B | 5×5, 8×64×64 | DRAM → PSRAM | Clamped | 99,424 | 0.6471× | 1.0054× | 0.6465× |
| 32 KiB / 32 B | 5×5, 21×21×64 | DRAM → PSRAM | Clamped | 91,869 | 0.6510× | 1.0061× | 0.6495× |
| 32 KiB / 32 B | 5×5, 22×22×64 | DRAM → PSRAM | Clamped | 100,516 | 0.6514× | 1.0055× | 0.6501× |
| 32 KiB / 32 B | 5×5, 16×24×64 | DRAM → PSRAM | Clamped | 78,285 | 0.6501× | 1.0034× | 0.6497× |
| 32 KiB / 32 B | 3×3, 16×32×32 | DRAM → PSRAM | Full range | 29,455 | 0.6543× | 1.0079× | 0.6548× |
| 32 KiB / 32 B | 3×3, 16×33×32 | DRAM → PSRAM | Full range | 30,257 | 0.6548× | 1.0077× | 0.6553× |
| 32 KiB / 32 B | 5×5, 16×33×64 | DRAM → PSRAM | Full range | 128,458 | 0.6557× | 1.0042× | 0.6551× |
| 32 KiB / 32 B | 3×3, 8×45×48 | DRAM → PSRAM | Full range | 29,505 | 0.6632× | 1.0079× | 0.6633× |
| 32 KiB / 32 B | 3×3, 28×28×32 | DRAM → PSRAM | Full range | 44,931 | 0.6634× | 1.0052× | 0.6637× |
| 32 KiB / 32 B | 5×5, 7×51×96 | DRAM → PSRAM | Full range | 126,482 | 0.6656× | 1.0044× | 0.6600× |
| 32 KiB / 32 B | 5×5, 7×51×96 | DRAM → PSRAM | Full range | 126,482 | 0.6656× | 1.0044× | 0.6600× |
| 32 KiB / 32 B | 3×3, 24×42×32 | DRAM → PSRAM | Full range | 55,695 | 0.6727× | 1.0094× | 0.6712× |
| 32 KiB / 32 B | 3×3, 24×42×32 | DRAM → PSRAM | Full range | 55,695 | 0.6727× | 1.0094× | 0.6712× |
| 32 KiB / 32 B | 5×5, 20×20×96 | PSRAM → DRAM | Full range | 273,703 | 0.6697× | 1.0027× | 0.6690× |
| 32 KiB / 32 B | 5×5, 64×8×64 | PSRAM → DRAM | Full range | 243,393 | 0.6720× | 1.0050× | 0.6710× |
| 32 KiB / 32 B | 5×5, 23×24×64 | PSRAM → DRAM | Full range | 249,406 | 0.6725× | 1.0029× | 0.6722× |
| 32 KiB / 32 B | 5×5, 22×22×64 | PSRAM → DRAM | Full range | 218,963 | 0.6738× | 1.0032× | 0.6732× |
| 32 KiB / 32 B | 5×5, 20×32×64 | PSRAM → DRAM | Full range | 286,846 | 0.6738× | 1.0024× | 0.6733× |
| 32 KiB / 32 B | 5×5, 19×40×64 | PSRAM → DRAM | Full range | 339,123 | 0.6739× | 1.0020× | 0.6735× |
| 32 KiB / 32 B | 5×5, 21×21×64 | PSRAM → DRAM | Full range | 199,433 | 0.6744× | 1.0020× | 0.6743× |
| 32 KiB / 32 B | 5×5, 16×47×64 | PSRAM → DRAM | Full range | 333,549 | 0.6775× | 1.0019× | 0.6772× |
| 32 KiB / 32 B | 5×5, 16×40×64 | PSRAM → DRAM | Full range | 284,466 | 0.6780× | 1.0022× | 0.6776× |
| 32 KiB / 32 B | 5×5, 16×33×64 | PSRAM → DRAM | Full range | 235,382 | 0.6789× | 1.0027× | 0.6785× |
| 32 KiB / 32 B | 5×5, 16×31×64 | PSRAM → DRAM | Full range | 221,357 | 0.6791× | 1.0029× | 0.6786× |
| 32 KiB / 32 B | 5×5, 16×32×64 | PSRAM → DRAM | Full range | 228,369 | 0.6791× | 1.0028× | 0.6786× |
| 32 KiB / 32 B | 5×5, 16×24×64 | PSRAM → DRAM | Full range | 172,124 | 0.6797× | 1.0020× | 0.6797× |
| 32 KiB / 32 B | 5×5, 64×8×64 | DRAM → PSRAM | Clamped | 115,327 | 0.6887× | 1.0047× | 0.6871× |
| 32 KiB / 32 B | 3×3, 32×32×32 | DRAM → PSRAM | Full range | 59,358 | 0.6950× | 1.0078× | 0.6946× |
| 32 KiB / 32 B | 3×3, 20×20×48 | DRAM → PSRAM | Full range | 33,735 | 0.6976× | 1.0069× | 0.6974× |
| 32 KiB / 32 B | 5×5, 8×64×64 | PSRAM → PSRAM | Full range | 435,193 | 0.6949× | 1.0011× | 0.6951× |
| 32 KiB / 32 B | 5×5, 7×51×96 | PSRAM → DRAM | Full range | 232,261 | 0.7027× | 1.0023× | 0.7023× |
| 32 KiB / 32 B | 5×5, 7×51×96 | PSRAM → DRAM | Full range | 232,262 | 0.7027× | 1.0023× | 0.7023× |
| 32 KiB / 32 B | 5×5, 8×64×64 | PSRAM → DRAM | Full range | 220,601 | 0.7036× | 1.0024× | 0.7032× |
| 32 KiB / 32 B | 3×3, 26×26×48 | DRAM → PSRAM | Full range | 54,790 | 0.7122× | 1.0095× | 0.7102× |
| 32 KiB / 32 B | 3×3, 26×26×48 | DRAM → PSRAM | Full range | 54,791 | 0.7122× | 1.0095× | 0.7102× |
| 32 KiB / 32 B | 5×5, 16×23×128 | PSRAM → DRAM | Full range | 316,340 | 0.7087× | 1.0021× | 0.7080× |
| 32 KiB / 32 B | 5×5, 8×64×64 | PSRAM → PSRAM | Clamped | 435,193 | 0.7145× | 1.0011× | 0.7147× |
| 32 KiB / 32 B | 5×5, 16×16×128 | PSRAM → DRAM | Full range | 220,579 | 0.7160× | 1.0030× | 0.7151× |
| 32 KiB / 32 B | 5×5, 15×15×128 | PSRAM → DRAM | Full range | 193,496 | 0.7188× | 1.0019× | 0.7186× |
| 32 KiB / 32 B | 5×5, 16×16×128 | DRAM → PSRAM | Clamped | 98,521 | 0.7217× | 1.0056× | 0.7202× |
| 32 KiB / 32 B | 5×5, 14×16×128 | PSRAM → DRAM | Full range | 192,164 | 0.7193× | 1.0018× | 0.7188× |
| 32 KiB / 32 B | 5×5, 14×16×128 | DRAM → PSRAM | Clamped | 83,678 | 0.7299× | 1.0067× | 0.7278× |
| 32 KiB / 32 B | 5×5, 45×7×128 | PSRAM → DRAM | Full range | 277,897 | 0.7289× | 1.0040× | 0.7272× |
| 32 KiB / 32 B | 5×5, 15×15×128 | DRAM → PSRAM | Clamped | 84,401 | 0.7323× | 1.0066× | 0.7301× |
| 32 KiB / 32 B | 5×5, 64×8×64 | PSRAM → DRAM | Clamped | 243,396 | 0.7434× | 1.0050× | 0.7424× |
| 32 KiB / 32 B | 5×5, 20×20×96 | PSRAM → DRAM | Clamped | 273,706 | 0.7429× | 1.0027× | 0.7425× |
| 32 KiB / 32 B | 5×5, 23×24×64 | PSRAM → DRAM | Clamped | 249,409 | 0.7472× | 1.0029× | 0.7469× |
| 32 KiB / 32 B | 5×5, 22×22×64 | PSRAM → DRAM | Clamped | 218,966 | 0.7481× | 1.0032× | 0.7475× |
| 32 KiB / 32 B | 5×5, 13×13×256 | PSRAM → DRAM | Full range | 281,343 | 0.7481× | 1.0021× | 0.7470× |
| 32 KiB / 32 B | 5×5, 20×32×64 | PSRAM → DRAM | Clamped | 286,849 | 0.7487× | 1.0024× | 0.7485× |
| 32 KiB / 32 B | 5×5, 21×21×64 | PSRAM → DRAM | Clamped | 199,436 | 0.7485× | 1.0020× | 0.7485× |
| 32 KiB / 32 B | 5×5, 19×40×64 | PSRAM → DRAM | Clamped | 339,126 | 0.7490× | 1.0020× | 0.7488× |
| 32 KiB / 32 B | 3×3, 12×16×64 | PSRAM → DRAM | Full range | 20,456 | 0.7569× | 1.0090× | 0.7565× |
| 32 KiB / 32 B | 5×5, 16×47×64 | PSRAM → DRAM | Clamped | 333,552 | 0.7523× | 1.0019× | 0.7522× |
| 32 KiB / 32 B | 5×5, 16×40×64 | PSRAM → DRAM | Clamped | 284,469 | 0.7526× | 1.0022× | 0.7524× |
| 32 KiB / 32 B | 5×5, 16×33×64 | PSRAM → DRAM | Clamped | 235,384 | 0.7531× | 1.0027× | 0.7528× |
| 32 KiB / 32 B | 5×5, 16×31×64 | PSRAM → DRAM | Clamped | 221,360 | 0.7532× | 1.0029× | 0.7527× |
| 32 KiB / 32 B | 5×5, 16×32×64 | PSRAM → DRAM | Clamped | 228,372 | 0.7532× | 1.0028× | 0.7527× |
| 32 KiB / 32 B | 5×5, 16×24×64 | PSRAM → DRAM | Clamped | 172,127 | 0.7533× | 1.0020× | 0.7533× |
| 32 KiB / 32 B | 3×3, 20×20×48 | PSRAM → DRAM | Full range | 45,696 | 0.7658× | 1.0125× | 0.7635× |
| 32 KiB / 32 B | 3×3, 24×43×32 | DRAM → PSRAM | Full range | 63,230 | 0.7706× | 1.0074× | 0.7703× |
| 32 KiB / 32 B | 5×5, 7×51×96 | PSRAM → DRAM | Clamped | 232,264 | 0.7715× | 1.0023× | 0.7712× |
| 32 KiB / 32 B | 5×5, 7×51×96 | PSRAM → DRAM | Clamped | 232,264 | 0.7715× | 1.0023× | 0.7712× |
| 32 KiB / 32 B | 5×5, 7×45×128 | PSRAM → DRAM | Full range | 260,683 | 0.7733× | 1.0020× | 0.7729× |
| 32 KiB / 32 B | 5×5, 8×64×64 | PSRAM → DRAM | Clamped | 220,604 | 0.7747× | 1.0024× | 0.7743× |
| 32 KiB / 32 B | 3×3, 8×45×48 | PSRAM → DRAM | Full range | 43,634 | 0.7807× | 1.0047× | 0.7808× |
| 32 KiB / 32 B | 3×3, 12×16×64 | DRAM → DRAM | Full range | 19,707 | 0.7864× | 1.0062× | 0.7860× |
| 32 KiB / 32 B | 3×3, 12×16×64 | DRAM → PSRAM | Full range | 19,707 | 0.7864× | 1.0062× | 0.7860× |
| 32 KiB / 32 B | 5×5, 16×33×64 | DRAM → PSRAM | Clamped | 128,458 | 0.7852× | 1.0042× | 0.7846× |
| 32 KiB / 32 B | 5×5, 16×23×128 | PSRAM → DRAM | Clamped | 316,342 | 0.7854× | 1.0021× | 0.7849× |
| 32 KiB / 32 B | 5×5, 16×16×128 | PSRAM → DRAM | Clamped | 220,582 | 0.7921× | 1.0030× | 0.7912× |
| 32 KiB / 32 B | 5×5, 15×15×128 | PSRAM → DRAM | Clamped | 193,498 | 0.7945× | 1.0019× | 0.7944× |
| 32 KiB / 32 B | 5×5, 14×16×128 | PSRAM → DRAM | Clamped | 192,166 | 0.7950× | 1.0018× | 0.7944× |
| 32 KiB / 32 B | 5×5, 45×7×128 | PSRAM → DRAM | Clamped | 277,900 | 0.8048× | 1.0040× | 0.8033× |
| 32 KiB / 32 B | 5×5, 23×24×64 | DRAM → PSRAM | Full range | 167,102 | 0.8046× | 1.0032× | 0.8001× |
| 32 KiB / 32 B | 5×5, 7×51×96 | DRAM → PSRAM | Clamped | 138,130 | 0.8053× | 1.0039× | 0.8048× |
| 32 KiB / 32 B | 5×5, 7×51×96 | DRAM → PSRAM | Clamped | 138,130 | 0.8053× | 1.0039× | 0.8048× |
| 32 KiB / 32 B | 3×3, 12×16×64 | PSRAM → PSRAM | Full range | 28,616 | 0.8285× | 1.0167× | 0.8250× |
| 32 KiB / 32 B | 5×5, 16×24×64 | PSRAM → PSRAM | Full range | 200,410 | 0.8258× | 1.0029× | 0.8256× |
| 32 KiB / 32 B | 5×5, 13×13×256 | PSRAM → DRAM | Clamped | 281,346 | 0.8252× | 1.0021× | 0.8243× |
| 32 KiB / 32 B | 5×5, 19×24×80 | DRAM → PSRAM | Full range | 196,147 | 0.8268× | 1.0027× | 0.8264× |
| 32 KiB / 32 B | 5×5, 64×8×64 | PSRAM → PSRAM | Full range | 343,138 | 0.8312× | 1.0033× | 0.8312× |
| 32 KiB / 32 B | 3×3, 55×11×32 | PSRAM → DRAM | Clamped | 82,397 | 0.8379× | 1.0106× | 0.8370× |
| 32 KiB / 32 B | 3×3, 55×11×32 | DRAM → PSRAM | Clamped | 41,514 | 0.8456× | 1.0056× | 0.8461× |
| 32 KiB / 32 B | 5×5, 7×45×128 | PSRAM → DRAM | Clamped | 260,686 | 0.8454× | 1.0020× | 0.8453× |
| 32 KiB / 32 B | 3×3, 16×32×32 | PSRAM → DRAM | Clamped | 30,590 | 0.8525× | 1.0087× | 0.8531× |
| 32 KiB / 32 B | 5×5, 21×21×64 | PSRAM → PSRAM | Full range | 263,794 | 0.8491× | 1.0024× | 0.8489× |
| 32 KiB / 32 B | 3×3, 16×33×32 | PSRAM → DRAM | Clamped | 32,003 | 0.8508× | 1.0020× | 0.8575× |
| 32 KiB / 32 B | 5×5, 64×8×64 | PSRAM → PSRAM | Clamped | 343,138 | 0.8608× | 1.0033× | 0.8607× |
| 32 KiB / 32 B | 3×3, 27×26×48 | DRAM → PSRAM | Full range | 81,448 | 0.8698× | 1.0057× | 0.8689× |
| 32 KiB / 32 B | 5×5, 16×24×64 | PSRAM → PSRAM | Clamped | 200,410 | 0.8675× | 1.0029× | 0.8673× |
| 32 KiB / 32 B | 3×3, 28×28×32 | PSRAM → DRAM | Full range | 129,309 | 0.8757× | 1.0031× | 0.8758× |
| 32 KiB / 32 B | 3×3, 55×11×32 | PSRAM → PSRAM | Full range | 122,221 | 0.8816× | 1.0068× | 0.8811× |
| 32 KiB / 32 B | 3×3, 16×32×32 | PSRAM → PSRAM | Full range | 85,786 | 0.8823× | 1.0074× | 0.8789× |
| 32 KiB / 32 B | 5×5, 16×31×64 | PSRAM → PSRAM | Full range | 318,691 | 0.8785× | 1.0018× | 0.8794× |
| 32 KiB / 32 B | 5×5, 16×32×64 | PSRAM → PSRAM | Full range | 321,424 | 0.8792× | 1.0018× | 0.8799× |
| 32 KiB / 32 B | 5×5, 16×32×64 | PSRAM → PSRAM | Full range | 320,902 | 0.8796× | 1.0018× | 0.8796× |
| 32 KiB / 32 B | 3×3, 16×32×32 | DRAM → PSRAM | Clamped | 29,457 | 0.8858× | 1.0079× | 0.8864× |
| 32 KiB / 32 B | 3×3, 16×33×32 | DRAM → PSRAM | Clamped | 30,259 | 0.8872× | 1.0077× | 0.8878× |
| 32 KiB / 32 B | 5×5, 16×33×64 | PSRAM → PSRAM | Full range | 354,586 | 0.8829× | 1.0016× | 0.8828× |
| 32 KiB / 32 B | 5×5, 21×21×64 | PSRAM → PSRAM | Clamped | 263,794 | 0.8844× | 1.0024× | 0.8843× |
| 32 KiB / 32 B | 3×3, 24×42×32 | PSRAM → DRAM | Full range | 162,704 | 0.8888× | 1.0040× | 0.8884× |
| 32 KiB / 32 B | 3×3, 24×42×32 | PSRAM → DRAM | Full range | 162,704 | 0.8888× | 1.0040× | 0.8884× |
| 32 KiB / 32 B | 3×3, 8×45×48 | DRAM → PSRAM | Clamped | 29,507 | 0.8930× | 1.0079× | 0.8933× |
| 32 KiB / 32 B | 5×5, 19×24×80 | DRAM → PSRAM | Clamped | 196,147 | 0.8899× | 1.0027× | 0.8892× |
| 32 KiB / 32 B | 3×3, 16×33×32 | PSRAM → PSRAM | Full range | 90,282 | 0.8924× | 1.0055× | 0.8924× |
| 32 KiB / 32 B | 5×5, 16×16×128 | PSRAM → PSRAM | Full range | 315,892 | 0.8962× | 1.0017× | 0.8958× |
| 32 KiB / 32 B | 5×5, 23×24×64 | DRAM → PSRAM | Clamped | 167,102 | 0.8995× | 1.0032× | 0.8949× |
| 32 KiB / 32 B | 3×3, 28×28×32 | DRAM → PSRAM | Clamped | 44,933 | 0.9016× | 1.0052× | 0.9019× |
| 32 KiB / 32 B | 5×5, 15×15×128 | PSRAM → PSRAM | Full range | 278,221 | 0.9014× | 1.0019× | 0.9026× |
| 32 KiB / 32 B | 5×5, 13×45×64 | DRAM → PSRAM | Full range | 219,637 | 0.9032× | 1.0024× | 0.9029× |
| 32 KiB / 32 B | 5×5, 23×24×64 | PSRAM → PSRAM | Full range | 395,917 | 0.9032× | 1.0016× | 0.9028× |
| 32 KiB / 32 B | 5×5, 16×31×64 | PSRAM → PSRAM | Clamped | 318,691 | 0.9077× | 1.0018× | 0.9085× |
| 32 KiB / 32 B | 5×5, 16×32×64 | PSRAM → PSRAM | Clamped | 321,424 | 0.9077× | 1.0018× | 0.9083× |
| 32 KiB / 32 B | 5×5, 16×32×64 | PSRAM → PSRAM | Clamped | 320,902 | 0.9081× | 1.0018× | 0.9080× |
| 32 KiB / 32 B | 5×5, 14×16×128 | PSRAM → PSRAM | Full range | 277,133 | 0.9100× | 1.0019× | 0.9115× |
| 32 KiB / 32 B | 3×3, 24×42×32 | DRAM → PSRAM | Clamped | 55,698 | 0.9169× | 1.0094× | 0.9155× |
| 32 KiB / 32 B | 3×3, 24×42×32 | DRAM → PSRAM | Clamped | 55,698 | 0.9169× | 1.0093× | 0.9155× |
| 32 KiB / 32 B | 5×5, 32×12×96 | DRAM → PSRAM | Full range | 204,472 | 0.9113× | 1.0026× | 0.9105× |
| 32 KiB / 32 B | 5×5, 16×33×64 | PSRAM → PSRAM | Clamped | 354,586 | 0.9107× | 1.0016× | 0.9106× |
| 32 KiB / 32 B | 5×5, 12×32×96 | DRAM → PSRAM | Full range | 197,465 | 0.9163× | 1.0027× | 0.9158× |
| 32 KiB / 32 B | 3×3, 55×11×32 | PSRAM → PSRAM | Clamped | 121,960 | 0.9209× | 1.0068× | 0.9203× |
| 32 KiB / 32 B | 3×3, 28×28×32 | PSRAM → DRAM | Clamped | 129,310 | 0.9200× | 1.0031× | 0.9201× |
| 32 KiB / 32 B | 3×3, 16×32×32 | PSRAM → PSRAM | Clamped | 86,119 | 0.9264× | 1.0068× | 0.9255× |
| 32 KiB / 32 B | 5×5, 45×13×64 | PSRAM → PSRAM | Full range | 473,986 | 0.9222× | 1.0020× | 0.9219× |
| 32 KiB / 32 B | 3×3, 32×32×32 | DRAM → PSRAM | Clamped | 59,358 | 0.9288× | 1.0078× | 0.9284× |
| 32 KiB / 32 B | 3×3, 20×20×48 | PSRAM → DRAM | Clamped | 47,745 | 0.9326× | 1.0119× | 0.9305× |
| 32 KiB / 32 B | 5×5, 16×16×128 | PSRAM → PSRAM | Clamped | 315,892 | 0.9259× | 1.0017× | 0.9255× |
| 32 KiB / 32 B | 3×3, 8×45×48 | PSRAM → DRAM | Clamped | 43,895 | 0.9334× | 1.0081× | 0.9315× |
| 32 KiB / 32 B | 5×5, 23×24×64 | PSRAM → PSRAM | Clamped | 395,917 | 0.9300× | 1.0016× | 0.9297× |
| 32 KiB / 32 B | 3×3, 24×42×32 | PSRAM → DRAM | Clamped | 162,704 | 0.9334× | 1.0040× | 0.9329× |
| 32 KiB / 32 B | 3×3, 24×42×32 | PSRAM → DRAM | Clamped | 162,704 | 0.9334× | 1.0040× | 0.9329× |
| 32 KiB / 32 B | 3×3, 16×33×32 | PSRAM → PSRAM | Clamped | 90,717 | 0.9358× | 1.0055× | 0.9358× |
| 32 KiB / 32 B | 5×5, 15×15×128 | PSRAM → PSRAM | Clamped | 278,221 | 0.9326× | 1.0019× | 0.9338× |
| 32 KiB / 32 B | 3×3, 20×20×48 | DRAM → PSRAM | Clamped | 33,737 | 0.9379× | 1.0069× | 0.9378× |
| 32 KiB / 32 B | 3×3, 26×26×48 | PSRAM → DRAM | Full range | 161,387 | 0.9349× | 1.0033× | 0.9344× |
| 32 KiB / 32 B | 3×3, 26×26×48 | PSRAM → DRAM | Full range | 161,387 | 0.9349× | 1.0033× | 0.9344× |
| 32 KiB / 32 B | 5×5, 20×32×64 | DRAM → PSRAM | Full range | 332,179 | 0.9353× | 1.0016× | 0.9352× |
| 32 KiB / 32 B | 3×3, 8×45×48 | PSRAM → PSRAM | Full range | 90,400 | 0.9403× | 1.0056× | 0.9396× |
| 32 KiB / 32 B | 5×5, 32×12×96 | PSRAM → PSRAM | Full range | 426,724 | 0.9379× | 1.0017× | 0.9377× |
| 32 KiB / 32 B | 5×5, 14×16×128 | PSRAM → PSRAM | Clamped | 277,133 | 0.9409× | 1.0019× | 0.9424× |
| 32 KiB / 32 B | 5×5, 26×26×64 | PSRAM → PSRAM | Full range | 565,888 | 0.9455× | 1.0013× | 0.9455× |
| 32 KiB / 32 B | 5×5, 45×13×64 | PSRAM → PSRAM | Clamped | 473,986 | 0.9473× | 1.0020× | 1.0012× |
| 32 KiB / 32 B | 5×5, 16×49×64 | DRAM → PSRAM | Full range | 400,927 | 0.9471× | 1.0013× | 0.9469× |
| 32 KiB / 32 B | 5×5, 16×49×64 | DRAM → PSRAM | Full range | 400,927 | 0.9471× | 1.0013× | 0.9469× |
| 32 KiB / 32 B | 5×5, 20×40×64 | DRAM → PSRAM | Full range | 409,564 | 0.9472× | 1.0013× | 0.9470× |
| 32 KiB / 32 B | 5×5, 16×47×64 | PSRAM → PSRAM | Full range | 618,667 | 0.9477× | 1.0009× | 0.9476× |
| 32 KiB / 32 B | 5×5, 19×40×64 | DRAM → PSRAM | Full range | 388,477 | 0.9486× | 1.0014× | 0.9484× |
| 32 KiB / 32 B | 5×5, 16×48×64 | DRAM → PSRAM | Full range | 391,777 | 0.9495× | 1.0014× | 0.9493× |
| 32 KiB / 32 B | 5×5, 16×48×64 | DRAM → PSRAM | Full range | 391,777 | 0.9495× | 1.0014× | 0.9493× |

## 32 KiB profile, 64-byte cache lines

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.

| Cache | Shape | Input → Output | Activation | Master (cycles) | Approved PR / Master | Simplified / Master | Final PR / Master |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 32 KiB / 64 B | 5×5, 16×32×64 | DRAM → PSRAM | Full range | 105,781 | 0.4800× | 1.0011× | 0.4797× |
| 32 KiB / 64 B | 5×5, 8×64×64 | DRAM → PSRAM | Full range | 98,911 | 0.4809× | 1.0011× | 0.4807× |
| 32 KiB / 64 B | 5×5, 64×8×64 | DRAM → PSRAM | Full range | 114,811 | 0.5400× | 1.0009× | 0.5389× |
| 32 KiB / 64 B | 5×5, 16×16×128 | DRAM → PSRAM | Full range | 97,891 | 0.5497× | 1.0012× | 0.5486× |
| 32 KiB / 64 B | 3×3, 55×11×32 | PSRAM → DRAM | Full range | 51,887 | 0.6223× | 1.0013× | 0.6388× |
| 32 KiB / 64 B | 3×3, 16×32×32 | PSRAM → DRAM | Full range | 30,953 | 0.6334× | 1.0087× | 0.6338× |
| 32 KiB / 64 B | 5×5, 7×51×96 | DRAM → PSRAM | Full range | 116,170 | 0.6376× | 1.0009× | 0.6373× |
| 32 KiB / 64 B | 3×3, 55×11×32 | DRAM → PSRAM | Full range | 41,512 | 0.6421× | 1.0056× | 0.6424× |
| 32 KiB / 64 B | 5×5, 16×32×64 | DRAM → PSRAM | Clamped | 105,781 | 0.6440× | 1.0011× | 0.6437× |
| 32 KiB / 64 B | 5×5, 8×64×64 | DRAM → PSRAM | Clamped | 98,911 | 0.6495× | 1.0012× | 0.6494× |
| 32 KiB / 64 B | 3×3, 16×32×32 | DRAM → PSRAM | Full range | 29,455 | 0.6543× | 1.0079× | 0.6548× |
| 32 KiB / 64 B | 3×3, 24×42×32 | DRAM → PSRAM | Full range | 55,695 | 0.6749× | 1.0094× | 0.6803× |
| 32 KiB / 64 B | 5×5, 20×20×96 | PSRAM → DRAM | Full range | 213,638 | 0.6852× | 1.0016× | 0.6846× |
| 32 KiB / 64 B | 5×5, 64×8×64 | DRAM → PSRAM | Clamped | 114,811 | 0.6910× | 1.0010× | 0.6900× |
| 32 KiB / 64 B | 3×3, 26×26×48 | DRAM → PSRAM | Full range | 54,800 | 0.7142× | 1.0095× | 0.7192× |
| 32 KiB / 64 B | 5×5, 64×8×64 | PSRAM → DRAM | Full range | 188,181 | 0.7121× | 1.0046× | 0.7111× |
| 32 KiB / 64 B | 5×5, 7×51×96 | PSRAM → DRAM | Full range | 178,160 | 0.7216× | 1.0010× | 0.7215× |
| 32 KiB / 64 B | 5×5, 16×16×128 | DRAM → PSRAM | Clamped | 97,891 | 0.7254× | 1.0012× | 0.7245× |
| 32 KiB / 64 B | 5×5, 13×13×256 | PSRAM → DRAM | Full range | 230,960 | 0.7404× | 1.0011× | 0.7393× |
| 32 KiB / 64 B | 5×5, 16×32×64 | PSRAM → DRAM | Full range | 169,845 | 0.7446× | 1.0017× | 0.7443× |
| 32 KiB / 64 B | 3×3, 12×16×64 | PSRAM → DRAM | Full range | 20,456 | 0.7569× | 1.0090× | 0.7565× |
| 32 KiB / 64 B | 5×5, 20×20×96 | PSRAM → DRAM | Clamped | 213,638 | 0.7607× | 1.0016× | 0.7604× |
| 32 KiB / 64 B | 3×3, 64×12×48 | DRAM → PSRAM | Full range | 91,146 | 0.7691× | 1.0034× | 0.7715× |
| 32 KiB / 64 B | 5×5, 8×64×64 | PSRAM → DRAM | Full range | 162,366 | 0.7718× | 1.0012× | 0.7717× |
| 32 KiB / 64 B | 3×3, 12×16×64 | DRAM → DRAM | Full range | 19,707 | 0.7864× | 1.0062× | 0.7860× |
| 32 KiB / 64 B | 3×3, 12×16×64 | DRAM → PSRAM | Full range | 19,707 | 0.7864× | 1.0062× | 0.7860× |
| 32 KiB / 64 B | 5×5, 16×16×128 | PSRAM → DRAM | Full range | 164,279 | 0.7837× | 1.0015× | 0.7828× |
| 32 KiB / 64 B | 5×5, 64×8×64 | PSRAM → DRAM | Clamped | 188,181 | 0.7864× | 1.0046× | 0.7854× |
| 32 KiB / 64 B | 5×5, 7×51×96 | PSRAM → DRAM | Clamped | 178,160 | 0.8005× | 1.0010× | 0.8004× |
| 32 KiB / 64 B | 5×5, 7×51×96 | DRAM → PSRAM | Clamped | 122,491 | 0.8130× | 1.0009× | 0.8127× |
| 32 KiB / 64 B | 5×5, 13×13×256 | PSRAM → DRAM | Clamped | 230,960 | 0.8192× | 1.0011× | 0.8184× |
| 32 KiB / 64 B | 5×5, 16×32×64 | PSRAM → DRAM | Clamped | 169,845 | 0.8256× | 1.0017× | 0.8254× |
| 32 KiB / 64 B | 3×3, 55×11×32 | DRAM → PSRAM | Clamped | 41,514 | 0.8456× | 1.0056× | 0.8461× |
| 32 KiB / 64 B | 3×3, 55×11×32 | PSRAM → DRAM | Clamped | 65,764 | 0.8533× | 1.0084× | 0.8536× |
| 32 KiB / 64 B | 3×3, 16×32×32 | PSRAM → DRAM | Clamped | 30,954 | 0.8536× | 1.0087× | 0.8541× |
| 32 KiB / 64 B | 3×3, 12×16×64 | PSRAM → PSRAM | Full range | 24,983 | 0.8639× | 1.0191× | 0.8750× |
| 32 KiB / 64 B | 5×5, 8×64×64 | PSRAM → DRAM | Clamped | 162,366 | 0.8559× | 1.0012× | 0.8558× |
| 32 KiB / 64 B | 5×5, 16×16×128 | PSRAM → DRAM | Clamped | 164,279 | 0.8677× | 1.0015× | 0.8669× |
| 32 KiB / 64 B | 5×5, 64×8×64 | PSRAM → PSRAM | Full range | 246,136 | 0.8798× | 1.0027× | 0.8792× |
| 32 KiB / 64 B | 3×3, 16×32×32 | DRAM → PSRAM | Clamped | 29,457 | 0.8858× | 1.0079× | 0.8864× |
| 32 KiB / 64 B | 3×3, 55×11×32 | PSRAM → PSRAM | Full range | 90,361 | 0.9033× | 1.0051× | 0.9033× |
| 32 KiB / 64 B | 3×3, 24×42×32 | DRAM → PSRAM | Clamped | 55,698 | 0.9186× | 1.0094× | 0.9241× |
| 32 KiB / 64 B | 3×3, 16×32×32 | PSRAM → PSRAM | Full range | 59,779 | 0.9281× | 1.0035× | 0.9281× |
| 32 KiB / 64 B | 3×3, 43×26×32 | DRAM → PSRAM | Full range | 116,172 | 0.9306× | 1.0003× | 0.9306× |
| 32 KiB / 64 B | 3×3, 64×12×48 | DRAM → PSRAM | Clamped | 91,146 | 0.9354× | 1.0034× | 1.0045× |
| 32 KiB / 64 B | 5×5, 64×8×64 | PSRAM → PSRAM | Clamped | 246,136 | 0.9374× | 1.0027× | 0.9368× |
| 32 KiB / 64 B | 3×3, 24×42×32 | PSRAM → DRAM | Full range | 112,530 | 0.9472× | 1.0025× | 0.9472× |
