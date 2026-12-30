# Unresolved questions

These are gaps in the public record. Nothing was invented to fill them; where a part was needed to complete the assembly it is marked DESIGN or PLACEHOLDER.

| # | Question | Effect here |
|---|---|---|
| 1 | Original enclosure CAD | Not released. Soulscircuit says it will be, when units ship |
| 2 | 7-inch panel part number and drawing | Display is a PLACEHOLDER, 165 x 99 x 4.5. **Measure your panel, then edit `disp`, `open_x`, `open_y`** |
| 3 | Battery thickness, part number, current rating | 12 mm INFERRED from the 126090 class |
| 4 | Depth (Z) of every internal part | Only the 28 mm total is documented. The 2024 wireframe seems to show the HDMI ports nearer the back than the 2025 render; the 2025 position is used |
| 5 | Latch internals | Slot, tab outline and front pocket are measured. The rocker, pin, spring and pocket depth are DESIGN: no image shows the inside |
| 6 | Inside of the keyboard case | No image exists. Board, rubber mat, battery and trackball body are PLACEHOLDER; bracket, posts and screws are DESIGN. **Open your Rii donor and measure it before printing** (`rii`, `keys.py`) |
| 6a | Exact Rii model | Only "modified Rii" is stated. The key legends match the small Rii touchpad keyboards |
| 6b | How the keyboard connects | No contacts are visible on tab or slot. The black stub on the tablet's top edge in three photos is read as its USB receiver (INFERRED). The keyboard's charging opening is not visible anywhere, so none is modelled |
| 6c | Wiring of roller and trackball | Unknown. A flat cable lane is reserved, not a verified route |
| 6d | Shallow recess on the keyboard's left wall | Position measured on U1 (+-1 mm); purpose unknown |
| 7 | Battery module: charger IC, eFuse suffix, monitor IC, inductor, connector pinouts | Only part of the schematic is published. **No complete schematic or PCB is given** |
| 8 | Battery module position and mounting holes; USB-C charge opening | DESIGN |
| 9 | Display adapter board: circuit and parts | Outline and connector position ORIGINAL, circuit unknown |
| 10 | Audio module, NVMe module: position in this enclosure generation | Not visible in the interior drawing. The NVMe board with drive is 6.55 mm tall and does not fit the free depth here. Both are left out of the assembly |
| 11 | VESA hole pattern, kickstand, GPIO cover | Announced; no geometry published. Not modelled |
| 12 | Second speaker, microphone opening, 3.5 mm jack opening | Not located in this generation |
