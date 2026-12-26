# python -I measure/karate-bouts.py FOLDER   Counts the point karate bouts of Robalino and others 2026 (doi.org/10.5281/zenodo.24506031, CC BY 4.0; FOLDER is the unpacked kumite-notation-reliability). One row for each counter; evaluador3 saw only 8 bouts and wrote down hardly any defences
import json,glob,os,sys,collections as C
D=sys.argv[1]
for ev in sorted(os.listdir(D+'/datos')):
    q=C.Counter();mins=0;dur=[];gap=[];ph=C.Counter();acts=C.Counter()
    for f in sorted(glob.glob(f'{D}/datos/{ev}/*.karlos')):
        d=json.load(open(f));fps=30 if any(k in f for k in('ID32','ID34')) else 29.97
        st=[(a['f_start'],a['f_end']) for a in d['annotations'] if a['category']=='REFEREE STOP']; u=set()
        for a,b in st: u|=set(range(max(a,d['fight_start']),min(b,d['fight_end'])))
        mins+=(d['fight_end']-d['fight_start']-len(u))/fps/60
        X=[a for a in d['annotations'] if a['category']=='ATTACK']
        for a in X:
            t=a['technique'];p='Tsuki' in t; q['n']+=1;q['hand']+=p;q['kiz']+=t=='Kizami Tsuki';q['gya']+=t=='Gyaku Tsuki'
            sp=a.get('sport_specific_data',{});ct=sp.get('contact');q['score']+=ct in('Score','Down');acts[sp.get('action_type')]+=1
            if not p:
                q['kick']+=1; q['sweep']+=t=='Ashi-barai'; q['front']+=t=='Mae Geri'; q['lead']+='Kizami' in t; q['hook']+='Ura' in t; q['side']+='Yoko' in t
                if t!='Ashi-barai': q['k'+a['level'][:6]]+=1
            else: q['p'+a['level'][:6]]+=1
        for a in d['annotations']:
            q[{'TACTICS':a['technique'],'DEFENSE':a['technique']}.get(a['category'],'-')+(a['level'] if a['technique']=='Feint' else '')]+=1
            if a['technique']=='Clinch': q['cl_s']+=(a['f_end']-a['f_start'])/fps
        for w in ('AKA','AO'):
            Y=sorted(a['f_start'] for a in d['annotations'] if a['athlete']==w and a['category'] in('ATTACK',)); F=sorted(a['f_end'] for a in d['annotations'] if a['athlete']==w and a['technique']=='Feint')
            for y in Y: ph['after feint<1s']+=any(0<=y-e<=fps for e in F); ph['all']+=1
    m=2*mins;g=lambda k:q[k]
    print(ev,'min',round(mins,1),'blows/min',round(g('n')/m,1),'hand%',round(100*g('hand')/g('n')),'lead straight/rear %punch',round(100*g('kiz')/g('hand')),round(100*g('gya')/g('hand')),'score%',round(100*g('score')/g('n'),1),'| feints/min',round((g('FeintLower Limb')+g('FeintUpper Limb'))/m,1),'legs%',round(100*g('FeintLower Limb')/(g('FeintLower Limb')+g('FeintUpper Limb'))),'| def/min',round((g('Hand Block')+g('Dodge'))/m,1),'block%',round(100*g('Hand Block')/(g('Hand Block')+g('Dodge'))),'clinch/min',round(g('Clinch')/m,2),'s each',round(g('cl_s')/max(1,g('Clinch')),1))
    print('   kicks: ',{k:round(100*g(k)/g('kick')) for k in('sweep','front','lead','hook','side','kJodan','kChudan')},'punch high/mid',g('pJodan'),g('pChudan'),dict(acts),'blow within 1s after own feint %',round(100*ph['after feint<1s']/ph['all']))
