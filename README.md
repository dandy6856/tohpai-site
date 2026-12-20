# tohpai-site

The public page of Tohpai (โต๊ะไพ่) at www.tohpai.com and the game's status file, hosted on GitHub Pages so both stay
up when the game server is down.

- `index.html`, `icon.svg` — the page.
- `status.json` — read by the app when it cannot reach the game server:
  - `state`: `ok` · `maintenance` · `incident`
  - `backUtc`: when the game is expected back (UTC, or null)
  - `note`: optional extra words by language (`th`, `en`, …); the app words the rest itself in every language
  - `links`: e.g. `{"facebook": "https://…"}`
- Set the status from anywhere: Actions → **Set game status** → Run workflow (also works from the GitHub phone app).
