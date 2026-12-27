# For Claude

- Read `fighters/START.md` first: what paid off, what cost most, recipes, tools, where to look. Then `fighters/PLAN.md`: mission, decisions, to-do list, every link. Keep both true the same day something changes.
- How to work (measure, change, prove, look, write down): `fighters/method.md`. Every recording, project, paper and site already seen: `fighters/sources.md`.
- **The test of the handbook** (the owner): a new agent, with nothing but it, can make the same thing or better. Whatever you had to find out, ask or guess goes in the same day. A tool that lies only on your machine does not exist.
- After every change: `bash fighters/tools/check.sh PYTHON`. Read every failing line. Its part `book` finds files the handbook does not name, dead links and stale counters: a new file gets its line in the handbook the same day. After changing any `.txt` or script that makes a file, and after every commit: `bash fighters/tools/rebuild.sh WORK PYTHON quick` (half a minute) must say `same` everywhere. After a training save `fighters/brain.npz` too, not only `model.json`.
- A test or measuring script used twice goes into `fighters/tools/` or `fighters/measure/` the same day: this machine gets wiped.
- `fighters/lessons.md` holds what was already paid to learn. When the owner corrects something, write the rule there the same day; rewrite the older rule, do not stack a new one under it.
- One fact, one place. What is done or mended leaves *Right now* in `PLAN.md`; what it taught goes to `fighters/lessons.md`, under its heading.
- Do not search again for what `fighters/sources.md`, `fighters/repos.md` or `fighters/science.md` already hold.
- Order: from inside to outside, hand to hand before weapons. Finish the list of moves, then train once.
- **Make nothing up.** Every stance, move and number has a source somebody can open. No source: leave the gap and say so. Search first (`fighters/lessons.md` says in what order).
- Say honestly what a move is: recorded, drawn, built from research, or only an example. Never call a built move recorded.
- Explain in plain, short words, pictures first.
- Free tools only, unless the owner agrees to a cost. This repository is public: nothing private goes in it. No recording without checked terms.
- For any page or screen, use the two references in [Vesper](https://github.com/SufiSoulLabs/vesper): `library/aesthetic/README.md` before building, `library/anti-slop/README.md` when it looks finished.
- The folders `fighters/`, `moves/` and `library/motion/` find each other by place. Do not move one alone.
