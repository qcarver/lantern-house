# Sound diagnostics

The root game provides a **Test Sound ♪** button and a status readout. Pressing it is an explicit browser user gesture; if audio is blocked or invalid, the readout displays the error and the browser console records it.

Ordinary movement now triggers a short footsteps sound, mapped through the same `soundboard.js` cue registry as the other Wumpus events. The audio pack remains original synthesized WAV placeholders.

To replace any cue with properly licensed recordings, set `LanternSoundboard.sources.step = "audio/footstep.ogg"` (or another cue name) before the game script initializes. The `test` cue is reserved for diagnostics.

This is not yet live-browser verified. If **Test Sound ♪** reports successful playback but is inaudible, inspect site tab mute, browser output device and system volume; if it shows an error, its name identifies the next fix.
