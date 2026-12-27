# Fixed grounds, mailbox, and contextual continuation

The outdoor play area is now an authored 13×13 world, with the player starting at the center of the initial 7×7 viewport. One tile east lies a mailbox; the white house is to its east. An irregular forest contour blocks wandering outside the local region, using the existing collision and copse art. The old random generator remains removed from the entry path.

The mailbox is a stateful container: Open reveals the README. Read displays a scrollable parchment-style overlay with a fixed × close control. Take moves the README to inventory; Drop returns it to the current region. All document copy is original and does not reproduce Zork text. Multiple document sections are represented as document data; later letters can be added easily.

Action menus now persist across state updates (Open -> Enter or Open -> Read/Take) instead of vanishing automatically. The same noun is re-rendered with state-derived verbs, preserving the existing sideways-T vocabulary. A region transition naturally hides the old menu.

The score/treasure inert glyphs remain unchanged. Legacy helper functions and audio remain in the monolith temporarily but do not affect the authored opening world. Browser playtest is needed for map composition, menu continuation, and reader positioning.
