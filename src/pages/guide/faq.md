---
title: FAQ
description: Answers to common Gambit Fighters questions: installing on macOS and Windows, saving, gamepads, plain chess, draws, online play and versions.
format: faq
image: menu_rules
---
<p class="eyebrow">Player guide</p>

# Frequently asked questions

Can't find your answer? The [rules](/guide/rules/), [controls](/guide/controls/) and [online play](/guide/online/) pages go into more detail.

## Getting the game {#getting}

Q: Is Gambit Fighters free?
Yes. You can [play it in your browser]({PLAY}) or [download it]({DOWNLOAD}) for Windows or macOS at no cost.

Q: Browser or download: which should I pick?
The browser version needs nothing installed and is the quickest way to start. The desktop versions add the full-strength chess engine, so Versus AI plays a stronger game on the board. Everything else, including online play, is the same, and browser and desktop players can play each other.

Q: Which browsers work?
You need a browser with WebGL 2. A current version of Chrome is what the game is tested in. If the page stays blank or reports a graphics error, try Chrome, or download the desktop version.

Q: macOS says the app cannot be opened. What do I do? {#macos}
The app is not yet signed by Apple, so macOS asks you to confirm the first time. You only need to do this once.

1. Unzip the download and drag GambitFighters.app to Applications.
2. Control-click the app, choose **Open**, then **Open** again in the dialog.
3. If macOS only offers **Move to Bin**, click **Done**, then open **System Settings > Privacy & Security** and click **Open Anyway**.

Q: Windows warns me before it starts. Is that normal?
Yes. Windows SmartScreen warns about apps it has not seen often. Choose **More info**, then **Run anyway**. Unzip the whole download first and keep the folder together: the chess engine sits beside GambitFighters.exe.

## Playing {#playing}

Q: Can I play ordinary chess without the Duels?
Yes. Turn **Duels** off in Settings. Captures then happen on the board, checkmate ends the game and draws stay draws. The change applies from your next game.

Q: Can a game end in a draw?
Not with Duels on. Stalemate, repetition, the 50-move rule and too little material all lead to a [King's Duel](/guide/rules/#kings-duel) between the two Kings instead.

Q: Does a piece stay hurt after a Duel?
No. Every Duel starts with both fighters at full health.

Q: What happens if a Duel runs out of time?
The Attacker wins, so as the Defender you have to win outright. In a King's Duel, the King with more health left wins.

Q: Is checkmate the end?
Not quite. The mated King gets a [Last Stand](/guide/rules/#last-stand) against the checking piece. If it wins, the game goes on.

Q: My Magic or Power Move won't come out. What am I doing wrong?
Roll down, down-forward, forward quickly (in under a third of a second), then press the attack button. "Forward" means toward your opponent, so it flips when you are on the right. A Power Move needs the motion twice and all 3 Power bars full. The [Training room](/guide/modes/#training) can keep your Power meter full while you practise.

Q: How do I see all of a fighter's moves in the game?
Open the [Training room](/guide/modes/#training): it shows the move list for the fighter you pick, and **Play all** performs every move for you. The full lists, with keys, are also on [Fighters and moves](/guide/fighters/).

Q: Is there a single-player mode?
Yes: [Versus AI](/guide/modes/#versus-ai), with Easy, Normal and Hard levels. You can also practise alone in the Training room.

## Controls {#controls}

Q: Can I use a gamepad?
Yes, up to two. The first pad connected is Player 1 and the second is Player 2. Buttons are named for an Xbox-style pad; on a PlayStation pad, X is Square, Y is Triangle, B is Circle and A is Cross.

Q: Can I change the keys?
Yes, every key and button, for both players, in **Settings > Controls**. See [Remapping](/guide/controls/#remap).

Q: Two of us on one keyboard, and some moves don't register. Why?
Many keyboards can't detect lots of keys held at once. Try **Settings > Latency test** to see what yours can do, remap to keys that work together, or use a gamepad.

## Saving {#saving}

Q: How do I save my game?
You don't need to: the game saves after every move and every Duel. Choose **Continue** on the title screen to carry on. In the browser, saves stay in that browser on that device.

Q: Can I review my game in a chess program?
Yes. Choose **Export PGN** from the pause menu, or press `F4` on the board. Duel results are written into the file as comments.

## Online {#online}

Q: How do I play a friend online?
One of you chooses **Play Online > Make room** and shares the six-character code; the other chooses **Join room** and types it. See [Online play](/guide/online/).

Q: The desktop game can't reach the lobby. What's wrong?
Open **Play Online** and check the **Lobby** box says `https://gambit.port0.org`. The browser version fills this in for you; the desktop version needs it typed once.

Q: It says "A new version of Gambit Fighters is out". What now?
Online games only pair identical versions. Reload the page if you play in the browser, or [download the new version]({DOWNLOAD}) for the desktop.

Q: What if my connection drops mid-game?
The match pauses and your game reconnects by itself. If the game closed, start it again and choose **Play Online > Rejoin Match**. Your opponent waits at least 5 minutes before they can claim the win. See [disconnects](/guide/online/#disconnects).

Q: Are there accounts, rankings or matchmaking?
Not in the current version. Online play is by room code, between friends.

## Accessibility {#accessibility}

Q: I'm sensitive to flashing light. Can I tone it down?
Yes. **Reduce flashing** is on by default and dims the flashes that remain in Duels. You can also turn off **Camera shake** in Settings.
