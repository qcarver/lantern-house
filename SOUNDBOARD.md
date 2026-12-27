# Replaceable Soundboard

All existing Wumpus sound events now play via `soundboard.js`, which returns ordinary HTMLAudioElement objects. Cues are routed by semantic name, and the source can be replaced independently of the game code:

```js
window.LanternSoundboard.sources.gold = "audio/my-cleared-gold.ogg";
```

Add that assignment in an inline script **after** loading `soundboard.js` but **before** the game's inline script, or configure the `sources` object directly in `soundboard.js`. All files must be local relative URLs for offline `file://` use.

Until you commission or license recordings, the default soundboard synthesizes small, deterministic, original WAV effects in the browser. No third-party Wumpus sound files are redistributed. Audio still obeys browser gesture/autoplay policies.

The cues are: gold, dead, fall, bump, start, willhelm, warble-C, fart, taunt1, taunt2, miss, miss1, roar, map, exit, flies, bow, arrow.

# Movement

Game state transitions immediately as before, but the displayed actor begins at the *departure cell* and walks toward the destination for 850ms, cycling through four frames for the selected NESW direction. Destination square overflow is visible during travel, so the character is not clipped at its tile boundary. Idle remains static. The original monster/pit/score mechanics are unchanged.

No live browser test has yet been run; smoke-test walking to all four directions, hazards and sound volume fades.
