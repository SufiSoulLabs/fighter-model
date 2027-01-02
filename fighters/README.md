# Fighters

**New here? [START.md](START.md). Mission, to-do list and all links: [PLAN.md](PLAN.md).**

One small model that gives any number of game fighters a style of their own. It decides what a fighter does ten times a second. A **card** says who the fighter is: no new training for a new fighter.

It was trained here, from nothing, by fighting itself. It has seen no film. The reach, height and speed of its 47 moves were measured from recorded people in `library/motion/fights.json` and the clips in `book/`; throws and holds partly from drawings.

## Use it in a game

Copy `fighter.js` and `model.json`. No packages, no internet.

```js
import { load } from './fighter.js'
const school = await load('./model.json')
const marrow = school.card('Old Marrow')                                  // a name gives a fighter, always the same one
const heron  = school.card({ name: 'The Heron', distance: 1, trick: .8, favourites: ['side', 'crescent', 'boot'] })
const bout   = school.bout(marrow, heron, 'any seed')
const events = bout.step()                                                // every 0.1 s: start, feint, hit, blocked, ducked, miss, throw, hold, release, turn, tap, over; a hit that knocks him down has `knock` and `down` (seconds)
const events2 = bout.step({ 0: 'cross' })                                 // a person plays side 0; leave it out and the model does
```

`bout.fighters[i]` has `x` (metres), `hp`, `stam` and `phase`. `start` says in how many seconds the blow `lands`: play the animation to meet it. `shadow.js` is a working example.

For a game in another language: `node fighters/serve.mjs`, then the four addresses at the top of that file. It has no password, so keep it on your own machine or put one in front of it.

## Tell it who the fighter is

```js
import { describe } from './words.js'
const { card, heard } = describe('an old boxer who fakes a lot', 'Bo', school.styles)   // heard: what it understood
const viking = school.style('viking')                                                  // or straight from the style book
```

It is a list of words, not a language model: it says what it understood and ignores the rest. `styles.txt` holds every style of the [book](book/README.md) with its other names (272), and 105 characters such as `golem`. How a real style thinks comes from counted fights (`fights.txt`) or a quoted page (`traits.txt`); with no source it stays in the middle. The numbers in `styles.txt` count for the characters only. Blows the book names for a style come first; `said` lists the traits a page speaks of, `school.styles[name].stand` lists the blows that only stand in, `lacks` what the ring cannot show (throws, holds, weapons, elbows, knees). After changing it: `python3 fighters/styles.py`, then `pack.py`.

## The card

| Trait | Low | High |
|---|---|---|
| `aggression` 0..1 | waits | attacks |
| `distance` 0..1 | chest to chest | far |
| `combos` 0..1 | single blows | chains |
| `counter` 0..1 | takes the lead | answers a miss |
| `guard` 0..1 | ducks | blocks |
| `trick` 0..1 | honest | feints |
| `temper` -1..1 | quiet when badly hurt | wild when badly hurt |
| `weight`, `size` -1..1 | light, small | heavy, tall |
| `favourites` | one to three blows, names in `school.moves` | |

It sees the other fighter 0.2 seconds late, as a person does.

## Throws and holds

| Move | What happens | Stopped by |
|---|---|---|
| `tackle` | dives at the legs from a distance, the other one goes down | a blow in time, stepping back |
| `throw`, `lift` | puts the other one on the ground | the same, or ducking |
| `clinch`, `waist` | holds; it hurts little by little | the same; ducking against `clinch` |
| `hip`, `shoulder`, `trip` | over the hip, over the shoulder, a leg hooked from inside; the other one goes down | a blow in time, stepping back, `sprawl` |
| `reap` | the leg swept from behind | a sprawl, a blow in time, stepping back |
| `snap` | the head pulled down | a duck, a blow in time, stepping back |
| `choke` | arm round the neck from behind | the same; ducking |
| `guillotine`, `armbar`, `triangle`, `armlock`, `leglock` | a choke or lock on somebody who is on the ground | getting up in time, struggling |
| `pin` | holds down somebody who is on the ground | getting up in time |
| `sweep` | the old leg sweep, now it fells | a blow in time, stepping back |

**Giving up.** In a choke or lock (`choke` and the five on the ground) somebody with 18 health or less gives up, and the bout is over: event `tap`.

**Two more defences.** `shin` raises the shin and stops kicks at the legs, which a block does not. `sprawl` throws the legs back and stops `tackle lift waist hip shoulder trip`; whoever does it can be struck hard meanwhile.

`chop`, `ridge`, `hammer` and `spear` come from karate recordings (G1 Moves), `push` from tai chi, four times faster than it was done there. `elbow`, `knee` and `legkick` come from the same recordings. They only touched each other lightly, so the harm these do is chosen by us too (`HARM`). A low kick goes under a block.

## A fight for a film

