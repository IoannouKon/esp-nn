# Small-cache runs more than 5% slower than master

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.

Shape lists the filter followed by H×W×C. Each row is a completed allocation and timing run. Full range is [−128, 127] and clamped is [0, 96]. Lower cycle ratios are better.

## 16 KiB profile, 16-byte cache lines

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.

| Cache | Cache line | Shape | Input → Output | Activation | Master (cycles) | PR (cycles) | PR / Master | Case / allocation order |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 16 KiB | 16 B | 3×3, 55×11×32 | DRAM → PSRAM | Clamped | 107,746 | 116,308 | 1.0795× | 399 / output first |
| 16 KiB | 16 B | 5×5, 20×20×96 | PSRAM → PSRAM | Full range | 689,767 | 738,046 | 1.0700× | 263 / output first |

## 16 KiB profile, 32-byte cache lines

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.

| Cache | Cache line | Shape | Input → Output | Activation | Master (cycles) | PR (cycles) | PR / Master | Case / allocation order |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 16 KiB | 32 B | 5×5, 7×45×128 | PSRAM → DRAM | Clamped | 665,332 | 1,088,144 | 1.6355× | 316 / output first |
| 16 KiB | 32 B | 5×5, 7×45×128 | PSRAM → DRAM | Full range | 665,329 | 1,078,001 | 1.6203× | 315 / output first |
| 16 KiB | 32 B | 5×5, 16×31×64 | PSRAM → PSRAM | Clamped | 401,821 | 472,799 | 1.1766× | 202 / output first |
| 16 KiB | 32 B | 5×5, 19×24×80 | PSRAM → PSRAM | Clamped | 431,470 | 504,168 | 1.1685× | 804 / output first |
| 16 KiB | 32 B | 5×5, 15×15×128 | PSRAM → PSRAM | Clamped | 360,652 | 419,934 | 1.1644× | 568 / output first |
| 16 KiB | 32 B | 5×5, 16×31×64 | PSRAM → PSRAM | Full range | 401,818 | 466,936 | 1.1621× | 201 / output first |
| 16 KiB | 32 B | 5×5, 19×24×80 | PSRAM → PSRAM | Full range | 431,467 | 499,986 | 1.1588× | 803 / output first |
| 16 KiB | 32 B | 5×5, 15×15×128 | PSRAM → PSRAM | Full range | 360,649 | 413,517 | 1.1466× | 564 / output first |
| 16 KiB | 32 B | 3×3, 55×11×32 | DRAM → PSRAM | Clamped | 77,709 | 89,049 | 1.1459× | 399 / output first |
| 16 KiB | 32 B | 3×3, 28×28×32 | DRAM → PSRAM | Clamped | 148,446 | 169,033 | 1.1387× | 415 / output first |
| 16 KiB | 32 B | 5×5, 16×23×128 | PSRAM → PSRAM | Full range | 753,817 | 855,399 | 1.1348× | 759 / output first |
| 16 KiB | 32 B | 5×5, 20×24×80 | PSRAM → PSRAM | Full range | 453,022 | 507,354 | 1.1199× | 807 / output first |
| 16 KiB | 32 B | 3×3, 24×42×32 | DRAM → PSRAM | Clamped | 219,750 | 245,645 | 1.1178× | 654 / output first |
| 16 KiB | 32 B | 3×3, 24×42×32 | DRAM → PSRAM | Clamped | 219,750 | 245,645 | 1.1178× | 654 / input first |
| 16 KiB | 32 B | 3×3, 43×26×32 | DRAM → PSRAM | Clamped | 244,248 | 272,787 | 1.1168× | 774 / output first |
| 16 KiB | 32 B | 3×3, 24×43×32 | DRAM → PSRAM | Clamped | 225,984 | 251,470 | 1.1128× | 670 / output first |
| 16 KiB | 32 B | 3×3, 32×32×32 | DRAM → PSRAM | Clamped | 225,258 | 249,732 | 1.1086× | 662 / output first |
| 16 KiB | 32 B | 5×5, 13×45×64 | PSRAM → PSRAM | Full range | 607,396 | 668,778 | 1.1011× | 875 / output first |
| 16 KiB | 32 B | 3×3, 9×53×32 | PSRAM → PSRAM | Clamped | 135,840 | 149,100 | 1.0976× | 384 / output first |
| 16 KiB | 32 B | 3×3, 28×28×32 | DRAM → PSRAM | Full range | 148,443 | 162,717 | 1.0962× | 411 / output first |
| 16 KiB | 32 B | 5×5, 24×20×96 | PSRAM → PSRAM | Full range | 556,927 | 610,043 | 1.0954× | 815 / output first |
| 16 KiB | 32 B | 5×5, 20×20×96 | PSRAM → PSRAM | Full range | 467,476 | 509,336 | 1.0895× | 263 / input first |
| 16 KiB | 32 B | 3×3, 24×42×32 | DRAM → PSRAM | Full range | 219,747 | 238,490 | 1.0853× | 653 / output first |
| 16 KiB | 32 B | 3×3, 24×42×32 | DRAM → PSRAM | Full range | 219,747 | 238,490 | 1.0853× | 653 / input first |
| 16 KiB | 32 B | 3×3, 43×26×32 | DRAM → PSRAM | Full range | 244,245 | 264,559 | 1.0832× | 773 / output first |
| 16 KiB | 32 B | 5×5, 15×15×128 | DRAM → PSRAM | Clamped | 210,490 | 227,808 | 1.0823× | 567 / output first |
| 16 KiB | 32 B | 3×3, 24×43×32 | DRAM → PSRAM | Full range | 225,981 | 244,173 | 1.0805× | 669 / output first |
| 16 KiB | 32 B | 3×3, 27×44×32 | DRAM → PSRAM | Full range | 260,235 | 281,113 | 1.0802× | 769 / output first |
| 16 KiB | 32 B | 3×3, 9×53×32 | PSRAM → PSRAM | Full range | 135,837 | 146,371 | 1.0775× | 380 / output first |
| 16 KiB | 32 B | 3×3, 56×56×32 | DRAM → PSRAM | Full range | 687,789 | 740,779 | 1.0770× | 157 / input first |
| 16 KiB | 32 B | 3×3, 56×56×32 | DRAM → PSRAM | Full range | 687,789 | 740,779 | 1.0770× | 157 / output first |
| 16 KiB | 32 B | 3×3, 32×32×32 | DRAM → PSRAM | Full range | 225,255 | 242,341 | 1.0759× | 661 / output first |
| 16 KiB | 32 B | 5×5, 28×28×32 | DRAM → PSRAM | Clamped | 184,932 | 198,713 | 1.0745× | 423 / output first |
| 16 KiB | 32 B | 3×3, 26×26×48 | DRAM → PSRAM | Clamped | 223,840 | 239,151 | 1.0684× | 678 / output first |
| 16 KiB | 32 B | 3×3, 26×26×48 | DRAM → PSRAM | Clamped | 223,840 | 239,151 | 1.0684× | 678 / input first |
| 16 KiB | 32 B | 3×3, 27×26×48 | DRAM → PSRAM | Clamped | 233,329 | 248,331 | 1.0643× | 686 / output first |
| 16 KiB | 32 B | 3×3, 16×33×32 | PSRAM → PSRAM | Clamped | 156,030 | 165,320 | 1.0595× | 78 / output first |
| 16 KiB | 32 B | 3×3, 24×42×32 | PSRAM → PSRAM | Clamped | 371,343 | 393,434 | 1.0595× | 656 / input first |
| 16 KiB | 32 B | 3×3, 55×11×32 | DRAM → PSRAM | Full range | 77,706 | 82,273 | 1.0588× | 395 / output first |
| 16 KiB | 32 B | 3×3, 24×42×32 | PSRAM → PSRAM | Clamped | 370,029 | 390,938 | 1.0565× | 656 / output first |
| 16 KiB | 32 B | 3×3, 28×28×32 | PSRAM → PSRAM | Clamped | 294,987 | 311,491 | 1.0559× | 416 / output first |
| 16 KiB | 32 B | 3×3, 16×32×32 | PSRAM → PSRAM | Clamped | 149,607 | 157,935 | 1.0557× | 70 / output first |
| 16 KiB | 32 B | 3×3, 9×49×32 | PSRAM → PSRAM | Clamped | 105,560 | 111,363 | 1.0550× | 796 / output first |
| 16 KiB | 32 B | 5×5, 15×15×160 | DRAM → PSRAM | Clamped | 269,719 | 284,499 | 1.0548× | 850 / output first |
| 16 KiB | 32 B | 3×3, 16×31×32 | PSRAM → PSRAM | Clamped | 147,141 | 155,188 | 1.0547× | 62 / output first |
| 16 KiB | 32 B | 3×3, 9×53×32 | PSRAM → PSRAM | Clamped | 130,322 | 137,093 | 1.0520× | 384 / input first |

