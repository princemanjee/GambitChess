# Gambit Fighters: Move List

Every playable fighter, with the exact keys for Player 1 (keyboard), Player 2 (keyboard) and gamepad.

> Generated from the game's own data by `tools/gen_moves`. Do not edit by hand; regenerate instead.

## Controls

| Action | Player 1 keyboard | Player 2 keyboard | Gamepad |
|---|---|---|---|
| Move left | `A` | `←` | `D-pad Left` |
| Move right | `D` | `→` | `D-pad Right` |
| Jump | `W` | `↑` | `D-pad Up` |
| Crouch | `S` | `↓` | `D-pad Down` |
| Light attack | `F` | `Numpad 1` | `X` |
| Strong attack | `G` | `Numpad 2` | `Y` |
| Power | `H` | `Numpad 3` | `B` |
| Block | `J` | `Numpad 0` | `A` |

Gamepad buttons are named for an Xbox-style pad (on PlayStation: X = Square, Y = Triangle, B = Circle, A = Cross). The first pad connected is Player 1, the second is Player 2. Left stick also moves and jumps (8 directions, dead zone 50%). Diagonals count, so down-forward on the stick works for the Magic motion.

Directions in the combos below are written for a fighter facing right: **→ is toward your opponent**, ← is away. If you face left, swap them.

## The basics

- **Walk**: hold `←` or `→` (toward or away from your opponent). Walking back is slower.
- **Dash**: tap **→ →** (toward the opponent) twice within 0.20 seconds, standing, without holding ↓ or ↑.
- **Jump**: `↑`. You can steer with ← or → as you leave the ground. Only Light and Strong work in the air.
- **Crouch**: hold `↓`.
- **Block**: hold **Block** on the ground. Blocked hits do only 20% damage but wear down your Block meter; when it empties your guard breaks. It refills when you are not blocking. Hold **↓ + Block** to block crouching.
- **Throws**: there are none. Blocking is answered by Magic, Power Moves and pressure.
- **Chain**: a Light that hits or is blocked can be cancelled straight into another Light, then into a Strong (Light, Light, Strong).
- **Combo variants**: each of Light and Strong has 3 versions. Each time that same attack lands inside one combo, the next version plays, so the three names per button below are its 1st, 2nd and 3rd landed hit (then back to the 1st). Every hit in a combo adds 10% damage (up to 50%); the combo resets after 1.0 seconds without a hit.
- **Power bar**: you start with 1 bar and hold at most 3. Every 250 damage dealt or taken fills one bar for both fighters. Powered attacks cost 1 bar, the Huge Magic costs 1 bar, and a Power Move costs all 3. Holding Power with no bar does nothing.
- **Powered attack**: hold **Power** while pressing Light or Strong (1 bar). Same button, harder hit, new move name.
- **Magic**: roll the stick or keys **↓ ↘ →** (down, down and toward the opponent together, toward; the last → is optional) in under 0.33 seconds, then press **Light** (Small), **Strong** (Large) or **Power + Light** (Huge, 1 bar). Only one Magic can be on screen from you at a time.
- **Power Move**: do the Magic motion twice in a row, **↓ ↘ → ↓ ↘ →**, within 0.67 seconds, then press **Power** with all 3 bars full.
- Left-over presses are remembered for a tenth of a second, so you do not need frame-perfect timing.

## Board controls

These work on the chessboard between Duels. The mouse also works: click a piece, then click its square.

| Action | Keyboard | Gamepad |
|---|---|---|
| Move cursor left | `←`, `A` | `D-pad Left` or left stick |
| Move cursor right | `→`, `D` | `D-pad Right` or left stick |
| Move cursor up | `↑`, `W` | `D-pad Up` or left stick |
| Move cursor down | `↓`, `S` | `D-pad Down` or left stick |
| Select a piece / confirm the move | `Enter`, `Space`, `Numpad Enter` | `A` |
| Cancel / put a piece back | `Esc`, `Backspace` | `B` |
| Pause menu | `P` | `Start` |
| Withdraw (resign): press twice to confirm | `Q` | `Back` |
| Restart the game | `R` | n/a |
| Toggle the computer playing Black | `F2` | n/a |
| Versus AI setting | `F3` | n/a |
| Export the game as PGN | `F4` | n/a |

