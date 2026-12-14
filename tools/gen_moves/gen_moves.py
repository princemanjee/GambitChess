#!/usr/bin/env python3
"""Generate the Gambit Fighters move list from the game's own data.

Reads a GambitFighters checkout (read-only):
  godot/scripts/inputs.gd   keyboard / gamepad bindings and board controls
  godot/data/fight.json     per-piece move tables, meters, motion windows
  godot/core/move_list.gd   (checked) the slot order and the Magic / Power Move motions

Writes, inside this repo:
  guide/moves.md            the player-facing move list
  data/moves.json           the same facts for the site

Usage: python3 tools/gen_moves/gen_moves.py /path/to/GambitFighters
"""
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]

# ---------------------------------------------------------------- key names
KEY_LABEL = {"LEFT": "←", "RIGHT": "→", "UP": "↑", "DOWN": "↓", "ENTER": "Enter", "SPACE": "Space",
             "ESCAPE": "Esc", "BACKSPACE": "Backspace", "KP_ENTER": "Numpad Enter"}
PAD_LABEL = {"DPAD_LEFT": "D-pad Left", "DPAD_RIGHT": "D-pad Right", "DPAD_UP": "D-pad Up",
             "DPAD_DOWN": "D-pad Down", "X": "X", "Y": "Y", "A": "A", "B": "B", "BACK": "Back",
             "START": "Start"}


def key_label(name):
    if name.startswith("KP_") and name != "KP_ENTER":
        return "Numpad " + name[3:]
    return KEY_LABEL.get(name, name)


def pad_label(name):
    return PAD_LABEL.get(name, name.title())


# ---------------------------------------------------------------- parsing
def array_after(text, name):
    m = re.search(r"const %s\s*(?::=|=)\s*(\[.*?\n?\])\s*(?:#.*)?\n" % name, text, re.S)
    if not m:
        sys.exit("inputs.gd: cannot find const " + name)
    return m.group(1)


def parse_inputs(text):
    actions = re.findall(r'"([^"]+)"', array_after(text, "FIGHT_ACTIONS"))
    names = re.findall(r'"([^"]+)"', array_after(text, "ACTION_NAMES"))
    keys_block = array_after(text, "KEYS")
    rows = re.findall(r"\[([^\[\]]+)\]", keys_block)
    keys = [[key_label(k) for k in re.findall(r"KEY_(\w+)", r)] for r in rows]
    pads = [pad_label(b) for b in re.findall(r"JOY_BUTTON_(\w+)", array_after(text, "PAD_BUTTONS").split("#")[0]
                                              if "\n" not in array_after(text, "PAD_BUTTONS") else array_after(text, "PAD_BUTTONS"))]
    dead = re.search(r"STICK_DEAD_ZONE\s*:?=\s*([\d.]+)", text)
    # board controls: _key("b_x", KEY_..), loops over key lists, _btn("b_x", JOY_BUTTON_..)
    board = {}
    for m in re.finditer(r"for k in \[([^\]]*)\]: _key\(\"(b_\w+)\"", text):
        board.setdefault(m.group(2), {"keys": [], "pad": []})["keys"] += [key_label(k) for k in re.findall(r"KEY_(\w+)", m.group(1))]
    for m in re.finditer(r"(?<!for k in \[)_key\(\"(b_\w+)\", KEY_(\w+)\)", text):
        board.setdefault(m.group(1), {"keys": [], "pad": []})["keys"].append(key_label(m.group(2)))
    for m in re.finditer(r"_btn\(\"(b_\w+)\", JOY_BUTTON_(\w+)", text):
        board.setdefault(m.group(1), {"keys": [], "pad": []})["pad"].append(pad_label(m.group(2)))
    return {"actions": actions, "names": names, "keys": keys, "pad": pads, "board": board,
            "dead_zone": float(dead.group(1)) if dead else None}


def parse_main_keys(text):
    """Function keys the board reads (F2..F5) straight from main.gd."""
    return sorted(set(re.findall(r"KEY_(F\d)", text)))