## 16 KiB profile, 64-byte cache lines

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.

| Cache | Cache line | Shape | Input → Output | Activation | Master (cycles) | PR (cycles) | PR / Master | Case / allocation order |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 16 KiB | 64 B | 5×5, 16×47×64 | PSRAM → PSRAM | Full range | 558,664 | 980,652 | 1.7554× | 233 / input first |
| 16 KiB | 64 B | 5×5, 8×64×64 | PSRAM → PSRAM | Clamped | 969,030 | 1,542,598 | 1.5919× | 272 / output first |
| 16 KiB | 64 B | 5×5, 8×64×64 | PSRAM → PSRAM | Full range | 969,030 | 1,541,722 | 1.5910× | 271 / output first |
| 16 KiB | 64 B | 5×5, 7×51×96 | PSRAM → DRAM | Clamped | 316,780 | 445,624 | 1.4067× | 502 / input first |
| 16 KiB | 64 B | 5×5, 7×51×96 | PSRAM → DRAM | Full range | 316,780 | 435,913 | 1.3761× | 498 / input first |
| 16 KiB | 64 B | 5×5, 20×24×96 | PSRAM → PSRAM | Full range | 510,892 | 651,733 | 1.2757× | 811 / output first |
| 16 KiB | 64 B | 5×5, 20×20×96 | PSRAM → PSRAM | Full range | 337,096 | 414,783 | 1.2305× | 263 / input first |
| 16 KiB | 64 B | 5×5, 16×16×128 | DRAM → PSRAM | Clamped | 173,956 | 210,911 | 1.2124× | 184 / output first |
| 16 KiB | 64 B | 5×5, 20×20×96 | PSRAM → PSRAM | Full range | 332,623 | 400,062 | 1.2027× | 263 / output first |
| 16 KiB | 64 B | 5×5, 8×64×64 | DRAM → PSRAM | Clamped | 174,187 | 208,397 | 1.1964× | 270 / output first |
| 16 KiB | 64 B | 5×5, 16×32×64 | DRAM → PSRAM | Clamped | 179,473 | 210,533 | 1.1731× | 206 / output first |
| 16 KiB | 64 B | 5×5, 7×51×96 | DRAM → PSRAM | Clamped | 181,828 | 211,254 | 1.1618× | 503 / input first |
| 16 KiB | 64 B | 5×5, 64×8×64 | DRAM → PSRAM | Clamped | 187,012 | 214,277 | 1.1458× | 278 / output first |
| 16 KiB | 64 B | 5×5, 15×15×160 | DRAM → PSRAM | Clamped | 190,087 | 217,398 | 1.1437× | 850 / output first |
| 16 KiB | 64 B | 3×3, 26×26×48 | DRAM → PSRAM | Clamped | 167,260 | 190,378 | 1.1382× | 678 / input first |
| 16 KiB | 64 B | 3×3, 26×26×48 | PSRAM → DRAM | Clamped | 111,698 | 127,122 | 1.1381× | 676 / input first |
| 16 KiB | 64 B | 5×5, 16×16×128 | DRAM → PSRAM | Full range | 173,956 | 197,255 | 1.1339× | 183 / output first |
| 16 KiB | 64 B | 3×3, 12×16×64 | PSRAM → DRAM | Clamped | 42,773 | 48,408 | 1.1317× | 26 / output first |
| 16 KiB | 64 B | 3×3, 12×16×64 | PSRAM → PSRAM | Clamped | 69,325 | 77,933 | 1.1242× | 30 / output first |
| 16 KiB | 64 B | 5×5, 8×64×64 | DRAM → PSRAM | Full range | 174,187 | 195,617 | 1.1230× | 269 / output first |
| 16 KiB | 64 B | 3×3, 9×53×32 | PSRAM → PSRAM | Clamped | 97,495 | 109,404 | 1.1221× | 384 / output first |
| 16 KiB | 64 B | 5×5, 12×12×128 | PSRAM → PSRAM | Clamped | 145,957 | 162,451 | 1.1130× | 8 / output first |
| 16 KiB | 64 B | 3×3, 24×42×32 | DRAM → PSRAM | Clamped | 165,459 | 182,885 | 1.1053× | 654 / input first |
| 16 KiB | 64 B | 3×3, 26×26×48 | PSRAM → PSRAM | Clamped | 266,101 | 293,716 | 1.1038× | 680 / input first |
| 16 KiB | 64 B | 3×3, 20×40×48 | DRAM → PSRAM | Full range | 196,192 | 216,493 | 1.1035× | 781 / output first |
| 16 KiB | 64 B | 3×3, 26×26×48 | PSRAM → PSRAM | Clamped | 265,501 | 292,855 | 1.1030× | 680 / output first |
| 16 KiB | 64 B | 5×5, 16×49×64 | DRAM → PSRAM | Full range | 273,025 | 300,929 | 1.1022× | 247 / input first |
| 16 KiB | 64 B | 5×5, 16×47×64 | DRAM → PSRAM | Full range | 261,985 | 288,710 | 1.1020× | 231 / input first |
| 16 KiB | 64 B | 5×5, 16×48×64 | DRAM → PSRAM | Full range | 267,793 | 294,821 | 1.1009× | 239 / input first |
| 16 KiB | 64 B | 5×5, 45×13×64 | DRAM → PSRAM | Full range | 206,215 | 226,937 | 1.1005× | 877 / output first |
| 16 KiB | 64 B | 5×5, 16×32×64 | DRAM → PSRAM | Full range | 179,473 | 197,081 | 1.0981× | 205 / output first |
| 16 KiB | 64 B | 5×5, 7×51×96 | DRAM → PSRAM | Full range | 181,828 | 199,353 | 1.0964× | 499 / input first |
| 16 KiB | 64 B | 3×3, 9×53×32 | PSRAM → PSRAM | Full range | 97,495 | 106,668 | 1.0941× | 380 / output first |
| 16 KiB | 64 B | 5×5, 20×20×96 | DRAM → PSRAM | Full range | 208,471 | 226,430 | 1.0861× | 261 / output first |
| 16 KiB | 64 B | 5×5, 20×20×96 | DRAM → PSRAM | Full range | 208,675 | 226,430 | 1.0851× | 261 / input first |
| 16 KiB | 64 B | 3×3, 9×53×32 | PSRAM → PSRAM | Clamped | 93,954 | 101,852 | 1.0841× | 384 / input first |
| 16 KiB | 64 B | 3×3, 16×32×32 | PSRAM → PSRAM | Clamped | 107,583 | 116,601 | 1.0838× | 70 / output first |
| 16 KiB | 64 B | 5×5, 20×24×96 | DRAM → PSRAM | Full range | 250,495 | 271,418 | 1.0835× | 809 / output first |
| 16 KiB | 64 B | 3×3, 24×42×32 | PSRAM → PSRAM | Clamped | 264,762 | 286,730 | 1.0830× | 656 / input first |
| 16 KiB | 64 B | 5×5, 24×20×96 | DRAM → PSRAM | Full range | 251,098 | 271,718 | 1.0821× | 813 / output first |
| 16 KiB | 64 B | 3×3, 26×26×48 | DRAM → PSRAM | Full range | 167,260 | 180,750 | 1.0807× | 677 / input first |
| 16 KiB | 64 B | 3×3, 24×42×32 | PSRAM → PSRAM | Clamped | 263,841 | 285,002 | 1.0802× | 656 / output first |
| 16 KiB | 64 B | 5×5, 29×16×96 | DRAM → PSRAM | Full range | 243,739 | 263,090 | 1.0794× | 825 / output first |
| 16 KiB | 64 B | 5×5, 12×12×128 | PSRAM → PSRAM | Clamped | 149,797 | 160,558 | 1.0718× | 8 / input first |
| 16 KiB | 64 B | 3×3, 32×32×48 | DRAM → PSRAM | Full range | 258,772 | 276,747 | 1.0695× | 91 / output first |
| 16 KiB | 64 B | 3×3, 32×32×48 | DRAM → PSRAM | Full range | 258,856 | 276,744 | 1.0691× | 91 / input first |
| 16 KiB | 64 B | 5×5, 64×8×64 | DRAM → PSRAM | Full range | 187,012 | 199,817 | 1.0685× | 277 / output first |
| 16 KiB | 64 B | 3×3, 26×26×48 | PSRAM → PSRAM | Full range | 266,101 | 284,287 | 1.0683× | 679 / input first |
| 16 KiB | 64 B | 3×3, 12×16×64 | PSRAM → PSRAM | Full range | 69,325 | 74,038 | 1.0680× | 29 / output first |
| 16 KiB | 64 B | 5×5, 12×12×128 | PSRAM → PSRAM | Full range | 145,957 | 155,787 | 1.0673× | 7 / output first |
| 16 KiB | 64 B | 3×3, 43×26×32 | DRAM → PSRAM | Clamped | 189,708 | 202,350 | 1.0666× | 774 / output first |
| 16 KiB | 64 B | 5×5, 64×8×64 | PSRAM → PSRAM | Clamped | 293,482 | 311,827 | 1.0625× | 280 / output first |
| 16 KiB | 64 B | 3×3, 40×20×48 | DRAM → PSRAM | Full range | 203,392 | 216,027 | 1.0621× | 785 / output first |
| 16 KiB | 64 B | 3×3, 24×42×32 | DRAM → PSRAM | Full range | 165,459 | 175,730 | 1.0621× | 653 / input first |
| 16 KiB | 64 B | 3×3, 12×16×64 | DRAM → PSRAM | Clamped | 20,237 | 21,437 | 1.0593× | 28 / input first |
| 16 KiB | 64 B | 3×3, 12×16×64 | DRAM → PSRAM | Clamped | 20,237 | 21,437 | 1.0593× | 28 / output first |
| 16 KiB | 64 B | 3×3, 24×42×32 | PSRAM → PSRAM | Full range | 264,762 | 279,725 | 1.0565× | 655 / input first |
| 16 KiB | 64 B | 3×3, 27×44×32 | DRAM → PSRAM | Full range | 196,185 | 207,187 | 1.0561× | 769 / output first |
| 16 KiB | 64 B | 3×3, 16×32×32 | PSRAM → PSRAM | Full range | 107,583 | 113,071 | 1.0510× | 69 / output first |
| 16 KiB | 64 B | 3×3, 9×53×32 | PSRAM → PSRAM | Full range | 93,954 | 98,726 | 1.0508× | 380 / input first |

