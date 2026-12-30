# Heat and strength

## Heat: calculation, not a simulation

Case surface 0.0605 m2, combined heat transfer 7 to 11 W/m2K, 60 to 100 % of the surface effective, fan 0.15 to 0.7 l/s through the case. All ranges are assumptions; 200 000 random combinations.

| Case | Heat W | Case fan | Rise K, low | Rise K, middle | Rise K, high |
|---|---|---|---|---|---|
| typical | 7.8 | fan off | 13.3 | 18.2 | 25.5 |
| typical | 7.8 | fan | 6.2 | 8.4 | 12.9 |
| stress | 14.7 | fan off | 25.0 | 34.2 | 47.9 |
| stress | 14.7 | fan | 11.7 | 15.8 | 24.3 |
| worst | 24.2 | fan off | 41.2 | 56.4 | 79.0 |
| worst | 24.2 | fan | 19.3 | 26.1 | 40.0 |

At a 30 C room and full Pi load with the fan running, the air around the packs reaches about 42 to 54 C. One pack listing allows 50 C. Charging should stop well below that. With the fan stopped the same load is **not acceptable**.

Do before release: temperature sensor on a pack, throttle or shutdown at 45 C pack temperature (E), and never charge at full load until measured.

## Strength: finite-element simulation of the docking tab

CalculiX 2.21, second-order elements, PETG 2000 MPa, clamped at the three posts. Load: 10 N pressed on the far edge of the keyboard, 62 mm from the tablet. The solver was first checked on a simple beam: 2.1 % from theory in deflection.

| Mesh mm | Nodes | Deflection mm | Stress 99.5 % MPa | Highest stress MPa |
|---|---|---|---|---|
| 1.6 | 16300 | 1.602 | 12.7 | 18.7 |
| 1.0 | 44307 | 1.539 | 12.7 | 19.8 |
| 0.7 | 114021 | 1.556 | 13.0 | 22.5 |
| 0.5 | 262508 | 1.554 | 13.1 | 23.3 |

Before the ramp was added the highest value climbed from 20.7 to 32.3 MPa with finer meshes. The clamp edge is left out because a rigid clamp gives an artificial peak there. The support by the slot walls is ignored, so the real tab should bend less.

PETG is usually quoted near 45 MPa along the layers, and much less across them. **Print the tab flat, 100 % infill.** Do not lift the tablet by the keyboard.

## Strength: hand calculations

| Point | Result |
|---|---|
| Pull-out of a 4 mm insert, 15 MPa shear (E) | about 750 N in theory; real prints reach less, but the load here is small |
| Pin against pocket wall at 50 N pull | 8.7 MPa |
| Pin against latch floor at 50 N pull | 11.4 MPa |
| PETG shell against aluminium panel, 40 K warmer | 0.26 mm over 175 mm, so 0.13 mm at each end; the screw holes leave 0.15 mm. Just enough; slot two holes if printing in another plastic |

Drop, creep, layer adhesion and vibration were **not** tested.
