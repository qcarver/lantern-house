# Wumpus navigation and copse update

- Obstacles now look like small **copses of trees**. They retain the original blocked-cell rules, discovery behavior and collision.
- Arrow keys **move one square** in their cardinal direction (north/east/south/west), without requiring a prior turn or charging a separate turn action. The hero faces the direction travelled.
- Clicking an adjacent accessible square uses the same direct movement.
- The **Back** button (keyboard `B`) steps into the square behind the hero, **without turning**. The hero keeps their facing.
- A/D and the existing round left/right controls still rotate in place; W moves forward.
- The N/E/S/W compass buttons and 1–4 keys still change facing without movement, useful for aiming arrows.

Like classic Zork, compass movement is about travel rather than a dedicated facing mechanic. Unlike Zork, Lantern House retains facing for arrow aiming and sprite direction.

Existing pitfalls, monsters, gold and scoring are unchanged. The copse SVG is original project artwork, not a third-party asset. Browser smoke testing remains recommended.
