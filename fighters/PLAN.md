# The fighter project: mission, decisions, what is next

Read [START.md](START.md) first (what paid off, what cost most, recipes, tools), then this. It holds the mission, what was decided, where things stand and what is next. How we work: [method.md](method.md). Every link and source: [sources.md](sources.md). **Keep it true: when something is done, decided or found, change it here the same day.** How the model works is in [README.md](README.md); fight moves are in [`moves/`](../moves/README.md).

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

- **Every style gets a fair chance; who the person is changes the odds.** Boxing against karate starts even: equally strong, only skill differs (28 December), so a style that loses is taught better, never made stronger, and nobody is held back. Drunk against calm does not, nor beginner against master: the odds are skewed, but the weaker one can still win. Mixing styles may change the odds too. Not rock, paper, scissors. "If we don't give every fighting style a fair chance then why even consider it."
- **What it is for** (the owner, 26 December: "the purpose of this is to use in ai games, and also perhaps to shoot fight scenes that would then be processed with ai video models for high quality fight scenes"). Two uses: a fighter in a game through the API, and, perhaps, staged fights whose pictures an AI video model turns into film. So a fight must also LOOK right: nobody hits the air for half a minute, blows meet the body, both can be seen. For film, not built: say who wins and by what, cameras, and clean pictures for the video model.
- **Order and measure** (the owner, 26 December: "keep the mma master the next priority. But yes the priority is cinematography. Asthetics."). First the MMA master, then the Hong Kong film styles (wing chun, kung fu, jeet kune do, eskrima, sanda). Everything is judged first by how it looks on film, then by the counts: no step is done before its film strip was looked at (`tools/strip.cjs`).
- **No style that is not aesthetic** (the owner, 26 December: "I don't want any fighting style that isn't aesthetic"). Which ones those are is the owner's eye, not ours. **Out so far: 25.** Sumo ("take sumo out"), and on 28 December, after "We can remove the non aesthetic ones from the other 356", 24 more that WE picked by what the book says they do: crude ones, ones that live on the ground, ones where two men lean on a belt until one falls. List and reasons: [out.txt](out.txt); one line deleted brings a style back, all research stays. It narrows "every hand-to-hand style" below; ten.txt has nine styles left.
- **Of the ground only the good-looking parts** (the owner, 26 December: "Yes, only the good-looking parts"): throws and takedowns, turning the other one over, getting up, short holds that finish. No long lying locked together, so the MMA master is on the ground less than real men are.
- **The look to think of: Sleeping Dogs** (the owner asked what styles it used). Its wiki names kung fu, wing chun, Muay Thai, taekwondo and eskrima for the hero, Muay Thai, sanshou (sanda), "Pao Chul" and jeet kune do for others; the makers name films (Tony Jaa's The Protector) and the MMA fighter Georges St-Pierre. Read only as search summaries: gamespot refuses programs, siliconera and tvtropes are closed here. The styles are real and free to use; the game's own animations are not. Of these ours are good for Muay Thai and taekwondo, thin for sanda, almost empty for wing chun, eskrima and the kung fu styles: no free recording found.
- **The master is the test that the model is complete.** One fighter who holds every style and answers each opponent with the right one. "Not because I want the model to be the greatest fighter but because if he is, it means our model is complete." He gets no extra strength, so the fair chance of every style stays: he is ahead only because he knows more, and he can still lose. Winning alone proves nothing, one good trick could do it: he must also win with moves out of many styles, and lose the edge when styles are taken away from him.
- **Everybody is equally strong; only skill differs** (the owner, 28 December: "Why are you weakening the specialists? Shouldn't you strengthen the others instead. In skill i mean", "Why were their strengthen unequal. That defeats the purpose", "all are equal and only their skills are different"). `par.mjs` makes every style with real moves hit with exactly 1. Who loses is taught (`tools/school.mjs`), never made stronger, and nobody is held back. Order: "First make sure all the specialists fight at equal levels. Then come back to the master." And: "there's no rule that the master must be weaker than the specialist at their own sport"; that rule was ours and is gone.
- **Test him against strangers when he is final** (the owner, 27 December: "is there somewhere online where people fight or where we can test him? That way we will get more clarity", and "There must be some"). Two searches that day found no public arena with MMA rules and human bodies where he fits as he is. **Decided the same day: not now.** "Putting effort on a new page is not worthwhile. Let's first build a great master in mma model, then everything else." Do not offer it again before he is finished. For then: (1) our own ring in a browser, people play against him, shown on itch.io, whose [Playtest & Feedback Exchange Jam](https://itch.io/jam/playtest-feedback-exchange-jam-7) trades testing for testing (monthly by the summary; itch.io refuses programs, so a person must look at the rules); (2) coders send fighters to a ranking built on Hugging Face's open [AI vs. AI](https://huggingface.co/blog/aivsai) (fights in the background, results, ELO; the post was read; whether the tool still runs is not checked); (3) the hard one: [Toribash](https://github.com/Miffyli/ToriLLE), a humanoid martial arts game with a community; ToriLLE lets a program play it, but its joints are moved one by one, so he would need new training, and it is old (Python 3.5, 3.6). **Another game, so it tests our teaching and not his MMA:** [DareFightingICE](https://cog2026.fdi.ucm.es/competitions.html) (yearly; 2026 for language models, final 7 August), [FightLadder](https://github.com/wenzhe-li/FightLadder) (Street Fighter and others; research only, needs the game files). DIAMBRA pays in tokens (one second-hand article): no. Not opened: robotwrestling.org (real robots, code sent in; a promotional page).
- **One master, not several models** (asked by the owner, 28 December: "If we train one mma master model and one hong kong model, can we add them together!"). Yes: one brain, a list of styles, one picker. The Hong Kong styles join `styles` in `mma.json`, each first a specialist of his own (stance, habits, sense, par), then the picker is taught again.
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

**Working on: the MMA master, until he is a great master; nothing else before** (the owner, 27 December: "Let's first build a great master in mma model, then everything else"; no new pages, no arenas). The six specialists now have judgement of their own (`sense.json`) and he wins less, honestly: every number under *THE MASTER NOW* in [mma.txt](mma.txt).

**NEXT, in this order** (the owner, 2 January 2027: "Right now priority is the mma master"): (a) THE MASTER. He wins: boxing 88, kickboxing 66, Muay Thai 60, wrestling 96, judo 92, jiu-jitsu 88: 82 on average (200 fresh bouts each, 2 January 2027, night), against opponents who remember his moves; the MMA specialist 54 (200). Against himself (`mma-real.mjs`): hard blows a minute 8.0 (real 7.2), land 47% (44), head body legs 73 22 5 (77 14 9). Left to do: throws (against strikers .4 to 1.2 a minute, the owner wants about 1.6; against wrestlers, judoka and jiu-jitsu hardly any); he lives almost only in Muay Thai and kickboxing, boxing, wrestling and jiu-jitsu are hardly used; against strangers his choice of style brings little (80 and 83, blind 79 and 76); up close he stands toe to toe. Then (b) a fresh attacker, trained only to beat him; (c) the three pages of the owner, which still show an older master. (d) SPECIALISTS, by skill: at equal strength (`measure/level.mjs`, 40 bouts a pair, 2 January, all six with memory) Muay Thai 63, jiu-jitsu 56, wrestling 47, boxing 45, kickboxing 45, judo 45. Open: the boxer against the judoka 30, against Muay Thai 25; his habits slipped while he learnt to wait (hooks 23% of his punches, real 32 to 34; defends 15 a minute). Then the other ten (`measure/table.mjs`), without judgement so far: taekwondo 13, Greco-Roman wrestling 26, sambo 33, ssireum 35; the MMA specialist 85. `tools/school.mjs` knows only the six; widen it. The 336 others (styles without real moves, and characters) still get their strength from the character net (`even`). (e) Very last (the owner: "This is very last priority"): which of the 105 characters are ugly and could go. Known and open: a drunk karate fighter beats a calm Muay Thai fighter 1 of 100; the owner wants no work on the drunk now.

What else is left, small:

1. **Better stances where only one person was measured:** kickboxing (in training), Muay Thai (a drill), judo (one black belt, upright, 4 moments). Boxing is well measured, MMA is the middle of four men since 27 December. All six new ones: [stances.txt](stances.txt), seen side by side with `tools/stand.cjs`. A stance changes only how he looks, not who wins.
2. **Somebody who trains MMA watches him:** last, if ever (the owner, 27 December: "Nah. We'll do this last if ever"). It holds nothing up; do not ask again.
3. **Small:** which kick follows which punch in MMA has no count ([science.md](science.md#which-blow-follows-which)); 

Done 27 December: own stances for boxing, kickboxing, Muay Thai, judo, MMA and combatives, measured on films and photos (the owner: "Recording won't help right? Look for pics"); combinations (half of his attacks, as counted in boxing), landing (43 of 100, real 44), takedowns halved (the owner: "keep half"); getting up from the ground (72 of 100 takedowns, real about 70; looks right now from the back and from hands and knees).

**After him,** in the owner's order: heavy hits and what else good fighting games know (ideas only, never their moves or characters: *Video games*, at the end), pictures and knockdowns done; **next: the Hong Kong film styles**; the other styles to the end ([ten.txt](ten.txt), counted by `tools/known.py`).
**Heavy hits, begun 27 December, the pictures only (`take` and `bend` in `shadow.js`):** head snaps back, belly folds, knee gives, a hook turns him, all by the force of the blow; the world stops a moment longer for hard ones; a heavy last blow throws him off his feet (`flung`, `react.py`) in slow motion. The sizes are OUR OWN. Knocked down in the middle of a bout and up again: done the same day, a rule in both places ([science.md](science.md#knocked-down)). Not done: sound; the film has not been looked at with it.

**Waits, begun:** the film. Two films are made, the way is in [README.md](README.md#a-fight-for-a-film). Open there: the owner's eye on the bodies, the depth and bones films tried in a video model, hands that grip, other places, sound.

**For the next training of the brain** (an hour; only when the list is full, and only with real habits as the anchor): how long boxers step and bounce and how long judo and jiu-jitsu stay in each phase (ten.txt), the distances of Kyokushin ([science.md](science.md#measured-by-us-on-recordings)), a foot sweep, counter-throws, `twist`, `twistthrow` and `suplex` as moves of their own, headbutt and palm strike, three round kicks instead of one, harm by measured force. Uchi mata takes 1.3 s from the first step to the top (.5 coming in, .2 turning, .6 throwing; 20 specialists, PMC12551108); ours is told .4 s before it lands. **Last time the newly trained brain was not better** (80 real counts with the old one, 75 with the new), so the old brain with new rules and habits is in use.

## Where it stands

| Part | State | Counted by |
|---|---|---|
| Book | [272 real styles, 1,548 named moves](book/README.md), 97% of the names found on a source page; 641 moves can be watched, most of them only an example | `book/match.py` |
| Fighters | 352: 247 styles and 105 characters. 25 styles are out ([out.txt](out.txt)). 47 shared moves; three favourites each. How a style thinks comes only from counts, rules or a quoted page; no source = the middle | `tools/known.py`, `styles.py` |
| Own bodies | Stances: only measured or drawn ones ([stances.txt](stances.txt)). Own blows: Kyokushin, Shotokan, Goju-ryu. Own steps: Shotokan | `tools/known.py` |
| Like real fights | 70 of 90 counts (79 before strength was made equal; boxing hooks, judo's time on the floor slipped), 16 styles equally strong, winning 13 to 85%, nobody defends against nothing. A game bout is taken 1.5 times as quick as a real one: our choice | `fights.mjs`, `measure/table.mjs` |
| Told apart | the right one of 376 first 83%, among five 97% | `exam.mjs` |
| MMA master | against specialists as strong as he is: boxing 88, kickboxing 66, Muay Thai 60, wrestling 96, judo 92, jiu-jitsu 88: 82 on average (200 fresh bouts each, 2 January 2027, night), against opponents who remember his moves; the MMA specialist 54 (200). Strangers 80 to 83, choosing blindly 76 to 79 | `measure/mma.mjs`, `measure/mma-real.mjs` |
| Full master (every style) | **not passed**, he hid in one style; not run since the new rules | `master.py` |
| Body and picture | real skin, builds from measured people, left is left; three clips a few degrees over what a joint can do | `measure/joints.py`, `measure/sides.mjs`, `measure/balance.mjs` |
| Describing | words in layers (`words.js`), says what it cannot show; unusual sentences are missed | `words-check.mjs` |
| API | works in the page (`fighter.js`) and over the web (`serve.mjs`, no password). **Never tried in a real game** | `serve-check.mjs` |
| Moves for other people's characters | begun; **none is ready** | |

## To do, from the inside out

Each ring stands on the one inside it. Rings 3 to 5 were built early, on 22 borrowed moves; they work, and have to be fed again once rings 1 and 2 are real.

**1. The body.** What every fighter stands on.
- [ ] One standard skeleton that every recording is put on, and that fits other characters.
- [ ] Stance, step, guard: measured or drawn for 13 stances ([stances.txt](stances.txt)), missing for the other styles.
- [x] Being hit, falling, getting up (`take`, `flung`, `rise` in `shadow.js`).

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

## Video games as a source (owner's question, 26 December)

Not for how a style fights: games bend it to look good and to be fair, and their figures and animations belong to their makers. Good games may guide how clearly a player *sees* it: how long a blow is announced, how a hit is felt, how a miss is punished. That comes after the styles are right.
