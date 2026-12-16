# Mirror Rush | Would the last point count?

[Watch the original WebStorm session at 0:52](https://youtu.be/dFvnSzPPNys?t=52) · [Open the tests](test.cjs) · [Inspect the game](dist/index.html)

Mirror Rush gives two players the same signal. Cyan means hit the glowing lane. Pink means hit its opposite. The whole contest turns on a fraction of a second, so I wanted to be able to explain where every point came from.

I built the game solo. I used ChatGPT and Codex outside the IDE to draft code, generate test cases and interpret failures. I used **JetBrains WebStorm** to inspect the project, launch it in Chrome, run the tests and examine values in the debugger. The video shows that original session. The later V6 through V8 checks described below ran separately in Node and Chromium through Codex.

## Five warnings led to one missing default

WebStorm flagged five references to the CSS variable `--signal`. The game looked fine because [the cue handler](dist/index.html#L564) assigned a colour each time a lane lit up. The stylesheet had no initial value. One [cyan default](dist/index.html#L7) covered all five references. I kept an [assertion](test.cjs#L25) for the declaration and used Chrome to check the switch to pink during play.

## What the debugger showed

I wanted to know whether a perfect streak could make Rookie unplayable. AI helped turn the question into a loop that calls the [game’s pacing function](dist/index.html#L243). I stopped in WebStorm at [the assignment on line 28](test.cjs#L28). Threads & Variables showed an undefined timer because the assignment had yet to execute. Expanding `cfg` revealed the starting window of 2,200 ms, a 17 ms step and a floor of 950 ms.

That gave me a concrete prediction. After 200 clean hits the window should be exactly 950 ms. The test checks that floor, then applies 200 misses to check the ceiling. It repeats for Pro and Elite. A separate simulation covers 9,200 paired cues, including attempts to score twice on one signal.

## A case the simulation missed

The simulation tested scores one cue at a time. It never asked what would happen if the browser drew a frame late. In V5, a scripted Chromium duel gave the human one hit and Echo zero, even though both answered before time ran out. The frame handler had already called `finish()` before checking Echo’s scheduled response.

The fix uses the scheduled answer time. A response must beat both the cue deadline and the round buzzer. The [browser test](finish_test.py) holds the next frame at 60.010 seconds and moves the answer by one millisecond at a time.

| Echo answers at | V6 human hits | V6 Echo hits |
| --- | ---: | ---: |
| 59.999 s | 1 | 1 |
| 60.000 s | 1 | 0 |
| 60.001 s | 1 | 0 |

**Try it in WebStorm.** Open the project with Node 20 or newer. Put a breakpoint on `return events` inside `atBuzzer` in [test.cjs](test.cjs). Debug the file. On the first stop, expand `events` to see player index 1 answer lane index 2 at 59,999 ms before the finish event. Resume once. At 60,000 ms only the finish event remains. The fourth case closes the cue early to check that a late answer cannot slip through.

For the booth, [a second browser test](cup_test.py) follows a four-player and an eight-player cup all the way to the spectator display. It checks that a draw advances nobody and that refreshing between duels preserves the winners. Those are the two moments when a booth host would otherwise have to reconstruct a bracket from memory.

## Which cue actually decided the match?

The first V7 browser test guessed that ACE lost the lead on a miss at cue 10. The replay jumped to cue 13 instead. Codex helped reproduce the sequence using the game's scoring function in [test.cjs](test.cjs#L67). The score history explained the difference. ACE still led by six after cue 12. On cue 13 both players hit. ACE earned 168 points and NOVA earned 197, including a 25-point streak bonus. That 29-point swing put NOVA ahead by 23.

The replay now shows the lead on either side of the selected cue. The browser test checks the exact text against the independently reconstructed score history. It also reloads the spectator window after the match. V6 lost the result on refresh. V7 restores it while results are on screen.

To inspect the comeback in WebStorm, set a breakpoint at [the history update](test.cjs#L77) with the condition `cueNumber === 12 || cueNumber === 13`. Debug the file and inspect `scores`, `margin` and each player's `chain`. Resume once to compare the two cues. This is a reproduction guide for the new test. The linked video covers the earlier pacing check.

## Showing the same turning point on two screens

The host can scrub the replay while the spectator display shows the lit lane, the target lane and the score swing. The game passes the selected cue through BroadcastChannel. If the second screen reloads, it asks for the current selection. The [browser test](replay_test.py) reloads that screen on cue 13, checks the two margins, then steps back to cue 12 and checks the second screen again.

The tournament screenshots in the V8 walkthrough come from simulated responses in Chromium. The earlier WebStorm footage shows the original pacing investigation. The replay and buzzer tests are available for judges to run directly.
