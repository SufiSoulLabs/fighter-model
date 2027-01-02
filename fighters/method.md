# How we work: the methods that paid off

For anybody, person or agent, who goes on from here or wants to bring something else this far. [START.md](START.md) says what is here and how to make each part; [lessons.md](lessons.md) holds each lesson with its story. This page is only the way of working. Every line was paid for in this project; nothing is general advice.

## The loop

One change at a time goes through all eight steps. Skipping one is how each of our dear mistakes happened.

1. **Say what better means, as a number and as a picture.** "Boxers: 75 to 80 wins in 100, by choosing better, never by strength; and it must look good." Agree on it with the owner before starting. A number alone once gave a champion who only boxed.
2. **Count what is.** Not from a note: notes said "he always gets up by the clock", the count said 72 of 100, real men 70, and nothing had to be built.
3. **Compare with the real thing,** counted by somebody else. Our own exam said 83% while boxers were kicking.
4. **Ask why each single case failed,** not what the average is. A table by distance, by what the other one was doing, by which style he was in. It usually takes one short script and one minute, and it ends days of turning knobs. Tools for it: *Why* in [measure/README.md](measure/README.md).
5. **Try the smallest change without saving it** (`measure/tune.mjs`; or a copy of the folder). Rules before numbers, numbers before training.
6. **Prove it on fresh cases:** how, below. Then look for what it broke elsewhere: the other opponents, the counts against himself, `tools/check.sh`.
7. **Look at it** (`tools/strip.cjs`). Every fault the owner ever found had passed all our numbers.
8. **Write it down and save it the same day:** the setting with its reason, the lesson, what was tried and left, the tool. Then tell the owner.

**An example, start to end** (27 December, the master against boxers): goal 75 to 80 (1); he won 58 (2); a pure judoka won 64 against boxers but the master in judo 29 (`measure/alone.mjs`), and three of four throws failed because he began too far away or into a punch (`measure/throws.mjs`) (4); six small settings, each tried alone (5); 75 of 100 over 840 fresh bouts, five other opponents about the same, 78% against characters he never met (6); the strip showed the kick, the step in and the throw (7); `pace.prey` in [mma.txt](mma.txt) (8). A new training was tried too: the same wins, uglier. Left out.

## When may I believe a number?

| Bouts | A result of 75% really means | Good for |
|---|---|---|
| 60 | 64 to 86 | nothing |
| 120 | 67 to 83 | throwing out bad ideas |
| 260 | 70 to 80 | choosing between settings that differ by 8 or more |
| 840 (three fresh seeds of 280) | 72 to 78 | telling the owner |

- **The setting that won among ten tries is partly lucky.** Always run it once more on a seed that was not used to choose it, and tell that number.
- Compare two versions on the *same* seed, then confirm on a new one.
- What a check would show if the thing were broken: break it once on purpose and see it fail (`tools/ends.cjs` was shown a page we knew to be broken).
- Opponents nobody trained on, beside the best simple rival and a blind copy (`measure/overfit.mjs`).
- Say what was not checked.

## Making something that learns

In this order; each step is some hundred times cheaper than the next. **Most of what we have was won in the first three.**

1. Mend the rules of the world (what costs breath, when a blow can reach).
2. Bind an instinct to its moment ("steps back *when a blow is coming*"), as a push on the wish, not as a fine.
3. Fit the habits to counted real ones (`habits.mjs`, `par.mjs`): a minute.
4. Teach a small picker on top of the finished brain (`mma.py`): seven minutes.
5. Train the brain: an hour, only with the whole list of changes ready. The last one was not better than the old.

Always: the same rules stand in the training and in the game and are compared to the last digit (`check.py`, `check.mjs`); keep the old brain; note what a trained thing was trained *with*.

## Making something that is looked at

- Plain first: a clay body, big, from the side, before skin and light.
- Beside the source: our stance next to the photo it was measured from.
- A strip of 12 to 16 small pictures shows what a film hides.
- To the end, on a phone and a wide screen, from the very folder that goes out: `tools/pages.sh`.
- What nobody recorded is said to be ours, in the page itself.

## Finding things

- [sources.md](sources.md) first. Then raw data before papers, the sport's own language, its federation, the figures in old papers.
- Licence inside the files; who, how old, how good; a second source.
- Closed sites: collect them, ask the owner once. No way round a door that is shut.

## Working with the owner

- Result first, a picture or a link, short plain words, no file names. Before and after in a small table.
- Say what is weak without being asked. One question at the end at most.
- **Their eye finds what our checks miss.** A complaint about one picture is a complaint about a kind of fault: find all of its kind, and build the check that would have seen it.
- When they ask "isn't that too little?", the goal was too low, not their patience.
- Decisions in their own words, the same day, in [PLAN.md](PLAN.md#decided-by-the-owner). Never ask again what is written there.

## Working on this machine

- It gets wiped: save and push after every finished step, tools too.
- One command at most two minutes; split long ones into parts that run side by side, three or four at once (four cores, no graphics card), and look at whether each part came to its end. Out of time is not passed.
- Numbers made while a training was still writing its file are worthless: wait for it to finish.
- Try a training in a copy of `fighters/`, never in place.
- What came from the internet gets its own folder and is read with `python -I`.

## Skills and guides: what each was worth to us

| Skill or guide | Where | For | What it gave |
|---|---|---|---|
| **fighter-floor** | here, `.claude/skills/fighter-floor/` | anything with fighters | the way into this handbook |
| **game-floor** | [Vesper](https://github.com/SufiSoulLabs/vesper), `.claude/skills/` | a new game, page, film | the first recorded blows, how a fight should look, the free body |
| `library/aesthetic/`, `library/anti-slop/` | Vesper | before and after every screen | in use for the pages |
| anatomy handbook | [Vesper, on a branch](https://github.com/SufiSoulLabs/vesper/tree/claude/friendly-goldberg-ca1cbl/library/anatomy) | before changing a body or judging a picture | true sizes of 6,068 people, how far joints go, hands, faces, what AI video gets wrong |
| game-feel | Vesper | freezes and shakes on a hit | proven there; the wait after a hard blow follows the same idea |
| web-game-playtest | Vesper | testing a playable page | proven there; here our own `tools/` do it |
| character-animation, blender-animation | Vesper | rigs, cleaning recordings | not used here: open these first when moves go to other people's characters |

What helped was reading them, not a skill that does the work.

## Bringing another subject this far

What we would do again, in this order: (1) the mission in the owner's words and one test that would prove it; (2) an honest list of parts with *yes, partly, no* ([ten.txt](ten.txt), counted by a tool); (3) search each part once, broadly, and write down also what was *not* found; (4) the smallest whole thing that works end to end; (5) real counts to compare with, before any tuning; (6) the weakest part first, through the loop; (7) one part finished completely before spreading; (8) an empty folder and this handbook: does it come back (`tools/rebuild.sh`)?
