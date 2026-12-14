---
title: Online play
description: Play Gambit Fighters online with a friend: make a room and share its code, join with a code, the chess clock, what happens if someone disconnects, and keeping your version up to date.
image: online_menu
---
<p class="eyebrow">Player guide</p>

# Online play

Play a friend on another machine. One of you makes a room and reads out its code; the other joins with it. Browser and desktop players can play each other in any mix, as long as both have the same version of the game.

{{shot online_menu}}

> **Playing from the desktop version?** Before your first online game, open **Play Online** and type `https://gambit.port0.org` into the **Lobby** box. The game remembers it. The browser version is set up already.

## Make a room {#make-room}

1. Choose **Play Online** on the title screen, then **Make room**.
2. Pick the settings for the match:
   - **Clock**: 5 min + 3 s, 10 min + 5 s (the default), 15 min + 10 s, 30 min, or No clock.
   - **Duels**: on or off.
   - **You play**: White, Black or Random. Your friend gets the other side.
3. The **Room** screen shows a six-character code. Read it out or press **Copy code** and send it to your friend.
4. Wait on that screen. It shows **Waiting for the other player...** until your friend joins, and the game starts by itself.

Press **Cancel** to close the room. A room that nobody joins expires after 30 minutes.

{{shot online_make_room}}

## Join a room {#join-room}

1. Choose **Play Online**, then **Join room**.
2. Type the code your friend gave you. Capitals don't matter, and spaces or dashes are ignored.
3. The game connects and starts.

{{shot online_join_room}}

### Room codes {#codes}

A code is 6 characters, made of the letters A to Z and the digits 2 to 9. It never uses 0, O, 1 or I, so it is hard to misread.

If joining fails, the game tells you why:

| Message | What to do |
|---|---|
| A room code has 6 letters and digits. | Check you typed all six characters. |
| No room has that code. | Check the code with your friend; they may have cancelled the room. |
| That room has expired. | Ask your friend to make a new room. |
| Too many tries. Wait a minute and try again. | Wait a minute, then type the code again. |
| The game server is not running. Try again in a few minutes. | The online service is down for a moment. Try again shortly. |

## The chess clock {#clock}

- Your clock runs only on your turn, and stops during Duels.
- After each of your moves you gain the extra seconds shown in the clock setting (the "+ 3 s" in 5 min + 3 s).
- If your clock runs out, it counts as a Withdraw: you lose.
- An online game cannot be paused.

## If someone disconnects {#disconnects}

The match pauses as soon as either player's connection drops.

- **If you dropped**, your game shows **Reconnecting...** and gets you back in by itself. If your game closed or crashed, start it again, open **Play Online** and choose **Rejoin Match**.
- **If your opponent dropped**, you see **Opponent disconnected** with a countdown. After 5 minutes you can choose:
  - **Claim the win**: the game ends, counted as a Withdraw by the player who left.
  - **Extend 5 minutes**: wait longer. You can extend as many times as you like.
- If both players stay away for 30 minutes, the match ends with no result.

## Versions {#versions}

Online games only pair players on exactly the same version. If yours is out of date you will see:

> A new version of Gambit Fighters is out. Download it at gambit.port0.org.

The browser version is always current: reload the page. For the desktop version, [download the new version]({DOWNLOAD}) and replace the old one. The version number is shown on the title screen.

## What's not there yet {#not-yet}

Online play works with room codes between friends. There are no accounts, matchmaking with strangers, rankings, chat or spectating in the current version.
