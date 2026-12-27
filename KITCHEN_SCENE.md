# Kitchen scene proof of concept

A self-contained pixel/vector kitchen scene lives in `assets/kitchen-scene.svg`. It echoes the generated reference image's palette and composition: stove, wall shelving, window, staircase, central table, bottle, pepper sack, rug, storage, and entrance. It is an **SVG adaptation**, not the original generated PNG.

The existing 7×7 grid, hero, collision, kitchen window state, and Take/Drop actions remain the source of truth. Kitchen hotspots are independent normalized rectangular metadata mapping to `PERCEPT_CATALOG` noun IDs. Holding Ctrl momentarily outlines active hotspots; touch users can toggle Reveal. Click a hotspot to open the existing one-shot action menu. After taking an item, its hotspot disappears; the item appears in inventory. A closed/open kitchen window keeps its prior action rules.

This intentionally experimental implementation does not replace outdoor rendering. Explore future geometry (polygons, conditional scenery, hotspot debug labels) after playtest.
