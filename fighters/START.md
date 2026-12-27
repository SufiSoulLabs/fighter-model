# Start here: what we paid to learn, on one page

Asked for by the owner on 26 December 2026: "I don't want to ever repeat and have to go through the lessons that we've that are so hard fought and won." And what makes it good enough: "The criteria is that any new agent would be able to create the same thing or better with just the reference of the handbook. That all our hard earned and won efforts are accessible. So that this is the floor for newer conquests." How that is tested: *The floor*, below. Read this page first, then [PLAN.md](PLAN.md) (mission, decisions, to-do). Everything else is opened when needed:

| You want to | Open |
|---|---|
| know what the owner decided, and what is next | [PLAN.md](PLAN.md) |
| know if a recording, project or paper was already seen | *Recordings* in [PLAN.md](PLAN.md#recordings), then [lessons.md](lessons.md), then [repos.md](repos.md) (389 names) |
| make the MMA master better | *THE MASTER NOW* in [mma.txt](mma.txt) |
| know what a tool or measuring script does | [measure/README.md](measure/README.md) |
| put a real number on a blow, a throw, a condition | [science.md](science.md) |
| know how real bouts of a style look, and what is forbidden in it | [fights.txt](fights.txt), [rules.txt](rules.txt) |
| use the model in a game | [README.md](README.md) |

## What gave the most for the least

Highest first. "Again when" says when to reach for it next time.

| | What we did | What it gave | Again when |
|---|---|---|---|
| 1 | **Compared our fighters with counted real bouts** (`fights.mjs`) | Showed in a minute that our taekwondo struck 38 times a minute (real: 14 to 15) and that boxers kicked, while our own exam said 83% | Before believing any score of our own |
| 2 | **Shifted habits without training** (`habits.mjs`, then `par.mjs`) | From 4 of 19 real numbers right to 82 of 94. About a minute for a few styles; a training takes an hour | A style does the right things too often or too seldom |
| 3 | **Looked for raw data, not only papers** (Zenodo, figshare) | Kyokushin, Shotokan and Goju-ryu bodies (CC0), 20 karate bouts written down action by action | A style has no body or no counts |
| 4 | **Took only the few MB we needed** out of huge sets | Two-person fights out of 350 GB; single karate files out of a 9.9 GB zip | Any set over 1 GB |
| 5 | **GrappleMap**, drawn by hand, public domain | All locks and chokes on the ground and most throws, in one go | A throw, lock or hold is missing. List *every* piece first: we missed the standing wrist lock and the suplex at first |
| 6 | **Tried rule changes on the trained model**, in a copy of the folder, before training again | Endless attackers fell from 94 to 63% in minutes. Second time: from 72 of 82 to 80 of 94 real counts before any training | Something wins too often, or before every training |
| 7 | **Asked what each act answers,** not only how often it is done | 78 of 100 blocks were at nothing; no check had seen it | Before believing that a number is right |
| 8 | **Asked the owner once for all closed sites together** | Counts for Muay Thai, judo, sumo and wrestling the same day | Several sites are closed |
| 9 | **Tried the owner's own example first** | Found in a minute what every test had missed | The owner describes a fighter |

**Gave little for the effort:** 48 GitHub searches (611 projects, about 30 worth opening; the list is in `repos.md`, so do not search again); more words for the condition of a fighter, before the styles themselves were real; stances made up from words, 27 of them, all thrown away; averages of fairness, which hid hopeless pairs.

## The floor: from this handbook alone to where we are

You start from the finished thing, not from zero: the brain, the bodies, the counts and every tool are in this repository. **Go up from here; do not build it again to see if it works.** First prove that your copy is whole: `tools/setup.sh`, then `tools/check.sh`. If something is lost or doubted, this is how each part comes back:

| Part | Made from | By |
|---|---|---|
| Recordings | their free homes, named in `book/clips.txt` | `book/recordings.py WORK` |
| `book/clips.json`, `matched.json`: which move can be watched | the recordings, `clips.txt`, `match.txt`, `reject.txt` | `book/match.py WORK` |
| `moves.json`: reach, height, speed of 47 moves | the recordings kept in the repository | `measure.py` |
| `poses.json`: how the bodies move | the same, `own/`, and `react.json` (blown off his feet, made by `react.py` from the free library in Vesper); bones and knees put right by `bones.py` | `poses.py` |
| `body.json`: the bodies themselves, skin, hands, builds | MakeHuman's body (CC0, inside the free package anny), `builds.txt`, `hands.json` | `body.py` |
| `film/man0.json`, `man1.json`, skins: the two film actors | [MHR](https://github.com/facebookresearch/MHR) (Meta, Apache 2.0), `film/muscle.npz` (its maker `film/muscle.py` needs the older MakeHuman actors, which are not kept: the finished file is) | `film/people.py` |
| `styles.json`: 377 fighters | `styles.txt`, the book, `traits.txt`, `favourites.txt` | `styles.py` |
| `stances.json` | `stances.txt`, `steps.txt` | `stances.py` |
| `brain.npz` | the rules in `ring.py`, about an hour | `train.py` |
| `mma.json`: the MMA master's picker | the brain, about 4 minutes | `mma.py` |
| `odds.json`, `model.json` | the brain | `odds.py`, `pack.py` |
| `chain.json`: combinations | written by hand from [science.md](science.md#which-blow-follows-which) and our own numbers; `stances.py` and `pack.py` carry it into the cards and the model | - |
| `habits.json`, `par.json` | `fights.txt`, `rules.txt`, the model | `habits.mjs`, `par.mjs` |

**How we know that this is true:** on 26 December a fresh copy was followed with nothing else at hand. Moves, bodies, styles, stances and model came out the same to the last byte. It also showed what was missing: one script that ran only on our machine, and four tools we used every day and had never saved. All are in now. The recordings came last and failed: the script did not know where the Kyokushin ones live. Mended, and then `clips.json` and `matched.json` came out the same too. Done again on 27 December after the handbook was put in order: empty folder, `setup.sh` (20 s), `rebuild.sh quick` all the same, every part of `check.sh` but the exam, the MMA master wins as often there. Not repeated that day: fetching the recordings, the body, teaching the master. **Do it again before every big step, and whenever somebody says the handbook is complete:** `bash fighters/tools/rebuild.sh WORK PYTHON` does all of it and says `same` or `BAD` for each file. Where you have to ask or guess, the handbook is wrong: mend it there and then.

**What the floor is not yet.** To go higher, start here and not with what already works: [mma.txt](mma.txt) is the milestone we are on, [ten.txt](ten.txt) says box by box what the ten styles miss; *Known to fail today*, at the end, what is wrong; *Right now* in [PLAN.md](PLAN.md) what comes next.

**The three pages the owner uses** (private; ask for the live version before changing one, and change only what changed):
| Page | Files |
|---|---|
| [Tell me a fighter](https://claude.ai/artifact/1zTaSZxVgY5mhaBC4CbyUn) | `index.html fighter.js shadow.js words.js model.json poses.json flesh.js body.json` out of `fighters/` |
| [Count a fight](https://claude.ai/artifact/Kimghx7Pb4CdrEjpcU7RU2) | `index.html` out of `count/`, the rest except `words.js` out of `fighters/`. Its red bars (`OURS`) are typed in |
| [Book of fighting styles](https://claude.ai/artifact/PiATisxgkiVjem6Peern4X) | `index.html book.json clips.json` out of `fighters/book/` |

How to use what people counted there: Count a fight** ([the page](https://claude.ai/artifact/Kimghx7Pb4CdrEjpcU7RU2), source in `count/`; the owner said yes, 26 December). Nobody has published counts of Kyokushin fights, so the owner taps what one fighter does in a real final. First a warm-up with our own fighter, whose blows we know: that says how far a count can be trusted. Counts lie in the page's store, collection `counts` (events with the time in the video). Before using them: at least two counts of the same minute that agree. The page needs `fighter.js`, `shadow.js`, `model.json` and `poses.json` beside it; the red bars (`OURS`) are typed in, count them again after a training.

**Working with the owner.** Short, plain words, the result first, a picture or a link before an explanation. Say what is weak and what was not checked without being asked. One question at the end at most, and only if the answer changes what you do. They correct the direction quickly and are usually right: write it down the same day, in their words, as a rule in [lessons.md](lessons.md). No talk of what waits (weapons, conditions) while the core is open.

## The ten rules that cost the most

1. **Make nothing up.** A recording, a measured photo or film, a drawing by somebody who does it, a published number; in that order. Nothing found: leave the gap and say so.
2. **Core first:** every bare-hand style, five things right in each (stands, moves, does, defends, thinks). Weapons, conditions, mixing, selling wait.
3. **Finish the list of moves, then train once.** One training was thrown away.
4. **Mend the rules before the numbers,** and measure all styles before explaining one.
5. **Judge against real people,** not against our own card.
6. **Read every failing line, not the end of the output.** On 26 December three failing checks were passed over because only the last lines were looked at.
7. **A check cut off by the clock did not pass.** Neither did one run with one seed.
8. **Open the files before trusting a page.** UMONS-TAICHI says CC BY on its page and non-commercial inside. The Kyokushin set holds children: adults only.
9. **Look at what a group holds before quoting its number,** and at the year: taekwondo of 2005 is another sport than that of 2025.
10. **What is used twice goes into the repository the same day.** The trained brain itself was found only on a machine that gets wiped. It is `brain.npz` now.

**How far are we?** `python3 tools/known.py`, not a feeling. Its last part is the ten styles we finish first (nine, since sumo is out); what is missing for each stands in [ten.txt](ten.txt).

## Is the material itself right?

The owner, 26 December: "The material you refer matters also doesn't it. What if you refer to something messed up or inaccurate". A source is not proof. Before anything goes in, answer all five, and write the answers beside it:

1. **Who is it?** A named grade or a known fighter of that style. A learner, a soldier in a demonstration or "somebody in a film" can test a tool, never teach the model.
2. **What was he doing?** A fight, practice, or a show? They look different.
3. **Does a second, independent source agree?** If not, mark it *one source*. If two disagree, use neither until we know why.
4. **Is it whole?** Hidden or guessed parts are left out, not filled in.
5. **Has a person looked?** We look at every picture; somebody who trains the style has the last word. That has not happened for any style yet.

**The model was put through these questions on 26 December, weakest first.** Do not do it again; go on from here:

| What | Found | Done |
|---|---|---|
| How each style thinks (9 numbers for 272 styles) | All of them our own idea | Out. 134 numbers of 88 styles have a quoted sentence ([traits.txt](traits.txt), checked by `tools/quotes.py`), the rest is the middle |
| 480 pictures "only an example" | 114 were another movement | Out, each with its reason ([reject.txt](book/reject.txt)) |
| 230 pictures "the same move" | 48 were only alike | Now called an example |
| Favourite blows of the bare-hand styles (666) | 95 the same move, 368 close, 203 our choice | Kept, and the page says so |
| Counts from real fights (75) | Nearly all one source | Marked in fights.txt, a second source still to be found |
| Punches of Shotokan and Goju-ryu | One person each | Known, more people still to be found |

It cost nothing in the ring: 66 of 75 real counts matched (65 before), all 17 fitted styles won 45 to 59%. **A picture and a move are two questions:** when a bad picture went, Muay Thai lost its round kick at first. The move stays if the book names it; only the picture goes.

## Recipes

**From nothing to working:** `bash fighters/tools/setup.sh WORK`, then `bash fighters/tools/check.sh WORK/py/bin/python`. Tried on an empty folder on 26 December.

**Give a style its own body**
1. Look in *Recordings* in PLAN.md. Read the licence in the files. Adults only.
2. Copy the nearest script in `measure/` (`karate-punch.py` is the shortest) and write `own/<stance name>.json`: frame 3 is the hit; end the clip when the recording ends, add nothing.
3. A line in `stances.txt` with its source; `python stances.py`; `python poses.py`. **No recording? A film or photo from the side is enough for a stance:** `measure/stance-film.py` gives the numbers (only bounce and sway stay unknown); no `own/` file then.
4. **Look at it:** `node fighters/tools/shot.cjs shotokan goju-ryu cross OUT`, and `tools/stand.cjs OUT.png STYLE...` beside the photo it came from. A number cannot see a wrong elbow.
5. Credit in the main README, and the count in PLAN.md.

**Make a style think like real ones**
1. Find counts: `python3 fighters/tools/paper.py find 'judo[ti] AND "time-motion"[tiab]'`, then `paper.py PMC... word`. Nothing there: one plain web search with the name of the federation, then Zenodo and figshare for raw lists.
2. Lines in `fights.txt` (every number with whose fights and where), rules in `rules.txt`.
3. In this order: `styles.py`, `stances.py` (habits reads the fighters out of model.json, so without this it fits the old ones), `habits.mjs STYLE`, `stances.py`, `par.mjs --only STYLE`, `stances.py`, `fights.mjs`.
4. A blow that is used more must also be in reach: more hooks alone only meant more air; stepping in brought the hits from 10 to 50%.

**Train again** (not before the list in PLAN.md is done)
1. `python grow.py brain.npz OLD_FOLDER NEW.npz` when moves were added; then `python train.py OUT.npz 1000 NEW.npz`: about 3.1 seconds a round here, 52 minutes for 1,000.
2. Look after 100 rounds how often each new move is used. Ignored: pay for landing its own favourite, charge for one left unused, and wire the favourite straight to the move. Only all three together worked.
3. `odds.py`, `pack.py`, the order above, `check.sh`, `master.py`. For the master, look at *which* styles he used before believing his score.
4. **Save the new `brain.npz`** with `model.json`. `model.json` is enough to play, not to train on.
5. To try then: real habits as an anchor during the whole training ([piKL](https://arxiv.org/abs/2112.07544); only summaries read), older selves and other styles as opponents, and a fresh attacker trained only to beat ours ([oice](https://github.com/thehon/oice-public)).

**Turn a film into movement** (not proven yet)
- [InstantHMR](https://github.com/Naturalpad-studio/InstantHMR), files from `momolesang/InstantHMR` on Hugging Face: only `instanthmr-medium-commercial-fit2.onnx` with `mhr-body.onnx`. People in the picture are found with `onnx-community/rfdetr_medium-ONNX` (Apache 2.0), as the usual way needs PyTorch, whose server is closed to us.
- **Tried 26 December** (`measure/film.py`), 8 pictures out of 2 seconds of the army's boxing film 963592. It runs, slowly: about 8 seconds for each person in each picture, so 30 pictures of two people take about 8 minutes. An earlier try with 70 pictures was cut off at 100 seconds with nothing saved.
- **Not good enough for a fighter's body from that film.** It finds everybody, trunk and direction look right, bones keep their length within 2 to 9%. But the fists come out lower than they are, one at the belly instead of the chin, and the whole body sits a little low. The legs were out of the picture or behind the referee: it guessed them, a knee jumping from 20 to 85 degrees and back, **and it does not say what it guessed**.
- **Tried again the same day on the army's Muay Thai film 914119**, whole bodies, bright light. A slow knee lift (second 103.2 to 105.4, 33 pictures) followed the man well: guard at the chin, bones within 6%, one picture in 33 with a jumping knee. **Fast kicks (709.4 to 710.6) failed at the moment that matters:** with the leg high and partly behind an arm, it drew the leg standing on the floor in several pictures.
- So: useful for stances, guards and slow steps, looked at picture by picture. **Not for kicks.** Nothing from these films is in the model: the kicker is a learner, and nobody knows how good the soldier is.
- Fetch a film with `curl` first: ffmpeg does not get through the network here.

## Tools

**Ours** (what each file does: [README.md](README.md#files)). In `tools/`: `setup.sh` an empty machine, `check.sh` every check, `handbook.py` does the handbook name every file and only real ones, `known.py` how far are we, `strip.cjs` a film strip of a moment, `stand.cjs` how styles stand, side by side, `film.cjs` a whole film, `style.mjs` one style on one line, `quotes.py` do the quotes stand on their pages, `rebuild.sh` does everything come back, `refit.sh` after a training, `refit-some.sh` some styles after a change of the rules, `fair.mjs` who wins too often, `shot.cjs` pictures of one blow or the page, `pages.cjs` both pages on phone and wide screen, `walk.cjs` a strip of somebody walking, `drawn-look.py` find and draw pieces of GrappleMap, `paper.py` medical papers with their tables. In `../moves/`: readers for Harmony4D (`two.py`), GrappleMap (`drawn.py`), BVH (`bvh.py`).

| Others' tools | For | How far |
|---|---|---|
| JAX, optax | the training, no graphics card needed | in use |
| c3d | reading Vicon recordings | in use |
| remotezip | single files out of a far zip | in use |
| Playwright with Chromium | pictures and tests of the page | in use |
| InstantHMR, RF-DETR | film to body | good on a slow move in a clear film, wrong on fast kicks |
| [MHR](https://github.com/facebookresearch/MHR), torch | the bodies of the film: joint limits, flesh that moves with the pose, faces | in use, `film/pose.py` |
| MediaPipe (pose, heavy) | body from a photo or film, for stances | **works from the side**, 5 to 9 pictures a second without a graphics card (`measure/stance-film.py`). In a crowd cut one person out first; a fence, or legs crossed in the picture, fool it. Good for how somebody stands, not for blows |
| pyribs | evolving styles, later | top of its page read |
| NightSkyEngine, Sakuga, BVH Motion Retargeter | into Unreal, Godot, other skeletons, later | tops of pages read |

**Projects and sets that carry the model today:** [Harmony4D](https://huggingface.co/datasets/Jyun-Ting/Harmony4D), [GrappleMap](https://github.com/Eelis/GrappleMap), [G1 Moves](https://huggingface.co/datasets/exptech/g1-moves), [Carnegie Mellon](http://mocap.cs.cmu.edu), [ACCAD](https://accad.osu.edu/research/motion-lab/mocap-system-and-data), [Kyokushin](https://doi.org/10.6084/m9.figshare.12315629), [Karate Stances](https://doi.org/10.6084/m9.figshare.32288943). **Closest work by others:** oice and [Blade & Soul](https://arxiv.org/pdf/1904.03821). **Best list of recordings:** [awesome-animation-datasets](https://github.com/Shimingyi/awesome-animation-datasets).

**Skills and guides.** What helped was reading, not a skill that does the work: [Vesper](https://github.com/SufiSoulLabs/vesper)'s `game-floor` handbook (its recorded blows and fight lessons were the beginning of this project), its `library/aesthetic/` before a page and `library/anti-slop/` after. The animation, Blender and game skills were not used for this model; for rigs and clean-up of recordings, `character-animation` and `blender-animation` are the ones to open first.

**How a body is built:** [the anatomy handbook](https://github.com/SufiSoulLabs/vesper/tree/claude/friendly-goldberg-ca1cbl/library/anatomy) in Vesper (on that branch until it is merged): true sizes of 6,068 people, how far joints go, hands, faces, and what AI video gets wrong. Open it before changing a body or judging a picture.

## Where to look, and how to get in

| Place | Good for | How |
|---|---|---|
| Zenodo, figshare | raw recordings and counts | open to us; both can be searched by machine |
| Hugging Face | recordings, models | open to us |
| PubMed Central | counts, forces, speeds | `tools/paper.py`. Its web page and Europe PMC often refuse or break |
| **J-STAGE**, jstage.jst.go.jp | sumo, judo, karate, kendo, taekwondo, back to 1968. Gave the first sumo stance and the first measured bounce | **search in Japanese** (相撲 動作分析), add `/_pdf` to the article's address, read with pymupdf (pdftotext loses the Japanese). Look at the figures: the numbers we need are often only drawn there |
| federations' and small journals' sites | Muay Thai, sumo, judo, wrestling, which medicine does not count | plain web search, then ask the owner to open the site |
| dvidshub.net | films in the public domain | its own search gives machines nothing: use a web search limited to the site. A page of a photo shows its whole gallery; the pictures lie on d1ldvf68ux039x.cloudfront.net (`.../1000w_q95.jpg`), the films on d34w7g4gy10iej.cloudfront.net |
| Wikimedia Commons | photos, films | slowly: one request every 4 seconds, 500 px photos, obey `Retry-After`. A quick list got 429, and it lasted more than a day. Openverse (api.openverse.org) locks a shared address for 19 hours. Neither gave a stance |
| osf.io (KickCap) | kickboxing recording | refuses machines. A person downloads it |

A site that refuses or asks for proof that no robot reads is left alone, and the owner is told what a person could fetch there.

## Known to fail today (27 December 2026)

Anything else that fails is new.

- `fights.mjs`: 11 to 15 of 90 lines, changing a little with the bouts (run it to see which). `fair.mjs`: nobody.
- `words-check.mjs`: one odd between conditions, 24% instead of at least 25 (25.4% over 1,500 bouts, 34 before the combinations: they make a small weakness cost more). It waits with the conditions.
- `joints`: 3 of 92 clips, `armbar` (knee 163), `hip` and `turn` (elbow 160, 158), each a few degrees over.
- The master still throws people five times as often as in real MMA: wanted ([mma.txt](mma.txt)); `choke` is hardly ever used.
- The red bars on *Count a fight* are older than the new habits.
