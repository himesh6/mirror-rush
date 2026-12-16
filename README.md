# Reflex Arena · Mirror Rush V8

A 60-second reaction game for a live event booth. Hit the glowing lane on a cyan cue. On a pink cue, flip the board in your head and hit the opposite lane. If the far left lights up pink, hit the far right.

## Play

Open [dist/index.html](dist/index.html) locally in a browser. No build step or account is required. Pick a mode and difficulty, enter initials if you want a personal record, then press Space to start. Esc cancels the round.

| Mode | Controls | Challenge |
| --- | --- | --- |
| Solo | A S J K or tap | Chase the daily leader's pace |
| Local duel | A S D F vs J K L ; | Two players get the same cues on one keyboard |
| Adaptive rival | A S J K or tap | Race Echo, a local opponent that adjusts to your responses |

Rookie gives you 2.2 seconds for the opening cue, Pro gives you 1.75 and Elite gives you 1.15. Elite introduces mirror cues in the first block. After three correct responses of each type, compare your median direct and mirror reaction times.

## Run a booth

From the repository root, start a local server for the spectator display.

```sh
python -m http.server 8080 --bind 127.0.0.1 --directory dist
```

Open http://127.0.0.1:8080/ in Chrome or Edge. Click Spectator screen before starting the game, allow the popup, and move it to a second monitor. Use the same browser profile. Keep the game visible. Hiding it cancels an active round to prevent stale scores. Esc cancels, Space starts and the results screen resets after 20 seconds. Opening a scorecard extends the viewing period.

## Booth operation

Use anonymous initials only. Today's top eight human scores and their time splits stay in browser storage by local date. Only the current day appears. Older data stays on the device until cleared. Use a dedicated browser profile for the event and remove it after the event. The second screen receives local updates through BroadcastChannel. No network needed for keyboard, touch, sound or local scoring once the page is loaded.

- Solo uses A S J K or the four pads. The first run sets the ghost pace.
- Local duel uses A S D F versus J K L and semicolon. Both players get identical cues. Use a keyboard supporting simultaneous key presses.
- Echo uses recent direct and mirror reaction times and a smoothed miss rate. This is a local algorithm, not a trained AI model. It never enters the leaderboard.
- Optional hand tracking needs internet for MediaPipe Tasks Vision 0.10.14 and Google's hand model and a secure context such as localhost. The browser asks permission before use. Pinch with your thumb and index finger and open between selections. The camera stops on exit, page hide, or round end. Hands-free mode needs a camera test before booth use.

## Verification

Run node test.cjs with Node 20 or newer. The harness reads the actual scoring functions from dist/index.html. It exercises 100 simulated matches and 9,200 paired cues. This is logic coverage only. Real playtesting still matters.

## Development

The game uses HTML, CSS and JavaScript in a single file. AI assisted with implementation and test generation. WebStorm was used to launch the game in Chrome, run the tests and inspect the difficulty settings at a breakpoint in test.cjs.

For static hosting, publish the contents of `dist`. Netlify reads the publish directory from netlify.toml.

## License

[MIT](LICENSE). Optional third-party libraries and model files remain subject to their respective licenses.

## Practice check

Open Practice 3 cues. Try an incorrect answer first and check that the hint explains the swap. Finish with S, K, S in Solo or S, F, S in Local Duel. Practice has no timer and creates no score. Try switching modes and difficulties with the spectator window already open. The displayed board should update immediately.

For optional browser regression tests, install Python Playwright and its Chromium browser. Run the local server above and use a second terminal to run `python booth_test.py http://127.0.0.1:8080/`.

### Booth trial

Invite five first-time players. Let each try the game without coaching. Note whether they can explain pink after the practice, whether they complete a round, and whether they choose a rematch. Ask the next person in line who is leading while the match is in progress. Report actual counts and one change made in response. No names or contact information needed.

## Booth cup

Choose a difficulty, open **Booth cup**, and choose four or eight players. Fill the slots in pairs or leave the defaults. Create the bracket and start the highlighted matchup. First player uses A S D F and second player uses J K L and semicolon. Each duel runs for 60 seconds. Allow at least 3 minutes for four players or 7 minutes for eight, plus handoffs, countdowns and tie replays. Cup matches also count on the daily duel board.

Open the spectator screen before entering the cup to show the bracket between matches. Press Escape during a duel to abandon that attempt. A tie repeats the pairing. Use View bracket after a match, or wait 20 seconds. Reloading the same tab retains completed results if session storage is available. Reopen View cup to continue. Finish cup clears the bracket. Use one controller tab per booth.

## Reproduce the timing checks

Run `node test.cjs` in WebStorm. See [the workflow story](AI_SHOWCASE.md) for the clock boundary test. For browser checks, use Python with Playwright and Chromium. Run `python finish_test.py`, `python cup_test.py` and `python booth_test.py` from the project root. The tournament test injects responses and advances the game clock. It checks the interface and bracket logic without waiting a minute per round. These are automated tests. No audience turnout or human playtest results are claimed.

## Match replay

Choose Review cues from the results screen. The solid line tracks the first player and the dashed line tracks the second. Use the arrows or slider to inspect each cue. The highlighted moment returns to the final lead change, the largest change in the score gap if nobody overtook, or the highest scoring cue in Solo. Only the last round is held in memory. The countdown pauses during review and restarts at 20 seconds when you close it.

Run `python replay_test.py` to reproduce a wall refresh and inspect an 18-cue comeback. Run `python timed_test.py` for a full 60-second keyboard duel plus countdown and bracket handoff. The latter uses real time and requires a foreground browser page with responsive rendering. Both tests simulate players. Browser checks used Chromium, including a mobile viewport. Camera input and physical phones require separate testing.

## V8 spectator replay

Open Spectator screen from the controller before starting a match. After a game, choose Review cues and move the slider. Both displays show the signal and the required lane. The audience can see how the lead changed. Close the replay to return to the result. During a review or while saving a card, the host controls the handoff. Close the dialog to restart the return timer.

For an automated check, install Playwright with `python -m pip install playwright` and `python -m playwright install chromium`. Run the scripts separately from this directory. The replay test includes refreshing the second window mid-review. The tests do not require a camera.
