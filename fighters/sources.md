# Every source, in one place

Recordings, projects, papers, sites: what is in use, what was looked at and left, and why. **Look here before you search.** Put together on 27 December 2026 out of four pages. Numbers taken from papers are in [science.md](science.md), counts of real bouts in [fights.txt](fights.txt), stances in [stances.txt](stances.txt); the raw list of 389 projects, mostly judged by their description only, is [repos.md](repos.md). "Summary only" and "top of its page" mean just that.

| You need | Start with |
|---|---|
| a throw, a lock, a hold | GrappleMap: all 1,485 pieces are drawn, tagged and free |
| two people touching each other | Harmony4D |
| any other movement | awesome-animation-datasets, then *Recordings* |
| how somebody stands | a film from the side, public domain (DVIDS), and `measure/stance-film.py` |
| how often somebody does something | PubMed Central (`tools/paper.py`), then raw tables on Zenodo and figshare |
| how to train a fighter by playing itself | oice and its diary: the best teacher we found |
| a body | [how a body is built](https://github.com/SufiSoulLabs/vesper/tree/claude/friendly-goldberg-ca1cbl/library/anatomy), then MHR |
| a way into Unity, Unreal, Godot | *Into other games* |

## In use today

**Projects and sets that carry the model today:** [Harmony4D](https://huggingface.co/datasets/Jyun-Ting/Harmony4D), [GrappleMap](https://github.com/Eelis/GrappleMap), [G1 Moves](https://huggingface.co/datasets/exptech/g1-moves), [Carnegie Mellon](http://mocap.cs.cmu.edu), [ACCAD](https://accad.osu.edu/research/motion-lab/mocap-system-and-data), [Kyokushin](https://doi.org/10.6084/m9.figshare.12315629), [Karate Stances](https://doi.org/10.6084/m9.figshare.32288943). **Closest work by others:** oice and [Blade & Soul](https://arxiv.org/pdf/1904.03821). **Best list of recordings:** [awesome-animation-datasets](https://github.com/Shimingyi/awesome-animation-datasets).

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

## Recordings

Before one goes in: licence read **inside the files**, adults only, `measure/joints.py` and `measure/sides.mjs` run on it, a strip looked at.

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
| [AnimationGPT](https://github.com/fyyakaxyy/AnimationGPT) | 14,883 game fight moves | **No**, jittery, source unclear |
| InterHuman, Inter-X, LAFAN1, AMASS, Bandai Namco, BONES-SEED, MotionMillion, SFU, NUS, ReMoCap | | **No**: research only, or terms not found |

**Look here first for any other movement:** [awesome-animation-datasets](https://github.com/Shimingyi/awesome-animation-datasets), 45 sets measured, with licences and moving previews.

**What we learned from opening them:**

- **Karate Stances:** [Karate Stances Dataset](https://doi.org/10.6084/m9.figshare.32288943), Porto, CC0: 12 karateka (7 Shotokan, 5 Goju-ryu, 11 black belts), three stances and the reverse punch, 180 recordings. **Used** for stances and for the reverse punch of Shotokan and Goju-ryu (`own/zenkutsu.json`, `own/neko.json`). They hold the punch out for show, so our clip ends a tenth of a second after it arrives.
- **Kyokushin:** [Kyokushin](https://doi.org/10.6084/m9.figshare.12315629), CC0: 37 people, 1,411 recordings, punch, front kick, round kicks, spinning back kick, some against an opponent. One 9.9 GB zip, but single files can be taken out of it from afar (`remotezip`). **Used** for Kyokushin's stance, blows and defences (`own/kumite.json`). Many of the people are children: adults only, and look who the partner is (the names before the colon in the file). `HEDO` is not the middle of the head but 10 cm behind it: take the four head markers. The calmest moment of a recording is somebody waiting for his turn, not a stance: ask for feet apart and hands up as well. One karate athlete's file: 200 pictures a second, and beside the dots it holds the bones already worked out (Vicon names such as `LFEP`, `LFEA`).
- **Two people at once: [Harmony4D](https://huggingface.co/datasets/Jyun-Ting/Harmony4D)**, marked **MIT** on its page and in its repository; 24 people wrestling, sword fighting, in MMA and karate, 208 takes in the paper. Opened, drawn and looked right: grabs, ducking under, holds; the shin keeps its length within 1.5 to 2.5%. It is 350 GB of photos with a few MB of movement inside, so take only that: `moves/two.py`, 12 seconds for 741 pictures. Weak: 17 points per body, no hands or feet, no sword; the picture rate is not stated in what we read. Use its 3D points, not its SMPL files: that body model has terms of its own.
- **Left alone:** [mocapr](https://github.com/steenharsted/mocapr): 25 s of real capoeira by Archi Montanez in 3D. The package is GPL-3: **not used**, ask first. [KungfuAthleteBot](https://huggingface.co/datasets/LuluCao/KungfuAthleteBot), says Apache 2.0, but made from the video posts of a training hall, small children among them, nothing said about their consent: **not used**. [KungfuAthlete](https://github.com/NPCLEI/KungFuAthleteBot), 848 kung fu clips ([paper](https://arxiv.org/pdf/2602.13656)) worked out from athletes' training videos. Its own pages disagree (MIT on GitHub, Apache-2.0 on Hugging Face), and it was made with GVHMR and a body model that have terms of their own. Not for products until that is settled.
- [Capoeira movements](https://zenodo.org/records/23737930), CC BY 4.0: 199 ginga clips as flat points, camera side unknown, so no stance could be taken. A ginga clip lasts about 1.3 s.
- Krakow GDL karate library (cci.up.krakow.pl/gdl2), 2,886 files: gave no answer on 26 December, terms not seen.
- **Films into movement: only for stances and slow steps.** [InstantHMR](https://github.com/Naturalpad-studio/InstantHMR) turns a film into 3D bodies with feet and fingers and runs without a graphics card. **Only its `medium-commercial` files may go into a product** (SAM License: yes to products, no to military use); its other files may not. It is off by about 5 cm at each joint on average, by its makers' own test. Tried 26 December on two films: good for a slow move in full view, wrong for fast kicks, nothing of it is used ([START.md](START.md#recipes)). Films that may be used: see *Recordings*, above. Before a film counts: adults, terms read on its own page, no faces or names kept, and somebody looks at the result beside the film.

## What others learned about training fighters

- **[oice](https://github.com/thehon/oice-public)**, MIT, read with its [diary](https://github.com/thehon/oice-public/blob/HEAD/JOURNEY.md): one person's small network, trained like ours, that beats the 2021 fighting-AI champion in 87 to 91% of games. **Take from it:** (1) who it practises on matters most: a quarter itself, 37% its own past selves, more often those it loses to, 37% fixed opponents of other styles; (2) keep play random enough (entropy 0.02), lower froze it into one habit; (3) it sees late, but its *judge* in training sees the truth; (4) **the hard test: train a fresh attacker only to beat it.** Theirs won 400 of 400 against an agent that had passed everything; (5) good results did not repeat with another seed, so train more than one; (6) their agent could never hold its guard, because of how the buttons worked, not the training: check that every move can really be done.
- **[Pro-level AI for Blade & Soul](https://arxiv.org/pdf/1904.03821)**, NCSOFT, parts read. The nearest to what we make: a commercial fighting game, three styles by paying for different behaviour, trained against each other, 62% of matches won against professionals. **Take from it:** opponents come from a shared pool of recent and *older* selves of every style, not only the newest. Ours plays only its newest self.
- **[Regret matching over match-ups](https://arxiv.org/pdf/2401.12557)**, parts read: one brain for 13 characters. An average can look good while single pairs stay hopeless, so practise the bad pairs more. **Take from it:** choose training pairs by how uneven they are.
- **[pyribs](https://github.com/icaros-usc/pyribs)**, MIT, top of its page only: breeds many different good answers and not one best. For evolving styles without all of them turning into the same fighter. [Generational Adversarial MAP-Elites](https://arxiv.org/pdf/2505.06617) does it for two sides; summary only.
- [Sirlin on Fantasy Strike](https://sirlin.net/posts/game-balance-and-fantasy-strike), summary only: uneven pairs, 7 to 3 or 8 to 2, are normal in finished fighting games.
- **How finished games do it.** [Killer Instinct](https://www.gamedeveloper.com/programming/the-killer-groove-the-shadow-ai-of-killer-instinct): learns *your* style from three matches by finding the most alike moment, and sometimes picks a worse move on purpose so it stays hard to read. Street Fighter 6, summary only: its fighters get worse under pressure, like people. [Style numbers per player](https://arxiv.org/pdf/2502.14998), parts read: 47,864 chess players in one model, each a short row of numbers that can be mixed and pushed. Our card is the same idea, so mixing styles later is a known road.

| Source | What we take |
|---|---|
| [Street Fighter 6](https://automaton-media.com/en/news/street-fighter-6s-cpu-is-designed-to-feel-pressured-just-like-a-human-and-make-input-mistakes/), summary only | Fighters who make mistakes under pressure feel human |
| [FightLadder](https://arxiv.org/abs/2406.02081), summary only | A benchmark; a fresh attacker beats every method |
| [GA Character Balancer](https://github.com/M-Gimenes/Simulation), MIT; [game-balance-audit](https://github.com/chugligames/game-balance-audit), MIT; [Game Designer Studio](https://github.com/qiankuanggg-eng/game-designer-studio), MIT | Balancing by simulation; pages read, nothing taken yet |
| [Martial arts for VR sparring](https://arxiv.org/pdf/2611.23825) | Close to our idea in one style, with physics |
| [Boxing finals measured](https://pmc.ncbi.nlm.nih.gov/articles/PMC12197034); [88 studies of kicks](https://pmc.ncbi.nlm.nih.gov/articles/PMC10974023) | Real numbers for the cards |

## Into other games

| For | Tool |
|---|---|
| Other skeletons, in Blender | [BVH Motion Retargeter](https://github.com/BacteriaJun/BVH-Motion-Retargeter), MIT, to Mixamo and Unreal 5 |
| Reading BVH in Python | [bvh-python](https://github.com/20tab/bvh-python), MIT |
| Unreal | [NightSkyEngine](https://github.com/WistfulHopes/NightSkyEngine), MIT |
| Godot | [Sakuga Engine](https://github.com/NoisyChain/Sakuga-Engine), MIT; [Castagne](https://github.com/panthavma/castagne), own licence; [animation libraries](https://github.com/catprisbrey/Godot4-OpenAnimationLibraries), no licence; retargeting is built into Godot 4 |
| Choosing the best next pose | Motion matching: [Unity](https://github.com/JLPM22/MotionMatching), [Godot](https://github.com/GuilhermeGSousa/godot-motion-matching), [the original](https://github.com/orangeduck/Motion-Matching), all MIT |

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

## Searched already: do not repeat

- 48 GitHub searches gave 611 projects; about 30 were opened, the rest judged by their description. No other project offers many fighting styles from one model.
- **Asked the medical library first (26 December).** eutils.ncbi.nlm.nih.gov answers questions like `taekwondo[ti] AND "time-motion"[tiab]` and gives summaries. It has counts of real fights for boxing, kickboxing, taekwondo, point karate, judo, Brazilian jiu-jitsu and mixed martial arts; none for Kyokushin, Muay Thai, sanda, savate, sambo or sumo. Not searched: numbers inside full papers. Counted blow by blow and free to download: [K-1 kickboxing](https://doi.org/10.6084/m9.figshare.31828759). A sensor set of 21 people with knee strikes, [here](https://doi.org/10.6084/m9.figshare.32310366), has only wrists and ankles and names no licence: not used. Two hours of kickboxing with knees and elbows, recorded for [SLMP](https://arxiv.org/abs/2603.01294): promised, not out yet, look again.
- **Numbers for the cards:** studies count what fighters do in real matches. Women's world boxing finals 2023 ([study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12197034)): exchanges of punches last about 1 to 2.6 seconds on average, with pauses of about 2 to 7 between. So real boxing comes in short bursts. [88 studies of kicks](https://pmc.ncbi.nlm.nih.gov/articles/PMC10974023): summary and one table read. Not used in the cards yet. Read such papers through eutils.ncbi.nlm.nih.gov, which works here.
- **Searched 26 December, second round, for recordings:** 30 fighting words on Zenodo and figshare, plus the web. New: KickCap, the army's films, InstantHMR (all in *Recordings*, above). Nothing free for judo, wrestling, Muay Thai, silat, wushu, sambo, sumo, savate or krav maga as movement. Not usable: [EnjoyPoomsae](https://zenodo.org/records/18436583) (flat, no files), [TKD-Kick3](https://zenodo.org/records/19818315) (flat points of kicks from phones), [taekwondo sensors](https://doi.org/10.6084/m9.figshare.33061775) (five sensors, no body), TUAD-3D (real suit recordings of 16 forms, no place to download found), [MA-Pose](https://doi.org/10.6084/m9.figshare.30455879) (6 GB, no licence), an MMA picture set (non-commercial). SLMP's kickboxing: still nothing seen. For counts, none found yet for savate, sambo or sanda; pencak silat has some, on a page we cannot open, and they contradict each other. [Wrestlers at the whistle](https://zenodo.org/records/25145004), CC BY 4.0: 50 men, middle values hip 63, knee 135, ankle 100 degrees; no hands, so no stance yet.
- **Judo throws still missing: tai otoshi, harai goshi, de ashi barai, tomoe nage** (and a standing seoi nage; ours goes to the knees). Looked 26 December, do not repeat: all 1,485 GrappleMap pieces also by their judo tags, two web searches, the medical library. Nobody shares a recording. **Who has one:** Sieluzycki and others 2019 (PMC6364886) recorded a two-time world champion in 3D doing de ashi barai, osoto gari and ouchi gari; their open file holds only the errors of the students, so it must be asked for. Choi and Song 2023 (PMC10709631, seoi nage, 20 people): "available on reasonable request".
- **Looked in Japan's own library, J-STAGE, 26 December, do not repeat.** Sumo: the charge itself was measured only in student theses at Waseda (5018A022, 5019A002: the site answers 401, a login is needed), in Kuwamori 1985 (Budogaku Kenkyu 18-2, not found online) and by Tanaka at Nihon University (children, so not used). Judo: Nose 1981 measured how the weight lies in shizentai and jigotai (one man, even on both feet) but gives no widths; Deguchi 2014 has the seoi nage thrower's joint angles against three stances of the other one; Kubota 2014: a hard grip makes a judoka react later, 333 ms plus about 10 ms for each step of grip (46 black belts). Boxing: only hip turning (Iwamoto 2012). Kickboxing and Muay Thai: nothing.
- **Stances again in the medical library, now for the figures, 26 December:** papers on boxing, kickboxing, Muay Thai and judo with motion capture. No standing pose in any of them. Found by the way: elite boxers' slips, ducks and side steps move the middle of the body 23 (national) to 26 cm (international) at 1.1 to 1.3 m/s, 28 boxers, the three pooled (PMC13220430). Our recorded duck drops 22.5 cm, so it is a real size. The kickboxing set behind PMC13667236 (2TRAX3) is not public.
- **Read by the owner's leave, 26 December:** Muay Thai (32 bouts, every technique), judo (Olympic Games 2012, tries of eight throws), sumo (a whole tournament, 2131 bouts), freestyle and Greco-Roman (world championships 2025), Brazilian jiu-jitsu (47 submissions). Points and wins are not tries: for wrestling, sumo and jiu-jitsu the shares say what works, not how often it is tried. Still closed: [Bhumipol 2023](https://rua.ua.es/dspace/handle/10045/133626) on Muay Thai (needs a browser) and the 2017 judo championships (its site asks for proof that no robot reads: not passed by us).
