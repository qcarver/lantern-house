# Third-party notices and asset provenance

This file is a living inventory. **No third-party engine code or art has been imported into Lantern House yet.**

## Project-owned code

Lantern House original code and documents: MIT, copyright (c) 2026 Quinn Carver. See [LICENSE](LICENSE).

## Wumpus

Upstream: https://github.com/qcarver/wumpus

The original Wumpus project is the prototype ancestor. Its source, Java and HTML game files and asset provenance must be audited **per component** before importing. An upstream README's informal free-use statement is not a substitute for clearing all third-party sprite/sound/font rights.

Prototype NESW branch: https://github.com/qcarver/wumpus/tree/feature/white-house-nesw

## Zork I–III

Official source repositories: https://github.com/historicalsource/zork1 , https://github.com/historicalsource/zork2 , https://github.com/historicalsource/zork3

MIT licenses attached to the historical source releases in 2025; retain original copyright/license notices in copied code and derivatives. Release announcement: https://opensource.microsoft.com/blog/2025/11/20/preserving-code-that-shaped-generations-zork-i-ii-and-iii-go-open-source/

This release does **not** license Zork trademarks or original commercial packaging/marketing material. No Zork source, game files or interpreter has been imported yet. An interpreter from a different publisher must be reviewed under *its own* license.

## Kenney (planned)

https://kenney.nl/

Reference packs under consideration: Tiny Town, Tiny Dungeon, Roguelike/RPG Pack. Kenney's asset pages identify CC0 licensing for qualifying packs. Before importing, record exact pack URLs, release versions, source hashes, and a copy/link to CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/

We can distribute verified CC0 artwork, but should preserve credit and provenance even if attribution is not mandatory.

## CraftPix (not bundled)

https://craftpix.net/file-licenses/

A royalty-free game-use license is **not** a general permission to redistribute raw sprite-sheet collections. Any optional importer must honor the relevant licensing and authorized download methods. Do not make restricted files a dependency of a fresh open-source build.

## Future commissioned work

Use an explicit written agreement specifying who owns the artwork and whether it may be distributed under CC0, MIT, another license, or only in compiled games. Following our runtime sprite format does not transfer artwork ownership.

## Release checklist

- [ ] All included assets have a documented license and provenance.
- [ ] All imported third-party source retains required copyright/license notices.
- [ ] No restricted raw asset files are tracked accidentally.
- [ ] Automated clean checkout/build works with approved resources.
- [ ] Deployment bundle rights and attribution are checked separately from source-code rights.
