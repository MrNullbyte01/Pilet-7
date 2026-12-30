# Geometry checks, R6

This file covers CAD geometry only. The overall verdict is in `08_Engineering_Validation/01_Final_Engineering_Validation_Report.md`.

Computed on the solid model with Open CASCADE. **Nothing has been printed, built or powered.**

| Check | Result |
|---|---|
| Solid validity | 60 part files, all valid |
| Collisions, docked and locked, every part pair | **0** (threshold 0.02 mm3) |
| Collisions, tablet with button pressed | **0** |
| Keyboard sliding in, button pressed, 13 positions from 0 to 16 mm | **0** collisions |
| Pulling the keyboard 1 mm while locked | Blocked by the pin, as intended (2.642 mm3 overlap) |
| Planted faults (pack, display, Pi, fan, keyboard case, roller and tab moved) | 7 of 7 detected |
| End stop | Keyboard case meets the tablet wall at a 0.15 mm gap; the tab tip still has 0.35 mm |
| STEP files written and re-read | 64, volume error under 0.1 % |
| STL files | 14, all watertight |
| DXF files re-read | 7 |

## Comparison with the original photographs

The finished CAD was projected back onto the photos (`06_Documentation/images/cmp_*.png`, original above, overlay below).

| Photo | Keys compared | Mean error | 95 % below |
|---|---|---|---|
| V12, official oblique view | 69 of 69 | 0.24 mm | 0.52 mm |
| V14, official 2025 photo | 68 of 69 | 0.2 mm | 0.41 mm |
| U1, your photo, keyboard detached | 69 of 69 | 0.41 mm | 0.96 mm |

What this proves: layout, proportions and size of the key field. The camera position of each photo was solved from the keys themselves, so the table does not test the absolute position. That comes from V11, where the camera was solved from the **tablet** outline and screws only, and the keyboard then fell in line with the tablet to about 0.5 mm. The 10 mm cutting mat in V11 reads 10.0 mm per square.

Weaker: depth values (+-1 mm), inside of the tab pocket, anything inside the case.

## Clearances (mm)

| Pair | Gap |
|---|---|
| battery_B / latch_screws | 0.7 |
| battery_B / latch_housing | 2.4 |
| release_button / front_shell | 0.05 |
| release_button / latch_housing | 0.35 |
| latch_rocker / latch_housing | 0.15 |
| latch_pin / docking_tab | 0.3 |
| latch_pin / latch_housing | 0.2 |
| docking_tab / front_shell | 0.25 |
| docking_tab / latch_housing | 0.25 |
| module_front_shell / front_shell | 0.15 |
| keycaps / module_front_shell | 0.15 |
| dpad_and_side_keys / module_front_shell | 0.14 |
| touchpad / module_front_shell | 0.13 |
| scroll_roller / module_front_shell | 0.19 |
| scroll_roller / module_back_panel | 4.66 |
| scroll_roller / controls_bracket | 0.3 |
| trackball_unit / module_front_shell | 0.15 |
| trackball_ball / trackball_unit | 0.25 |
| rii_board / trackball_unit | 5.23 |
| rii_battery / rii_board | 0.0 |
| docking_tab / rii_board | 0.95 |
| docking_tab / rii_battery | 13.98 |
| controls_cable / scroll_roller | 14.71 |
| usb_receiver / front_shell | 1.36 |
| docking_tab / module_back_panel | 0.0 |
| docking_tab / module_front_shell | 0.25 |
| battery_A / battery_module_parts | 0.9 |
| battery_A / battery_B | 0.5 |
| battery_A / front_shell | 0.2 |
| cooler / back_panel | 0.7 |
| cable_lanes / battery_A | 0.7 |
| cable_lanes / cooler | 2.0 |
| cable_lanes / battery_module_parts | 0.1 |
| display_7in_dsi / front_shell | 0.0 |
| pi5_connectors / front_shell | 0.8 |
| pressed: pin / docking tab | 0.39 |

A gap of 0.0 between display and shell is intended contact.

## Problems found and fixed during validation

- Button skirt hit the bottom wall when pressed: notch deepened.
- Cooler hit the Ethernet jack; chin board hit a bushing; a mounting hole sat under the USB-C connector: moved.
- Two midframe holes broke through its edge: moved.
- New keyboard: roller touched its opening, trackball and bracket hit screw posts, button lug hit the latch housing, pin slot jammed on the tilted rocker, spring bore broke through the housing edge. All corrected.

## Not verified

- Real display, battery and Pi 5 connector heights. The model uses placeholders or estimates.
- Snap-in with the button *not* pressed: the ramp geometry allows it, but friction and forces were not simulated.
- Strength, drop, thermal and electrical behaviour.
- KiCad ERC and DRC (see `04_Electronics/README.md`).
- Cables: only one reserved lane is modelled.
- The fit of a real Rii donor.
