import json,math
def D(a,b):
    la=math.radians((a[0]+b[0])/2);return 6371000*math.hypot(math.radians(a[0]-b[0]),math.radians(a[1]-b[1])*math.cos(la))
P=[tuple(x) for x in json.load(open('line.json'))]
d=json.load(open('river.json'));V=[]
for e in d['elements']:
    if e['type']=='way' and e['tags']['name']=='Vantaanjoki':V.append([(p['lat'],p['lon']) for p in e['geometry']])
S={g[0]:g for g in V}
# join at confluence
c=P[-1];bi=min(((D(c,p),g[0],i) for g in V for i,p in enumerate(g)))
if P[-1][0]>60.23:
    g=S[bi[1]];print('confluence offset m',bi[0]);KJ=len(P)
    P+=g[bi[2]:]
    while P[-1] in S:P+=S[P[-1]][1:]
CUM=[0]
for a,b in zip(P,P[1:]):CUM.append(CUM[-1]+D(a,b))
def proj(q):
    b=(1e9,0,0)
    k=math.cos(math.radians(q[0]))
    for i,(a,c) in enumerate(zip(P,P[1:])):
        ax,ay=a[1]*k,a[0];cx,cy=c[1]*k,c[0];qx,qy=q[1]*k,q[0]
        l=(cx-ax)**2+(cy-ay)**2
        t=max(0,min(1,((qx-ax)*(cx-ax)+(qy-ay)*(cy-ay))/l)) if l else 0
        m=(a[0]+(c[0]-a[0])*t,a[1]+(c[1]-a[1])*t);dd=D(q,m)
        if dd<b[0]:
            s=(c[1]-a[1])*k*(q[0]-a[0])-(c[0]-a[0])*(q[1]-a[1])*k
            b=(dd,CUM[i]+D(a,m),'V' if s>0 else 'O')
    return b
