# Aboveground house atlas

Living Room at (0,1) is west of Kitchen at (1,1); Attic at (1,0) lies north of Kitchen. No subterranean rooms. Each room has an independent 7×7 collision map and remembered player position. Room connections are implemented as directional crossings at threshold cells and as clickable doorway/stair nouns. All rooms use the same stateful inventory and verb engine.

Exterior cottage is a single tile. Exterior percepts now cluster on grid crosses near the hero's head, NE first, rather than searching far from the action. Kitchen scene is scaled to 67% width and height, with hotspot coordinates transformed to match the artwork. Living Room and Attic SVGs are new provisional scenery. Press Ctrl (or Reveal) to identify available indoor hotspots.

Browser visual and interaction tests are still required.