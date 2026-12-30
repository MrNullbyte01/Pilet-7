# Wiring harness

Only the first column is known from original files. Plugs and lengths are recommendations (E). Pin numbers on unpublished boards are **BLOCKED**.

| From | To | Wires | Wire | Plug | Status |
|---|---|---|---|---|---|
| Battery A | Battery board | + and - | AWG 20, about 90 mm | rated 8 A or more, polarised | ESTIMATED |
| Battery B | Battery board | + and - | AWG 20, about 120 mm | as above | ESTIMATED |
| Battery board | Pi 5, 5 V and GND | 2 x 5 V, 2 x GND | AWG 20, about 120 mm | entry point on the Pi not published | BLOCKED |
| Pi 5 DSI | Display adapter | 22-pin flat cable | 0.5 mm pitch | position on the adapter unknown | BLOCKED |
| Display | Display adapter | 40-pin flat cable of the panel | - | through the window in midframe and adapter | ESTIMATED |
| Case fan | driver, not published | 5 V, GND, (PWM) | AWG 26 | - | BLOCKED |
| Active Cooler | Pi 5 fan header | 4 | fitted | JST-SH 4-pin | documented |
| Chin buttons | not published | 3 to 4 | AWG 28 | - | BLOCKED |
| Speakers | audio board | 2 x 2 | AWG 28 | - | BLOCKED |
| USB receiver | Pi 5 USB port | plugged in | - | USB-A | ESTIMATED |
| Roller, trackball | Rii board | unknown | flat cable | - | BLOCKED |

Space for the battery leads, 5 V line and both flat cables is reserved in the CAD (`cable_lanes`) and free of collisions. Keep leads away from screw tips and the fan. Cover every pack edge near metal with polyimide tape.