In a Duel, `Esc` or `P` (Start on a pad) pauses. `Q` and Back are reserved by the game, so avoid them if you remap the fight keys.

## Fighters

Each attack has three versions. Each time the same attack lands within a combo, the next version plays: first landed hit → second → third (then round again).

### Pawn: Spear-bearer

Quick and light on their feet. The spear gives good reach.

**Attacks**

| Attack | Keys | 1st → 2nd → 3rd landed hit |
|---|---|---|
| Light | Light | Quick Jab → Shaft Sweep → Rising Thrust |
| Strong | Strong | Lunging Pierce → Overhead Slam → Spear-Brace Kick |
| Air Light | Jump (↑), then Light | Diving Jab → Air Sweep → Butt Strike |
| Air Strong | Jump (↑), then Strong | Plunging Spear → Cartwheel Cleave → Flying Kick |
| Powered Light | Power + Light | Twin Jab → Whirlwind → Skyward Pierce |
| Powered Strong | Power + Strong | Piercing Charge → Earth Splitter → Sweeping Reaper |
| Powered Air Light | Jump (↑), then Power + Light | Hail of Points → Air Whirl → Vaulting Double Kick |
| Powered Air Strong | Jump (↑), then Power + Strong | Meteor Spear → Sky Cleave → Spinning Heel |

**Magic**

| Move | Keys | Cost | What it does |
|---|---|---|---|
| Spear-point energy blast (small) | ↓  ↘  →  then Light | free | Fires an energy blast from the tip of the spear that flies straight across the arena. Small: quick and light. |
| Spear-point energy blast (large) | ↓  ↘  →  then Strong | free | Fires an energy blast from the tip of the spear that flies straight across the arena. Large: slower, hits harder. |
| Spear-point energy blast (huge) | ↓  ↘  →  then Power + Light | 1 Power bar | Fires an energy blast from the tip of the spear that flies straight across the arena. Huge: the heaviest, and it spends 1 Power bar (without a bar it comes out Large). |

**Power Move**

| Move | Keys | Cost | What it does |
|---|---|---|---|
| Phalanx Rush | ↓  ↘  →  ↓  ↘  →  then Power | all 3 Power bars | Ghostly spear-bearers charge alongside the Pawn. You cannot be hit while it winds up, then a rush of five quick hits. Blocking it drains your Block meter fast. |

### Knight: Armoured Lancer

Heavy and armoured: takes 10% less damage.

**Attacks**

| Attack | Keys | 1st → 2nd → 3rd landed hit |
|---|---|---|
| Light | Light | Diagonal Cut → Crossing Cut → Under-Guard Thrust |
| Strong | Strong | Crown Cleaver → Flanking Sweep → Lunging Impale |
| Air Light | Jump (↑), then Light | Falling Cut → Airborne Slash → Dropping Thrust |
| Air Strong | Jump (↑), then Strong | Plunging Cleave → Whirling Blade → Lance Dive |
| Powered Light | Power + Light | Twin Cut → Cyclone Slash → Skybreaker Thrust |
| Powered Strong | Power + Strong | Executioner's Chop → Ground Rend → Charging Impale |
| Powered Air Light | Jump (↑), then Power + Light | Flurry of Cuts → Aerial Cyclone → Meteor Edge |
| Powered Air Strong | Jump (↑), then Power + Strong | Falling Star → Titan Cleave → Spiral Dive |

**Magic**

| Move | Keys | Cost | What it does |
|---|---|---|---|
| Lance-Charge Shockwave (small) | ↓  ↘  →  then Light | free | Drives the weapon into the ground and sends a shockwave rolling along the floor. Jump over it. Small: quick and light. |
| Lance-Charge Shockwave (large) | ↓  ↘  →  then Strong | free | Drives the weapon into the ground and sends a shockwave rolling along the floor. Jump over it. Large: slower, hits harder. |
| Lance-Charge Shockwave (huge) | ↓  ↘  →  then Power + Light | 1 Power bar | Drives the weapon into the ground and sends a shockwave rolling along the floor. Jump over it. Huge: the heaviest, and it spends 1 Power bar (without a bar it comes out Large). |

**Power Move**

