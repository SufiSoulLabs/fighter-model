# What science says about fighting, and what we do with it

Asked for by the owner on 26 December 2026: "Even if we cannot watch live videos in some stuff, the science applies and we can get closer." Science does three jobs here: it **replaces our guessed numbers**, it lets us **build a move nobody has recorded**, and it lets us **check** a recorded or drawn one.

Rule: whatever is built this way is marked `built`, never `recorded`. A number is only written here if we read it at its source; the whole paper was read for Gavagan, Enatsu, the MMA blows and the leg reap, for the others the abstract.

## How hard each blow is

| What was measured | Result | Ours now | Next round |
|---|---|---|---|
| Ten men without training, same plate, as hard as they could ([Stadler 2026](https://pubmed.ncbi.nlm.nih.gov/41692005/)) | middle values: elbow 922 N, punch 721 N, headbutt 652 N. Knee clearly highest, up to 2,521 N | punch 4.2, elbow 6.5 (1.5 times), knee 7 (1.7 times) | elbow 1.3 times a punch, headbutt 0.9 times, knee at least 2 times |
| Boxers, straight punch ([Smith 2000](https://pubmed.ncbi.nlm.nih.gov/10902679/)) | back hand: elite 4,800 N, middle 3,722 N, beginner 2,381 N. Front hand: 2,847, 2,283, 1,604 | the level moves the odds only, not the force | front hand 0.6 times the back hand. An expert hits twice as hard as a beginner |
| Ten elite amateurs, one plate ([Finlay 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10414587/), summary) | jab 1,645 N, straight 2,425, front hook 2,524, back hook 2,624 | jab 3.2, straight 4.2, hook 5.0: jab right, hook a little strong | hook at most 1.1 times the straight |
| Sixteen cadets, one plate, punch and kick by the same people ([Vagner 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11359016/), table read) | first impact: straight punch 1,023 N, palm 1,968, elbow 1,878, front kick 3,111 | front kick 2.8 to 5.0, straight 4.2, elbow 6.5 | front kicks look too weak |
| Fourteen karate experts, punches and kicks at the same dummy head (Schwartz 1986, PMID 3944635, summary) | both moved the head "in the same range" | high kicks deal up to twice a punch | open: at the head a kick may be too strong; the two studies above disagree with it on plates |
| All kicks, a review ([2024](https://pubmed.ncbi.nlm.nih.gov/38535737/)) | round kick is fastest (up to 18.3 m/s), side kick hits hardest (up to 9,015 N) | side kick 5.7, round kick 6.3 | side kick above round kick |
| Punches, elbows and palms on the ground, MMA ([2020](https://pubmed.ncbi.nlm.nih.gov/33114304/)) | of 91 trained people, elbow and palm passed the force that breaks a skull bone (5.1 kN) in 26 to 27% of blows, a punch in 10% | no palm in the ring | palm a little above the punch |
| Upper-body blows, a review of many studies ([2020](https://pubmed.ncbi.nlm.nih.gov/32677587/)) | straight punches over 10 m/s | the recorded man reached 4 to 5 m/s: he did not hit at full speed | speed may be raised |

Numbers of different studies do not mix: each used another plate. Only compare inside one study.

## Which blow follows which

What was counted. Our numbers beside it: `measure/chains.mjs`.

- **Jab, then straight** is the most common combination in professional boxing; for middleweights jab, jab. Twelve kinds make up 43 to 64% of them, by weight class (24 bouts, [Harries and O'Donoghue 2012](https://www.sponet.de/Record/4027122), summary only: its table 1 not seen).
- **About half of the attacks are combinations:** single 41 to 50%, combinations 47 to 52% (12 finals of the women's world championships 2023, [PMC12452553](https://pmc.ncbi.nlm.nih.gov/articles/PMC12452553/)).
- **Two to five punches in a row** 78 to 103 times a bout, six or more 7 to 17 times, both boxers together (73 bouts, Tokyo 2020, [MDPI](https://doi.org/10.3390/app142210683)).
- **A punch in a combination is slower** than a single one: 7.5 to 8.0 against 9.26 m/s (10 boxers, [Piorkowski 2011](https://pubmed.ncbi.nlm.nih.gov/21560747/), summary only). Not built.
- **Kickboxing:** winners make more attacks of three and more ([17 Glory matches](https://pubmed.ncbi.nlm.nih.gov/39191384/), summary only).
- **Not found:** which blow follows which in MMA or Muay Thai; the time between two punches.

## How moves work

- **Round kick:** the power comes from turning the hips fast, lifting the leg sideways, stretching the knee and moving the body towards the target. Muay Thai is quicker from start to hit (1.02 s against 1.54 s in taekwondo) and rises more; karate and taekwondo snap the knee faster ([Gavagan 2017](https://pubmed.ncbi.nlm.nih.gov/28841670/)). **This is how one kick can be made into three styles**, from the whole paper (middle values of 8 experts each):

| Round kick at head height | Muay Thai | Karate | Taekwondo |
|---|---|---|---|
| From start to hit, seconds | 1.02 | 1.29 | 1.54 |
| Foot when it hits, m/s | **7.2** | 5.6 | 6.4 |
| Knee still bent when it hits, degrees | **43** (hits with the shin) | 15 | 16 |
| Turn of the hips, degrees | 92 | 114 | 122 |
| Knee snaps open, degrees a second | 706 | 947 | 943 |
| Back to the stance, seconds | 0.65 | 0.85 | 1.14 |

- **Headbutt:** normally a short movement without a run-up; practice in heading a football makes it no faster ([Adamec 2011](https://pubmed.ncbi.nlm.nih.gov/21922302/)). Built: hips forward, trunk and neck fold together, the head reaches about 4.6 m/s. That speed is **our choice**, the abstract gives none.
- **Palm strike:** goes the way of a straight punch, with the hand bent back so that its heel lands. Built on a recorded cross; how far the hand bends (65 degrees) is our choice, about the usual limit of a wrist.
- **Throws are of two kinds** ([Sacripanti](https://arxiv.org/abs/1506.01812)): over a *lever* (hip, shoulder), which costs more breath, and by a *couple*, two pushes in opposite directions (leg reap, foot sweep). Ours agree already: shoulder 18, hip 16, reap 14.
- **Leg reap (o-soto-gari):** seventeen black belts, measured with 47 markers ([2025](https://pubmed.ncbi.nlm.nih.gov/39866562/)): the faster the trunk and head tip forward while the leg is at its highest, the faster the sweep. This can check our drawn one.
- **Foot sweep:** the leg swings like a pendulum and meets the foot as it takes or leaves the weight ([Sacripanti](https://arxiv.org/abs/1907.01220)). So it must be a matter of *timing*, not strength. Not built yet.
- **Arm bar:** the elbow is stretched past straight; what goes first is the inner side of the elbow ([Almeida 2017](https://pubmed.ncbi.nlm.nih.gov/29081707/)).
- **Wrist locks:** a forearm can twist back with about 13 to 16 Nm ([O'Sullivan 2002](https://pubmed.ncbi.nlm.nih.gov/12121684/)). Two hands on the edge of somebody's hand are stronger than that, so it works by leverage and not by size. The anatomy of the aikido locks was studied one by one: [nikyo](https://pubmed.ncbi.nlm.nih.gov/8284142/), [sankyo](https://pubmed.ncbi.nlm.nih.gov/7936964/), [yonkyo](https://pubmed.ncbi.nlm.nih.gov/2087358/), [gokyo](https://pubmed.ncbi.nlm.nih.gov/8823894/). A brain surgeon who trains sorted all standing arm locks of Daito-ryu, Shorinji Kempo and aikido into 19 patterns by which way each joint is turned ([Enatsu 2022](https://www.jstage.jst.go.jp/article/budo/54/2/54_2113/_article/-char/en), in Japanese, read by us). These are recipes we can build from:

  | Lock | Wrist | Forearm | Elbow | Shoulder |
  |---|---|---|---|---|
  | Shihonage (four directions) | bent to the palm | turned out | bent | out to the side, turned out, raised |
  | Nikyo (at the chest) | bent to the palm | turned in | bent | out to the side, turned in |
  | Sankyo | bent back | turned in | bent | out to the side, turned in |

  The wrist has least room bending back and to the thumb side, so a lock can work there on the wrist alone. Not built yet: it needs two bodies that fit.
- **Chokes:** about 9 seconds from fully closed to unconscious, in 81 real MMA chokes, with no clear difference between kinds ([Stellpflug 2020](https://econpapers.repec.org/RePEc:taf:rpanxx:v:20:y:2020:i:4:p:720-728)). Ours last 2 seconds and end in giving up: a fight in the game is shorter than a real one, on purpose.

## How far joints go, and how a shoulder moves

- **Joint ranges of 20 to 44 year old men:** hip bends about 130 degrees and goes back 17, knee 138, arm lifts forward 169 ([Soucie and others 2011, table of the CDC](https://archive.cdc.gov/www_cdc_gov/ncbddd/jointrom/index.html)). For looking twice at a pose; fighters can be more supple.
- **The shoulder is not a ball on the trunk.** Measured with pins in the bones: when the arm goes up, the collar bone rises about 6 degrees and swings back 16, and of every 3 degrees the blade gives about 1 (2.4 to 1 forwards, 2.1 to 1 sideways) ([Ludewig and others 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2657311/)). A body whose arm turns alone looks torn off at the shoulder.
- **Not found free:** girths of trained fighters part by part (chest, thigh, neck). The men's build in the film is ours, by eye.

## Measured by us on recordings

Kyokushin, adults only, out of the open set (CC0). The ring uses the times, not yet the distances.

Measured on 8 adults (`measure/kyokushin-speed.py`), first movement to furthest point: punch .40 s, front kick .50, low round kick .46, high round kick .53, spinning back kick .40; and back until ready again: .55, .52, .58, .68, .87 s (348 blows; in the ring since 28 December, `TIMES` in `measure.py`, scaled to our cross); top speed of wrist or ankle 6.7, 7.2, 8.6, 8.3, 8.1 m/s.

Distance, 6 adults, 142 blows against another adult (`measure/kyokushin-distance.py`), hips to hips, metres on legs of .80:

| | Gap when ready | Gap when it lands | Attacker goes in | Defender goes back | Gap 1 s later |
|---|---|---|---|---|---|
| Punch | 1.04 | .91 | .32 | .13 | 1.04 |
| Front kick | 1.26 | 1.12 | .41 | .28 | 1.16 |
| Low round kick | 1.21 | .97 | .30 | .08 | 1.17 |
| High round kick | 1.28 | .97 | .34 | .03 | 1.27 |
| Spinning back kick | 1.23 | .88 | .42 | .03 | 1.16 |

This is practice with a partner, not a fight. **The ring does not use these yet**: they go in with the next training. The recordings of a style lie in [own/](own/), named after its stance; the drawing plays them before the shared ones.

## The condition

- **Tired:** in one study tired boxers lost only about 4% of their punch force, their weakest punches 10% ([2025](https://pubmed.ncbi.nlm.nih.gov/41463652/)). Twelve tired karate fighters answered 7 to 14% slower with fist and leg ([2023](https://pubmed.ncbi.nlm.nih.gov/36743962/)); seven tired taekwondo fighters kicked with less force but not measurably slower ([2017](https://pubmed.ncbi.nlm.nih.gov/27592682/)). In the ring up to 26 December a man without breath lost 40% of his force and no speed: wrong both ways. For the second training: 14% slower, 10% softer. How fast breath runs out and comes back is our own rule, nobody's number.
- **Drunk:** balance and reaction suffer first, strength hardly ([review](https://pubmed.ncbi.nlm.nih.gov/16822341/)). No study of drunk fighters was found. So our drunk should react later and sway, not hit softer.

## Not found

Measured movement of a headbutt, a wrist lock or a claw; the force of a wrist lock; the speed of a Muay Thai elbow or knee. The Hiroshima thesis on o-soto-gari was no longer at its address.

## Knocked down

Counted by us in 6,026 UFC fights of men since 2010 (`measure/ufc.py`): 2,805 knockdowns, .47 a fight, one for about 104 blows that land on the head. 995 of them, **.17 a fight, came in rounds that went on to the end**: the man got up again. Ours: .13 a bout over eleven pairs, both men together (`measure/knock.mjs`); the fall of a last blow is not in that number.

**What knocks down in the ring is OUR OWN** (`FELL`, `HURT`, `LIES` in `ring.py` and `fighter.js`): a clean blow at the head, hard in itself (limb, speed, whether it met him open), against a man who is hurt already. The damage may not be the measure: in it is the hidden number that keeps styles even, by which boxers would fall every other bout and karateka never. How long he lies (1.6 s and .4 to get up) is ours too; no source looked for.