## 32 KiB profile, 16-byte cache lines

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.

| Cache | Cache line | Shape | Input → Output | Activation | Master (cycles) | PR (cycles) | PR / Master | Case / allocation order |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 32 KiB | 16 B | 5×5, 45×13×64 | DRAM → PSRAM | Full range | 225,384 | 277,252 | 1.2301× | 877 / output first |
| 32 KiB | 16 B | 5×5, 29×16×96 | DRAM → PSRAM | Full range | 402,946 | 479,773 | 1.1907× | 825 / output first |
| 32 KiB | 16 B | 5×5, 57×9×96 | DRAM → PSRAM | Full range | 464,929 | 533,746 | 1.1480× | 515 / output first |
| 32 KiB | 16 B | 5×5, 22×16×112 | DRAM → PSRAM | Full range | 323,203 | 370,957 | 1.1478× | 829 / output first |
| 32 KiB | 16 B | 5×5, 20×20×96 | DRAM → PSRAM | Full range | 288,785 | 322,072 | 1.1153× | 261 / output first |
| 32 KiB | 16 B | 3×3, 40×20×48 | DRAM → PSRAM | Full range | 284,887 | 317,701 | 1.1152× | 785 / output first |
| 32 KiB | 16 B | 5×5, 20×20×96 | DRAM → PSRAM | Full range | 289,031 | 320,590 | 1.1092× | 261 / input first |
| 32 KiB | 16 B | 5×5, 24×20×96 | DRAM → PSRAM | Full range | 447,916 | 495,529 | 1.1063× | 813 / output first |
| 32 KiB | 16 B | 3×3, 43×26×32 | DRAM → PSRAM | Clamped | 181,324 | 198,568 | 1.0951× | 774 / output first |
| 32 KiB | 16 B | 5×5, 20×24×96 | DRAM → PSRAM | Full range | 454,543 | 495,001 | 1.0890× | 809 / output first |
| 32 KiB | 16 B | 5×5, 15×15×160 | DRAM → PSRAM | Clamped | 201,598 | 218,752 | 1.0851× | 850 / output first |
| 32 KiB | 16 B | 3×3, 20×40×48 | DRAM → PSRAM | Full range | 300,943 | 316,687 | 1.0523× | 781 / output first |