`node fighters/tools/film.cjs OUT.mp4 "mma master" "muay thai" 60` plays 60 takes, keeps the best one, plans the shots and films it with the game's simple skin gone and real bodies on. The last word before the width is the look: `film`, `depth` (near is white) or `bones` (coloured points as OpenPose draws them, near enough, not yet tried in a video model); same take, same camera, so the three lie exactly over each other. `STILLS=2` gives small pictures to look at first. `film.html` shows the same live. 
Four steps, each needs the one before (24 pictures a second, `take12` is the take the first step chose):
1. `node tools/film.cjs WORK/t.raw "mma master" "muay thai" 60 film 960 "" 24` : plays the takes, writes only the movement and names the take.
2. `python film/pose.py ASSETS WORK/t.raw WORK/t.bin 24` : puts the bodies on, the whole fight at once (about 6 minutes on 4 cores for 1,574 pictures). It keeps its answer in `t.npz`: **delete that file when a recording changed**, or it is used again. Needs a Python with torch (CPU) and `mhr`; `mhr-download-assets --lod 1` fetches the assets (700 MB, not in the repository).
3. `TAKE=WORK/t.bin PEEK='{"who":0,"far":0.55}' STILLS=4 node tools/film.cjs WORK/look.png ... film 960 take12 24` : small pictures first; `PEEK` follows one joint from near (`at`, `up`, `far`, `az`).
4. `TAKE=WORK/t.bin node tools/film.cjs OUT.mp4 "mma master" "muay thai" 60 film 1280 take12 24`, then the same with `depth` and `bones` (65 s of film: about 5 minutes each).
The two actors are invented, nobody's likeness: `film/people.py ASSETS` paints them and writes `man0.json`, `man1.json`; `film/muscle.npz` holds their muscle, `film/cloth.js` the shorts. Parts: `film/director.js` (which take, which shots, slow motion), `film/scene.js` (place, light, camera, skin, eyes, hair), `bout(a, b, seed, gap, { seconds })` (the slower rhythm). The game is not touched by any of it. three.js: MIT, `film/three-LICENSE.txt`.

## The MMA master

**Combinations.** Boxing, kickboxing (Dutch, American), Muay Thai, savate, sanda, mixed martial arts and the master throw them: jab then straight most, hand after hand. The event `start` then says `side`: `r` is the front hand, `l` the back one; mirror the clip if it was recorded with the other hand (`hand()` in shadow.js does). The numbers are in `chain.json`: how many attacks are combinations is fitted to counted boxing, the rest is our own.

`school.master()` holds six styles (boxing, kickboxing, Muay Thai, freestyle wrestling, judo, jiu-jitsu) and changes between them as the fight goes; event `style` says which (`style`, `stance`). He waits, keeps his distance and strikes in bursts. No extra strength. Use him like any card: `school.bout(school.master(), school.style('boxing'), 'seed')`. How good he is: [mma.txt](mma.txt).

## Knocked down

