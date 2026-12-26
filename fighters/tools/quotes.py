"""Do the words in traits.txt really stand on the page named there? python fighters/tools/quotes.py PAGES   (the folder book/fetch.py wrote). Prints the ones that do not."""
import json, pathlib, re, sys
h = pathlib.Path(__file__).parent.parent; W = json.loads((pathlib.Path(sys.argv[1]) / 'pages.json').read_text()); W = {d['title']: d for d in W.values()} | W
def clean(t):
    t = re.sub(r'<ref[^>/]*/>|<ref.*?</ref>|<!--.*?-->', '', t, flags=re.S)
    for _ in range(4): t = re.sub(r'\{\{[^{}]*\}\}', '', t)
    return re.sub(r'\s+', ' ', re.sub(r"'''?|<[^>]+>", '', re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', t))).lower()
R = [[x.strip() for x in l.split('|')] for l in (h / 'traits.txt').read_text().splitlines() if l and l[0] != '#']; T = {}; bad = 0
for s, t, p, q in R:
    if p not in T: T[p] = clean(W.get(p, {}).get('text', ''))
    if q.lower() not in T[p]: bad += 1; print('NOT THERE:', s, '|', t, '|', p, '|', q)
print(len(R), 'traits of', len({r[0] for r in R}), 'styles,', bad, 'without their words')
