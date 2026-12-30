# Pilet 7 reconstruction R6: final engineering validation

Date 2026-12-30. Basis: files only. **No part was printed, no board was built, nothing was powered.**

## Verdict

| Question | Answer |
|---|---|
| Manufacture the complete device? | **No.** 8 critical items are open |
| Print the case and latch as a fit-check prototype? | **Yes**, starting with the test pieces in `09_Physical_Test_Plan.md` |
| Order the original NVMe board? | Files are consistent, but the board does not fit this case |

Checklist: 13 PASS, 10 BLOCKED, 10 FAIL, 7 ESTIMATED, 4 NOT TESTED. Every line with its evidence is in `02_Acceptance_Checklist.csv`.

## Critical open items

| Item | Status | Finding | What to do |
|---|---|---|---|
| Panel type and part number | BLOCKED | Soulscircuit names only controller chips and resolution | Buy a panel first, then set disp, open_x, open_y |
| Panel width fits the opening | FAIL | Common bare panels are 161.6 mm wide, the opening is 162.3 mm: needs a wider cover glass or a frame | Decide with the panel in hand |
| Adapter board (40-pin to Pi DSI) | BLOCKED | Outline only; no schematic published | Needs data from Soulscircuit or an own circuit design |
| Battery pack current | FAIL | 2.1 to 2.6 A per pack under full Pi load, up to 4.2 A worst case; listings for this size range from 1.6 A to 24 A | Use packs with a datasheet stating at least 6 A continuous each |
| Battery plug | FAIL | Many such packs have JST PH plugs, rated 2 A | Use a connector rated at least 8 A |
| Battery swelling space | FAIL | 12.9 mm free above the back panel; a 12.2 mm pack swollen 8 % needs 13.2 mm | Choose packs of 11.9 mm or less when full |
| Battery board (charger, protection, boost) | BLOCKED | Only 23 parts of the schematic are published; charger chip unknown | Needs data from Soulscircuit or an own circuit design |
| Full load with the case fan stopped | FAIL | 25 to 48 K above the room | Software must throttle or shut down |

## Faults found in R5 and corrected in R6

| # | Fault | Cause | Correction | Repeat test |
|---|---|---|---|---|
| 1 | **Keyboard case could not be assembled** | Tab was screwed to the back panel but must pass a closed slot in the front shell | Tab goes in from inside; three screws from the rear into nuts in the tab | All keyboard steps free |
| 2 | Common 7-inch panels did not fit | Pocket 99.6 mm, panels 99.75 mm | Pocket 100.4 mm | Measured in the STEP file |
| 3 | Release button could not be fitted | Notch in the wall 0.2 mm too shallow | Notch deeper | Step free |
| 4 | Midframe could not hook in | 0.4 mm room, 0.8 mm needed | Lower edge shortened by 0.7 mm | Step free |
| 5 | Trackball could not pass a screw post | Post in its path | Post moved 0.7 mm to the corner | Step free |
| 6 | Display cable had no way through the adapter board | Window missing in our model, visible in the original drawing | Window added | 0 collisions with the reserved cable space |
| 7 | Latch pin and axle likely to jam in print | 0.05 to 0.10 mm play | 0.15 to 0.30 mm, axle now a standard 2 mm rod | Tolerance simulation |
| 8 | Walls too thin to print: 0.27 mm at the fan rail, 0.34 to 0.55 mm in the latch, 0.6 mm button hook | Details crowded | 0.8 mm or more in the critical places | Wall scan |
| 9 | Insert holes and posts | Holes 3.6 mm, one post pair too slim | Holes 3.7 mm, posts 6.0 mm for inserts of 4.0 mm | Measured in the STEP file |
| 10 | Sharp corner in the docking tab | Stress rises without limit there | 45 degree ramp | Simulation repeated |
| 11 | Donor battery and speaker floated | No contact | Moved against board and wall | Contact scan |

Faults caused by these corrections (an open mesh edge at a post, a cable corner) were also found by the tests and removed.

## What was tested

| Test | Result |
|---|---|
| Collisions, all part pairs | 0 docked, 0 with button pressed, 0 at 13 slide positions |
| Lock | Pulling 1 mm is blocked by the pin |
| Planted faults | 7 of 7 found |
| Assembly order | 33 steps, 0 blocked |
| Screwdriver access | 25 screws, 0 blocked |
| Dimensions measured in the exported STEP files | 50 of 50 within limits |
| Files | 64 STEP, 14 STL, 7 DXF re-read |
| KiCad 9.0.8 ERC and DRC, Gerber and drill comparison | `05_PCB_Audit.md` |
| Finite-element simulation of the docking tab (CalculiX 2.21) | `06_Thermal_and_Structural.md` |
| Heat, power, voltage drop | Calculations, not simulations |

## Not covered

- Assembly paths are straight moves of rigid parts. Bending cables, glue, hand room and inserts melting in were not simulated.
- The hidden parts are our design, so passing these tests does not make them original.
- Friction, wear, drop, noise, radio range and electromagnetic interference.
