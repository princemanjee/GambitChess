---
title: The board and Duels
description: The rules of Gambit Fighters: chess moves, capture attempts and Duels, Capture or Repelled, the exposed king, Last Stand, King's Duel and how a game ends.
image: board_transition
---
<p class="eyebrow">Player guide</p>

# The board and Duels

The pieces move exactly as in chess. The difference is captures: every capture attempt is fought out as a Duel, and the Duel decides what happens on the board.

## The board {#board}

- Every piece moves as it does in chess. **Castling**, **en passant** and **promotion** all work.
- When a Pawn reaches the far rank, a **Promote to** chooser opens: pick a Queen, Rook, Bishop or Knight.
- White moves first. The top of the screen says whose turn it is.
- Draws are never claimed or offered: the game spots them for you (stalemate, threefold repetition, the 50-move rule and too little material to mate). With Duels on, a draw becomes a [King's Duel](#kings-duel).

{{gallery board_start promotion}}

## Capture attempts {#capture-attempts}

Moving onto a square held by an enemy piece is a **capture attempt**. The board gives way to an arena and the two pieces fight a **Duel**: your piece is the **Attacker**, theirs is the **Defender**. No other move starts a Duel, castling included.

- **En passant** is a Duel against the Pawn that just moved two squares.
- A Pawn that captures onto the last rank fights as a Pawn, and promotes only if it wins.

{{shot board_transition}}

## Capture or Repelled {#capture-or-repelled}

- **Capture**: the Attacker wins. The Defender is removed and the Attacker takes the square.
- **Repelled**: the Defender wins. The Attacker is removed and the Defender stays where it was. The turn still passes to the other side.

## The Duel {#duel}

- A Duel is **one round of 60 seconds**.
- Both fighters start with full health and **1 Power bar** (the meter holds 3).
- Bring the other fighter's health to zero to win.
- If time runs out, the **Attacker wins**. The Defender has to win outright.
- Every Duel starts fresh: a piece never carries damage from one Duel to the next.

How to fight, from walking and blocking to Magic and Power Moves, is on [Fighters and moves](/guide/fighters/), with the keys on [Controls](/guide/controls/).

{{gallery duel_combo duel_block}}

## Exposed king {#exposed-king}

If your Attacker is Repelled and its loss leaves your own King in check, the game warns **Your king is exposed!** (your opponent sees **The enemy king is exposed!**). On their turn they may try to capture your King, which starts a Duel like any other capture attempt, or play any other move.

## Last Stand {#last-stand}

Checkmate does not end the game straight away. The mated King gets a **Last Stand**: it fights the piece giving check.

- If the King wins, that piece is removed and the King's side moves next.
- If the King loses, the crown falls and the game is over.
- In a double check, the King fights each checking piece in turn.

## King's Duel {#kings-duel}

With Duels on there are no draws. Stalemate, repetition, the 50-move rule and too little material all lead to a **King's Duel** between the two Kings, and the winner's side wins the game.

- If a King's Duel times out, the King with more health left (as a share of its full health) wins.
- An exact tie goes to **Sudden death! Next hit wins**.
- Any Duel resets the 50-move count.

## The crown falls {#crown-falls}

A King that loses **any** Duel, whether attacking, defending, in a Last Stand or in a King's Duel, loses the game for its side at once. Send your King into a fight only when you mean it.

## How a game ends {#game-end}

- **The crown falls**: a King loses a Duel.
- **Withdraw**: a player resigns. Press `Q` (or Back on a gamepad), then `Q` or Back again to confirm; `Esc` or B plays on.
- **Out of time**: in an online game with a clock, running out of time counts as a Withdraw.
- **Draw**: only with Duels off.

The result screen says who won and how. Press `R`, `Enter`, Start or A to play again.

{{shot result}}

## Duels off: plain chess {#duels-off}

Turn **Duels** off in Settings to play ordinary chess. Captures happen on the board, checkmate ends the game and draws stay draws. The change takes effect from your next game.

## Saving and PGN {#saving}

- The game saves itself after every move, every Duel and a Withdraw. Choose **Continue** on the title screen to pick up an unfinished game. If you quit during a Duel, you resume at the start of that Duel.
- In the browser, saves are kept in your browser's storage, so they stay on that browser on that device.
- To save a game for analysis, choose **Export PGN** in the pause menu, or press `F4` on the board or the result screen. Duel results are written into the file as comments.