## 32 KiB profile, 32-byte cache lines

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.

| Cache | Cache line | Shape | Input → Output | Activation | Master (cycles) | PR (cycles) | PR / Master | Case / allocation order |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 32 KiB | 32 B | 3×3, 43×26×32 | DRAM → PSRAM | Clamped | 129,555 | 151,020 | 1.1657× | 774 / output first |
| 32 KiB | 32 B | 3×3, 9×53×32 | PSRAM → PSRAM | Clamped | 84,597 | 97,938 | 1.1577× | 384 / output first |
| 32 KiB | 32 B | 5×5, 29×16×96 | DRAM → PSRAM | Full range | 294,964 | 338,974 | 1.1492× | 825 / output first |
| 32 KiB | 32 B | 3×3, 64×12×48 | DRAM → PSRAM | Full range | 151,081 | 170,726 | 1.1300× | 701 / output first |
| 32 KiB | 32 B | 3×3, 40×20×48 | DRAM → PSRAM | Full range | 194,203 | 218,134 | 1.1232× | 785 / output first |
| 32 KiB | 32 B | 5×5, 57×9×96 | DRAM → PSRAM | Full range | 335,563 | 376,899 | 1.1232× | 515 / output first |
| 32 KiB | 32 B | 3×3, 9×53×32 | PSRAM → PSRAM | Full range | 84,531 | 94,828 | 1.1218× | 380 / output first |
| 32 KiB | 32 B | 3×3, 27×44×32 | DRAM → PSRAM | Full range | 188,376 | 208,810 | 1.1085× | 769 / output first |
| 32 KiB | 32 B | 5×5, 24×20×96 | DRAM → PSRAM | Full range | 323,551 | 350,093 | 1.0820× | 813 / output first |
| 32 KiB | 32 B | 3×3, 56×56×32 | DRAM → PSRAM | Full range | 686,784 | 740,587 | 1.0783× | 157 / input first |
| 32 KiB | 32 B | 3×3, 56×56×32 | DRAM → PSRAM | Full range | 686,784 | 740,587 | 1.0783× | 157 / output first |
| 32 KiB | 32 B | 5×5, 7×45×128 | PSRAM → PSRAM | Full range | 650,938 | 699,684 | 1.0749× | 319 / output first |
| 32 KiB | 32 B | 5×5, 45×13×64 | DRAM → PSRAM | Full range | 189,280 | 202,918 | 1.0721× | 877 / output first |
| 32 KiB | 32 B | 3×3, 43×26×32 | DRAM → PSRAM | Full range | 129,555 | 138,673 | 1.0704× | 773 / output first |
| 32 KiB | 32 B | 5×5, 20×24×96 | DRAM → PSRAM | Full range | 326,974 | 349,515 | 1.0689× | 809 / output first |
| 32 KiB | 32 B | 3×3, 20×40×48 | DRAM → PSRAM | Full range | 203,116 | 217,074 | 1.0687× | 781 / output first |
| 32 KiB | 32 B | 3×3, 24×42×32 | PSRAM → PSRAM | Clamped | 263,318 | 281,371 | 1.0686× | 656 / output first |
| 32 KiB | 32 B | 3×3, 24×42×32 | PSRAM → PSRAM | Clamped | 255,935 | 273,148 | 1.0673× | 656 / input first |
| 32 KiB | 32 B | 3×3, 26×26×48 | PSRAM → PSRAM | Clamped | 263,648 | 281,330 | 1.0671× | 680 / output first |
| 32 KiB | 32 B | 5×5, 7×51×96 | PSRAM → PSRAM | Clamped | 470,677 | 500,935 | 1.0643× | 504 / output first |
| 32 KiB | 32 B | 5×5, 30×32×48 | DRAM → PSRAM | Full range | 319,929 | 339,371 | 1.0608× | 749 / output first |
| 32 KiB | 32 B | 5×5, 22×16×112 | DRAM → PSRAM | Full range | 232,945 | 246,220 | 1.0570× | 829 / output first |
| 32 KiB | 32 B | 5×5, 7×51×96 | PSRAM → PSRAM | Clamped | 497,278 | 525,573 | 1.0569× | 504 / input first |
| 32 KiB | 32 B | 3×3, 32×32×48 | DRAM → PSRAM | Full range | 335,212 | 354,283 | 1.0569× | 91 / output first |
| 32 KiB | 32 B | 3×3, 32×32×48 | DRAM → PSRAM | Full range | 335,350 | 354,286 | 1.0565× | 91 / input first |
| 32 KiB | 32 B | 5×5, 20×20×96 | DRAM → PSRAM | Full range | 219,968 | 231,872 | 1.0541× | 261 / output first |

