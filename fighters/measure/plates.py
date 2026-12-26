"""How much of their weight real karateka carry on the front foot, and how tall and heavy they are: python fighters/measure/plates.py FOLDER   Reads single files out of the big archives (needs remotezip). Karate Stances Dataset, Porto, CC0, doi.org/10.6084/m9.figshare.32288943. Second of five tries, seconds 1 to 2.5, before the punch. Plate 3 is the back foot, plate 4 the front one (their README, version 5)."""
import json, urllib.request
import zipfile,re,sys,io,pathlib,numpy as np
from concurrent.futures import ThreadPoolExecutor
from remotezip import RemoteZip
D=sys.argv[1];F={f['name']:f['download_url'] for f in json.load(urllib.request.urlopen('https://api.figshare.com/v2/articles/32288943'))['files']};pathlib.Path(D).mkdir(exist_ok=True);urllib.request.urlretrieve(F['KDS_Info.xlsx'],D+'/KDS_Info.xlsx');z=zipfile.ZipFile(D+'/KDS_Info.xlsx');seen={}
for r in re.findall(r'<row[^>]*>(.*?)</row>',z.read('xl/worksheets/sheet1.xml').decode(),re.S)[1:]:
    o=[(re.findall(r'<v>(.*?)</v>|<t[^>]*>([^<]*)</t>',b or '') or [('','')])[0] for a,b in re.findall(r'<c([^>]*?)(?:/>|>(.*?)</c>)',r,re.S)];o=[x or y for x,y in o];seen[o[1]]=[o[k] for k in(8,9,10,11,14,15)]
for k,v in seen.items():print(k,v)
for st in('Shotokan','Goju-Ryu'):
    for sx in 'MF':
        g=[(float(v[2]),float(v[3])) for v in seen.values() if v[5]==st and v[0]==sx]
        if g:print(st,sx,len(g),'height, weight',np.mean(g,0).round(1))
U=F['KDS_kinetic_timeseries.zip']
def one(j):
    s,b=j
    try:
        with RemoteZip(U) as r:a=np.genfromtxt(io.BytesIO(r.read(f'Kinetic Timeseries/{s}_{b}_T2_kinetics.csv')),delimiter=',',skip_header=1,usecols=(1,4,13))
        a=a[(a[:,0]>1)&(a[:,0]<2.5)];back,front=-np.nanmean(a[:,1]),-np.nanmean(a[:,2]);return s,b,front/(front+back),(front+back)/9.81
    except Exception as e:return s,b,None,str(e)[:60]
J=[(s,b) for s,v in seen.items() for b in((['ZEN'] if v[5]=='Shotokan' else []) or ['KOK'])]
R=list(ThreadPoolExecutor(4).map(one,J))
for s,b,f,k in R:print(s,b,f if f is None else round(f*100),'% on the front foot; plates say',k if f is None else round(k,1),'kg, scales',seen[s][3])
for b in('ZEN','KOK'):
    x=[f*100 for s,q,f,k in R if q==b and f is not None and abs(k-float(seen[s][3]))<5];print(b,len(x),'people, front',np.mean(x).round(),'%, from',min(x).__round__(),'to',max(x).__round__())
