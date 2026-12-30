# Tolerances

## Limits used

| Process | Assumed spread (3 sigma) | Basis |
|---|---|---|
| FDM print, in plane | +-0.20 mm, holes 0.12 mm smaller | E |
| FDM print, height | +-0.10 mm | E |
| Turned or cut steel | +-0.03 mm | E |
| Display outline | +-0.20 mm | E |
| Battery pack | +-0.5 mm width, +-0.15 mm thickness | E |

Your printer may differ. **Print the test pieces and correct the scale first.**

## Simulated fits (400 000 combinations)

| Fit | Works in % | Mean room mm | Worst case mm |
|---|---|---|---|
| tab width in slot, per side (0.40) | 100.0 | 0.4 | 0.26 |
| tab thickness in slot, per side (0.25) | 100.0 | 0.25 | 0.14 |
| pin in housing bore R5 (radial 0.10) | 88.2 | 0.04 | -0.06 |
| pin in housing bore R6 (radial 0.20) | 100.0 | 0.14 | 0.04 |
| pin drops into tab pocket R5 (radial 0.20) | 84.72 | 0.06 | -0.13 |
| pin drops into tab pocket R6 (radial 0.30) | 99.51 | 0.16 | -0.03 |
| rocker axle in bearing R5 (0.05) | 92.46 | 0.05 | -0.05 |
| rocker axle in bearing R6 (0.15) | 100.0 | 0.15 | 0.05 |
| keys in openings, per side (0.15) | 99.21 | 0.09 | -0.02 |
| release button, per side (0.25) | 100.0 | 0.25 | 0.11 |
| keyboard to tablet gap (0.15) | 99.92 | 0.15 | 0.01 |
| module insert boss wall R6 (1.00, need 0.75) | 100.0 | 1.0 | 0.9 |
| display 99.75 in pocket R5 (99.60) | 5.59 | -0.15 | -0.43 |
| display 99.75 in pocket R6 (100.40) | 100.0 | 0.65 | 0.37 |
| two packs max 60.5 in 121.0 bay | 50.04 | 0.0 | -0.2 |
| two packs nominal 60.0 in 121.0 bay | 100.0 | 1.0 | 0.27 |
| pack 12.2 max under inductor (12.9 free) | 100.0 | 0.7 | 0.49 |
| pack swollen 8 % of 12.2 (12.9 free) | 0.0 | -0.28 | -0.48 |
| pin lift over tab R6 (0.25) | 100.0 | 0.25 | 0.1 |

Rows marked R5 show the old design. The two failing battery rows are limits for buying packs, not CAD errors: at most **60.0 mm wide and 11.9 mm thick when full**.

## Thinnest walls, measured on the print files

| Part | Thinnest mm | 1 % of the surface below mm | Overhang mm2 | Closed mesh |
|---|---|---|---|---|
| back_panel | 1.0 | 1.03 | 3542.0 | True |
| controls_bracket | 1.15 | 1.5 | 0.0 | True |
| docking_tab | 0.8 | 0.8 | 0.0 | True |
| front_shell | 0.8 | 0.8 | 536.0 | True |
| latch_housing | 0.8 | 0.95 | 708.0 | True |
| latch_pin | 0.85 | 0.85 | 15.0 | True |
| latch_rocker | 0.65 | 0.65 | 82.0 | True |
| midframe | 0.5 | 1.0 | 112.0 | True |
| module_back_panel | 1.09 | 1.6 | 0.0 | True |
| module_front_shell | 0.7 | 0.82 | 475.0 | True |
| orange_button_cap | 1.0 | 1.0 | 0.0 | True |
| release_button | 0.9 | 0.9 | 88.0 | True |
| scroll_roller | 5.47 | 5.47 | 0.0 | True |
| slide_switch_cap | 0.9 | 0.9 | 11.0 | True |

Midframe 0.5 mm: rings under the threaded bushings, pressed flat against the board behind them. Latch rocker 0.65 mm: steel. Front shell 0.8 mm: recess in front of the HDMI ports. Module front shell 0.7 to 0.8 mm: webs between the openings, given by the original layout.

Measured dimensions: `07_Validation/dimensional_inspection.csv`.
