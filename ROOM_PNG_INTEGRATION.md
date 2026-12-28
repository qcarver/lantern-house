# Room PNG integration

- New room backgrounds are the four root PNGs supplied on commit `5fd6b24`.
- Kitchen remains 67% width and height, centered against the 7×7 board; living room and attic fill the board.
- Kitchen bottle/sack are the same transparent canonical `assets/water-bottle.svg` and `assets/pepper-sack.svg` used in the percept and inventory tiles. Each overlay is present only if `game.items[id]==="kitchen"`.
- Hotspots for kitchen window, west passage, stairs, both sundries, living room door, trophy case, rug, attic stairs and grue were mapped into the 700×700 image coordinates. Hold Ctrl to inspect them.
- Moving the oriental rug toggles the living-room backdrop to `livingroom_open.png`, plays the one-time passage creak, and shows a trapdoor explanation. No subterranean navigation has been added.
- Source revision badge moved up 6px and changed from dark brown to light gold.

### Visual checklist
1. In kitchen, compare bottle and sack overlays with the table; take each one, confirm it vanishes, and compare inventory tiles.
2. Hold Ctrl in each room to identify hotspot rectangles and check that they match depicted objects.
3. In the living room, Move Rug and check whether the open-trapdoor art switches cleanly; confirm passage-creak cue.
4. Verify kitchen west doorway, window, attic steps, and attic grue encounter.
5. Confirm the hash label is legible 6px higher.

Browser layout/gameplay not available to test through this connector. Hotspot rectangles are provisional.