| Move | Keys | Cost | What it does |
|---|---|---|---|
| Cavalry Charge | ↓  ↘  →  ↓  ↘  →  then Power | all 3 Power bars | A spectral warhorse carries the Knight clean through the opponent, lance first. You cannot be hit while it winds up. One heavy hit, and it knocks them down. |

### Bishop: Storm Cleric

Quick. Strikes with a crosier and calls down lightning.

**Attacks**

| Attack | Keys | 1st → 2nd → 3rd landed hit |
|---|---|---|
| Light | Light | Crook Rap → Rising Crook → Palm Strike |
| Strong | Strong | Crosier Push → Thunder Slam → Storm Kick |
| Air Light | Jump (↑), then Light | Falling Rap → Wind Spin → Palm Flash |
| Air Strong | Jump (↑), then Strong | Heaven's Hammer → Crescent Cleave → Descending Kick |
| Powered Light | Power + Light | Twin Raps → Gale Spin → Sunbeam Rise |
| Powered Strong | Power + Strong | Smiting Charge → Thunder Crash → Tempest Sweep |
| Powered Air Light | Jump (↑), then Power + Light | Hail of Raps → Cyclone → Palm Burst |
| Powered Air Strong | Jump (↑), then Power + Strong | Meteor Staff → Halo Cleave → Spiral Heel |

**Magic**

| Move | Keys | Cost | What it does |
|---|---|---|---|
| Lightning bolt (small) | ↓  ↘  →  then Light | free | Marks the spot, then a lightning bolt strikes from above where the opponent stands. Small: quick and light. |
| Lightning bolt (large) | ↓  ↘  →  then Strong | free | Marks the spot, then a lightning bolt strikes from above where the opponent stands. Large: slower, hits harder. |
| Lightning bolt (huge) | ↓  ↘  →  then Power + Light | 1 Power bar | Marks the spot, then a lightning bolt strikes from above where the opponent stands. Huge: the heaviest, and it spends 1 Power bar (without a bar it comes out Large). |

**Power Move**

| Move | Keys | Cost | What it does |
|---|---|---|---|
| Judgement | ↓  ↘  →  ↓  ↘  →  then Power | all 3 Power bars | A warning circle appears under the opponent, then a pillar of light falls on it. Jumping does not help; walking out of the circle does. Knocks down. |

### Rook: Stone Warden

On the board the Rook is a castle; in a Duel it becomes a huge stone golem. Slow, takes 30% less damage, and hits a long way.

**Attacks**

| Attack | Keys | 1st → 2nd → 3rd landed hit |
|---|---|---|
| Light | Light | Stone Jab → Rubble Hook → Crag Uppercut |
| Strong | Strong | Boulder Haymaker → Hammer Fall → Quake Stomp |
| Air Light | Jump (↑), then Light | Falling Rock → Shoulder Drop → Granite Knee |
| Air Strong | Jump (↑), then Strong | Meteor Hammer → Avalanche Splash → Rockfall Stomp |
| Powered Light | Power + Light | Pebble Barrage → Millstone Backfist → Geyser Uppercut |
| Powered Strong | Power + Strong | Rampart Charge → Earthshaker → Fault Line |
| Powered Air Light | Jump (↑), then Power + Light | Stone Hail → Rolling Boulder → Twin Granite Knees |
| Powered Air Strong | Jump (↑), then Power + Strong | Crashing Keep → Cliff Fall → Drop Kick of Ages |

**Magic**

| Move | Keys | Cost | What it does |
|---|---|---|---|
| Boulder (small) | ↓  ↘  →  then Light | free | Rips a boulder from the floor and throws it in an arc. It lands with a burst of rubble. Small: quick and light. |
| Boulder (large) | ↓  ↘  →  then Strong | free | Rips a boulder from the floor and throws it in an arc. It lands with a burst of rubble. Large: slower, hits harder. |
| Boulder (huge) | ↓  ↘  →  then Power + Light | 1 Power bar | Rips a boulder from the floor and throws it in an arc. It lands with a burst of rubble. Huge: the heaviest, and it spends 1 Power bar (without a bar it comes out Large). |

**Power Move**