# ---------------------------------------------------------------- words
# Authored plain-language text. Everything numeric (names, costs, which pieces have what) comes from the data;
# the generator stops if the data grows a piece, magic kind or Power Move this table does not describe.
MAGIC_WORDS = {
    "blast": "Fires an energy blast from the tip of the spear that flies straight across the arena.",
    "wave": "Drives the weapon into the ground and sends a shockwave rolling along the floor. Jump over it.",
    "bolt": "Marks the spot, then a lightning bolt strikes from above where the opponent stands.",
    "boulder": "Rips a boulder from the floor and throws it in an arc. It lands with a burst of rubble.",
    "beam": "Fires a beam of light from the tiara that crosses the whole arena.",
}
SIZE_WORDS = {"small": "Small: quick and light.", "large": "Large: slower, hits harder.",
              "huge": "Huge: the heaviest, and it spends 1 Power bar (without a bar it comes out Large)."}
POWER_MOVE_WORDS = {
    "Phalanx Rush": "Ghostly spear-bearers charge alongside the Pawn. You cannot be hit while it winds up, then a rush of five quick hits. Blocking it drains your Block meter fast.",
    "Cavalry Charge": "A spectral warhorse carries the Knight clean through the opponent, lance first. You cannot be hit while it winds up. One heavy hit, and it knocks them down.",
    "Judgement": "A warning circle appears under the opponent, then a pillar of light falls on it. Jumping does not help; walking out of the circle does. Knocks down.",
    "Landslide": "The Rook slams the ground and a wave of rock spikes rolls across the arena. Only a well-timed jump clears it. Knocks down.",
    "Royal Storm": "The Queen fires a fan of blade-light across five metres: a rapid string of hits ending in a knockdown.",
    "Checkmate": "A chessboard of light spreads under the opponent and follows them, then snaps shut. Only a jump escapes it. Knocks down.",
}
PIECE_WORDS = {
    "pawn": "Quick and light on their feet. The spear gives good reach.",
    "knight": "Heavy and armoured: takes 10% less damage.",
    "bishop": "Quick. Strikes with a crosier and calls down lightning.",
    "rook": "On the board the Rook is a castle; in a Duel it becomes a huge stone golem. Slow, takes 30% less damage, and hits a long way.",
    "queen": "Quick, with sabre work and a tiara beam.",
    "king": "Heavy, with the longest reach and hardest ordinary hits.",
}
SLOT_KIND = {"L": "Light", "S": "Strong", "AL": "Air Light", "AS": "Air Strong"}


def attack_words(key, powered):
    base = {"light": "A fast, short-range jab at upper-body height. Strings into a Strong.",
            "strong": "A slower, harder swing that reaches further and hits low and mid.",
            "air_light": "A quick strike while in the air.",
            "air_strong": "A heavy strike while in the air."}[key]
    return ("Powered: " + base[0].lower() + base[1:] + " Hits harder.") if powered else base


def attack_input(key, powered):
    btn = "Light" if "light" in key else "Strong"
    if powered:
        btn = "Power + " + btn
    return ("Jump (↑), then " + btn) if key.startswith("air") else btn


