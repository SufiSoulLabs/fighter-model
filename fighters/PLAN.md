# The fighter project: everything in one place

Read [START.md](START.md) first (what paid off, what cost most, recipes, tools), then this. It holds the mission, what was decided, where things stand, what is next and every useful link. **Keep it true: when something is done, decided or found, change it here the same day.** How the model works is in [README.md](README.md); fight moves are in [`moves/`](../moves/README.md).

Last changed: 26 December 2026.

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
- **Of the ground only the good-looking parts** (the owner, 26 December: "Yes, only the good-looking parts"): throws and takedowns, turning the other one over, getting up, short holds that finish. No long lying locked together, so the MMA master is on the ground less than real men are, and mma.txt's 107 s is no aim any more.
- **The look to think of: Sleeping Dogs** (the owner asked what styles it used). Its wiki names kung fu, wing chun, Muay Thai, taekwondo and eskrima for the hero, Muay Thai, sanshou (sanda), "Pao Chul" and jeet kune do for others; the makers name films (Tony Jaa's The Protector) and the MMA fighter Georges St-Pierre. Read only as search summaries: gamespot refuses programs, siliconera and tvtropes are closed here. The styles are real and free to use; the game's own animations are not. Of these ours are good for Muay Thai and taekwondo, thin for sanda, almost empty for wing chun, eskrima and the kung fu styles: no free recording found.
- **The master is the test that the model is complete.** One fighter who holds every style and answers each opponent with the right one. "Not because I want the model to be the greatest fighter but because if he is, it means our model is complete." He gets no extra strength, so the fair chance of every style stays: he is ahead only because he knows more, and he can still lose. Winning alone proves nothing, one good trick could do it: he must also win with moves out of many styles, and lose the edge when styles are taken away from him.
- **The MMA master is the next milestone** (26 December: "Yes, make the MMA master the next milestone"). One fighter made of boxing, kickboxing, Muay Thai, wrestling, judo and jiu-jitsu, on the way to the full master, not instead of him. Why he comes first: six of the ten styles are his, and MMA fights are counted better than any other, so it can be proved. It brings two things forward: positions on the ground, and changing styles inside a fight, for him only. What done means, every number with its source: [mma.txt](mma.txt).
- **Hand to hand first, weapons after.** "Leave the weapons for now. Let it come next when hand to hand is mastered." Said again the same day: "I want the model to master all forms of hand to hand contact. Then only next step arrived." Hand to hand is 1,293 of the 1,548 moves in the book. What *mastered* means is in the list below, ring 2.
- **Later, not now** (but for the MMA master, above)**:** mix and match styles; let styles evolve; work out how two styles would fight each other, and why one wins.
- **From inside to outside.** "Prioritize what forms first." The to-do list follows that: nothing outer is polished while something inside it is missing.
- Search widely before building: repositories, best practices, materials.
- **The core is to master every hand-to-hand style, and nothing else until that is done.** Every style counts the same, boxing too. Said twice on 26 December.
- **What the core is** (agreed with the owner, 26 December). One brain that fights as every bare-hand style, each with its own body, moves and habits. A style is mastered when five things are right: **how he stands** (stance, guard), **how he moves** (steps, distance), **what he does** (strikes, kicks, throws, holds, ground), **how he defends**, **how he thinks** (attacks, waits, answers). You would know the style without its name. Really that move, not just an example, on 26 December: stances 16 of 136, footwork 2 of 140, defence 16 of 109, elbows 1 of 35, all strikes, kicks, throws and holds 233 of 908. So stances, footwork and defence come next. Done when all 222 pass, then the master. Waiting: weapons, conditions, mixing, plug-ins, selling.
- **"Hand to hand" means the full body** (the owner, 26 December: "full body physical fighting"): fists, open hands, elbows, knees, legs, head, throws, holds, locks, chokes and the ground, with footwork and defence. Only weapons are outside.
- **First one fighter from every style, healthy and sober.** "We don't need the drunk right now. We just need a fighter from every different fighting style." (26 December.) Drunk, angry, tired, beginner and the pasts stay in `words.js` as they are and get no more work until every style has its fighter.
- **Free to try** (26 December). Whether and when somebody pays after that is not decided; the suggestion on the table is free for hobby games, paid once a game earns money. Before anything is sold: choose a licence and check the terms of every recording again.
- **The handbook is the floor** (26 December): "any new agent would be able to create the same thing or better with just the reference of the handbook." Tested by following it in an empty folder, not by reading it again: *The floor* in [START.md](START.md).
- Free tools only, unless the owner agrees to a cost. Nothing private in this repository.
- The owner judges 20 finished sample moves before the rest are made.
- Explain in plain, short words, pictures first. Twice the owner could not tell what was being done.

## Right now (26 December 2026)

Working on **the MMA master** ([mma.txt](mma.txt)), and through him on the **ten styles to the end**. Read this first if a chat was cut off.

**The ten** (the owner, 26 December: "go for ten complete styles first"): boxing, kickboxing, Muay Thai, taekwondo, Shotokan, Kyokushin, judo, freestyle wrestling, Brazilian jiu-jitsu, sumo. Chosen because the most real material exists for them. What *complete* means, what we have and what is missing, line by line: [ten.txt](ten.txt). `python3 tools/known.py` counts it. **First count: of 50 boxes 4 yes, 34 partly, 12 no; no style complete (32 and 14 in the morning).** Of their 104 moves 68 can be seen (58 of 103 before).

- Done that day: the three moves a style uses most now come from counts, not from us ([favourites.txt](favourites.txt)): sumo walks out by the belt, Thai boxers kick and push, boxers jab. Jiu-jitsu's chokes and armbars came right by that alone. Ten drawn moves after Ben Askren, Marcelo Garcia, Cary Kolat and Karo Parisyan. A second count each for boxing and kickboxing, and they agree. Judo no longer takes the legs (rules of 2025); sumo and ssireum end when somebody is down.
- **New rules and new habits are in the model, with the old brain** (evening): tired blows, a miss costs time, defences only when a blow comes, and a fighter with short weapons goes inside before he strikes. The brain trained for those rules was not better and is not used (lessons.md).
- **The film version stands** (26 December, late; the owner: "keep the game version fast and build the slower film version"). Pause, burst, pause; about 60 s; best of 60 takes; the camera never cuts on a blow and stays on one side; slow motion on the last blow and two before it; pictures, depth and bones. **The second film has real bodies** (same night). The owner saw it three times by eye: "The anatomy is still not sorted", "your shapes become uncanny often", "You're still moving the body at wrong angles as I can see in the pics". Each time the measurements proved it: the first bodies were stretched by the recordings, and every throw and twelve blows were mirror images (lessons.md). Now: MHR bodies with their own bone lengths and joint limits, faces, eyes, hair, shorts that hang, left is left. The game shares the corrected movements; brain, rules and counts did not change (`moves.json` came out the same to the byte). **Next for it:** the owner's eye; the depth and bones films tried in a video model; men built to measured girths (none found free yet); hands that really grip; other places; sound. The game's own small body still has the old, simpler flesh.
- **The first MMA master fights** (night): he changes between six styles inside a bout and is not hiding in one; he beats five and is even with judo, and aims like real MMA men. Defending and his pace were mended the same night. What is left for him: NOT DONE in [mma.txt](mma.txt), first the boxers. **Start there.** After him the Hong Kong styles.
- **Learning from Street Fighter and Tekken waits for him** (the owner, 27 December: "start with heavy hits and combos. But wait till he's a true master first?"). Order: he becomes a master; real combinations, from counted fights, belong to that; then heavy hits (a short freeze, a shake, bodies that fly) after research on how good games do it. Ideas only, never their moves or characters.
- **The good-looking ground is in the ring** (night): turning over, getting up, no snapping upright. 77 of 90 real counts, 16 styles between 43 and 58%. New against real: judo is on the ground 29% of the time, real 23.
- How Shotokan steps is measured and in the ring ([steps.txt](steps.txt), `measure/shotokan-steps.py`).
- Measured, waiting for the next training: how long boxers step and bounce, how long judo and jiu-jitsu stay in each phase, distances of Kyokushin. All in ten.txt.
- **Judo throws still missing: tai otoshi, harai goshi, de ashi barai, tomoe nage** (and a standing seoi nage; ours goes to the knees). Looked 26 December, do not repeat: all 1,485 GrappleMap pieces also by their judo tags, two web searches, the medical library. Nobody shares a recording. **Who has one:** Sieluzycki and others 2019 (PMC6364886) recorded a two-time world champion in 3D doing de ashi barai, osoto gari and ouchi gari; their open file holds only the errors of the students, so it must be asked for. Choi and Song 2023 (PMC10709631, seoi nage, 20 people): "available on reasonable request".
- **For the next training:** uchi mata takes 1.3 s from the first step to the top of the throw (.5 coming in, .2 turning, .6 throwing; 20 specialists, PMC12551108), ours is told .4 s before it lands; our drawn one takes about 1.7 s to the same point. Counter-throws, foot sweep as a move of its own.
- **What stands in the way now, biggest first:** (1) stances of boxing, kickboxing, Muay Thai, judo: no paper read gives numbers; KickCap would give kickboxing; (2) sumo, 1 of 12 moves to be seen; (3) nobody who trains one of the ten has looked yet; (4) the ring knows no positions on the ground and no defences against throws except the sprawl.

- **Looked in Japan's own library, J-STAGE, 26 December, do not repeat.** Sumo: the charge itself was measured only in student theses at Waseda (5018A022, 5019A002: the site answers 401, a login is needed), in Kuwamori 1985 (Budogaku Kenkyu 18-2, not found online) and by Tanaka at Nihon University (children, so not used). Judo: Nose 1981 measured how the weight lies in shizentai and jigotai (one man, even on both feet) but gives no widths; Deguchi 2014 has the seoi nage thrower's joint angles against three stances of the other one; Kubota 2014: a hard grip makes a judoka react later, 333 ms plus about 10 ms for each step of grip (46 black belts). Boxing: only hip turning (Iwamoto 2012). Kickboxing and Muay Thai: nothing.
- **Stances again in the medical library, now for the figures, 26 December:** papers on boxing, kickboxing, Muay Thai and judo with motion capture. No standing pose in any of them. Found by the way: elite boxers' slips, ducks and side steps move the middle of the body 23 (national) to 26 cm (international) at 1.1 to 1.3 m/s, 28 boxers, the three pooled (PMC13220430). Our recorded duck drops 22.5 cm, so it is a real size. The kickboxing set behind PMC13667236 (2TRAX3) is not public.
- **Real anatomy** (the owner, 26 December: "would your work be better if you used better human anatomy because right now you don't", and on body, movement and hands: "all three"). Done that day: a real body with fingers (`body.py`, `flesh.js`), builds of all ten main styles, and of point karate, from measured people ([builds.txt](builds.txt)), bones and knees put right in every clip (`bones.py`), eyes on the other one. **Still open:** a better build for Shotokan (three men only); how muscular each is is our estimate, only height and weight are measured (sumo: legs too); balance while he strikes or is pushed (standing still is checked: `measure/balance.mjs`, all eight stances stand, the whole body's weight taken from its volume, lungs not counted); wrists follow the forearm, nobody recorded them; shoulders, hips and necks are not checked against how far a joint goes, no open table found yet; a sumo wrestler hits as far as anybody, the ring does not know builds.

1. **Trained, 26 December, 07:03 UTC:** 47 moves, 1,000 rounds. The model is in `model.json`. Rules of game and training agree (seeds 3, 7, 11). Styles are told apart much better (right one of 377 first: 83%, was 52%). All numbers: [README.md](README.md#exam).
2. **What is wrong with it, to mend before the next training:** *(a)* attacking without end wins too often (berserker 95%, tinku 93%): the rules have to punish it, tired arms and answers to a miss, before the odds are learned; *(b)* the standing `choke` and `rise` are never used, `reap` is overused; *(c)* the master hides in one style because of (a). **The first master run said 84%, and that was a berserker:** he had been allowed characters. Look at which styles he uses before believing his score.
   **Mended for (a), tried on the trained model, goes into the next training:** no breath comes back while striking or recovering, a tired blow starts up to 1.8 times slower, a miss costs .25 s instead of .1. Tinku falls from 94 to 63%, swarming from 85 to 52%, berserker from 98 to 72%, before the odds are learned again. Only taking the breath was nearly as good (78, 55, 84); a dearer miss alone did little.
   **Stances, 26 December:** [stances.txt](stances.txt) holds only stances that were measured, or drawn by somebody who does the style. The 27 we had made up are gone (the owner: "i don't want you making stuff up"). **Measured or drawn so far, 8 of 222 bare-hand styles:** taekwondo and olympic taekwondo (one competitor, with his bounce), sumo (one professional, outline from film, in an exercise), Shotokan (7 people), Goju-ryu (5), Kyokushin (5, adults only), freestyle wrestling (3 elite wrestlers, feet and hands drawn after Ben Askren), Brazilian jiu-jitsu (drawn by a grappler). All others stand like the recorded guard, and the page says "I cannot show this yet: how boxing stands". How each number was taken: [measure/](measure/). Bounce: only taekwondo's is measured (6 cm, 2.75 a second); sway: nobody's, so 0. Only the drawing uses stances. `styles.py` drops them: run `stances.py` after it, then `pack.py`.

   **Kyokushin first, then style by style** (the owner said yes, 26 December). Real recordings of the style itself, adults only (the set also holds children: `ADULT` in `measure/kyokushin_read.py`). A style passes when all five lines pass.

   | | Kyokushin | Still open |
   |---|---|---|
   | Stands | **pass**: a 2nd dan, recorded ready in front of an opponent | |
   | Does | partly: back-hand punch to the chest, front kick, low and high round kick, spinning back kick, all recorded, all from the back side | knee, inside leg kick, front-hand punches, rolling kick (kaiten geri): the set has none |
   | Defends | partly: covers against the high kick, turns the punch away with the forearm, sweeps the front kick down stepping back, lifts the shin against the low kick; each recorded against that attack, and he picks the one that fits | against the spinning kick; hitting back after a defence: the set has none |
   | Moves | measured, not used yet: table below | goes in with the next training |
   | Thinks | partly: he keeps the rules of his competitions (no hand or elbow to the head, no grabbing) and uses most what real ones use most. Finals of national and international championships: the most used are the back-hand punch and the round kick ([Videv, Petrov, Penov 2019](https://congress.nsa.bg/pdf/2019/28.pdf), who give no counts) | how often he attacks, waits, answers: still general knowledge. Searched in English, Polish and Japanese, no counts of Kyokushin fights found. Do not use counts from point karate for it |

   **How a style thinks, judged by real fights (26 December).** [fights.txt](fights.txt): what was counted in real bouts, each number with its study. [rules.txt](rules.txt): what a style's competitions forbid, each with its page. `fights.mjs` plays our fighters and puts them beside it. Before: 4 of 19 numbers like the real thing (boxers kicked). `habits.mjs` now shifts how often a style does each thing until it fits, without training: **82 of 94** (17 styles and two characters; 72 of 82 before the new rules). Then `par.mjs` evens the odds: the 17 styles win 44 to 56% against the others, boxing 52%. Done for boxing, kickboxing, American and Dutch kickboxing, sanda, sambo, ssireum, Brazilian jiu-jitsu, taekwondo, savate, Kyokushin, judo, sumo, Greco-Roman, freestyle, mixed martial arts, and the characters point karate and olympic taekwondo. Real tempo is taken 1.5 times, as a game bout is short; **that 1.5 is our choice**.
   **Feints are counted now, too:** point karate fighters feint nearly as often as they strike (20 elite bouts, every action written down by two people), taekwondo fighters 1.5 to 1.9 times a minute. Taekwondo was corrected: 14 to 15 blows a minute, not the 5 to 6 of 2005, before the electronic vests.
   Still wrong: point karate punches too little with the hand behind, olympic taekwondo turns and side-kicks too little, kickboxers push too little, Thai boxers hook too little, judo trips too little. The net itself has not learned any of this, it is steered: the next training should have these numbers as its goal. No count tells how fast judo, sumo and wrestling go, nor how anybody waits or answers. Read the same day, by the owner's leave for the sites: Muay Thai (32 bouts, every technique), judo (Olympic Games 2012, tries of eight throws), sumo (a whole tournament, 2131 bouts), freestyle and Greco-Roman (world championships 2025), Brazilian jiu-jitsu (47 submissions). Points and wins are not tries: for wrestling, sumo and jiu-jitsu the shares say what works, not how often it is tried. Still closed: [Bhumipol 2023](https://rua.ua.es/dspace/handle/10045/133626) on Muay Thai (needs a browser) and the 2017 judo championships (its site asks for proof that no robot reads: not passed by us).

   **Count a fight** ([the page](https://claude.ai/artifact/Kimghx7Pb4CdrEjpcU7RU2), source in `count/`; the owner said yes, 26 December). Nobody has published counts of Kyokushin fights, so the owner taps what one fighter does in a real final. First a warm-up with our own fighter, whose blows we know: that says how far a count can be trusted. Counts lie in the page's store, collection `counts` (events with the time in the video). Before using them: at least two counts of the same minute that agree. The page needs `fighter.js`, `shadow.js`, `model.json` and `poses.json` beside it; the red bars (`OURS`) are typed in, count them again after a training.

   Order after a change: `styles.py`, `stances.py`, `habits.mjs`, `stances.py`, `par.mjs`, `stances.py`, `fights.mjs`.

   Measured on 8 adults (`measure/kyokushin-speed.py`), first movement to furthest point: punch .40 s, front kick .50, low round kick .46, high round kick .53, spinning back kick .40; top speed of wrist or ankle 6.7, 7.2, 8.6, 8.3, 8.1 m/s. 

   Distance, 6 adults, 142 blows against another adult (`measure/kyokushin-distance.py`), hips to hips, metres on legs of .80:

   | | Gap when ready | Gap when it lands | Attacker goes in | Defender goes back | Gap 1 s later |
   |---|---|---|---|---|---|
   | Punch | 1.04 | .91 | .32 | .13 | 1.04 |
   | Front kick | 1.26 | 1.12 | .41 | .28 | 1.16 |
   | Low round kick | 1.21 | .97 | .30 | .08 | 1.17 |
   | High round kick | 1.28 | .97 | .34 | .03 | 1.27 |
   | Spinning back kick | 1.23 | .88 | .42 | .03 | 1.16 |

   This is practice with a partner, not a fight. **The ring does not use these yet**: they go in with the next training. The recordings of a style lie in [own/](own/), named after its stance; the drawing plays them before the shared ones.
   **Shotokan and Goju-ryu have a recording of their own now** (26 December, `measure/karate-punch.py`): the stance and the back-hand punch (gyaku-zuki) of a 3rd dan each. All their other moves are still shared ones. So 3 of 272 styles have an own recorded body, none of them complete.
   **Films into movement: only for stances and slow steps.** [InstantHMR](https://github.com/Naturalpad-studio/InstantHMR) turns a film into 3D bodies with feet and fingers and runs without a graphics card. **Only its `medium-commercial` files may go into a product** (SAM License: yes to products, no to military use); its other files may not. It is off by about 5 cm at each joint on average, by its makers' own test. Tried 26 December on two films: good for a slow move in full view, wrong for fast kicks, nothing of it is used ([START.md](START.md#recipes)). Films that may be used: see *Recordings*. Before a film counts: adults, terms read on its own page, no faces or names kept, and somebody looks at the result beside the film.
   **Next for stances:** free photos on Wikimedia Commons (allowed by the owner), body found by MediaPipe, every photo looked at before it counts, credit kept. The site allows few requests: standard sizes only (500 px), one every 4 seconds, and wait as long as `Retry-After` says.
3. **This repository** was opened by the owner on 26 December: "Main has something. We'll open a new repo." The fighter model lives here, on `main`, and came with its whole history from [Vesper](https://github.com/SufiSoulLabs/vesper), a game. Work on it here only; the copy on Vesper's branch `claude/friendly-goldberg-ca1cbl` is old and was never merged there.
4. **Then a fighter for every style.** 222 of the 272 styles have at least one bare-hand move; the other 50 are weapons only and wait. Of the 222, by how many of their three favourite moves are really theirs: **38 all three, 65 two, 49 one, 70 none** (aikido, hung ga, chen tai chi, eagle claw, freestyle wrestling and others fight with stand-ins). No two are exactly the same, but 15 share the same three grabs. Goal: all 222 at three. Start with the 70.
5. **Then:** the master test without weapons (ring 7). It shows what is still missing.
6. **The way to the master (the owner asked "how long?", 26 December):**
   - *First master:* this training (about 3.3 s a round, 1,000 rounds, done about 07:05 UTC), then odds, checks and `master.py`. The same day.
   - *A master who passes the three checks:* a guess of three to six more rounds of "see what he lacks, add it, train again", about an hour of training each.
   - *A master who holds every hand-to-hand move:* no date. It waits for recordings nobody has given away yet (headbutts, palms, wrist locks), and for people who practise a style to say whether it is right.
7. **Next round, from [science.md](science.md):** headbutt and palm strike into the ring; harm by measured force; (tired and drunk wait, see the decision above). One round kick becomes three (Muay Thai, karate, taekwondo) from measured numbers. Then build the foot sweep and the first wrist lock (shihonage, nikyo, sankyo have recipes).
8. **Still nothing to watch for:** claws, the small wrist locks of aikido (nikyo, sankyo, kotegaeshi), foot sweeps. **Found after all in GrappleMap on 26 December, by listing every piece where both stand:** a standing double wrist lock (`d-lock`, 29 styles), the throw from it (`d-lockthrow`), the backwards suplex (`d-suplex`). Next round they need a move of their own in the ring: `twist`, `twistthrow`, `suplex`. Not looked at closely yet: 1664 whizzer sweep, 1589 trip from an arm grip, 1596 foot block with knee pick. The karate files (Harmony4D 9 to 11) hold many good kicks not yet cut, such as high side kicks.

## Where it stands

| Part | State |
|---|---|
| Moves | Begun. Tools find and fetch them; **no move is ready for a game yet** |
| **Book of styles** | [272 real styles with 1,548 named moves](book/README.md), 97% of the names found on a source page. **641 of the moves can be watched** (749 before every example was checked one by one, 26 December): 14 by a person of that style (Shotokan, tai chi, kyokushin), 128 the same move by somebody else, 63 the same move **drawn by hand after a teacher, not recorded**, 26 **built by us from research, because nobody recorded them** (headbutt, palm strike), 410 only an example |
| Fight cards | All 272 styles of the book, and 105 characters. **How a real style thinks comes only from counts ([fights.txt](fights.txt)) or a quoted page ([traits.txt](traits.txt)); no source = the middle** (26 December). `python3 tools/known.py` counts how far we are: of 222 bare-hand styles 5 stand by a source, 11 were counted in real fights, 79 have a page that says something of how they think, 126 have nothing; of their 666 favourite blows 96 are the same move, 367 a close one, 203 our choice. **70 of the styles have no favourite move of their own yet**, most of them weapon styles; they fight with stand-ins and the model says so |
| Model | In three bouts the right one of 377 comes first 83% of the time, among the first five 95%. The master wins 74% but hides in one style: **not passed** |
| Describing a character | Works in layers: style, past, nature, condition (`words.js`). Says what it understood and what it cannot show yet, such as nunchucks. A list of words, so unusual sentences are missed |
| Odds | Follow from the condition (`odds.py`). `words-check.mjs` tests them: drunk against calm, champion against rookie, and more |
| Complete? | **No.** Of the 1,548 moves in the book, the ring can do 509 (33%): 11 by a person of that style, 114 the same move by somebody else, 50 the same but drawn by hand, 334 only a close example. `styles.py` counts it every time. 103 styles have three favourites out of their own book, 70 have none yet. Steps and stances are not counted |
| Fairness | Before throws and holds: 85% of the 272 styles win 30 to 70% (`balance.py`), **not fair pair by pair**: about 12% of pairs were hopeless for one side, in a sample of 40 styles. To be measured again |
| Style's own moves | **Only partly.** Each style has three favourites out of 47 shared moves. A Muay Thai kick and a karate kick are the same recording. Own stance: 4 styles; own recorded blows: Kyokushin (5), Shotokan and Goju-ryu (1 each); own steps: none |
| API | A first version works, in the page (`fighter.js`) and over the web (`serve.mjs`, no password yet) |
| Test page | "Tell me a fighter", private, among the owner's Claude pages |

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
| Films of the American army, [DVIDS](https://www.dvidshub.net) | Real fights and lessons, marked public domain: boxing and combatives [963592](https://www.dvidshub.net/video/963592) (slow motion), [150419](https://www.dvidshub.net/video/150419), [1002112](https://www.dvidshub.net/video/1002112); Muay Thai [914119](https://www.dvidshub.net/video/914119), [943116](https://www.dvidshub.net/video/943116), [823988](https://www.dvidshub.net/video/823988); judo [903109](https://www.dvidshub.net/video/903109); jiu-jitsu [920113](https://www.dvidshub.net/video/920113), [1031853](https://www.dvidshub.net/video/1031853); taekwondo [414852](https://www.dvidshub.net/video/414852) | Films, not movement. [Terms](https://www.dvidshub.net/about/copyright): no army names or signs, no hint that the army approves, the people keep their right to their own picture. Only 963592 was looked at: ropes and other people hide the legs |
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
