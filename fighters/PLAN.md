# The fighter project: everything in one place

Read [START.md](START.md) first (what paid off, what cost most, recipes, tools), then this. It holds the mission, what was decided, where things stand, what is next and every useful link. **Keep it true: when something is done, decided or found, change it here the same day.** How the model works is in [README.md](README.md); fight moves are in [`moves/`](../moves/README.md).

Last changed: 27 December 2026.

## Mission

> A model that game makers can tell which fighter they want, and it fights that way, knowing hundreds of styles, using real recorded moves, and easy to plug into any indie game (API).

The owner's own picture of it: a game maker takes our API, links it to their character and says, "he boxes, but he's drunk, impatient and angry, he has a history of guerrilla fighting, and he likes nunchucks". The model puts together the fighting style for him. When two such characters fight, each fights as described, **and the odds are what they are supposed to be: a drunk is less likely to beat a calm one.** Skewed, not impossible: "I'm not saying the drunk can never win. The odds get skewed."

For small game makers everywhere, not for one hero. Vesper is one person; this is for thousands of fighters.

1. **Moves:** real recorded fight moves, cut, cleaned, named, ready for any character, so that nobody has to dig through raw recordings.
2. **Fight cards:** one for each style.
3. **The model:** told who the fighter is, it fights that way.
4. **The API:** simple for a game to use.
5. **The player too:** pick a style, press buttons, and every button gives a move that belongs to that style. Asked for by the owner: "so that a gamer can just start fighting in the correct style."

**Not wanted:** newly invented moves; videos; something for one character only.

## Decided by the owner