def build(game):
    gd = Path(game) / "godot"
    inputs_text = (gd / "scripts/inputs.gd").read_text()
    inp = parse_inputs(inputs_text)
    cfg = json.loads((gd / "data/fight.json").read_text())
    ml = (gd / "core/move_list.gd").read_text()
    # Cross-check the motions the page prints against the game's own Move List definition.
    assert '"Down, Down-Forward, Forward, " + MAGIC_BUTTONS[lv]' in ml, "Magic motion text changed in move_list.gd"
    assert re.search(r"MAGIC_BUTTONS := \[\"Light\", \"Strong\", \"Power \+ Light\"\]", ml), "Magic buttons changed"
    assert "Down, Down-Forward, Forward twice, Power" in ml, "Power Move motion changed in move_list.gd"

    assert inp["actions"] == ["left", "right", "up", "down", "light", "strong", "power", "block"], inp["actions"]
    assert len(inp["keys"]) == 2 and all(len(r) == 8 for r in inp["keys"]), inp["keys"]
    assert len(inp["pad"]) == 8, inp["pad"]
    act = {a: i for i, a in enumerate(inp["actions"])}

    def bind(player, action):
        return inp["keys"][player][act[action]]

    controls = {
        "p1": {a: bind(0, a) for a in inp["actions"]},
        "p2": {a: bind(1, a) for a in inp["actions"]},
        "pad": {a: inp["pad"][act[a]] for a in inp["actions"]},
    }
    pw = cfg["power"]
    mg = cfg["magic"]
    out = {
        "generated_from": "GambitFighters godot/scripts/inputs.gd, godot/data/fight.json",
        "controls": controls,
        "stick": "Left stick also moves and jumps (8 directions, dead zone %.0f%%). Diagonals count, so down-forward on the stick works for the Magic motion." % (100 * (inp["dead_zone"] or 0.5)),
        "board": inp["board"],
        "rules": {
            "power_start": pw["start"], "power_max": pw["max"], "power_per_damage": pw["charge_damage"],
            "powered_cost": pw["powered_cost"], "huge_magic_cost": pw["huge_magic_cost"],
            "power_move_cost": pw["power_move_cost"],
            "dash_tap_seconds": round(cfg["dash"]["tap_ticks"] / cfg["tick_hz"], 2),
            "magic_window_seconds": round(mg["motion_window_ticks"] / cfg["tick_hz"], 2),
            "power_move_window_seconds": round(cfg["power_move"]["motion_window_ticks"] / cfg["tick_hz"], 2),
            "chain": cfg["chain"]["steps"], "combo_variants": cfg["combo"]["variants"],
            "combo_bonus_pct": cfg["combo"]["bonus_pct"], "combo_bonus_cap_pct": cfg["combo"]["bonus_cap_pct"],
            "combo_reset_seconds": round(cfg["combo"]["reset_ticks"] / cfg["tick_hz"], 2),
            "block_damage_pct": cfg["block"]["damage_pct"],
            "round_seconds": cfg["round_ticks"] // cfg["tick_hz"],
        },
        "pieces": [],
    }
    for pid, piece in cfg["pieces"].items():
        formname = piece.get("duel_form", "base")
        form = piece["forms"][formname]
        names = form.get("move_names", {})
        item = {"id": pid, "name": piece["display"].split(" - ")[0], "title": piece["display"].split(" - ")[1] if " - " in piece["display"] else "",
                "class": piece["class"], "duel_form": formname, "summary": PIECE_WORDS[pid],
                "armour_pct_less_damage": 100 - form["damage_taken_pct"], "moves": []}
        assert pid in PIECE_WORDS, "describe new piece " + pid
        for powered in (False, True):
            for key in ("light", "strong", "air_light", "air_strong"):
                if key not in form["moves"]:
                    continue
                pre = {"light": "L", "strong": "S", "air_light": "AL", "air_strong": "AS"}[key]
                for v in range(1, cfg["combo"]["variants"] + 1):
                    sid = ("P-" if powered else "") + pre + str(v)
                    item["moves"].append({
                        "id": sid, "name": names.get(sid, sid), "group": "powered" if powered else "normal",
                        "type": SLOT_KIND[pre], "input": attack_input(key, powered),
                        "cost": "1 Power bar" if powered else "free",
                        "variant": v,
                        "what": attack_words(key, powered) + ("" if v == 1 else " Plays as the %s landed hit of this attack in a combo." % ("2nd" if v == 2 else "3rd"))})
        if "magic" in form:
            m = form["magic"]
            assert m["kind"] in MAGIC_WORDS, "describe magic kind " + m["kind"]
            for lv, size in enumerate(cfg["magic"]["levels"]):
                if size not in m:
                    continue
                btn = ["Light", "Strong", "Power + Light"][lv]
                item["moves"].append({
                    "id": "M-" + size, "name": "%s (%s)" % (m["name"], size), "group": "magic", "type": "Magic",
                    "input": "↓  ↘  →  then " + btn, "cost": ("1 Power bar" if size == "huge" else "free"),
                    "what": MAGIC_WORDS[m["kind"]] + " " + SIZE_WORDS[size]})
        pm = form.get("power_move")
        if pm:
            assert pm["name"] in POWER_MOVE_WORDS, "describe power move " + pm["name"]
            item["moves"].append({
                "id": "PM", "name": pm["name"], "group": "power_move", "type": "Power Move",
                "input": "↓  ↘  →  ↓  ↘  →  then Power", "cost": "all %d Power bars" % pw["power_move_cost"],
                "what": POWER_MOVE_WORDS[pm["name"]]})
        out["pieces"].append(item)
    return out


