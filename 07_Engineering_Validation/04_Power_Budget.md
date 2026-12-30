# Power budget

D = documented or measured by a source, E = estimate. Sources are listed in `00_Research/Sources.md` (D1, D2, D4 to D6).

## Loads at 5.1 V (W)

| Load | Low | Typical | Pi at full load | Worst case | Basis |
|---|---|---|---|---|---|
| Raspberry Pi 5 board + Active Cooler | 2.7 | 4.5 | 10.1 | 12.0 | D: 2.7 idle, 10.1 stress incl. fan, about 12 peak; 4.5 typical is E |
| 7-inch panel logic | 0.13 | 0.13 | 0.13 | 0.4 | D: 40 mA to 120 mA at 3.3 V on two ILI9881C 7-inch panels |
| Backlight incl. 85 % driver | 0.5 | 1.4 | 1.4 | 3.4 | D: 80 mA x 15 V and 300 mA x 9.6 V on two panels; driver efficiency E |
| Enclosure fan 25 mm | 0.0 | 0.3 | 0.5 | 0.6 | E |
| Audio codec, amplifier, speakers | 0.05 | 0.3 | 0.5 | 2.0 | E |
| Power MCU, monitor, LEDs | 0.05 | 0.05 | 0.05 | 0.1 | E |
| Keyboard receiver | 0.05 | 0.1 | 0.1 | 0.15 | E; the keyboard has its own battery |
| USB ports | 0.0 | 0.5 | 1.0 | 3.0 | D limit: 600 mA without 5 A detection |

Totals: 3.5 / 7.3 / 13.8 / 21.7 W, which is 0.7 / 1.4 / 2.7 / 4.2 A. With an NVMe drive (3 W) and USB at 1.6 A the worst case is 29.7 W or **5.8 A, more than the stated 5 A**.

## Battery current (two packs in parallel, converter efficiency 84 to 90 %, E)

| Case | Battery V | Total A | Each pack A | Weaker sharing, 30 % |
|---|---|---|---|---|
| typical | 3.7 | 2.19 | 1.09 | 1.42 |
| typical | 3.0 | 2.7 | 1.35 | 1.75 |
| stress | 3.7 | 4.23 | 2.12 | 2.75 |
| stress | 3.0 | 5.22 | 2.61 | 3.39 |
| worst | 3.7 | 6.8 | 3.4 | 4.42 |
| worst | 3.0 | 8.39 | 4.2 | 5.45 |
| worst_plus | 3.7 | 9.54 | 4.77 | 6.2 |
| worst_plus | 3.0 | 11.77 | 5.88 | 7.65 |

- Listings for the same 126090 size give 1.6 A, 1C (8 A) and 3C (24 A). **The size does not tell the rating.** The original packs are not identified.
- JST PH plugs are rated 2 A. Do not use them here.
- Required: protected packs with a datasheet, at least 6 A continuous each, plug rated at least 8 A, fuse 10 A per pack close to the cell (E).

## Converter TPS61088 (values from the published schematic)

| Point | Result |
|---|---|
| Output voltage | 5.19 V (PWM) or 5.23 V (PFM); 5.04 to 5.35 V with 1 % resistors |
| Current limit with 100 k | 11.9 A typical, 10.6 A minimum (datasheet) |
| Largest output current, weak chip, 2 A ripple (E) | 5.9 A at 3.7 V, 5.2 A at 3.3 V, **4.8 A at 3.0 V** |
| Soft start with 8.2 nF | 2.0 ms; 2.6 A into 1000 uF |
| Chip temperature rise (E) | 36 to 47 K at full Pi load; 68 to 89 K in the worst case |

A brownout is likely near an empty battery under load. Shut down at about 3.3 V measured under load.

## Wires, 0.12 m each way

| Wire | 5 V line at 5 A | One battery lead at 3.5 A |
|---|---|---|
| AWG 24 | 101 mV | 71 mV |
| AWG 22 | 64 mV | 45 mV |
| **AWG 20** | **40 mV** | **28 mV** |
| AWG 18 | 25 mV | 18 mV |

Use AWG 20 for the 5 V line and the battery leads. AWG 24 is enough for fan and buttons.

## Runtime and charging (E)

59.2 Wh, 90 % usable: 13 h low, 6.6 h typical, 3.4 h full load, 2.1 h worst case. Charging from 5 V 3 A with the device off: about 4.6 h, if the unknown charger allows it. The published input has only 5.1 k resistors, so it is a 5 V input without power negotiation.

## Pi behaviour

The Pi does not detect a 5 A supply on such a rail, so it limits USB to 600 mA. Raise that only after the rail has passed test E4.

Architecture diagram: `04_Electronics/Schematics/Block_and_power_diagram.pdf`.
