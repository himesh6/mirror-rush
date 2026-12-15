# Mirror Rush | From a glowing lane to a timing test

[Play the game](https://mirror-rush-arena.netlify.app/) · [Watch the WebStorm breakpoint and test results at 0:52](https://youtu.be/dFvnSzPPNys?t=52)

A player sees the left lane light up. On cyan, the right move is to press A. On pink, it’s K. For a booth game, that split second of hesitation is the fun part. I wanted to be sure the game was giving players a fair chance to make that decision.

I built Mirror Rush solo. I used ChatGPT and Codex outside the IDE to generate and revise game code, draft automated tests and interpret debugging output. I used **JetBrains WebStorm** to inspect the project, launch it in Chrome, run the tests and examine the timing values while the code was running.

## One missing default, five warnings

WebStorm flagged five references to the CSS custom property `--signal` in an early build. The game looked fine when I played it because JavaScript [sets the color on each active pad](dist/index.html#L278). The stylesheet itself had no starting value.

I used the inspection messages to narrow the problem down to one declaration. The [V4 stylesheet](dist/index.html#L7) now starts with `--signal: var(--ice)` on the root. A mirror cue can still override it with pink. The [test suite](test.cjs#L25) checks that the default stays in the file. Launching the game in Chrome let me check what that assertion can’t tell me — whether I could actually see the switch during play.

## Why I stopped at line 28

I wanted to check how quickly each difficulty could speed up after a streak. AI helped turn that question into a short loop that exercises the game's own [pace function](dist/index.html#L148). That let me try hundreds of consecutive hits and misses without having to play a perfect round by hand.

In WebStorm I set a breakpoint at [`let time=cfg.open`](test.cjs#L28) and opened **Threads & Variables**. The debugger showed `time` as undefined. That made sense once I looked at the highlighted line — the assignment was about to run. The Rookie configuration already held the starting value of 2,200 ms, a 17 ms step and a 950 ms lower limit.

The test applies 200 clean hits and checks the lower limit, then applies 200 misses and checks the upper limit. It repeats for all three levels. In a separate simulation, 100 matches covered 9,200 paired cues, including a check that a second response to the same cue cannot increase the score.

## What playing revealed

The tests passed, but a player can still find mirrored cues much harder than direct ones. In [my Solo run](https://youtu.be/dFvnSzPPNys?t=14), the gap between the two medians was over a second. That’s why I like showing both numbers on the scorecard. They give the next player something more specific to chase than a total score.

To reproduce the check, open the repository in WebStorm, run `node test.cjs` from the project root, then debug the same file with a breakpoint on line 28. Expand `cfg` and resume to compare Rookie, Pro and Elite.