A hard, clean blow at the head of a man already hurt (60 of 100 or less left) puts him on the floor for two seconds, and he gets up again: about once in eight bouts, as in real fights ([science.md](science.md#knocked-down)). Nobody strikes at him while he lies there; who can hold or lock on the ground may, everybody else steps back.

## On the ground

**Turned over** (event `turn`). Who is held on the ground, struggles to the end and has more breath left turns the other one over and is on top for a second. After a throw or a hold on the ground everybody gets up (three quarters of a second in the pictures). Nobody lies there longer than about four seconds: that is wanted.

A block does not stop a grab. Who is held can struggle (`out`): out sooner, but it costs breath. Nobody can be struck while on the ground, only pinned, choked or locked. The bodies of `tackle throw lift clinch waist pin` come from two people really wrestling (Harmony4D). The others were **drawn by hand** after teachers (GrappleMap, public domain), so their speed is a guess; how strong and how long each one is was chosen by us (`GRABS` in `measure.py`), not measured. In the events: `throw`, `hold`, `release`; `poses.json` has both bodies for each under `duo`.

## Files

| File | What it does |
|---|---|
| `stances.txt`, `stances.py`, `measure/` | how a style stands between blows: only measured or drawn ones, with where each comes from |
| `styles.txt`, `styles.py`, `words.js`, `words-check.mjs` | the style book, and plain words to a card |
| `measure.py` | recorded blows to `moves.json` |
| `ring.py`, `train.py`, `pack.py` | rules, training, `model.json` |
| `brain.npz` | the trained brain in full, 26 December: a next training starts from it, `check.py` and `odds.py` need it |
| `steps.txt` | how a style steps, where somebody was measured |
| `ten.txt`, `favourites.txt` | the ten styles we finish first, what each still misses; the three moves a style uses most, from counts |
| `fights.txt`, `rules.txt`, `fights.mjs`, `habits.mjs`, `par.mjs` | what real bouts look like, and making ours look like them |
| `own/`, `poses.py` | recordings that belong to one style; all recordings to `poses.json` |
| `tools/`, `measure/` | every tool, one line each: [measure/README.md](measure/README.md) |
| `out.txt` | styles the owner left out |
| `mma.py`, `mma.json` | the MMA master: how his picker is taught, and his settings |
| `traits.txt` | quoted sentences on how a style thinks |
| `film/`, `film.html` | a fight as a film |
| `hands.json` | how the fingers are held |
| `method.md`, `lessons.md` | how we work; what we paid to learn |
| `sources.md`, `repos.md`, `science.md` | every source used or left, and why; the raw list of 389 projects; what research measured |
| `fighter.js`, `serve.mjs` | the model for games, and over the web |
| `grow.py`, `master.py` | carries an old model over to new moves; the test whether the model is complete |
| `odds.py`, `odds.json` | the odds: fair by nature, skewed by condition. Run it after training, before `pack.py` |
| `balance.py`, `edges.json` | the older way, style by style; still used in training |
| `check.py`, `check.mjs`, `serve-check.mjs` | do the game's rules equal the training's; does the web side answer |
| `exam.mjs` | does the card show in the fight |
| `index.html`, `shadow.js`, `poses.json` | the test page: who is who |
| `ground.txt` | 22 ways to move on the ground and get up, each with its teacher and page (`measure/ground-look.py` shows them) |
| `mma.txt` | the milestone we are on: what the MMA master must do, with sources. Counted by `measure/ufc.py` (22,594 rounds), `measure/grapplers.py` (real jiu-jitsu, move after move), `measure/ground.py` (the map of the ground) |
| `flesh.js`, `body.json`, `body.py`, `builds.txt` | a real human body on every fighter: MakeHuman's (CC0), as tall and heavy as the people of the style were measured. .1 ms a body |
| `bones.py`, `measure/joints.py` | bones keep their length, knees bend one way; and the check of every move |
| `measure/balance.mjs` | does each stance stand, or would he fall over; with the front foot's share beside real karateka on force plates (`measure/plates.py`) |

Train again: `bash fighters/tools/setup.sh WORK`, then `python fighters/train.py model.npz 1500` and `python fighters/pack.py model.npz`; the whole order is in [START.md](START.md#recipes). Free, no graphics card.

## Exam

`node fighters/exam.mjs` gives the numbers for the model in the folder. This one, 27 December 2026:

| Question | Answer |
|---|---|
| Does behaviour follow the card? (1 is perfectly) | chains .95, feints .94, blocks not ducks .89, blows a second .84, answers .76, distance .60 |
| Does it throw its favourites? | 70%, by chance 6% |
| Three bouts watched, which of the 376 is it? | right first 82%, among five 98%, among twenty 99% |
| Against simple opponents | one blow over and over 76% won, block and poke 93%, pressing anything 73% |
| Like counted real fights? (`fights.mjs`) | 70 of 90 numbers (2 January 2027) |
| Equally strong, who wins? (`table.mjs`) | the 16 best known styles 13 to 85%: only skill differs, and ten of them have not been taught yet |
| Any 60 fighters, not only those 16 | the weakest tenth wins 15%, the strongest 80%: **characters and little-known styles are not even yet** |

What a condition does to the odds (drunk, angry, champion) was last measured before the new rules; `odds.py` and `words-check.mjs` do it. Weak: distance follows the card least; `choke` is hardly ever used.

## Asked for by the owner, for later

**The rule for fairness (owner, 26 December 2026):** every style starts with a fair chance; the person's condition skews the odds, and mixing styles may too. `odds.py` learns how much a card wins by its nature alone and cancels that, then adds the `level` that was asked for. Since 28 December the 16 styles with real habits are simply all equally strong and only skill differs (the owner: "all are equal and only their skills are different"; `par.mjs`); the others still go through `odds.py`. `level` 0 is a fair chance; `slip` is how often the fighter hesitates; both can be set on a card. Each bout also has good and bad days, so the weaker one can win.

1. **Mix and match:** two or more styles become one fighter.
2. **Evolve:** styles change over generations of fights, and good ones carry on.
3. **Style against style:** how would these two fight each other, and who tends to win, and why.

A card is only numbers and favourite blows, so mixing and changing cards needs no new training. What stands in the way: the brain must fight well first, or evolving only finds its weak spots; and results between styles say how these *cards* do under these *rules*, not who would win in life.

## Not there yet

- Weapons: kendo, arnis, longsword and the other weapon styles are in the book but fight with empty hands. The model says so.
- It picks from recorded blows. It does not invent movements.
- One against one, on a line. No walls to use, no groups.
- Nobody has played against it by hand, and no person has done the guessing test yet.

Recordings: Carnegie Mellon University motion capture database (mocap.cs.cmu.edu, funded by NSF EIA-0196217) and the Open Motion Project by ACCAD, The Ohio State University (CC BY 3.0). See `library/motion/LICENSE.txt`. Karate blows: G1 Moves by Experiential Technologies, moves by Mike Gassaway (CC BY 4.0). Throws, chokes and locks: GrappleMap (public domain, drawn by hand). Two people wrestling: Harmony4D by Khirodkar, Song, Cao, Luo and Kitani (MIT).
