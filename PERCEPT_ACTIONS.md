# Percept interaction: the rotated T

Percepts remain first-class data objects with a glyph, label, flavor and visibility predicate. When a percept first appears, its tile flashes three times and plays the short `percept` soundboard cue (subject to browser audio permission). Re-renders in the same location do not retrigger the cue; leaving and returning does.

Selecting a percept opens a vertical three-slot action menu **directly to its right**. The noun is the leftward projection of a rotated T; the actions are a warm yellow/orange/red column. Click again, click outside, or press Escape to dismiss it.

Each percept may define `actions: [{id,glyph,label,run(game,percept)}]`. Menus always contain at least three slots, and unfilled slots display a stylized **∅ / N/A** glyph. A percept without actions displays three empty slots. The component does not hardcode window behaviors.

The half-open kitchen window has a working **Examine** action, displaying its short description in the game's message panel. There is deliberately **no Enter action yet**, since the kitchen region transition hasn't been implemented. Future actions can be added to the percept definition.

The former **Behind House** text overlay on the map has been removed; arrival flavor and the window percept are the discovery cues. Browser smoke-test is still needed, particularly menu placement and triple blink.
