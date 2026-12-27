# Überproject-Q hosting handoff

Lantern House is enrolled in Überproject-Q as a public static project website. Its root `index.html` is the project entry point. The game loads `soundboard.js` and the linked `assets/` SVG files as its runtime dependencies.

## How Q serves this project

- Q's public launchpad lists Lantern House and links to the `LanternHouse` route.
- The Q route page provides the standard return-to-Q frame.
- The project page is served from the route's `site/index.html` entry.
- Q's public build copies only `index.html`, `soundboard.js`, and `assets/`; the project README, license, provenance notes, design notes, and this handoff remain available in the source repository but are not copied into the hosted game directory.
- The same project enrollment feeds Q's local development and Granville LAN builds.

## Hosting contract to preserve

1. Keep a working static entry page at the repository root named `index.html`.
2. Keep browser-loaded files in this repository and refer to them with paths relative to the project root. The current page uses `soundboard.js` and `assets/*.svg`.
3. When adding a runtime dependency, update Q's `include_files` allowlist in `projects.toml`. Do not broaden it to the entire repository unless the whole tree is intentionally safe and needed by the hosted site.
4. Keep source documentation, licensing records, design notes, and tools in the repository without adding them to the hosted artifact unless the site actually needs them.
5. Preserve the project license and third-party asset provenance. A future asset import must be documented and cleared before it enters the public site.
6. Keep the root site usable when opened directly as well as when Q serves it from the project route.
7. After changing hosted files, verify both the Q public route and Granville route so path assumptions and copied assets remain correct.

The project is playable in its current form. Q is its host and navigation frame; gameplay, world design, assets, and project history remain owned by this repository.