# ---------------------------------------------------------------- markdown
ARROWS = {"left": "←", "right": "→", "up": "↑", "down": "↓"}


def md(d):
    c, r = d["controls"], d["rules"]
    L = []
    w = L.append
    w("# Gambit Fighters: Move List\n")
    w("Every playable fighter, with the exact keys for Player 1 (keyboard), Player 2 (keyboard) and gamepad.\n")
    w("> Generated from the game's own data by `tools/gen_moves`. Do not edit by hand; regenerate instead.\n")
    w("## Controls\n")
    w("| Action | Player 1 keyboard | Player 2 keyboard | Gamepad |")
    w("|---|---|---|---|")
    label = {"left": "Move left", "right": "Move right", "up": "Jump", "down": "Crouch",
             "light": "Light attack", "strong": "Strong attack", "power": "Power", "block": "Block"}
    for a in ["left", "right", "up", "down", "light", "strong", "power", "block"]:
        w("| %s | `%s` | `%s` | `%s` |" % (label[a], c["p1"][a], c["p2"][a], c["pad"][a]))
    w("")
    w("Gamepad buttons are named for an Xbox-style pad (on PlayStation: X = Square, Y = Triangle, B = Circle, A = Cross). The first pad connected is Player 1, the second is Player 2. %s\n" % d["stick"])
    w("Directions in the combos below are written for a fighter facing right: **→ is toward your opponent**, ← is away. If you face left, swap them.\n")
    w("## The basics\n")
    w("- **Walk**: hold `←` or `→` (toward or away from your opponent). Walking back is slower.")
    w("- **Dash**: tap **→ →** (toward the opponent) twice within %.2f seconds, standing, without holding ↓ or ↑." % r["dash_tap_seconds"])
    w("- **Jump**: `↑`. You can steer with ← or → as you leave the ground. Only Light and Strong work in the air.")
    w("- **Crouch**: hold `↓`.")
    w("- **Block**: hold **Block** on the ground. Blocked hits do only %d%% damage but wear down your Block meter; when it empties your guard breaks. It refills when you are not blocking. Hold **↓ + Block** to block crouching." % r["block_damage_pct"])
    w("- **Throws**: there are none. Blocking is answered by Magic, Power Moves and pressure.")
    w("- **Chain**: a Light that hits or is blocked can be cancelled straight into another Light, then into a Strong (Light, Light, Strong).")
    w("- **Combo variants**: each of Light and Strong has %d versions. Each time that same attack lands inside one combo, the next version plays, so the three names per button below are its 1st, 2nd and 3rd landed hit (then back to the 1st). Every hit in a combo adds %d%% damage (up to %d%%); the combo resets after %.1f seconds without a hit." % (r["combo_variants"], r["combo_bonus_pct"], r["combo_bonus_cap_pct"], r["combo_reset_seconds"]))
    w("- **Power bar**: you start with %d bar and hold at most %d. Every %d damage dealt or taken fills one bar for both fighters. Powered attacks cost %d bar, the Huge Magic costs %d bar, and a Power Move costs all %d. Holding Power with no bar does nothing." % (r["power_start"], r["power_max"], r["power_per_damage"], r["powered_cost"], r["huge_magic_cost"], r["power_move_cost"]))
    w("- **Powered attack**: hold **Power** while pressing Light or Strong (1 bar). Same button, harder hit, new move name.")
    w("- **Magic**: roll the stick or keys **↓ ↘ →** (down, down and toward the opponent together, toward; the last → is optional) in under %.2f seconds, then press **Light** (Small), **Strong** (Large) or **Power + Light** (Huge, 1 bar). Only one Magic can be on screen from you at a time." % r["magic_window_seconds"])
    w("- **Power Move**: do the Magic motion twice in a row, **↓ ↘ → ↓ ↘ →**, within %.2f seconds, then press **Power** with all %d bars full." % (r["power_move_window_seconds"], r["power_move_cost"]))
    w("- Left-over presses are remembered for a tenth of a second, so you do not need frame-perfect timing.\n")
    w("## Board controls\n")
    b = d["board"]
    w("These work on the chessboard between Duels. The mouse also works: click a piece, then click its square.\n")
    w("| Action | Keyboard | Gamepad |")
    w("|---|---|---|")
    rows = [("b_left", "Move cursor left"), ("b_right", "Move cursor right"), ("b_up", "Move cursor up"),
            ("b_down", "Move cursor down"), ("b_confirm", "Select a piece / confirm the move"),
            ("b_cancel", "Cancel / put a piece back"), ("b_pause", "Pause menu"),
            ("b_withdraw", "Withdraw (resign): press twice to confirm"), ("b_restart", "Restart the game"),
            ("b_ai", "Toggle the computer playing Black")]
    for key, text in rows:
        e = b.get(key, {"keys": [], "pad": []})
        ks = ", ".join("`%s`" % k for k in e["keys"]) or "n/a"
        ps = ", ".join("`%s`" % k for k in e["pad"]) or "n/a"
        if key == "b_left" or key == "b_right" or key == "b_up" or key == "b_down":
            ps += " or left stick"
        w("| %s | %s | %s |" % (text, ks, ps))
    w("| Versus AI setting | `F3` | n/a |")
    w("| Export the game as PGN | `F4` | n/a |")
    w("")
    w("In a Duel, `Esc` or `P` (Start on a pad) pauses. `Q` and Back are reserved by the game, so avoid them if you remap the fight keys.\n")
    w("## Fighters\n")
    w("Each attack has three versions. Each time the same attack lands within a combo, the next version plays: first landed hit → second → third (then round again).\n")
    for p in d["pieces"]:
        w("### %s: %s\n" % (p["name"], p["title"]))
        w(p["summary"] + "\n")
        w("**Attacks**\n")
        w("| Attack | Keys | 1st → 2nd → 3rd landed hit |")
        w("|---|---|---|")
        for g, prefix in (("normal", ""), ("powered", "Powered ")):
            for typ in ("Light", "Strong", "Air Light", "Air Strong"):
                ms = [m for m in p["moves"] if m["group"] == g and m["type"] == typ]
                if ms:
                    w("| %s%s | %s | %s |" % (prefix, typ, ms[0]["input"], " → ".join(m["name"] for m in ms)))
        w("")
        for g, title in (("magic", "Magic"), ("power_move", "Power Move")):
            ms = [m for m in p["moves"] if m["group"] == g]
            if not ms:
                continue
            w("**%s**\n" % title)
            w("| Move | Keys | Cost | What it does |")
            w("|---|---|---|---|")
            for m in ms:
                w("| %s | %s | %s | %s |" % (m["name"], m["input"], m["cost"], m["what"]))
            w("")
    w("*Keys are the defaults. All of them can be remapped in the game's settings.*")
    return "\n".join(L) + "\n"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    d = build(sys.argv[1])
    (REPO / "data").mkdir(exist_ok=True)
    (REPO / "guide").mkdir(exist_ok=True)
    (REPO / "data/moves.json").write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
    (REPO / "guide/moves.md").write_text(md(d))
    print("wrote guide/moves.md and data/moves.json (%d fighters)" % len(d["pieces"]))


if __name__ == "__main__":
    main()
