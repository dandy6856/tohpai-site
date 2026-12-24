# tohpai-site

The public page of Tohpai (โต๊ะไพ่) at www.tohpai.com and the game's status file, hosted on GitHub Pages so both stay
up when the game server is down.

- `index.html` — the page; `game.png` is a picture of the app's game page.
- `games/*.png` — the games' icons, 192 px copies of the app's `dummydesk_master/assets/images/games/`; copy them again when one
  changes there. Names and rules follow the app too.
- `icon.svg`, `icon.png`, `logo.svg` — the Tohpai logo, written by the game's `tools/branding/make_icons.py --site`; do not edit
  them here. `share.png` (1200 × 630) is what LINE and Facebook show with a link.
- `status.json` — read by the app when it cannot reach the game server:
  - `state`: `ok` · `maintenance` · `incident`
  - `backUtc`: when the game is expected back (UTC, or null)
  - `note`: optional extra words by language (`th`, `en`, …); the app words the rest itself in every language
  - `links`: e.g. `{"facebook": "https://…"}`
- Set the status from anywhere: Actions → **Set game status** → Run workflow (also works from the GitHub phone app).
