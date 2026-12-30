# Assembly

See `images/09_exploded_tablet.png`, `images/06_exploded_keyboard.png` and drawing sheets 5, 6 and 7.

> **Battery safety.** Use protected packs rated for at least 5 A each, with a datasheet. Common 126090 packs are rated near 1.6 A, which is too low for a Pi 5. Bring both packs to the same voltage before connecting them in parallel. Never let a screw tip face a pack. Do the first power-up from a current-limited supply, without batteries.

## Tablet

1. Heat-set 2 M2.5x4 inserts in the front shell (latch bosses). In the midframe set 2 M2.5x4 (chin) and 2 M2.5x5 (right-hand blocks). Press the 8 flanged bushings into the midframe from the display side.
2. Front shell face down. Drop in the slide-switch cap and orange button. Fix the chin board with 2 M2x4 screws.
3. Latch, shell face down: put the release button in its opening. Slide the rocker into the button hook from the right, axle in the two shell grooves. Slide the pin onto the rocker tines from the right. Put the spring on the button lug. Lower the latch housing over everything and fix it with 2 M2.5x8 screws. **Test the latch with the docking tab now.**
4. Slide the 25 mm fan into its rails, blowing toward the vents.
5. Lay the display in its pocket. Apply the 0.4 mm foam frame.
6. Lay the adapter board in the midframe pocket and pass the panel FPC through the window.
7. Hook the two midframe tongues into the top wall, then lower the midframe and push it up 1 mm so the tongues sit in the wall. Fit the 2 black M2.5x10 screws from the front.
8. Fix the battery module board with 4 M2.5x3 screws. Fit the speaker behind the grille.
9. Mount the Pi 5 with its cooler, components toward the rear: 2 M2.5x5 screws on the GPIO side. Put the 2 spacers on the micro-HDMI side.
10. Connect the DSI cable, fan and audio. Keep cables in the channel between the Pi and the packs (X 60 to 75).
11. Fix both packs with foam tape to the back panel. Leave at least 0.5 mm for swelling. Connect them last.
12. Hook the back panel lugs into the two right-hand notches and close it: 2 M2.5x20 through the spacers, 2 M2.5x6 on the right.

## Keyboard module

Donor: a small Rii keyboard with touchpad. **Measure its board, key heights and battery first**, then adjust `rii`, `cap_top` and `keys.py`.

1. Set 6 M2.5 inserts in the shell (4 corners, 2 for the bracket). Glue 3 M2.5 nuts into the pockets of the docking tab.
2. Shell face down: put in the donor's rubber keys, D-pad and side keys, then the touchpad and the board.
3. Place the trackball. Put the roller on its 3 mm shaft into the bracket and fix the bracket with 2 M2.5x8 screws.
4. Wire roller and trackball to the board. The original wiring is not known.
5. Lay the docking tab inside, nuts and pocket facing the keys, and push it out through the slot of the shell.
6. Tape the donor battery to the board. Put on the back panel; its three posts now touch the tab.
7. From the rear: 3 countersunk M2.5x20 screws into the tab nuts, then 4 M2.5x25 screws in the corners.

## Closing and opening

- **Close (dock):** push the keyboard 11.8 mm straight into the slot. Bevels on tab and pin lift the pin, which drops into the pocket.
- **Open (detach):** press the orange button about 1.6 mm and pull the keyboard straight out.
