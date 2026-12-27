# Lantern House — control cleanup tranche

Completed:
- Title and heading are now **Lantern House**.
- The old Values/configuration form has been reduced to **Restart**, retaining its submit handler.
- **Test Sound ♪** and its audio-status indicator sit beside Restart.
- The arcade, Ready Bow, Action, and compass HUD panels have been removed.
- Arrow-key movement, click-to-move, and the named noun/action menus remain.
- Keyboard bow/shoot/grab/climb shortcuts were retired with the visible buttons; facing 1–4 and WASD/B remain.

**Important transitional state:** procedural Wumpus world generation and some legacy combat state/helpers still exist behind programmatic fixed defaults; they are explicitly not yet pruned. This tranche does **not** implement the fixed west-of-house map, mailbox, or parchment reader. The unified Things grid and kitchen example are preserved.

No browser playtest has been completed.
The obsolete seed-input listener and its UI-specific seed-picking helpers were removed after a startup check found that the input no longer existed. The internal hashing and seeded RNG remain until world generation itself is replaced.
