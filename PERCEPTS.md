# Percepts are things

A percept is a data object with `id`, `label`, optional image or glyph, `flavor`, and a visibility predicate. The Percepts panel renders a wrapping sequence of equal-sized tiles using one universal component, with concise flavor text on hover or keyboard focus. The Wumpus environmental cues have been ported to the same rendering contract; their underlying hazard logic is unchanged.

**First demonstration:** The square immediately east of the starting White House square is a named placeholder location, **Behind House**. It is reserved from generated hazards so it can be reached on every seed. When standing there, a half-open kitchen window appears in Percepts with the rollover text: “A kitchen window stands slightly ajar, offering a glimpse inside.” No actions or transitions are attached.

This prototype positioning is not Zork's canonical topology; later a proper region map should own these locations and object definitions. The window art is an original SVG.

To test, pull main, start a game, press Right Arrow once to walk east from the entrance, then hover or focus the Window tile. Move away and it disappears. Other percepts may coexist beside it.
