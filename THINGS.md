# A single Things grid (visual experiment)

One unlabeled frame contains all nouns, rendered with the **same component**, in this order:

1. Perceived nouns: pale blue.
2. Carried nouns: manila/yellow.
3. Inert nouns: muted control gray, never dimming the actual icon.

All tiles are the same 68×70 px size and wrap naturally; there are no forced category row breaks. The icon color stays intact. Inert nouns (currently Score and Gold) reuse the same model, with numeric value badges and no action menu. For clarity during this experiment the score trophy and gold counter are read-only derived UI nouns, **not transferable inventory**. They are not item definitions in the underlying world yet.

The category is a property of the *view placement*, not the thing's identity: a sack uses the same noun whether perceived in the kitchen or carried in inventory. Perceived noun arrival blips and triple blink remain. Examinations remain hover/focus; verbs still occupy a sideways-T menu for actionable nouns only.

The old Expedition panel has been visually consolidated; Wumpus-only HUD bindings remain hidden until the separately agreed Wumpus pruning removes their dependencies. Old arcade and procedural features are not yet removed as part of this UI-only experiment.

Implementation notes: one `#things` flex-wrap grid, `renderPerceptObject(item,newlySeen,category)`, and stateless badge derivation. Recheck menu overlaps at narrow widths in a real browser.

# Things categories: independent flow rows

Perceived nouns, carried nouns, and inert/muted nouns now each start on a fresh visual line. Within each category, tile-sized glyphs wrap into additional lines when necessary. Entirely empty categories take up **no vertical space**: when no percepts are visible, inventory starts the panel if populated; otherwise the inert glyphs start it. No headings or placeholder boxes were added. Existing distinct pale-blue, manila-yellow, and muted-gray tile backgrounds are unchanged, and icons remain fully colored. The noun renderer and menu behavior are shared across the three categories.
