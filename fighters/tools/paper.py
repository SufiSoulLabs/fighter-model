"""Medical papers in full, with their tables, without a browser: python3 fighters/tools/paper.py find 'judo[ti] AND "time-motion"[tiab]'   or   paper.py PMC13438380 [word]
Prints the licence and every table; with a word, also each place in the text where it stands. PubMed Central answers machines here, while its web page and Europe PMC often do not."""
import sys, re, html, json, time, urllib.request, urllib.parse
E = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
def get(u):
    for w in (1, 4, 10, 0):
        try: return urllib.request.urlopen(urllib.request.Request(E + u, headers={'User-Agent': 'research'}), timeout=40).read().decode(errors='ignore')
        except Exception as e:
            if not w: raise
            time.sleep(w)
c = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s))).strip(); first = lambda p, t: c((re.search(p, t, re.S) or [''])[0])
if sys.argv[1] == 'find':
    I = json.loads(get('esearch.fcgi?db=pmc&retmode=json&retmax=30&term=' + urllib.parse.quote(sys.argv[2])))['esearchresult']; print(I['count'], 'papers')
    if I['idlist']: time.sleep(.4); [print('PMC' + k, v['pubdate'][:4], v['title'][:150]) for k, v in json.loads(get('esummary.fcgi?db=pmc&retmode=json&id=' + ','.join(I['idlist'])))['result'].items() if k != 'uids']
else:
    t = get('efetch.fcgi?db=pmc&id=' + sys.argv[1].upper().replace('PMC', '')); print(first(r'<article-title.*?</article-title>', t)); print('LICENCE', first(r'<license.*?</license>', t)[:200] or 'none named'); print('ABSTRACT', first(r'<abstract.*?</abstract>', t)[:1800])
    for b in re.findall(r'<table-wrap[ >].*?</table-wrap>', t, re.S):
        print('\nTABLE', first(r'<caption.*?</caption>', b)); [print(' | '.join(c(x) for x in re.findall(r'<t[dh][^>]*?(?:/>|>.*?</t[dh]>)', r, re.S))[:300]) for r in re.findall(r'<tr.*?</tr>', b, re.S)]
    if len(sys.argv) > 2: [print('\n..', m) for m in re.findall(r'.{0,250}' + re.escape(sys.argv[2]) + r'.{0,250}', c(t), re.I)[:12]]
