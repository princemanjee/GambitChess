# GambitChess

The promo site and player guide for Gambit Fighters, a chess game where every capture is fought out as a one-on-one Duel.

The site is built locally and published to GitHub Pages from the `gh-pages` branch. There are no GitHub Actions.

## Build and publish

```sh
tools/check.sh                 # the project's check: builds the site into _site/ and checks every internal link
tools/build_site               # build _site/ and commit it to the local gh-pages branch (with .nojekyll)
tools/publish                  # check every link (external too), then push gh-pages to GitHub
```

Commit your source changes before `tools/build_site`: `tools/publish` refuses a `gh-pages` that was not built from
the current commit. To preview, serve `_site/` with any static server, for example `python3 -m http.server -d _site`.

Needs only `python3` (standard library) and `git`.

## Where things are

| Path | What |
|---|---|
| `src/pages/index.html` | the promo page |
| `src/pages/guide/*.md` | the player guide pages (Markdown, with `{{directives}}`) |
| `src/pages/guide/fighters.html` | the fighters page; the move lists are generated |
| `src/layout.html`, `src/assets/` | the page shell, CSS, JS and icon |
| `guide/moves.md`, `data/moves.json` | every fighter's moves and key combinations, generated from the game by `tools/gen_moves` |
| `site/media/` | screenshots and clips from the release build, made by `tools/capture` |
| `tools/build_site` | the site builder |
| `tools/check_links` | the link check (`--external` also fetches outside links) |

### Directives

Guide pages can use these on a line of their own (or inline in HTML pages):

| Directive | Output |
|---|---|
| `{{moves <section>}}` | a section of `guide/moves.md`, such as `Controls`, `Board controls` or `The basics` |
| `{{fighters}}` | every fighter's full move list, with a Player 1 / Player 2 / gamepad key switch |
| `{{roster}}` | the fighter cards on the promo page |
| `{{shot <id>}}`, `{{clip <id>}}`, `{{gallery <id> <id> ...}}` | media from `site/media/manifest.json` |

In Markdown, `` `F` `` renders as a key cap, `/guide/...` links are made relative, `{PLAY}` and `{DOWNLOAD}` become the
game's links, and `## Heading {#id}` sets an anchor. The FAQ page uses `Q: question {#id}` lines.