- **Every style gets a fair chance; who the person is changes the odds.** Boxing against karate starts even. Drunk against calm does not, nor beginner against master: the odds are skewed, but the weaker one can still win. Mixing styles may change the odds too. Not rock, paper, scissors. "If we don't give every fighting style a fair chance then why even consider it."
- **What it is for** (the owner, 26 December: "the purpose of this is to use in ai games, and also perhaps to shoot fight scenes that would then be processed with ai video models for high quality fight scenes"). Two uses: a fighter in a game through the API, and, perhaps, staged fights whose pictures an AI video model turns into film. So a fight must also LOOK right: nobody hits the air for half a minute, blows meet the body, both can be seen. For film, not built: say who wins and by what, cameras, and clean pictures for the video model.
- **Order and measure** (the owner, 26 December: "keep the mma master the next priority. But yes the priority is cinematography. Asthetics."). First the MMA master, then the Hong Kong film styles (wing chun, kung fu, jeet kune do, eskrima, sanda). Everything is judged first by how it looks on film, then by the counts: no step is done before its film strip was looked at (`tools/strip.cjs`).
- **No style that is not aesthetic** (the owner, 26 December: "I don't want any fighting style that isn't aesthetic"). Which ones those are is the owner's eye, not ours. **Out so far: sumo** ("take sumo out"; the list is [out.txt](out.txt), its research stays). It narrows "every hand-to-hand style" below; ten.txt has nine styles left.
- **Of the ground only the good-looking parts** (the owner, 26 December: "Yes, only the good-looking parts"): throws and takedowns, turning the other one over, getting up, short holds that finish. No long lying locked together, so the MMA master is on the ground less than real men are.
- **The look to think of: Sleeping Dogs** (the owner asked what styles it used). Its wiki names kung fu, wing chun, Muay Thai, taekwondo and eskrima for the hero, Muay Thai, sanshou (sanda), "Pao Chul" and jeet kune do for others; the makers name films (Tony Jaa's The Protector) and the MMA fighter Georges St-Pierre. Read only as search summaries: gamespot refuses programs, siliconera and tvtropes are closed here. The styles are real and free to use; the game's own animations are not. Of these ours are good for Muay Thai and taekwondo, thin for sanda, almost empty for wing chun, eskrima and the kung fu styles: no free recording found.
- **The master is the test that the model is complete.** One fighter who holds every style and answers each opponent with the right one. "Not because I want the model to be the greatest fighter but because if he is, it means our model is complete." He gets no extra strength, so the fair chance of every style stays: he is ahead only because he knows more, and he can still lose. Winning alone proves nothing, one good trick could do it: he must also win with moves out of many styles, and lose the edge when styles are taken away from him.
- **The MMA master is the next milestone** (26 December: "Yes, make the MMA master the next milestone"). One fighter made of boxing, kickboxing, Muay Thai, wrestling, judo and jiu-jitsu, on the way to the full master, not instead of him. Why he comes first: six of the ten styles are his, and MMA fights are counted better than any other, so it can be proved. It brings two things forward: positions on the ground, and changing styles inside a fight, for him only. What done means, every number with its source: [mma.txt](mma.txt).
- **Hand to hand first, weapons after.** "Leave the weapons for now. Let it come next when hand to hand is mastered." Said again the same day: "I want the model to master all forms of hand to hand contact. Then only next step arrived." Hand to hand is 1,293 of the 1,548 moves in the book. What *mastered* means is in the list below, ring 2.
- **Later, not now** (but for the MMA master, above)**:** mix and match styles; let styles evolve; work out how two styles would fight each other, and why one wins.
- **From inside to outside.** "Prioritize what forms first." The to-do list follows that: nothing outer is polished while something inside it is missing.
- Search widely before building: repositories, best practices, materials.
- **The core is to master every hand-to-hand style, and nothing else until that is done.** Every style counts the same, boxing too. Said twice on 26 December.
- **What the core is** (agreed with the owner, 26 December). One brain that fights as every bare-hand style, each with its own body, moves and habits. A style is mastered when five things are right: **how he stands** (stance, guard), **how he moves** (steps, distance), **what he does** (strikes, kicks, throws, holds, ground), **how he defends**, **how he thinks** (attacks, waits, answers). You would know the style without its name. Done when all bare-hand styles pass, then the full master. Waiting: weapons, conditions, mixing, plug-ins, selling.
- **"Hand to hand" means the full body** (the owner, 26 December: "full body physical fighting"): fists, open hands, elbows, knees, legs, head, throws, holds, locks, chokes and the ground, with footwork and defence. Only weapons are outside.
- **First one fighter from every style, healthy and sober.** "We don't need the drunk right now. We just need a fighter from every different fighting style." (26 December.) Drunk, angry, tired, beginner and the pasts stay in `words.js` as they are and get no more work until every style has its fighter.
- **Free to try** (26 December). Whether and when somebody pays after that is not decided; the suggestion on the table is free for hobby games, paid once a game earns money. Before anything is sold: choose a licence and check the terms of every recording again.
- **The handbook is the floor** (26 December): "any new agent would be able to create the same thing or better with just the reference of the handbook." Tested by following it in an empty folder, not by reading it again: *The floor* in [START.md](START.md).
- Free tools only, unless the owner agrees to a cost. Nothing private in this repository.
- The owner judges 20 finished sample moves before the rest are made.
- Explain in plain, short words, pictures first. Twice the owner could not tell what was being done.

## Right now (27 December 2026)

Read this first if a chat was cut off. Numbers that a tool can count are not typed here: run the tool.

**Working on: the MMA master, until he is a true master.** The owner, 27 December: heavy hits and combinations as in Street Fighter "but wait till he's a true master first". Where he stands, with every number: *THE MASTER NOW* in [mma.txt](mma.txt). What is left, in this order:

1. **Better stances where only one person was measured:** kickboxing (in training), Muay Thai (a drill), judo (one black belt, upright, 4 moments). Boxing is well measured, MMA is the middle of four men since 27 December. All six new ones: [stances.txt](stances.txt), seen side by side with `tools/stand.cjs`. A stance changes only how he looks, not who wins.
2. **Somebody who trains MMA watches him:** last, if ever (the owner, 27 December: "Nah. We'll do this last if ever"). It holds nothing up; do not ask again.
3. **Small:** which kick follows which punch in MMA has no count ([science.md](science.md#which-blow-follows-which)); Muay Thai is now his hardest opponent (69%), then boxers (75%).

Done 27 December: own stances for boxing, kickboxing, Muay Thai, judo, MMA and combatives, measured on films and photos (the owner: "Recording won't help right? Look for pics"); combinations (half of his attacks, as counted in boxing), landing (43 of 100, real 44), takedowns halved (the owner: "keep half"); getting up from the ground (72 of 100 takedowns, real about 70; looks right now from the back and from hands and knees).

**After him,** in the owner's order: heavy hits and what else good fighting games know (ideas only, never their moves or characters: *Video games*, below); the Hong Kong film styles; the other styles to the end ([ten.txt](ten.txt), counted by `tools/known.py`).
**Heavy hits, begun 27 December, the pictures only (`take` and `bend` in `shadow.js`):** head snaps back, belly folds, knee gives, a hook turns him, all by the force of the blow; the world stops a moment longer for hard ones; a heavy last blow throws him off his feet (`flung`, `react.py`) in slow motion. The sizes are OUR OWN. Not done: being knocked down and getting up again in the middle of a bout (real men in 4% of their rounds, mma.txt; a rule for `ring.py` and `fighter.js`), sound, the same in the film.

**Waits, begun:** the film. Two films are made, the way is in [README.md](README.md#a-fight-for-a-film). Open there: the owner's eye on the bodies, the depth and bones films tried in a video model, hands that grip, other places, sound.

**For the next training of the brain** (an hour; only when the list is full, and only with real habits as the anchor): how long boxers step and bounce and how long judo and jiu-jitsu stay in each phase (ten.txt), the distances of Kyokushin ([science.md](science.md#measured-by-us-on-recordings)), a foot sweep, counter-throws, `twist`, `twistthrow` and `suplex` as moves of their own, headbutt and palm strike, three round kicks instead of one, harm by measured force. Uchi mata takes 1.3 s from the first step to the top (.5 coming in, .2 turning, .6 throwing; 20 specialists, PMC12551108); ours is told .4 s before it lands. **Last time the newly trained brain was not better** (80 real counts with the old one, 75 with the new), so the old brain with new rules and habits is in use.

## Where it stands

| Part | State | Counted by |
|---|---|---|
| Book | [272 real styles, 1,548 named moves](book/README.md), 97% of the names found on a source page; 641 moves can be watched, most of them only an example | `book/match.py` |
| Fighters | 376: 271 styles and 105 characters. Sumo is out ([out.txt](out.txt)). 47 shared moves; three favourites each. How a style thinks comes only from counts, rules or a quoted page; no source = the middle | `tools/known.py`, `styles.py` |
| Own bodies | Stances: only measured or drawn ones ([stances.txt](stances.txt)). Own blows: Kyokushin, Shotokan, Goju-ryu. Own steps: Shotokan | `tools/known.py` |
| Like real fights | 77 of 90 counts, 16 styles all win 40 to 60%, nobody defends against nothing. A game bout is taken 1.5 times as quick as a real one: our choice | `fights.mjs`, `tools/fair.mjs` |
| Told apart | the right one of 376 first 84%, among five 97% | `exam.mjs` |
| MMA master | beats all six of his styles, boxers least. Not finished | `measure/mma.mjs`, `measure/mma-real.mjs` |
| Full master (every style) | **not passed**, he hid in one style; not run since the new rules | `master.py` |
| Body and picture | real skin, builds from measured people, left is left; three clips a few degrees over what a joint can do | `measure/joints.py`, `measure/sides.mjs`, `measure/balance.mjs` |
| Describing | words in layers (`words.js`), says what it cannot show; unusual sentences are missed | `words-check.mjs` |
| API | works in the page (`fighter.js`) and over the web (`serve.mjs`, no password). **Never tried in a real game** | `serve-check.mjs` |
| Moves for other people's characters | begun; **none is ready** | |

## To do, from the inside out

Each ring stands on the one inside it. Rings 3 to 5 were built early, on 22 borrowed moves; they work, and have to be fed again once rings 1 and 2 are real.

**1. The body.** What every fighter stands on.
- [ ] One standard skeleton that every recording is put on, and that fits other characters.
- [ ] Stance, step, guard, being hit, falling, getting up.

**2. The techniques.** Real recorded moves, one by one.
- [x] The book of styles: which named moves belong to each style ([`book/`](book/README.md)). Asked for by the owner: "a compilation of all 200+ fighting styles with accurate moves".
- [x] Link every move in the book to a recording: *own*, *same*, *like* or none ([how](book/README.md#the-movements)).
- [ ] Fill the holes, biggest first: holds (83 still empty, mostly wrist and other joint locks), throws (87), hand blows (98: palms, claws, single knuckles), kicks (about 50), headbutts (19), elbows (one of the many kinds is in).
- [ ] Somebody who practises a style reads its page.
- [ ] Better names (a roundhouse is called a front kick), then cleaning.
- [ ] **20 sample moves for the owner to judge.** The karate set is the cleanest.
- [ ] For each move: when it starts, lands and ends.
- [ ] Throws and holds: six from the two-person recordings are in training. Eleven more, drawn by hand (GrappleMap), are in the ring and trained.
- [ ] **Hand to hand is mastered when:** every hand-to-hand move in the book has something to watch or is on a short list with the reason; the ring can do each *family* of them (blows with hand, elbow, knee, foot, head; throws; holds; locks and chokes with giving up; defences); every style uses its own; and the master test of ring 7 passes without weapons.
- [x] Knees, elbows and low kicks, from real sparring (Harmony4D, MMA files 12 to 15).
- [x] Chokes and arm, leg and shoulder locks (GrappleMap); knife-hand, ridge hand, falling arm (G1 Moves); tai chi push and press (Carnegie Mellon 12).
- [x] **Science where there is no recording** ([science.md](science.md)). The owner: "Even if we cannot watch live videos in some stuff, the science applies and we can get closer." The headbutt and the palm strike are built that way, on a recorded body, and marked *built*.
- [ ] Build the same way: foot sweep, small wrist locks, claw. Somebody who knows them has to look at them.
- [ ] **Only after hand to hand is mastered:** weapons. The largest job: the sword recordings do not show the sword, and no free nunchuck recording has been found.

**3. The styles.** Which techniques belong together.
- [x] One list: the book is the list of styles, characters (golem, bully) are a layer of their own.
- [ ] Throws and holds in the ring: rules, drawing, styles and training are done; a move of their own for `twist`, `twistthrow`, `suplex` is missing.
- [ ] A move set for every style: stance, step, guard, quick, heavy, low, high, special, answer to a miss. Every move marked *from this style*, *borrowed from a close one* or *missing*.
- [ ] Check them against real matches and with people who know the styles.

**4. The person.** Past, nature, condition. *Waits until every style has its fighter.*
- [x] Layers from plain words, a first version.
- [ ] Understand unusual sentences.
- [ ] Condition must be seen as well as counted: a drunk sways, a tired one drops the hands.

**5. Two people meet.** The odds.
- [x] Odds follow from the condition, a first version.
- [ ] Pairs of styles that are hopeless for one side.
- [ ] Train again on the real move sets. Then the hard test: a fresh attacker trained only to beat our model.

**6. Into a game.**
- [ ] Files for Unity, Unreal, Godot and the web; try it in a real game.
- [ ] A player picks a style and fights in it at once.
- [ ] A person plays against it; people try "Who is who?". Nobody has yet.
- [ ] Password and limits before the web API is offered to anyone.

**7. The master.** The last test, and a guide on the way: whatever he has no answer to shows what is missing.
- [x] A fighter who may change style during the bout, with no extra strength (`master.py`): 74%, **not passed**, he hides in one style.
- [ ] Pass the three checks: he is ahead of every single style; he used many of them; he gets worse with each family of styles taken away.

**8. Later.** Mix, evolve, style against style and why. Perhaps learn a player's own style from a few matches, as Killer Instinct does.

**Waiting for others:** permission to use the 22 named Chinese styles (HKMALA-Motion). A letter is written; the owner sends it. Nothing may depend on it before a yes in writing.

Missing styles by name: [README.md, *Not there yet*](README.md#not-there-yet).

Styles left out of the book for lack of a source: [book/README.md](book/README.md).

## Recordings

| Set | What | In a product? |
|---|---|---|
| [Carnegie Mellon](http://mocap.cs.cmu.edu) | 60 fight recordings, in use | Yes. The raw recordings may not be resold |
| [ACCAD, Open Motion Project](https://accad.osu.edu/research/motion-lab/mocap-system-and-data) | Martial arts, in use | Yes, CC BY 3.0, credit |
| [Harmony4D](https://huggingface.co/datasets/Jyun-Ting/Harmony4D) ([code](https://github.com/jyuntins/harmony4d), [paper](https://arxiv.org/pdf/2410.20294)) | **Two people:** wrestling in use; MMA (5 files), karate (3), hugging, swords, ballroom | Marked MIT. 20 pictures a second. Take the 3D points, not the SMPL files. No hands, feet or swords |
| [GrappleMap](https://github.com/Eelis/GrappleMap) (commit `032c8f9`; reader `moves/drawn.py`) | **Two people, drawn by hand** after named teachers: 1,485 throws, locks, chokes and escapes, joined like a map, 29 end in a tap. In use | Yes, public domain. Not a recording: the shapes are right, the speed is a guess. No jacket grips |
| [G1 Moves](https://huggingface.co/datasets/exptech/g1-moves) (reader `moves/bvh.py`) | 27 karate recordings by Mike Gassaway. In use | Yes, CC BY 4.0, credit. The fingers never move, the wrist hardly bends |
| Karate forms, Casa Paganini InfoMus (infomus.org/karate) | Bassai Dai and Heian Yondan, 7 people | Said to be CC BY 4.0 in [this paper](https://arxiv.org/pdf/2303.04244). The owner allowed the site on 26 December, but it does not answer (connection dropped); not seen yet |
| [RTK Motion](https://huggingface.co/rtk-training) | Real two-person jiu-jitsu, hands included (kimura, de la riva, side control) | Costs 99 dollars for one recording; a free version is non-commercial. Not bought |
| [judo_throws](https://huggingface.co/datasets/adenhaus/judo_throws), [BJJ positions](https://huggingface.co/datasets/carlosj934/BJJ_Positions_Submissions) | Videos and flat points of judo throws and jiu-jitsu | Marked MIT, but nobody says who filmed them. Not used |
| [KungFu-Fiesta](https://huggingface.co/datasets/MingfuYAN/KungFu-Fiesta) | Two-person kung fu videos out of a game engine | **No**, non-commercial |
| [Kyokushin karate](https://springernature.figshare.com/collections/Optical_motion_captured_dataset_of_selected_techniques_in_beginner_and_advanced_Kyokushin_karate_athletes/4981073) ([paper](https://www.nature.com/articles/s41597-021-00801-5)) | 37 people, 3,229 kicks and punches, four techniques | Yes, CC0 |
| [UMONS-TAICHI](https://zenodo.org/records/2784581) | 2,200 tai chi recordings, 12 people | **No.** Its page says CC BY 4.0, but the licence inside its files and on its GitHub says non-commercial. Ask the makers first |
| [Kinder-Gator 2.0](https://zenodo.org/records/4079507) | Adults and children, same moves, some punches and kicks | Yes, CC BY 4.0, credit |
| [Environment-aware Motion Matching](https://zenodo.org/records/17220516) | One person moving, some boxing and weapon stances | Yes, CC BY 4.0, credit |
| [HKMALA-Motion](https://huggingface.co/datasets/aLongZJU/HKMALA-Motion) ([code](https://github.com/wanglongzju/DirtyMoCap), [paper](https://arxiv.org/pdf/2609.19927)) | 22 named Chinese styles, the best match anywhere | **No**, not without written permission |
| [KickCap](https://osf.io/pqnw5/) | Kickboxing in five situations, alone and with a partner (the partner is not recorded), October 2026 | Said to be CC BY 4.0. **Not seen yet:** its site refuses robots, a person has to download it |
| Films of the American army, [DVIDS](https://www.dvidshub.net) | Real fights and lessons, marked public domain: boxing and combatives [963592](https://www.dvidshub.net/video/963592) (slow motion), [1002112](https://www.dvidshub.net/video/1002112), **boxing title bouts 2012** [151565](https://www.dvidshub.net/video/151565), [151471](https://www.dvidshub.net/video/151471), [151559](https://www.dvidshub.net/video/151559), [151538](https://www.dvidshub.net/video/151538) (nearly an hour each, whole bodies), All-Army combatives 2026 [1002236](https://www.dvidshub.net/video/1002236); MMA [954429](https://www.dvidshub.net/video/954429) (through a fence), [957702](https://www.dvidshub.net/video/957702) (short, but filmed inside the cage: use this one); kickboxing [1034192](https://www.dvidshub.net/video/1034192); Muay Thai [282046](https://www.dvidshub.net/video/282046), [914119](https://www.dvidshub.net/video/914119), [943116](https://www.dvidshub.net/video/943116), [823988](https://www.dvidshub.net/video/823988); judo [464031](https://www.dvidshub.net/video/464031) (two black belts sparring, whole bodies, 3 seconds), [903109](https://www.dvidshub.net/video/903109); jiu-jitsu [920113](https://www.dvidshub.net/video/920113), [1031853](https://www.dvidshub.net/video/1031853); taekwondo [414852](https://www.dvidshub.net/video/414852) | Films, not movement. [Terms](https://www.dvidshub.net/about/copyright): no army names or signs, no hint that the army approves, the people keep their right to their own picture. **Used for six stances** (`measure/stance-film.py`, `measure/stance-one.py`), numbers only, none of their pictures is in here. No use for stances: 963592 (ropes hide the legs), 903109, 823988, 943116, 941828, 914235, 947556, 913842, and 912785 (a kickboxing class for beginners); nor the photos of eight fight nights and lessons (first pictures 8906715, 8935706, 8936938, 8297694, 8229440, 9777578, 9809310, 7096442: they show blows, holds and faces, nobody waiting from the side); the four films All Army Combatives 2012 (150419, 150421 to 150423) are gone (404) |
| Films on [Wikimedia Commons](https://commons.wikimedia.org/wiki/Category:Videos_of_martial_arts) | Capoeira, judo, sambo, sumo | Each file has its own terms, several CC BY. Allows few requests: 429 after one quick list |
| [KungfuAthlete](https://github.com/NPCLEI/KungFuAthleteBot) ([paper](https://arxiv.org/pdf/2602.13656)) | 848 kung fu clips from videos | **No**, its licence is unclear |
| [AnimationGPT](https://github.com/fyyakaxyy/AnimationGPT) | 14,883 game fight moves | **No**, jittery, source unclear |
| InterHuman, Inter-X, LAFAN1, AMASS, Bandai Namco, BONES-SEED, MotionMillion, SFU, NUS, ReMoCap | | **No**: research only, or terms not found |

Look here first for any other movement: [awesome-animation-datasets](https://github.com/Shimingyi/awesome-animation-datasets), 45 sets measured, with licences and moving previews.

## What others already learned

| Source | What we take |
|---|---|
| [oice](https://github.com/thehon/oice-public), MIT, and its [diary](https://github.com/thehon/oice-public/blob/HEAD/JOURNEY.md) | Practise against older selves and other styles; keep play random enough; the judge may see the truth while the fighter sees late; test with a fresh attacker; train more than once, a good result may be luck |
| [Blade & Soul](https://arxiv.org/pdf/1904.03821) | Styles made by paying for different behaviour, trained against each other |
| [Regret over match-ups](https://arxiv.org/pdf/2401.12557) | Averages hide hopeless pairs; practise those more |
| [Killer Instinct's shadows](https://www.gamedeveloper.com/programming/the-killer-groove-the-shadow-ai-of-killer-instinct) | Learning a player's style; a worse move now and then, on purpose |
| [Style numbers for 47,864 chess players](https://arxiv.org/pdf/2502.14998) | A style as a row of numbers can be pushed and mixed |
| [Street Fighter 6](https://automaton-media.com/en/news/street-fighter-6s-cpu-is-designed-to-feel-pressured-just-like-a-human-and-make-input-mistakes/), summary only | Fighters who make mistakes under pressure feel human |
| [Sirlin on balance](https://sirlin.net/posts/game-balance-and-fantasy-strike), summary only | 7 to 3 pairs are normal in finished games |
| [FightLadder](https://arxiv.org/abs/2406.02081), summary only | A benchmark; a fresh attacker beats every method |
| [pyribs](https://github.com/icaros-usc/pyribs), MIT; [GAME](https://arxiv.org/pdf/2505.06617), summary only | Evolving many different good styles, not one winner |
| [GA Character Balancer](https://github.com/M-Gimenes/Simulation), MIT; [game-balance-audit](https://github.com/chugligames/game-balance-audit), MIT; [Game Designer Studio](https://github.com/qiankuanggg-eng/game-designer-studio), MIT | Balancing by simulation; pages read, nothing taken yet |
| [Martial arts for VR sparring](https://arxiv.org/pdf/2611.23825) | Close to our idea in one style, with physics |
| [Boxing finals measured](https://pmc.ncbi.nlm.nih.gov/articles/PMC12197034); [88 studies of kicks](https://pmc.ncbi.nlm.nih.gov/articles/PMC10974023) | Real numbers for the cards |

## Tools for getting it into games

| For | Tool |
|---|---|
| Other skeletons, in Blender | [BVH Motion Retargeter](https://github.com/BacteriaJun/BVH-Motion-Retargeter), MIT, to Mixamo and Unreal 5 |
| Reading BVH in Python | [bvh-python](https://github.com/20tab/bvh-python), MIT |
| Unreal | [NightSkyEngine](https://github.com/WistfulHopes/NightSkyEngine), MIT |
| Godot | [Sakuga Engine](https://github.com/NoisyChain/Sakuga-Engine), MIT; [Castagne](https://github.com/panthavma/castagne), own licence; [animation libraries](https://github.com/catprisbrey/Godot4-OpenAnimationLibraries), no licence; retargeting is built into Godot 4 |
| Choosing the best next pose | Motion matching: [Unity](https://github.com/JLPM22/MotionMatching), [Godot](https://github.com/GuilhermeGSousa/godot-motion-matching), [the original](https://github.com/orangeduck/Motion-Matching), all MIT |

All other projects that came up and touch this work, by name: [repos.md](repos.md). The longer notes: [lessons.md](lessons.md), *Many fighters with styles of their own*.

## Mistakes already made

The dearest ones, and what paid off, are in [START.md](START.md). Smaller ones, still true:

- Each new move needed its own wiring in the net by hand. Now every move has one number, its own pull when it is a favourite (`f` in `train.py`), and `grow.py` carries an old model over to more moves by name.
- "No free recordings of two people exist." They do. **Open the good finds, not only the search results.**
- The fighters floated: feet have to be put on the floor for each move.
- The model was balanced with edges it had never practised with.
- "Fingers are open, so it is a chop." The fingers in those files never move at all. **Check that a measurement can change before believing it.**
- One test run said the game and the training agree. Five runs, with the edges on, found a rounding slip at exactly 0.6 seconds. **Several seeds, everything switched on.**

## Video games as a source (owner's question, 26 December)

Not for how a style fights: games bend it to look good and to be fair, and their figures and animations belong to their makers. Good games may guide how clearly a player *sees* it: how long a blow is announced, how a hit is felt, how a miss is punished. That comes after the styles are right.
