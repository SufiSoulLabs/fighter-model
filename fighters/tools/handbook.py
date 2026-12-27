"""Does the handbook hold together? python3 fighters/tools/handbook.py   Three things a newcomer trips over: a file no page names, a link to a file or heading that is not there, a tool named that does not exist.
Pages: every .md and the .txt pages of fighters/. repos.md is only a list of projects, its names do not count."""
import re, pathlib, subprocess, sys
top = pathlib.Path(__file__).resolve().parents[2]; files = [f for f in subprocess.run(['git', '-C', str(top), 'ls-files', '-co', '--exclude-standard'], capture_output=True, text=True).stdout.split('\n') if f and (top / f).exists()]
pages = [f for f in files if (f.endswith('.md') and not f.endswith('repos.md')) or f in ('fighters/mma.txt', 'fighters/ten.txt')]; text = {f: (top / f).read_text() for f in pages}; every = '\n'.join(text.values()); bad = 0
anchor = lambda h: re.sub(r'[^\w\- ]', '', re.sub(r'\[([^]]*)\]\([^)]*\)', r'\1', h).lower()).strip().replace(' ', '-')
def say(*x): global bad; bad += 1; print('BAD', *x)
known = {pathlib.Path(f).name for f in files}
for f in files:
    n = pathlib.Path(f).name
    if f not in pages and n not in every and not re.search(r'(^|/)(\.gitignore|README\.md|three.*|skin\d.*|man\d.*)$', f): say('no page names', f)
for f, t in text.items():
    for to in re.findall(r'\]\((?!https?:|mailto:)([^)\s]+)\)', t):
        path, _, head = to.partition('#'); p = (top / f).parent / path if path else top / f
        if not p.exists(): say(f, 'points to', to)
        elif head and p.suffix == '.md' and head not in [anchor(h) for h in re.findall(r'^#+ (.*)$', p.read_text(), re.M)]: say(f, 'points to a heading that is not there:', to)
    for n in re.findall(r'(?:tools|measure)/([\w-]+\.(?:py|mjs|cjs|sh))', t):
        if n not in known: say(f, 'names a tool that is not there:', n)
print('handbook: every file named, every link there' if not bad else f'{bad} to mend'); sys.exit(bad > 0)
