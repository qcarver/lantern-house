# Page focus and build identification

## Keyboard focus
The board is now keyboard-focusable, and the game focuses it after initial render, on pageshow, and when a browser tab regains focus **if focus is currently on the page body or board**. It will not move focus away from a form button, other control, document reader, or another application. Browsers cannot steal OS focus from a separate window or their address bar.

## Revision in the title
The small tag on the title plaque shows the current GitHub `main` seven-character SHA (with `main ·` prefix), fetched from the GitHub public REST API. This identifies **upstream GitHub**, not necessarily the deployed Granville build. Its title tooltip states that clearly. If the request fails, it displays `main · ?`.

To identify the **actual deployed commit**, stamp this optional HTML meta tag into `index.html` during the build/deploy pipeline:

```html
<meta name="lantern-build-sha" content="THE_40_CHAR_GIT_SHA">
```

When provided, the page prefers it, displays its first seven characters without `main`, and sets the browser-tab title. A static webpage has no reliable way to read `git rev-parse` from the server automatically, and this repo does not control the `~/Dev/Q` generator/deploy scripts.

Local workflow supplied by the developer:

```sh
cd ~/Dev/lantern-house; git pull --ff-only origin main; cd ~/Dev/Q; python3 -m generator --target local; ./scripts/deploy_granville.sh
```