| Move | Keys | Cost | What it does |
|---|---|---|---|
| Landslide | ↓  ↘  →  ↓  ↘  →  then Power | all 3 Power bars | The Rook slams the ground and a wave of rock spikes rolls across the arena. Only a well-timed jump clears it. Knocks down. |

### Queen: Crowned Duelist

Quick, with sabre work and a tiara beam.

**Attacks**

| Attack | Keys | 1st → 2nd → 3rd landed hit |
|---|---|---|
| Light | Light | Sabre Flick → Rising Riposte → Fleche Thrust |
| Strong | Strong | Royal Cleave → Court Sweep → Sovereign Kick |
| Air Light | Jump (↑), then Light | Falling Flick → Crescent Cut → Air Thrust |
| Air Strong | Jump (↑), then Strong | Crown Splitter → Spiral Slash → Regal Dropkick |
| Powered Light | Power + Light | Double Flick → Pirouette Cut → Ascendant Lunge |
| Powered Strong | Power + Strong | Imperial Charge → Gilded Guillotine → Crimson Waltz |
| Powered Air Light | Jump (↑), then Power + Light | Flurry of Steel → Air Pirouette → Vaulting Kick |
| Powered Air Strong | Jump (↑), then Power + Strong | Falling Crown → Sovereign Arc → Tempest Heel |

**Magic**

| Move | Keys | Cost | What it does |
|---|---|---|---|
| Tiara beam (small) | ↓  ↘  →  then Light | free | Fires a beam of light from the tiara that crosses the whole arena. Small: quick and light. |
| Tiara beam (large) | ↓  ↘  →  then Strong | free | Fires a beam of light from the tiara that crosses the whole arena. Large: slower, hits harder. |
| Tiara beam (huge) | ↓  ↘  →  then Power + Light | 1 Power bar | Fires a beam of light from the tiara that crosses the whole arena. Huge: the heaviest, and it spends 1 Power bar (without a bar it comes out Large). |

**Power Move**

| Move | Keys | Cost | What it does |
|---|---|---|---|
| Royal Storm | ↓  ↘  →  ↓  ↘  →  then Power | all 3 Power bars | The Queen fires a fan of blade-light across five metres: a rapid string of hits ending in a knockdown. |

### King: Sceptre Lord

Heavy, with the longest reach and hardest ordinary hits.

**Attacks**

| Attack | Keys | 1st → 2nd → 3rd landed hit |
|---|---|---|
| Light | Light | Sceptre Rap → Royal Backhand → Orb Jab |
| Strong | Strong | Crown Breaker → Throne Sweep → Sovereign Uppercut |
| Air Light | Jump (↑), then Light | Falling Rap → Airborne Backhand → Royal Knee |
| Air Strong | Jump (↑), then Strong | Falling Crown → Orbit Swing → Regal Stomp |
| Powered Light | Power + Light | Double Rap → Court Wheel → Orb Barrage |
| Powered Strong | Power + Strong | Royal Decree → Kingdom Sweep → Heaven's Uppercut |
| Powered Air Light | Jump (↑), then Power + Light | Hail of Raps → Air Wheel → Orb Spike |
| Powered Air Strong | Jump (↑), then Power + Strong | Meteor Sceptre → Titan's Arc → Crown Comet |

**Magic**

| Move | Keys | Cost | What it does |
|---|---|---|---|
| Shockwave (small) | ↓  ↘  →  then Light | free | Drives the weapon into the ground and sends a shockwave rolling along the floor. Jump over it. Small: quick and light. |
| Shockwave (large) | ↓  ↘  →  then Strong | free | Drives the weapon into the ground and sends a shockwave rolling along the floor. Jump over it. Large: slower, hits harder. |
| Shockwave (huge) | ↓  ↘  →  then Power + Light | 1 Power bar | Drives the weapon into the ground and sends a shockwave rolling along the floor. Jump over it. Huge: the heaviest, and it spends 1 Power bar (without a bar it comes out Large). |

**Power Move**

| Move | Keys | Cost | What it does |
|---|---|---|---|
| Checkmate | ↓  ↘  →  ↓  ↘  →  then Power | all 3 Power bars | A chessboard of light spreads under the opponent and follows them, then snaps shut. Only a jump escapes it. Knocks down. |

*Keys are the defaults. All of them can be remapped in the game's settings.*
