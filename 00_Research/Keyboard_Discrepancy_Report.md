# Keyboard: what was wrong in R4 and what replaced it

## Cause

R4 joined two different design stages. The tablet came from photos of the real prototype (2024 to early 2025). The keyboard came from a computer render of May 2025. That keyboard/gamepad module appears on no photographed Pilet 7. All photos and both official videos reviewed (V2, V11 to V16, U1) show another unit, which Soulscircuit calls a modified Rii (S28).

## Differences

| Item | R4 | R5 and R6 | Evidence |
|---|---|---|---|
| Keyboard | 83 keys in two halves, wheel, window | 66 keys in one block, touchpad 33.7 mm, D-pad with two side keys, orange roller, trackball | V11, V12, V14, U1 |
| Position | below the tablet, same width, face flush | unchanged, confirmed | V11 |
| Orientation | landscape, keys facing the same way as the screen | unchanged, confirmed | V11, V12 |
| Outline | 175 x 76.6 | **175 x 62.0** (+-0.3) | V11 |
| Thickness | 28 | 28, confirmed (reads -0.3 to +0.6) | V12, U1 |
| Key pitch / cap | 10.0 x 9.0 / 8.4 x 7.9 | **8.79 x 8.50 / 7.67 x 7.30** | V11 |
| Case split from the rear | 5.5 | **7.2** (keyboard reads 7.1 to 7.6, tablet 6.8) | U1 |
| Front edge | four grooves | plain wall | V12, U1 |
| Left wall | plain | long shallow recess | U1 |
| Slot | 52 x 3.2 at Z 17.6 to 20.8 | 52 x 3.4 at Z 17.5 to 20.9 | V2, U1 |
| Travel | 8.0 | **11.8** (+-0.7) | U1 |
| Tab | flat, deep recess, through-hole | two thick pads, thin middle only 0.9 shorter, **blind pocket in the front face** | U1 |
| Pocket centre from the docking edge | 4.6 | **8.0** (U1 7.5, V1 8.6) | U1, V1 |
| Latch | spring plate behind the tab, pin from the rear | rocker in front of the tab, pin from the button side | follows from the front pocket; parts are DESIGN |
| Inner support | posts for a custom PCB | posts and ribs for a Rii board, bracket for roller and trackball | DESIGN |

## No sliding mechanism was found

Your request mentions sliding, retracting and opening. No reviewed photo or video shows the keyboard retracting into the tablet or folding. The only motion with evidence is straight docking: tab into slot, release with the orange button. A drawer was therefore **not** added. End stop: keyboard case against the tablet wall.

## How the sizes were measured

1. The camera of V11 was solved from the tablet (175 x 125 mm, documented), its two screws and corners: residual 0.95 pixel.
2. Independent scale check: the cutting mat in the same photo reads 10.0 mm per square.
3. Keys, touchpad, buttons and outline were then read on V11 and compared with V12, V14 and U1.
4. Heights and the docking tab were read on U1, where the keyboard lies detached.

Scripts: `measurement/`. Overlays: `../06_Documentation/images/cmp_*.png`.
