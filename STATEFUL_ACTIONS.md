# Stateful percept actions and the first kitchen region

The half-open window is now a stateful object. **Hover/focus** remains the universal Examine interaction: the original percept glyph provides the short descriptive rollover without spending an action slot. When the window is ajar, its action menu offers **Open**. When open, it offers **Enter** and **Close** outside; **Leave** and **Close** from inside. Actions are derived from current world state, not queued as arbitrary follow-on buttons.

Entering switches from the Wumpus grounds to a separate, basic 7×7 kitchen region. It retains the same renderer and facing controls, with solid kitchen walls and an exit through the window. The outside Wumpus map, visited tiles, monster, gold and scoring are preserved when returning.

Two objects appear in kitchen Percepts: **pepper-scented sack** and **bottle**. Each uses a small original SVG glyph and **Take**. Taking transfers its location to the inventory; inventory items expose **Drop**, transferring the item back to the current region. This same transfer rule is suitable for future objects. **Give** is reserved in the action dictionary; no Give action appears without a recipient.

Action glyphs are small project-owned Unicode placeholders so no unreviewed third-party art is distributed. The icon vocabulary maps separate semantics to visuals; later the glyphs can be replaced by CC0 Kenney icons or commissioned art without changing effects.

This is a playable demonstration, **not a complete Zork engine or canonical Zork room model**. It does not yet model sack contents, bottle filling, inventory weight, NPC recipients, detailed kitchen hotspots or save games. The kitchen is a simplified separate region. Browser testing is recommended for navigation, scene transitions and inventory.
