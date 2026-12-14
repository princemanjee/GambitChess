#!/bin/sh
# Capture screenshots and short clips from a Gambit Fighters release build into site/media, with a manifest.
#
#   tools/capture/capture.sh <GambitFighters.app>            capture everything and encode it
#   tools/capture/capture.sh <GambitFighters.app> --only pawn,menus
#   GAMBIT_APP=<GambitFighters.app> tools/capture/capture.sh
#
# The build is driven by its own playtest scripting (scenes/*.txt feed key presses through the real input map and
# save frames from the game's viewport), so what is captured is the shipped game, not a mock-up. Saves and settings
# go to a throw-away HOME, so nothing of the player's is touched. Needs: a Mac with a display, ffmpeg, cwebp, python3.
# Output: site/media/{shots,thumbs,clips}/ and site/media/manifest.json. Re-running replaces them (a partial
# --only run replaces just those scenes' media and keeps the rest).
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
APP="${GAMBIT_APP:-}"
ONLY=""
RES="${CAPTURE_RES:-1920x1080}"
while [ $# -gt 0 ]; do
	case "$1" in
		--only) ONLY="$2"; shift 2 ;;
		--res) RES="$2"; shift 2 ;;
		-h|--help) sed -n 2,13p "$0"; exit 0 ;;
		*) APP="$1"; shift ;;
	esac
done
[ -n "$APP" ] || { echo "usage: $0 <GambitFighters.app> [--only scene,scene] [--res WxH]" >&2; exit 1; }
APP="$(cd "$(dirname "$APP")" && pwd)/$(basename "$APP")"
case "$APP" in
	*.app) EXE="$APP/Contents/MacOS/Gambit Fighters"; [ -x "$EXE" ] || EXE="$APP/Contents/MacOS/GambitFighters" ;;
	*) EXE="$APP" ;;
esac
[ -x "$EXE" ] || { echo "no game executable at $EXE" >&2; exit 1; }
for tool in ffmpeg cwebp python3; do
	command -v "$tool" >/dev/null 2>&1 || { echo "missing tool: $tool" >&2; exit 1; }
done

WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
RAW="$WORK/raw"; mkdir -p "$RAW"

wanted() {
	[ -z "$ONLY" ] && return 0
	case ",$ONLY," in *",$1,"*) return 0 ;; esac
	return 1
}

# run_scene <scene id> <script template> <piece or ""> <game options...>
run_scene() {
	id="$1"; tpl="$2"; piece="$3"; shift 3
	wanted "$id" || return 0
	script="$WORK/$id.txt"
	{ printf 'size %s\n' "$RES"; sed "s/@P@/${piece:-x}/g" "$HERE/scenes/$tpl.txt"; } > "$script"
	out="$RAW/$id"; mkdir -p "$out"
	echo "== $id"
	( cd "$WORK" && HOME="$WORK/home-$id" APPDATA="$WORK/home-$id" timeout 600 "$EXE" --fixed-fps 60 -- "$@" \
		"--playtest=$script" "--playtest-out=$out" ) > "$WORK/$id.log" 2>&1 || true
	if grep -aE "SCRIPT ERROR|SHADER ERROR|playtest: " "$WORK/$id.log" >&2; then
		echo "FAIL ($id): the build logged an error" >&2; exit 1
	fi
	n=$(find "$out" -name '*.png' | wc -l | tr -d ' ')
	[ "$n" -gt 0 ] || { echo "FAIL ($id): no frames captured" >&2; tail -n 20 "$WORK/$id.log" >&2; exit 1; }
	echo "   $n frames"
}

# Board and menus.
run_scene board board "" --duels --seed=1
run_scene board_moves board_moves "" --duels --seed=1 --moves=e2e4,d7d5,g1f3,g8f6,e4d5 --cpu-duels
run_scene menus menus "" --duels
run_scene results results "" --duels "--fen=1r5k/P7/8/8/8/8/8/4K3 w - - 0 1"
run_scene training training "" --duels

# Each fighter in a Duel: White's piece takes a Black Pawn on d5 (Player 1 plays it).
for p in pawn knight bishop rook queen king; do
	case $p in
		pawn) FEN="4k3/8/8/3p4/4P3/8/8/4K3 w - - 0 1"; MV=e4d5 ;;
		knight) FEN="4k3/8/8/3p4/8/2N5/8/4K3 w - - 0 1"; MV=c3d5 ;;
		bishop) FEN="4k3/8/8/3p4/2B5/8/8/4K3 w - - 0 1"; MV=c4d5 ;;
		rook) FEN="4k3/8/8/3p4/3R4/8/8/4K3 w - - 0 1"; MV=d4d5 ;;
		queen) FEN="4k3/8/8/3p4/3Q4/8/8/4K3 w - - 0 1"; MV=d4d5 ;;
		king) FEN="7k/8/8/3p4/3K4/8/8/8 w - - 0 1"; MV=d4d5 ;;
	esac
	run_scene "$p" piece "$p" --duels --seed=4 "--fen=$FEN" "--moves=$MV"
done
run_scene duel_hud duel_hud "" --duels --seed=4 "--fen=4k3/8/8/3p4/4P3/8/8/4K3 w - - 0 1" --moves=e4d5

VERSION_STR="unknown"
if [ -f "$APP/Contents/Info.plist" ]; then
	VERSION_STR="$(/usr/libexec/PlistBuddy -c 'Print :CFBundleShortVersionString' "$APP/Contents/Info.plist" 2>/dev/null || echo unknown)"
fi
python3 -I "$HERE/encode.py" --raw "$RAW" --catalog "$HERE/catalog.json" --out "$ROOT/site/media" --game-version "$VERSION_STR" \
	${ONLY:+--partial}
