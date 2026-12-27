# Board percept placement and house correction

- The house is drawn once over its blocked 3×3 footprint; individual house squares are not copies of the house sprite or copse.
- Perceived nouns occupy half-tile blue overlays atop board grid crosshairs near the player. They have a southeast offset drop shadow. Tile artwork stays fully opaque.
- Positioning preference NW, SW, NE, SE, with expanding radius. Avoid the player tile, the percept's source cell, mailbox, window, house, and placed percept/shadow footprints. A perimeter fallback prevents loss of UI when overcrowded.
- Inventory and inert nouns stay in the sidebar, their own rows as before. The same noun/action renderer powers both sidebar and board.
- Mailbox holds two individually readable/takeable documents: a newly authored adventure leaflet (an homage, **not** copied from Zork) and README.md.
- Current webpage still requires visual browser testing of board overlays and responsive behavior.
