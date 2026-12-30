# PCB and electronics audit

## Boards

| Board | Files | Audit |
|---|---|---|
| NVMe module, original Soulscircuit | Complete KiCad 9 project | Audited below |
| Battery module | Part of a schematic, photos | **BLOCKED**: no complete schematic, no layout |
| Display adapter, audio, chin buttons, keyboard | Outline, picture or nothing | **BLOCKED** |

We did not draw replacements. A guessed charger or pinout next to lithium cells is dangerous, and it would not be the original.

## NVMe module, KiCad 9.0.8

| Check | Result |
|---|---|
| DRC with the project's rules, schematic parity on | 0 errors, 3 warnings, 2 parity warnings, 0 unconnected |
| DRC on a copy with **every ignored rule switched on** | 0 errors; 42 + 4 warnings, all about libraries, text, silkscreen or missing courtyards |
| ERC with KiCad libraries | 7 errors, 43 warnings |
| Outline | 64.0 x 31.0 mm, 4 layers, 1.0 mm |
| Smallest track / via | 0.2 mm / 0.45 mm with 0.3 mm hole |
| Production files | 480 plated holes = 474 vias + 6 pads; 4 unplated = 4; copper layers share one outline |

The original files were not changed. ERC errors, one by one:

| Message | Finding |
|---|---|
| U2 power pins not placed | False alarm: on the board pad 5 is on +5V and pad 2 on GND |
| 3 x power input not driven | Power comes in through connectors, which carry no power flag |
| J2 pins 41 and 43 not driven | Driven by the drive through the cable connector |
| J2 pins 71 and 73, output to output | Both are GND |

Points to confirm with Soulscircuit before ordering:
- J1 is named AFC07-S16ECA-00 in the symbol and AFC11-S16ICC-00 on the board. The two may differ in contact side.
- X1 has no exact part number, L1 has two different names.
- Vias have a ring of only 0.075 mm. Check that your board maker accepts it.
- Drives above about 1 A at 5 V need the extra power plug J4, because the Pi connector supplies 1 A in total.

## J1 to Raspberry Pi 5 PCIe connector

J1 counts the other way round (pin n meets Pi pin 17 - n). This is correct only with a cable that has contacts on **opposite** sides, as Raspberry Pi requires. Pi pins 1 and 2 (5 V) and the DET_WAKE and PWR_EN rules were checked against the official document. The other Pi pin names come from general knowledge, because the pin table in that document is a picture.

| J1 | Net on the board | Pi pin | Pi signal | Status |
|---|---|---|---|---|
| 1 | PCIE_RST_B | 16 | RST_B | ESTIMATED |
| 2 | PCIE_CLKREQ_N | 15 | CLKREQ_N | ESTIMATED |
| 3 | DET_WAKE | 14 | DET_WAKE | ESTIMATED |
| 4 | PWR_EN | 13 | PWR_EN | ESTIMATED |
| 5 | GND | 12 | GND | ESTIMATED |
| 6 | PCIE_TX_N | 11 | TX_N | ESTIMATED |
| 7 | PCIE_TX_P | 10 | TX_P | ESTIMATED |
| 8 | GND | 9 | GND | ESTIMATED |
| 9 | PCIE_RX_N | 8 | RX_N | ESTIMATED |
| 10 | PCIE_RX_P | 7 | RX_P | ESTIMATED |
| 11 | GND | 6 | GND | ESTIMATED |
| 12 | PCIE_CLK_N | 5 | CLK_N | ESTIMATED |
| 13 | PCIE_CLK_P | 4 | CLK_P | ESTIMATED |
| 14 | GND | 3 | GND | ESTIMATED |
| 15 | +5V | 2 | 5 V | PASS |
| 16 | +5V | 1 | 5 V | PASS |

| Detail | Board | Raspberry Pi rule | Status |
|---|---|---|---|
| DET_WAKE divider | 3k6 / 6k8 from 5 V | 3k6 / 6k8 from 5 V | PASS |
| PWR_EN pull-down | 100 k | 100 k | PASS |
| 3.3 V supply | 0.6 V x (1 + 453/100) = 3.32 V (reference voltage from general knowledge) | M.2 needs 3.3 V | ESTIMATED |
| Data pairs at the M.2 socket | P and N are swapped on both pairs | PCIe receivers correct this by design | ESTIMATED |

All pins of J1, J2 and J4 as read from the board: `04_Electronics/Pinouts/NVMe_module_connectors_ORIGINAL.md`.

## Battery schematic fragment

ERC: 1 error (EN has no driver) and 6 loose labels. All leave the published picture, so this is expected. It is not a complete circuit.

## GPIO use

No published pin list exists. Known chips need I2C (battery monitor, codec, touch) and I2S (codec). These do not collide on a Pi 5 in principle, but the real pins, addresses and pull-ups are **BLOCKED**.
