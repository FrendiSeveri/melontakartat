"""Tekee päiväkirjan taustakartan (tausta.js): maakunnat, järvet ja kaupungit. Käyttö: python3 tausta.py <kansio, jossa mk1.json, jr.json, jr2.json, jw.json ja paikat.json>
Maakunnat: Tilastokeskus (CC BY 4.0). Järvet ja paikat: OpenStreetMapin tekijät (ODbL)."""
import json,math,sys
from pathlib import Path
D=Path(sys.argv[1]);K=.485
def simp(P,t):
    keep={0,len(P)-1};st=[(0,len(P)-1)]
    while st:
        a,b=st.pop();x0,y0=P[a];x1,y1=P[b];dx,dy=x1-x0,y1-y0;L=dx*dx+dy*dy;m=0;j=None
        for i in range(a+1,b):
            x,y=P[i];u=max(0,min(1,((x-x0)*dx+(y-y0)*dy)/L)) if L else 0;d=math.hypot(x-x0-u*dx,y-y0-u*dy)
            if d>m:m,j=d,i
        if m>t:keep.add(j);st+=[(a,j),(j,b)]
    return [P[i] for i in sorted(keep)]
def rengas(G,t):# G=[(lat,lon)] -> yksinkertaistettu, metreinä
    P=[(o*111320*K,a*111320) for a,o in G]
    if len(P)<4:return None
    i=max(range(len(P)),key=lambda i:math.dist(P[0],P[i]));Q=simp(P[:i+1],t)[:-1]+simp(P[i:],t)
    return [[round(y/111320,4),round(x/111320/K,4)] for x,y in Q] if len(Q)>3 else None
def ala(G):
    P=[(o*111.32*K,a*111.32) for a,o in G];return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,P[1:]+P[:1])))/2
maa=[]
for f in json.load(open(D/'mk1.json'))['features']:
    g=f['geometry'];M=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for poly in M:
        G=[(p[1],p[0]) for p in poly[0]]
        if max(p[0] for p in G)<59.5 or min(p[0] for p in G)>62.8 or max(p[1] for p in G)<20.8 or min(p[1] for p in G)>29.2 or ala(G)<.8:continue
        q=rengas(G,180)
        if q:maa.append(q)
jarvi=[]
E={(e['type'],e['id']):e for f in('jr','jr2','jw') for e in json.load(open(D/f'{f}.json'))['elements']}
osat={m['ref'] for e in E.values() if e['type']=='relation' for m in e['members'] if m['type']=='way'}
for e in E.values():
    if e['type']=='way':
        if e['id'] in osat:continue
        e['members']=[dict(type='way',role='outer',geometry=e['geometry'])]
    for rooli in('outer','inner'):
        S=[[(p['lat'],p['lon']) for p in m['geometry']] for m in e['members'] if m['type']=='way' and m.get('role')==rooli and m.get('geometry')];R=[]
        while S:
            c=S.pop()
            while c[0]!=c[-1]:
                for i,s in enumerate(S):
                    if s[0]==c[-1]:c=c+S.pop(i)[1:];break
                    if s[-1]==c[-1]:c=c+S.pop(i)[::-1][1:];break
                else:break
            R.append(c)
        if rooli=='outer':ulko=[q for c in R if ala(c)>.7 and (q:=rengas(c,95))]
        else:sis=[q for c in R if ala(c)>.4 and (q:=rengas(c,95))]
    if ulko:jarvi.append(ulko+sis)
P=[]
for e in json.load(open(D/'paikat.json'))['elements']:
    t=e['tags'];n=t.get('name:fi') or t['name']
    v=int(''.join(c for c in t.get('population','0') if c.isdigit()) or 0)
    if 59.7<e['lat']<62.6 and (v>1500 or t['place']=='city'):P.append([n,round(e['lat'],3),round(e['lon'],3),v])
P.sort(key=lambda p:-p[3])
o='const TAUSTA='+json.dumps(dict(maa=maa,jarvi=jarvi,paikat=P),ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+';\n'
(Path(__file__).parent/'tausta.js').write_text(o,'utf-8');print(len(o),len(maa),len(jarvi),len(P),[p[0] for p in P[:25]])
