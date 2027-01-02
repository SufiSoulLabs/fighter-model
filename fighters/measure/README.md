# Every tool and measuring script, one line each

How to call one stands in its first lines. `node` for `.mjs` and `.cjs`, the python of `tools/setup.sh` for `.py`. Read this before writing a new one.

## Every day

| Tool | Question it answers |
|---|---|
| `tools/check.sh PYTHON [part]` | everything still right? Parts: book, body, rules, words, fights, exam |
| `tools/handbook.py` | does the handbook name every file, and only files that exist |
| `tools/known.py` | how far are we, style by style |
| `fights.mjs`, `tools/style.mjs STYLE` | is a style like counted real fights; the same for one style on one line |
| `alone-ring.py [styles]` | the master kept in ONE style against each of the six: where his skill is weak. First thing to run before `mma.py`. `PACE`, `CALM` |
| `takedowns.mjs BOUTS "boxing,master"` | the master: wins, throws tried a minute, how many work, blows. `PACE`, `CALM`, `MMA`, `SEED` |
| `when.mjs STYLE "other style" [bouts]` | at what moment his blows land and what they cost him: ready, just missed, hurt. Shows the skill he lacks |
| `level.mjs [bouts] [styles]` | the six specialists each against each, with the strength they really hit with (must be 1); `BARE`, `SENSE` try settings |
| `table.mjs [bouts]` | the same for all 16 styles with real moves: who needs teaching |
| `tools/school.mjs STYLE` | looks for the judgement with which a specialist does best, by many tries |
| `tools/ends.cjs [FOLDER]` | do whole bouts play to their end without an error, ours or a page about to go out |
| `tools/stand.cjs OUT.png STYLE...` | how do styles stand, side by side in one picture |
| `tools/strip.cjs A B MOVE OUT.png` | how does a moment look; `"straight>cross"` for two blows in a row. Look before calling anything done |
| `tools/shot.cjs`, `tools/walk.cjs` | one blow big; stepping |
| `tools/pages.sh OUT` | the three pages ready to go out: puts their folders together, plays bouts to the end, opens them on phone and wide screen (`tools/pages.cjs`) |

## The MMA master

| Tool | Question it answers |
|---|---|
| `mma.mjs [bouts] [styles]` | how often he wins, and with which mix |
| `mma-real.mjs` | he beside 22,594 counted UFC rounds |
| `mma-ring.py` | is he the same in training and in the game |
| `chains.mjs A B [bouts] [gap]` | which blow follows which, and how many in a row. Gap .6 to see combinations, 1 to cut attacks |
| `alone.mjs [style]` | does one of OUR rules cripple one of his styles: each of the six pure, beside the master kept in it |
| `ends.mjs [style] [bouts]` | every blow, throw and hold of the master: how often it lands, how it fails, what it deals and costs. Look here first when he loses |
| `mix.mjs [bouts]` | which styles the master uses against invented characters, and how often he wins |
| `own-sport.mjs [bouts] [styles]` | how the master does against each specialist in that one sport. No limit is wanted. `SENSE='{"cover":6}'`, `PACE='{...}'`, `CALM`, `SEED` try settings |
| `mma-alone.py` | which of his six styles beats whom. Look here before turning a knob |
| `tune.mjs` | tries settings without saving them, everything on one line |
| `why.mjs [who] [other] [bouts]` | why his blows do not land: too far, stepped away, blocked |
| `loses.mjs [style]` | where he loses his health, and to what |
| `throws.mjs [style]` | why his throws work or fail: move, distance, what the other one was doing |
| `knock.mjs [bouts]` | how often is somebody knocked down, by what, what happens then, does he still win |
| `getup.mjs [bouts] [A] [B,B]` | how does the time on the ground end: up, held, turned over, given up |
| `overfit.mjs` | did he only learn his opponents by heart |
| `ufc.py`, `grapplers.py` | the counts themselves: real MMA, real jiu-jitsu |

## Why does a style do that

| Tool | Question it answers |
|---|---|
| `defence.mjs [style]` | what does it defend against, and with what |
| `miss.mjs A STYLE "others"` | why do its blows miss: too far, too close, dodged |

## The body

| Tool | Question it answers |
|---|---|
| `joints.py`, `sides.mjs` | can a real body do this; is left on the left. Run both on every new recording |
| `balance.mjs`, `plates.py` | would he fall over; how real karateka carry their weight |

## From a recording to a fighter

| Tool | What it makes |
|---|---|
| `karate-stances.py`, `karate-punch.py` | stance and back-hand punch of Shotokan and Goju-ryu (Porto, CC0) |
| `shotokan-steps.py` | how Shotokan steps (Carnegie Mellon 135) |
| `karate-bouts.py` | counts out of 20 point karate bouts |
| `stance-film.py` | how people stand, out of any film that shows them from the side; `show` draws the bones on the pictures. Boxing, kickboxing, Muay Thai, combatives |
| `stance-one.py` | the same for one man with the camera close, or two who hold each other: every moment and a sheet, you choose the ones where he stands ready. Judo, MMA |
| `kyokushin-fetch.py`, `kyokushin_read.py`, `kyokushin_bones.py` | single files out of the 9.9 GB zip; reading them, adults only; onto our skeleton |
| `kyokushin.py`, `kyokushin-guard.py`, `kyokushin-moves.py` | its stance; its guard; `own/kumite.json`. Order of all of them: first lines of `kyokushin-moves.py` |
| `kyokushin-speed.py`, `kyokushin-distance.py`, `kyokushin-book.py` | how fast; how near; the pictures for the book |
| `grapplemap.py`, `ground.py`, `ground-look.py`, `tools/drawn-look.py` | drawn grappling: how low and bent; the map of the ground; pieces by number; find and draw pieces |
| `film.py` | a piece of film to bodies: slow moves only |

## Setting up, saving, papers

| Tool | What it does |
|---|---|
| `tools/setup.sh`, `tools/rebuild.sh`, `tools/refit.sh` | an empty machine; does everything come back out of the repository; everything after a training, in order (`tools/refit-some.sh`: some styles only) |
| `tools/paper.py`, `tools/quotes.py` | medical papers with their tables; do our quotes stand on their pages |
| `tools/film.cjs` | a whole fight as a film ([how](../README.md#a-fight-for-a-film)) |
