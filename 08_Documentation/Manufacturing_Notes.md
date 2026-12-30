# Manufacturing notes

STL files are already in print orientation, resting on Z = 0. Largest part: 175 x 125 mm.

| Part | Process | Notes |
|---|---|---|
| Front shell, module front shell | FDM PETG/ASA, 0.4 mm nozzle, 0.2 mm layers | Face down. The webs between keys are only 0.8 to 0.9 mm: use a 0.4 mm nozzle with 2 walls, or print in SLA/MJF |
| Midframe | PETG/ASA | Display side down, no supports |
| Latch housing | PETG/ASA, 100 % infill | Print a test piece with the docking tab first |
| Docking tab | PETG/PA, 100 % infill, flat | Carries the full pull load |
| Scroll roller, controls bracket | PLA/PETG, roller standing on its end | The bracket is a DESIGN part |
| Keys, D-pad, touchpad, trackball | From the donor / bought | Modelled for fit only, no STL |
| Back panel | CNC aluminium 6061 from the STEP file | The STL is for a printed fit-check. Insulate the inside under the boards and packs |
| Latch rocker | 1 mm steel cut from the DXF, with a 2 mm steel rod soldered on as axle | Tines are 1.35 mm wide; too thin for FDM |
| Latch pin | Turned or filed steel/brass, or SLA | Bevel faces the keyboard |
| Latch spring | Buy: OD 4.2, wire 0.4, 5 active turns, free length 7.5 | |
| Foam frame | 0.4 mm foam tape | From DXF |

**Latch force (spring formula, not tested).** About 0.9 N/mm: 1.8 N at rest, 3.3 N with the button pressed, roughly 580 MPa in the wire, which music wire carries.

**Inserts:** M2.5 heat-set, outer diameter 4.0 mm, hole 3.7 mm, length 3.5 to 4 mm (the two in the right-hand midframe blocks may be 5 mm). Inserts with 4.6 mm outer diameter do not fit these posts.

**Printed test order:** docking tab + latch housing + rocker + pin, then the chin area of the front shell, then full parts.
