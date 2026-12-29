"""Tekee suunnitelmat.html:n. Käyttö: python3 build.py [päiväkirjan tiedosto]"""
import json,math,re,sys
from pathlib import Path
sys.dont_write_bytecode=True
from suunnitelmat import S
from tarkat import T as TARKAT
T=Path(__file__).resolve().parent;J=T.parent.parent
MAA=json.loads((T/'maa.json').read_text('utf-8'))
def D(a,b):return 6371*math.hypot(math.radians(a[0]-b[0]),math.radians(a[1]-b[1])*math.cos(math.radians((a[0]+b[0])/2)))
etu=(J/'index.html').read_text('utf-8');out=[]
for k,nimi,vali in re.findall(r'<a class="k" href="([a-z-]+)\.html">([^<]+)</a><br>([^<]+)<br>',etu):
    A=json.loads(re.search(r'^const A=(.*);$',(J/f'{k}.html').read_text('utf-8'),re.M).group(1));s=S[k]
    P=[];km=0
    for g in A['segs']:
        for p in g['g']:
            if P and p==P[-1][:2]:continue
            if P:km+=D(P[-1],p)
            P.append([p[0],p[1],km])
    # harva viiva: [lat, lon, km]
    H=[P[0]]
    for p in P:
        if p[2]-H[-1][2]>=max(.25,km/260):H.append(p)
    H.append(P[-1]);d=[]
    for a,an,b,bn,yo in s['paivat']:
        assert 0<=a<b<=km+.1,(k,a,b,km)
        R=[r for r in A['rap'] if a<r['km']<b-.02]
        c=sum(r['l']=='carry' for r in R);h=sum(r['l']=='hard' for r in R);m=b-a
        d.append(dict(a=a,an=an,b=b,bn=bn,yo=yo,km=round(m),t=[max(1,round(m/4+.5*c)),math.ceil(m/3+1*c+.25*h)],kanna=[[r['n'],r['km'],r['s']] for r in R if r['l']=='carry'],vaikea=[[r['n'],r['km'],r['s']] for r in R if r['l']=='hard']))
    for r in A['rap']:
        for x in d:
            if r['l']=='carry' and r['a']+.05<x['b']<r['km']:print('HUOM loppu maihinnousun jälkeen',k,r['n'],r['a'],x['b'])
    out.append(dict(k=k,n=nimi,v=vali,s=s['sopii'],y=s['ydin'],d=d,kulku=s['kulku'],av=s['avoin'],maa=MAA[k],tk=TARKAT.get(k),vesi=A['vesi'][0][1],hki=round(D((60.17,24.94),next(p for p in P if p[2]>=d[0]['a']))/10)*10,g=[[round(x,4),round(y,4),round(z,1)] for x,y,z in H],rap=[[r['km'],r['l'][0]] for r in A['rap'] if r['l']!='ok']))
assert len(out)==len(S)
t=(T/'pohja.html').read_text('utf-8');data=json.dumps(out,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
def tee(p,muistio):
    x=t.replace('/*DATA*/',data)
    x=x.replace('/*MUISTIOKOODI*/',(T/'muistio.js').read_text('utf-8') if muistio else '')
    if muistio:x=re.sub(r'<!--JULKINEN-->.*?<!--/-->','',x,flags=re.S)
    else:x=re.sub(r'<!--MUISTIO-->.*?<!--/-->','',x,flags=re.S)
    Path(p).write_text(re.sub(r'<!--(JULKINEN|MUISTIO|/)-->','',x),'utf-8')
tee(J/'suunnitelmat.html',False)
if len(sys.argv)>1:tee(sys.argv[1],True)
for o in out:print(o['k'],o['s'],o['hki'],'km Hki',[(x['km'],x['t'],len(x['kanna']),len(x['vaikea'])) for x in o['d']])
