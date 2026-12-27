# Window as traversable passage

The window has one meaningful state: `windowOpen`, initially false. Its Open action sets that state. No Close, Enter, or Leave verb is exposed for the window.

- From the rear of the house (the single tile north of its house tile), press **South / ArrowDown**. With the window open this crosses directly into the kitchen at floor tile 11. With it closed, the move bumps and suggests opening the window.
- From the kitchen floor at tile 11, press **North / ArrowUp** to emerge behind the house.
- Keyboard navigation and clicking the adjacent south house tile both go through the normal movement pipeline; state-aware passage detection occurs before the collision check.
- This does not change attic/living-room graph transitions.

The window itself is no longer a menu to navigate after opening: platform movement performs the traversal.