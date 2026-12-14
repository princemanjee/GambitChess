extends SceneTree
## Replays documented inputs through the game's own DuelSim and checks the sim reacts as guide/moves.md says.
## Run from a scratch copy of the game's godot/core and godot/data (never inside the game checkout):
##   godot --headless --path <scratch project> -s tools/gen_moves/verify_sample.gd
const L := 1
const R := 2
const U := 4
const D := 8
const LI := 16
const ST := 32
const PW := 64
const BL := 128
var fails := 0

func fresh(a: String, b: String, power := 1) -> DuelSim:
	var cfg: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://data/fight.json"))
	var s := DuelSim.new(cfg, a, b, true)
	for i in 200: s.step(0, 0)
	s.fighters[0].x = -400
	s.fighters[1].x = 400
	s.fighters[0].power = power
	return s

func run(s: DuelSim, seq: Array) -> void:
	for m in seq: s.step(m, 0)

func check(name: String, ok: bool, detail := "") -> void:
	print(("PASS  " if ok else "FAIL  ") + name + (("  " + detail) if detail != "" else ""))
	if not ok: fails += 1

func _init() -> void:
	var s := fresh("pawn", "pawn")
	run(s, [LI]); check("Light -> Light attack, variant 1", s.fighters[0].state == DuelSim.S_ATTACK and s.fighters[0].attack == 0 and s.fighters[0].variant == 1)
	s = fresh("pawn", "pawn"); run(s, [U, 0, 0, 0, LI]); s.step(0, 0)
	check("Up then Light -> air attack", s.fighters[0].state == DuelSim.S_AIR_ATTACK, str(s.fighters[0].state))
	s = fresh("pawn", "pawn"); run(s, [PW | LI]); check("Power + Light -> powered, costs 1 bar", s.fighters[0].powered and s.fighters[0].power == 0)
	s = fresh("pawn", "pawn", 0); run(s, [PW | LI]); check("Power + Light with no bar -> plain attack", not s.fighters[0].powered)
	s = fresh("pawn", "pawn"); run(s, [BL]); check("Block -> block state", s.fighters[0].state == DuelSim.S_BLOCK)
	s = fresh("pawn", "pawn"); run(s, [D | BL]); check("Down + Block -> crouching block", s.fighters[0].state == DuelSim.S_BLOCK and s.fighters[0].crouching)
	s = fresh("pawn", "pawn"); run(s, [R, 0, R, 0, 0, 0]); check("Forward, forward -> dash", s.fighters[0].dash > 0 or s.fighters[0].x > -400 + 3 * 53, "x=%d dash=%d" % [s.fighters[0].x, s.fighters[0].dash])
	s = fresh("pawn", "pawn"); run(s, [R, 0, R, 0, 0, 0]); var dx: int = s.fighters[0].x
	s = fresh("pawn", "pawn"); run(s, [R, R, R, R, R, R]); check("Held forward is a walk, not a dash", s.fighters[0].x - -400 < dx - -400, "walk=%d dash=%d" % [s.fighters[0].x + 400, dx + 400])
	for t in [["pawn", LI, 0, "small"], ["pawn", ST, 1, "large"], ["knight", LI, 0, "small"], ["bishop", ST, 1, "large"], ["rook", LI, 0, "small"], ["queen", ST, 1, "large"], ["king", LI, 0, "small"]]:
		s = fresh(t[0], "pawn"); run(s, [D, D | R, R, R | t[1]])
		check("%s: Down, Down-Forward, Forward + button -> %s Magic" % [t[0], t[3]], s.fighters[0].state == DuelSim.S_MAGIC and s.fighters[0].magic == t[2])
	for p in ["pawn", "knight", "bishop", "rook", "queen", "king"]:
		s = fresh(p, "pawn"); run(s, [D, D | R, R, R | PW | LI]); check("%s: motion + Power + Light -> huge Magic, 1 bar" % p, s.fighters[0].state == DuelSim.S_MAGIC and s.fighters[0].magic == 2 and s.fighters[0].power == 0)
		s = fresh(p, "pawn", 3); run(s, [D, D | R, R, D, D | R, R | PW]); s.step(0, 0)
		check("%s: double motion + Power -> Power Move (3 bars)" % p, s.fighters[0].state == DuelSim.S_POWER_MOVE and s.fighters[0].power == 0, "state=%d power=%d" % [s.fighters[0].state, s.fighters[0].power])
		s = fresh(p, "pawn", 2); run(s, [D, D | R, R, D, D | R, R | PW]); s.step(0, 0)
		check("%s: double motion with 2 bars -> no Power Move" % p, s.fighters[0].state != DuelSim.S_POWER_MOVE)
	# Combo variants and the Light-Light-Strong chain against a standing opponent.
	s = fresh("pawn", "pawn"); s.fighters[1].x = s.fighters[0].x + 700
	var vs := []
	var seq := [LI, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
	for i in 3:
		s.fighters[1].state = DuelSim.S_IDLE
		run(s, seq); vs.append(s.fighters[0].variant)
	print("INFO  repeated Light variants: ", vs)
	s = fresh("pawn", "pawn"); s.fighters[1].x = s.fighters[0].x + 700
	run(s, [LI]); var chain_steps := []
	for i in 40:
		s.step(LI if i % 6 == 0 else 0, 0)
		if s.fighters[0].chain >= 0 and (chain_steps.is_empty() or chain_steps[-1] != s.fighters[0].chain): chain_steps.append(s.fighters[0].chain)
	print("INFO  chain steps reached when pressing Light repeatedly: ", chain_steps)
	print("FAILS: ", fails)
	quit(1 if fails > 0 else 0)