## 32 KiB profile, 64-byte cache lines

ESP32-S3-EYE (ESP32-S3 rev v0.2), 240 MHz, 8 MiB octal PSRAM at 80 MHz, 8-way DCache, ESP-IDF v6.1 at `fff9895c82d744c7237be8847347bdd1b07c6643`.

| Cache | Cache line | Shape | Input → Output | Activation | Master (cycles) | PR (cycles) | PR / Master | Case / allocation order |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 32 KiB | 64 B | 5×5, 7×45×128 | PSRAM → PSRAM | Full range | 464,392 | 570,537 | 1.2286× | 319 / output first |
| 32 KiB | 64 B | 5×5, 29×16×96 | DRAM → PSRAM | Full range | 221,092 | 262,928 | 1.1892× | 825 / output first |
| 32 KiB | 64 B | 5×5, 7×45×128 | PSRAM → PSRAM | Full range | 484,561 | 569,989 | 1.1763× | 319 / input first |
| 32 KiB | 64 B | 5×5, 7×51×96 | PSRAM → PSRAM | Clamped | 338,923 | 397,142 | 1.1718× | 504 / output first |
| 32 KiB | 64 B | 5×5, 24×20×96 | DRAM → PSRAM | Full range | 237,268 | 271,556 | 1.1445× | 813 / output first |
| 32 KiB | 64 B | 5×5, 20×24×96 | DRAM → PSRAM | Full range | 238,552 | 271,256 | 1.1371× | 809 / output first |
| 32 KiB | 64 B | 3×3, 26×26×48 | PSRAM → DRAM | Clamped | 111,698 | 126,879 | 1.1359× | 676 / input first |
| 32 KiB | 64 B | 3×3, 26×26×48 | PSRAM → PSRAM | Clamped | 187,392 | 212,640 | 1.1347× | 680 / input first |
| 32 KiB | 64 B | 3×3, 26×26×48 | PSRAM → PSRAM | Clamped | 189,754 | 215,041 | 1.1333× | 680 / output first |
| 32 KiB | 64 B | 3×3, 9×53×32 | PSRAM → PSRAM | Clamped | 59,598 | 67,193 | 1.1274× | 384 / output first |
| 32 KiB | 64 B | 5×5, 16×47×64 | DRAM → PSRAM | Full range | 259,387 | 288,548 | 1.1124× | 231 / input first |
| 32 KiB | 64 B | 5×5, 7×51×96 | PSRAM → PSRAM | Clamped | 357,049 | 396,311 | 1.1100× | 504 / input first |
| 32 KiB | 64 B | 5×5, 16×48×64 | DRAM → PSRAM | Full range | 265,924 | 294,656 | 1.1080× | 239 / input first |
| 32 KiB | 64 B | 5×5, 16×49×64 | DRAM → PSRAM | Full range | 271,879 | 300,764 | 1.1062× | 247 / input first |
| 32 KiB | 64 B | 3×3, 24×42×32 | PSRAM → PSRAM | Clamped | 184,211 | 202,801 | 1.1009× | 656 / input first |
| 32 KiB | 64 B | 3×3, 24×42×32 | PSRAM → PSRAM | Clamped | 189,447 | 208,400 | 1.1000× | 656 / output first |
| 32 KiB | 64 B | 3×3, 32×32×48 | DRAM → PSRAM | Full range | 251,800 | 276,600 | 1.0985× | 91 / input first |
| 32 KiB | 64 B | 3×3, 32×32×48 | DRAM → PSRAM | Full range | 251,959 | 276,600 | 1.0978× | 91 / output first |
| 32 KiB | 64 B | 5×5, 16×33×64 | PSRAM → PSRAM | Clamped | 248,791 | 270,748 | 1.0883× | 22 / output first |
| 32 KiB | 64 B | 5×5, 7×51×96 | PSRAM → PSRAM | Full range | 357,049 | 387,802 | 1.0861× | 500 / input first |
| 32 KiB | 64 B | 3×3, 26×26×48 | PSRAM → PSRAM | Full range | 187,392 | 203,148 | 1.0841× | 679 / input first |
| 32 KiB | 64 B | 3×3, 9×53×32 | PSRAM → PSRAM | Full range | 57,713 | 62,207 | 1.0779× | 380 / output first |
| 32 KiB | 64 B | 3×3, 20×40×48 | DRAM → PSRAM | Full range | 159,985 | 172,273 | 1.0768× | 781 / output first |
| 32 KiB | 64 B | 5×5, 16×40×64 | PSRAM → PSRAM | Full range | 363,286 | 390,282 | 1.0743× | 225 / input first |
| 32 KiB | 64 B | 5×5, 57×9×96 | DRAM → PSRAM | Full range | 265,003 | 284,028 | 1.0718× | 515 / output first |
| 32 KiB | 64 B | 3×3, 12×16×64 | PSRAM → PSRAM | Clamped | 24,986 | 26,705 | 1.0688× | 30 / output first |
| 32 KiB | 64 B | 5×5, 20×20×96 | PSRAM → PSRAM | Full range | 331,180 | 353,583 | 1.0676× | 263 / output first |
| 32 KiB | 64 B | 5×5, 45×13×64 | DRAM → PSRAM | Full range | 155,332 | 165,743 | 1.0670× | 877 / output first |
| 32 KiB | 64 B | 5×5, 16×32×64 | PSRAM → PSRAM | Clamped | 218,908 | 233,020 | 1.0645× | 18 / input first |
| 32 KiB | 64 B | 5×5, 16×32×64 | PSRAM → PSRAM | Clamped | 219,850 | 233,920 | 1.0640× | 18 / output first |
| 32 KiB | 64 B | 3×3, 24×42×32 | PSRAM → PSRAM | Full range | 184,211 | 195,610 | 1.0619× | 655 / input first |
| 32 KiB | 64 B | 5×5, 16×16×128 | PSRAM → PSRAM | Clamped | 218,524 | 231,535 | 1.0595× | 186 / output first |
| 32 KiB | 64 B | 5×5, 20×20×96 | DRAM → PSRAM | Full range | 173,306 | 183,125 | 1.0567× | 261 / output first |
| 32 KiB | 64 B | 5×5, 16×47×64 | PSRAM → PSRAM | Full range | 419,152 | 441,924 | 1.0543× | 233 / input first |
| 32 KiB | 64 B | 5×5, 20×20×96 | DRAM → PSRAM | Full range | 173,525 | 182,699 | 1.0529× | 261 / input first |
| 32 KiB | 64 B | 3×3, 56×56×32 | DRAM → PSRAM | Full range | 518,595 | 545,467 | 1.0518× | 157 / input first |
| 32 KiB | 64 B | 3×3, 56×56×32 | DRAM → PSRAM | Full range | 518,595 | 545,467 | 1.0518× | 157 / output first |
