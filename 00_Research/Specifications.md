# Specifications: every model parameter with its evidence

Generated from `01_CAD/src/params.py`, the single source of truth. Frame: X right (seen from the front), Y up, Z toward the viewer, origin at the lower-left rear corner. Units mm.

| Status | Meaning |
|---|---|
| ORIGINAL | read from an original Soulscircuit or Raspberry Pi file |
| DOCUMENTED | stated in text by Soulscircuit |
| MEASURED | measured on an original render, drawing or photo (typically +-0.5 to 1 mm) |
| ESTIMATED | read from a photo with low accuracy |
| INFERRED | deduced from original evidence; may be wrong |
| DESIGN | chosen by this reconstruction. **Not original** |
| PLACEHOLDER | stands in for a part whose data was never published |

| Parameter | Value | Status | Evidence | Note |
|---|---|---|---|---|
| `W` | 175 | DOCUMENTED | S1 | campaign spec 175 x 125 x 28 |
| `H` | 125 | DOCUMENTED | S1 |  |
| `D` | 28 | DOCUMENTED | S1 |  |
| `split_z` | 7.2 | MEASURED | U1 | split line: keyboard 7.4 (5 readings 7.1-7.6), tablet 6.8 +-0.7; one value used for both |
| `R` | 5 | MEASURED | V1,V3 | plan corner radius, +-1 |
| `edge_r` | 2 | MEASURED | V3 | front edge round |
| `wall` | 2 | DESIGN | - | limited to 2.0 by battery B lower edge at Y 2.2 (V1) |
| `face` | 2 | DESIGN | - |  |
| `open_x` | 6.5, 168.8 | MEASURED | V2,V3,V6 | display opening |
| `open_y` | 20.9, 117 | MEASURED | V2,V3,V6 |  |
| `open_r` | 3 | MEASURED | V6 |  |
| `disp` | 165, 99.8, 4.5 | PLACEHOLDER | D1 | height raised from 99.0: common ILI9881C 7-inch panels are 99.75 high; 7in 1280x800 DSI panel; part number and drawing never published |
| `lip` | 1.6 | DESIGN | - | face thickness in front of the glass |
| `foam` | 0.4 | DESIGN | - | foam tape display/midframe |
| `vent_x` | 23.41, 27.33, 31.25, 35.17, 39.09, 43.01, 46.93, 50.85 | ORIGINAL | V1 | slot centres |
| `vent_w` | 1.85 | ORIGINAL | V1 |  |
| `vent_top` | 13.3 | MEASURED | V1,V3 |  |
| `vent_z` | 11 | MEASURED | V2 | lower end on the bottom wall |
| `btn_x` | 74.4, 99.8 | MEASURED | V2,V3 | release button |
| `btn_h` | 12.5 | MEASURED | V3 |  |
| `btn_skirt_z` | 24.3 | MEASURED | V2 |  |
| `btn_clr` | 0.25 | ORIGINAL | V4 | "0.250 mm" on the original CAD, read as the button clearance (assignment INFERRED) |
| `sw_x` | 126.6, 144 | MEASURED | V3 | grey slider pocket: gap is on the left in one photo, on the right in another -> slide switch INFERRED |
| `sw_y` | 4, 12.5 | MEASURED | V3 |  |
| `sw_cap` | 15.2 | MEASURED | V2,V3 |  |
| `ob_x` | 147.6, 158.5 | MEASURED | V3 | small orange button |
| `ob_y` | 4.2, 12.4 | MEASURED | V3 |  |
| `chin_screw` | 7.6, 9; 167.4, 9 | MEASURED | V1,V2,V3 | black socket screws in the face |
| `slot_x` | 61.5, 113.5 | MEASURED | V2 | centre 87.5 = mid body |
| `slot_z` | 17.5, 20.9 | MEASURED | V2,U1 | V2 gives 17.2-20.3, U1 gives 17.7-21.2 |
| `tab_clr_x` | 0.4 | ORIGINAL | V4 | "0.400 mm" on the original CAD (assignment INFERRED) |
| `tab_t` | 2.9 | INFERRED | U1,V4 | pads: slot 3.4 minus 2 x 0.25 |
| `tab_len` | 11.8 | MEASURED | U1 | protrusion of the two pads = docking travel, +-0.7 (R4 had 8.0) |
| `pad_l` | 0, 0.262 | MEASURED | U1 | left thick pad, fraction of tab width |
| `pad_r` | 0.728, 1 | MEASURED | U1 | right thick pad (with pocket) |
| `web_short` | 0.9 | MEASURED | U1 | middle part is shorter by this, +-0.4 |
| `web_step` | 1.4 | DESIGN | U1 | middle part is visibly thinner; amount not measurable |
| `pin_x` | 108 | MEASURED | U1,V1 | pocket centre: U1 108.7, mirrored V1 feature 107.4 |
| `pin_y` | 8 | MEASURED | U1,V1 | U1 7.5, V1 8.64 (R4 had 4.6) |
| `hole_d` | 5 | MEASURED | U1 | blind pocket in the FRONT face of the tab, 4.7-5.5 |
| `pocket` | 1.6 | DESIGN | - | pocket depth: blind floor visible, depth unknown |
| `pin_d` | 4.4 | DESIGN | - | 0.3 radial play for printing tolerance |
| `pin_engage` | 1.3 | DESIGN | - |  |
| `pin_lift` | 1.55 | DESIGN | - |  |
| `pivot_x` | 101.5 | DESIGN | - | rocker pivot |
| `press_x` | 94 | DESIGN | - | button fork on the rocker |
| `block` | 59.6, 115.4, 2.3, 18 | ORIGINAL | V1 | left edge, lower and upper edge from the drawing; right edge mirrored |
| `battA` | 75, 164.8, 62.8, 122.8 | ORIGINAL | V1 | 8000mAh 29.6Wh |
| `battB` | 75, 164.8, 2.3, 62.3 | ORIGINAL | V1 |  |
| `batt_t` | 12 | INFERRED | B9 | 126090 class; thickness is not visible |
| `batt_z` | 1.9 | DESIGN | - |  |
| `pi_x0` | 4 | ORIGINAL | V1 | Pi 5 HDMI edge |
| `pi_y0` | 32.6 | ORIGINAL | V1 | Pi 5 microSD edge |
| `pi_z` | 16.2 | INFERRED | V1,V7,V8 | component side to the rear, USB shells visible through the back panel |
| `adapter` | 4, 73.9, 30.9, 117 | ORIGINAL | V1 | board behind the Pi with 40-pin panel FPC; outline only |
| `fan` | 24.8, 49.8, 2.7, 9.7 | ORIGINAL | V1 | 25 x 25 x 7 axial fan on edge in slide-in rails (R1-R3 called it a speaker) |
| `fpc_win` | 60.5, 73.5, 44.7, 67.4 | ORIGINAL | V1 |  |
| `blocks` | 165.9, 172.3, 86.3, 103.8; 165.9, 172.3, 25.9, 43.8 | ORIGINAL | V1 | right-hand screw blocks |
| `rim_notch` | 95.1, 101.3; 22.8, 29.1 | ORIGINAL | V1,V2 | lugs of the back panel, visible in photos |
| `bp_screws` | 7.5, 36.1; 7.5, 94.1; 169.1, 95.1; 169.1, 34.9 | ORIGINAL | V1 | cap-screw heads at two Pi holes and two blocks; fitted to the Pi hole pattern |
| `grille_y` | 55.43, 58.5, 61.63, 64.77 | ORIGINAL | V1 | right wall |
| `grille_z` | 8, 15.5 | MEASURED | V2 |  |
| `top_notch` | 5.8, 59.4 | ORIGINAL | V1 |  |
| `top_ribs` | 23.4, 25.9; 41.3, 43.8 | ORIGINAL | V1 |  |
| `cutout` | 116.6, 24.9; 27, 24.9; 20, 4.4; 20, -1; 116.6, -1 | ORIGINAL | V1 | midframe cut-out round fan + latch; right end DESIGN |
| `skin` | 1.8 | DESIGN | - |  |
| `bp_mat` | CNC aluminium | DOCUMENTED | S20 |  |
| `groove_x` | 77.3, 157.6 | MEASURED | V7 | from the Pilet 5 panel, which shares footprint and internals |
| `groove_n` | 14 | MEASURED | V7 |  |
| `bp_grille` | 18.7, 45.1, 41.8, 67.6 | MEASURED | V7 | 14 slots |
| `gpio_slot` | 50.6, 60.6, 37.8, 89.8 | INFERRED | V1,V7 | over the Pi header |
| `bm` | 104.5, 47.8 | MEASURED | V10 | battery module PCB; scaled by the 50 mm KiCad sheet zones |
| `bm_pos` | 117, 17.6 | DESIGN | - | position in the Pilet 7 is not published |
| `bm_usbc` | 5.8 | MEASURED | V10 | USB-C centre from the long edge |
| `m_h` | 62 | MEASURED | V11 | keyboard case height, +-0.3 |
| `m_gap` | 0.15 | DESIGN | - |  |
| `m_d` | 28 | MEASURED | V12,U1 | face flush with the tablet; base reads -0.3 to +0.6 |
| `cap_top` | 28.9 | ESTIMATED | V12,V14 | caps stand slightly proud, about 1 mm |
| `strip` | -50, -9.6, 17, 22.5 | MEASURED | U1 | long shallow recess on the left wall, +-1; purpose unknown |
| `rii` | 145.2, 54, 1 | PLACEHOLDER | S28,K1 | board of the modified Rii mini keyboard; retail body is 151 x 59 x 12.5 |
| `roller_d` | 14 | ESTIMATED | V12 | largest roller that turns inside the measured 13.4 mm opening; orange scroll roller; length and opening MEASURED on V11 |
| `receiver_x` | 33.1 | INFERRED | V11,V13,V15 | black USB stub on the top edge in every photo with this keyboard |

Count: 35 MEASURED, 19 ORIGINAL, 15 DESIGN, 5 INFERRED, 4 DOCUMENTED, 2 PLACEHOLDER, 2 ESTIMATED.
