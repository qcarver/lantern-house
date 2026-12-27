# First playable Lantern House

Open [index.html](index.html) from the repository root. No compiler, network or application server is needed. For GitHub Pages, serve the root of the `main` branch.

This is an adapted snapshot of [qcarver/wumpus, feature/white-house-nesw](https://github.com/qcarver/wumpus/tree/feature/white-house-nesw). It retains the cave generator, pits, Wumpus monster, arrow shooting, gold, map, scores and action rules. The grid and directions are orthogonal NESW.

Controls: N/E/S/W compass buttons face without movement; keyboard 1/2/3/4 do the same. Existing rotate, move, click-to-adjacent, pickup, shoot, climb and restart controls remain.

The original source sheets and sound files had unclear third-party redistribution provenance, so no binaries were copied. Instead the presentation uses original project SVG stand-ins. Sound cues have been stubbed silently until approved CC0 sounds are selected.

The original hero prototype sheet has 4 cardinal directions and 4 frames each. The later plan is a standardized, replaceable tilesheet / animation atlas import contract, using verified Kenney CC0 art. **Kenney artwork is not bundled yet.**

Manual smoke tests to perform on a live browser: new cave, compass facing, rotate, walking and walls, shooting, pits, monster, gold pickup, climb. This import has not been browser-tested.
