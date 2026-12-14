# tools/capture

Regenerates the screenshots and short clips in `site/media` from a Gambit Fighters release build, with a manifest.

```sh
GAMBIT_APP=/path/to/GambitFighters.app tools/capture/capture.sh          # everything (about 10 minutes)
tools/capture/capture.sh /path/to/GambitFighters.app --only pawn,menus   # some scenes, keeping the rest
```

Needs a Mac with a display, `ffmpeg`, `cwebp` and `python3`.

## How it works

- The build is driven by its own `--playtest` scripting. `scenes/*.txt` feed key presses through the game's real input
  map and save frames from its viewport, so every image is the shipped game. Each scene runs with a throw-away `HOME`,
  so no player's saves or settings are touched.
- The build runs with `--fixed-fps 60`: game time advances 1/60 s per rendered frame however slow the capture is, so
  clips play back at true speed.
- `encode.py` paints out the debug fps counter (the game has no switch for it) and turns the raw frames into web media: shots become WebP (1600 px wide, plus a 480 px thumbnail), clips
  become H.264 MP4 (1280 px, no audio, `faststart`) with a WebP poster.

## Output

```
site/media/shots/<id>.webp      full-size screenshot
site/media/thumbs/<id>.webp     thumbnail (the poster frame for a clip)
site/media/clips/<id>.mp4       short clip
site/media/manifest.json        one entry per item: id, kind (shot|clip), category, title, caption, file, thumb, size, duration
```

A full run rebuilds the folders from scratch; a run with `--only` replaces just those scenes' media. Titles and
captions come from `catalog.json`; `encode.py` stops if a capture has no entry there.

## Scenes

| Scene | Script | Captures |
|---|---|---|
| `board`, `board_moves` | `board.txt`, `board_moves.txt` | start position, a game under way, the dive into a capture |
| `menus` | `menus.txt` | title, mode, versus, training, rules, settings, controls, credits, pause, Play Online (menu, make room, join room) |
| `results` | `results.txt` | promotion chooser, result screen |
| `training` | `training.txt` | training room and its move list |
| `pawn` `knight` `bishop` `rook` `queen` `king` | `piece.txt` | each fighter in a Duel: start, Light, Strong, powered Strong, aerial Strong, large Magic, plus Magic and Strong clips |
| `duel_hud` | `duel_hud.txt` | Combo counter and Block |

Add a shot: add a `shot <name>` (or `clip <name> <frames>`) line to a scene and an entry to `catalog.json`.
The playtest command language is in the game's `playtest.gd`.
