# gen_moves

Builds the player move list from the game's own data, so it can be regenerated whenever the game changes.

    python3 tools/gen_moves/gen_moves.py /path/to/GambitFighters

Reads (never writes) `godot/scripts/inputs.gd`, `godot/data/fight.json` and `godot/core/move_list.gd` in the game checkout. Writes `guide/moves.md` and `data/moves.json`. It stops with an error if the game gains a piece, Magic kind or Power Move that the plain-words table does not describe, or if the Magic / Power Move motions no longer match the game's own Move List.

`verify_sample.gd` replays the documented inputs through the game's simulation in headless Godot. Copy the game's `godot/core` and `godot/data` into a scratch project (do not run Godot inside the game checkout), import it once, then:

    godot --headless --path <scratch> -s tools/gen_moves/verify_sample.gd
