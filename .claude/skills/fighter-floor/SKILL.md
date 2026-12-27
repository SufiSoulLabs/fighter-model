---
name: fighter-floor
description: The floor for anything with fighters - a working, tested model of 376 fighters (boxing, judo, karate, Muay Thai, MMA and hundreds more) that a game or a staged film fight can use at once, with recorded moves, bodies, real fight counts, tools, sources and every mistake already paid for. Use it before building, tuning, judging or animating a fighter, a fight, a fighting style, a fight move, a throw or a combat AI; before searching for fight recordings or fight statistics; and when somebody asks for an opponent that fights in a certain way.
---

# The fighter floor

Everything here works already. Start from it and put the effort into what is new.

Paths start at the top of the fighter-model repository: `${CLAUDE_SKILL_DIR}/../../..`. If this came as an installed plugin, read and copy from it but do not write in it; to improve the model itself, work in a clone of [SufiSoulLabs/fighter-model](https://github.com/SufiSoulLabs/fighter-model).

| The job | Read | Then |
|---|---|---|
| Put fighters into a game | `fighters/README.md`, *Use it in a game* | copy `fighters/fighter.js` and `fighters/model.json`; `fighters/shadow.js` shows how to draw them |
| "He boxes, but he is patient and angry" | `fighters/README.md`, *Tell it who the fighter is* | `fighters/words.js` |
| A fight for a film | `fighters/README.md`, *A fight for a film* | `fighters/tools/film.cjs` |
| Make the model better | `fighters/START.md`, `fighters/PLAN.md`, `fighters/method.md`, in this order | `fighters/tools/setup.sh`, then `fighters/tools/check.sh` |
| Find a recording, count, paper or project | `fighters/sources.md` | search only for what it does not hold |
| A real number for a blow, a throw, a rest | `fighters/science.md`, `fighters/fights.txt` | |
| Work out why something looks or fights wrong | `fighters/measure/README.md`: every tool by the question it answers | look before tuning |
| Build another thing that learns, or is judged by eye | `fighters/method.md` | |

## What must not be broken

1. Make nothing up. Every stance, move and number has a source somebody can open; what is ours is called ours.
2. Nobody wins by hidden strength. Styles start even; who the person is moves the odds.
3. Looks come first, then the counts. Look at a strip before calling anything done.
4. A number counts after 250 fresh bouts, and is told to anybody only after about 800.
5. Recordings keep their licences: credits in `README.md` and `library/motion/LICENSE.txt` go with them. Our own part has no licence chosen yet: ask the owner before anything is sold.
6. The rules stand twice, in `fighters/fighter.js` and `fighters/ring.py` or `fighters/mma.py`. Change both, then `check.sh PYTHON rules`.
