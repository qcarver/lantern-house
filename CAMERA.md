# The Seven-by-Seven Window

Lantern House now shows **exactly 7 × 7 world tiles** at any time. This is a camera/renderer restriction, not a change to the world graph.

The `World size` field controls the underlying square world (7–20 cells on each side; default 12). The center of the viewport follows the player when possible, and the camera clamps to the world boundaries. At the edges the player moves away from the center; no nonexistent off-map cells are displayed. A world of exactly 7×7 fits the whole window and never scrolls.

The renderer maps each of 49 viewport cells to a world-space room index, so click movement, hazards, inventory, visited rooms, gold, monster behavior and compass facing continue to use the original world coordinates.

Obstacles now render the original copse-of-trees SVG at legible brightness during play, rather than showing only dim silhouettes before the world is revealed. Their collision state is unchanged.

The camera currently snaps one tile on each step. Continuous camera tweening can be added independently of the world rules later. Verify in a browser, especially travel in each cardinal direction, camera clamps at all corners, and animated motion while scrolling.
