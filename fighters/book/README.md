# Book of fighting styles

272 real styles, 1,547 moves by name, each with what it is in plain words. Read it as a page: `index.html`. For a program: `book.json`, one style on a line.

| File | What |
|---|---|
| `1.txt` `2.txt` `3.txt` | the book itself, written by hand: `style\|place\|kind Name/other spelling: what it is;...` |
| `sources.txt` | the Wikipedia pages each style is checked against |
| `fetch.py OUTDIR` | gets those pages, forty in one request |
| `check.py OUTDIR -v` | is each name on a page of its style? Lists what is not. Writes `styles-book.json`, with the exact revision of each page |
| `page.py` | writes `book.json` and `index.html` from `page.html` |

**How sure is it?** 97% of the names stand on a page of their own style. 60 were read in their sentence: about 54 really said that the style uses the move, the rest were the word in another meaning. 41 are marked *not checked*: well known, name not found. The explanations are our own words from general knowledge, not read by anybody who practises the styles. About 50 styles have only two or three moves, because little is written about them.

**Left out:** nine styles with fewer than two moves we could check (among them musangwe, donga and Bajan stick-licking); archery and riding; characters such as `golem` or `coward`, which are in the model's list but are not styles.

## The movements

On the page, a move with an arrow can be watched: 90 movements, tied to 749 of the 1,547 moves in 213 styles. 38 show two people. 60 were recorded from real people, **28 throws, locks and chokes were drawn by hand** after named teachers, and the page says so each time.

| | Moves | What it means |
|---|---|---|
| own | 14 | done by a person who practises that style (Shotokan karate, tai chi, kyokushin) |
| same | 127 | the same move, by another fighter |
| drawn | 54 | the same move, drawn by hand after a teacher; the speed is a guess |
| built | 26 | nobody recorded it: a recorded body, moved by us the way [research](../science.md) measured it (headbutt, palm strike) |
| like | 414 | only an example: the book's entry is general, or the move is close |
| none | 912 | nothing to watch |

**Checked one by one on 26 December 2026:** all 480 examples were read against what the book says. 114 showed another movement and are out ([reject.txt](reject.txt), each with its reason; `match.py` keeps them out). 48 more had been called the same or drawn move and are now only examples (general joint locks, general low kicks, Thai shin kicks). Judged by us, not by anybody who trains.

**What is missing:** most throws and holds, most kinds of elbow, headbutts by a real person, weapons. Whether a hand is open was never recorded, so finger blows are only examples.

| File | What |
|---|---|
| `clips.txt` | the recorded movements: which recording, from where to where. Each was looked at |
| `match.txt` | the rules that tie a move to a recording, strict on purpose |
| `recordings.py WORK` | gets the recordings |
| `match.py WORK` | writes `clips.json` (the movements, 17 points) and `matched.json`. `-v` lists every match |

Then run `page.py`. Credit is due in any product: Open Motion Project by ACCAD, The Ohio State University (CC BY 3.0), G1 Moves by Experiential Technologies, karate by Mike Gassaway (CC BY 4.0), Harmony4D by Khirodkar, Song, Cao, Luo and Kitani (MIT; two people, 20 pictures a second, checked against how fast people fall), and Carnegie Mellon (mocap.cs.cmu.edu, NSF EIA-0196217; the raw recordings may not be resold).
