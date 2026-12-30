# Tests that need real parts

Do them in this order. Stop at the first failure.

## Mechanical

| # | Test | Pass if |
|---|---|---|
| M1 | Print docking tab, latch housing and the lower 35 mm of the front shell; fit pin, rocker, spring | Tab slides in and out 50 times without force; locks each time |
| M2 | Screw one insert into a test post | No crack; M2.5 screw holds firmly |
| M3 | Print 10 key openings, fit donor keys | No key sticks |
| M4 | Put your display in the pocket | 0.3 mm room on all sides, picture fully visible |
| M5 | Complete print, dry assembly without electronics | All steps of the assembly guide work |
| M6 | Press 10 N on the keyboard edge, 100 times | No crack, less than 2 mm bend |
| M7 | Lay two dummy blocks 60 x 90 x 11.9 mm in the battery bay | Back panel closes without pressure |

## Electrical, always with a current-limited bench supply first

| # | Test | Pass if |
|---|---|---|
| E1 | Battery board alone, supply 3.7 V, limit 0.5 A | No short, output 5.0 to 5.25 V |
| E2 | Supply 4.2 V down to 3.0 V, electronic load 0.5 A | Output stays 5.0 to 5.25 V |
| E3 | Load steps 0.5 to 3 A | Dips stay above 4.8 V |
| E4 | 5 A for 30 minutes at 3.7 V and 3.3 V | Above 4.9 V at the Pi, no part above 85 C |
| E5 | Over-current, short circuit, over-discharge | Protection switches off and recovers safely |
| E6 | Charging: voltage and current of each pack | Ends at 4.20 V +-0.05 V, current within the pack's datasheet |
| E7 | First start of the Pi from the battery board, no packs in the case | `get_throttled` = 0x0 |

## System

| # | Test | Pass if |
|---|---|---|
| S1 | Full CPU load 1 h, closed case, 25 C room | Pi below 80 C, packs below 45 C |
| S2 | Same with the case fan blocked | Device throttles or switches off by itself |
| S3 | Run down the battery | Clean shutdown before the converter stops |
| S4 | Wi-Fi and keyboard radio with the aluminium panel on | Same rooms as without the panel |

**Lithium packs:** protected cells only, never pierce, clamp or solder on them, same voltage before connecting in parallel, test outdoors or on a fireproof base, never leave alone while charging.
