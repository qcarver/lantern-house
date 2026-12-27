# Lantern House

*Two brothers, an empty room, a box of parts, and no particularly good reason to stop at one door.*

We're going to make a cool room. Put a floor in it. Hang a lantern. Find out what's behind the door. And, inevitably, discover we need a hallway, a monster, and perhaps a slightly better way to carry gold.

**We write as we play.** Not a hundred rooms on a whiteboard before the first turn. We make the next bit of the world because we walked there, looked around, and wanted to see what happened.

This is an open-ended graphical adventure experiment descended from [Wumpus](https://github.com/qcarver/wumpus), interested in the wit and persistence of classic interactive fiction, but aiming for a more approachable NESW world.

## Our house rules

1. **Play first.** Each session should leave behind a playable increment, a new question, or both.
2. **The game state wins.** The room graph, inventory, hazards, actions and puzzles belong to the engine; a tile drawing is only their representation.
3. **Facing is not moving.** North, East, South and West are true compass headings. The player may turn to face any of them without entering a new room.
4. **A tilesheet is a tilesheet.** Gameplay uses semantic tile IDs, never artist-specific pixel coordinates. An adapter maps an art pack into our runtime atlas and tile metadata.
5. **A character is an animation contract.** Actors expose NESW idle, walk, attack and death states, with per-direction frames and timing. A placeholder can fall back to an idle frame until an artist supplies a full set.
6. **Keep the doors interchangeable.** The first environment packs may come from Kenney. They are reference implementations, not a permanent artistic dependency; a future commission or differently licensed pack must fit the same contract.
7. **Don't rewrite what already works.** We can keep Wumpus pits, Wumpuses, arrows, gold and scoring while upgrading its look and feel. Later adventures can replace the world without breaking the renderer.
8. **Everything should build from first principles.** Pinned artwork, deterministic processing, checksums, local builds and static hosting. Where an upstream requires a human login, it cannot be a required dependency.
9. **License provenance matters.** No borrowed sprite sheet gets to ride into a commit or deployment merely because it was easy to download.

## The first room

Our immediate target is the existing Wumpus rules in a pleasant, square, north-up world. Start with a little white house, grass and paths. Add an NESW hero sprite sheet. Preserve the hazards, gold, movement consequences, and other playable mechanics as far as practical.

The current Wumpus NESW visual experiment lives at [qcarver/wumpus, feature/white-house-nesw](https://github.com/qcarver/wumpus/tree/feature/white-house-nesw). It is **not yet imported into this repository**.

## Architecture we want to grow into

```text
lantern-house/
├── LICENSE                    # Our MIT-licensed work
├── README.md                  # You are here
├── THIRD_PARTY_NOTICES.md     # Provenance, licensing and boundaries
├── docs/                      # Sessions, design discoveries, and game rules
├── world/                     # Room graph, objects and puzzle state
├── engine/                    # Rules independent of the renderer
├── client/                    # Input, presentation, audio and UI
├── assets/
│   ├── contracts/             # Semantic tiles and NESW animation specifications
│   ├── adapters/              # Kenney / commissioned-art importers
│   └── generated/             # Rebuilt runtime atlases (when appropriate)
└── tools/                     # Download, verify, assemble, test and publish
```

This is a **proposed floor plan**, not a claim that the rooms have already been furnished. We will put the folders in place as they become useful.

## What happens when somebody brings new artwork?

It should be almost boring. Give the adapter a licensed pack. It declares tile IDs, atlas rectangles, collision tags, NESW animation rows, frame dimensions and frame timing. It validates the contract, then builds the runtime files. No changes to movement or combat logic.

We should be able to swap Kenney for a hired artist's work and have the same map and state transitions. If art fails to provide a required animation, the contract reports it (and the preview may use a documented fallback).

## Open source, not an asset free-for-all

Our original project code and documentation are released under the [MIT License](LICENSE). MIT permits commercial and private use, modification, redistribution and sublicensing provided the copyright and license notices are preserved. Open source is how the room stays inviting; it does **not** guarantee anyone fame, reserve an exclusive right to sell a game, or automatically license a brand name.

Third-party code and art keep **their own** copyright and license obligations. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). In particular:

- **Wumpus:** original repository is the starting point; preserve its existing notices and check individual asset provenance before copying it.
- **Zork:** the historical Zork I, II and III codebases were made available under MIT in 2025. Preserve their license notices if we actually import code. This does not confer trademark rights in the Zork name or commercial packaging. We do not currently bundle a Zork engine.
- **Kenney:** our intended CC0 reference artwork; record pack names, exact source URLs, version/hash and CC0 terms if imported.
- **CraftPix or commissioned art:** never assume our MIT LICENSE applies to it. Honor its separate terms, and do not put restricted raw assets in public Git history.

Branding, names, and independently commissioned assets may be managed separately when that becomes relevant. A future release should have an explicit credits / third-party notices audit.

## Starting without a grand plan

Open a door. Face north. Wonder about the light on the floor. If the room needs something, build that something. Then keep playing.

*The room is never quite finished. That's why we built a door.*
