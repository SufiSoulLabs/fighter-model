# Fighter model

Tell it which fighter you want, and it fights that way. For people who make small games.

> "He boxes, but he's drunk, impatient and angry, he has a history of guerrilla fighting."

The model puts together a fighting style for him. Every style is equally strong and only skill differs; who the person is (drunk, calm, a beginner, a master) shifts the odds, but never decides the fight.

**Still being made.** The model in `fighters/model.json` works: its styles can be told apart, 16 of them fight much like counted real fights, and an MMA master changes between six styles inside one bout. Not finished: most styles have no stance or steps of their own yet, and nobody has tried it in a real game. Weapons come after hand to hand.

| Where | What |
|---|---|
| [`fighters/`](fighters/README.md) | The model, and how a game uses it |
| [`fighters/book/`](fighters/book/README.md) | 272 real fighting styles with their named moves, 641 of the 1,548 to watch |
| [`fighters/science.md`](fighters/science.md) | What research has measured, and what we do with it |
| [`fighters/START.md`](fighters/START.md) | **The handbook, first page:** what gave most, what cost most, recipes, tools, where to look |
| [`fighters/PLAN.md`](fighters/PLAN.md) | The handbook: mission, decisions, to-do list, every link |
| [`fighters/method.md`](fighters/method.md) | How we work: what to do in which order, when to believe a number |
| [`fighters/sources.md`](fighters/sources.md) | Every recording, project, paper and site we looked at, used or left, and why |
| [`fighters/lessons.md`](fighters/lessons.md) | What was learned on the way |
| [`moves/`](moves/README.md) | Tools that find, fetch and read free recordings |
| [`fighters/measure/`](fighters/measure/README.md) | Every tool and measuring script, one line each |
| `count/` | The page *Count a fight*: a person taps what a fighter does in a film |
| `library/motion/` | The first recorded blows |

## For AI agents

In this folder the skill `fighter-floor` (`.claude/skills/fighter-floor/`) shows the way. From any other project, in Claude Code:

```
/plugin marketplace add SufiSoulLabs/fighter-model
/plugin install fighter-floor@sufisoullabs-fighters
```

(What it installs: `.claude-plugin/marketplace.json` and `plugin.json`.) Then say, for example: *"Use the fighter floor. I want a patient boxer as the last opponent."*

## Thanks to

Carnegie Mellon University motion capture database (funded by NSF EIA-0196217); Open Motion Project, ACCAD, The Ohio State University (CC BY 3.0); G1 Moves by Experiential Technologies, moves by Mike Gassaway (CC BY 4.0); Harmony4D by Khirodkar, Song, Cao, Luo and Kitani (MIT); GrappleMap (public domain); Karate Stances Dataset by Pavani, Parolini, Goethel and Vilas-Boas (CC0) and Kyokushin recordings by Szczesna, Blaszczyszyn and Pawlyta (CC0), the first for the stances and the back-hand punch of Shotokan and Goju-ryu, the second for Kyokushin's stance, blows and defences. Counts of real fights: every source is named in [`fighters/fights.txt`](fighters/fights.txt), among them the karate bouts of Robalino and others (CC BY 4.0). Details: [`library/motion/LICENSE.txt`](library/motion/LICENSE.txt) and the [book](fighters/book/README.md).

The recordings keep their own terms. No licence has been chosen yet for our own part.
