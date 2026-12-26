import sys,concurrent.futures as cf,os
from remotezip import RemoteZip
U='https://ndownloader.figshare.com/files/24601187'; ppl=sys.argv[1].split(','); z=RemoteZip(U,timeout=20); c=[x for x in z.infolist() if x.filename.split('/')[0] in ppl and x.filename.endswith('.c3d') and any(k in x.filename for k in sys.argv[2].split(',')) and not os.path.exists('kya/'+x.filename)]
print(len(c),round(sum(x.compress_size for x in c)/1e6),'MB')
def g(ws):
    y=RemoteZip(U,timeout=40); [y.extract(x,'kya') for x in ws]
with cf.ThreadPoolExecutor(6) as e: list(e.map(g,[c[i::6] for i in range(6)]))
