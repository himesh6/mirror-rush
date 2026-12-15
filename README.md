# Reflex Arena · Mirror Rush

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
