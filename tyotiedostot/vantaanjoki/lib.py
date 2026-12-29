import json,math
def D(a,b):
    la=math.radians((a[0]+b[0])/2);return 6371000*math.hypot(math.radians(a[0]-b[0]),math.radians(a[1]-b[1])*math.cos(la))
P=[tuple(x) for x in json.load(open('line.json'))]
CUM=[0]
for a,b in zip(P,P[1:]):CUM.append(CUM[-1]+D(a,b))
def proj(q):
    b=(1e9,0,0);k=math.cos(math.radians(q[0]))
    for i,(a,c) in enumerate(zip(P,P[1:])):
        ax,ay=a[1]*k,a[0];cx,cy=c[1]*k,c[0];qx,qy=q[1]*k,q[0];l=(cx-ax)**2+(cy-ay)**2
        t=max(0,min(1,((qx-ax)*(cx-ax)+(qy-ay)*(cy-ay))/l)) if l else 0
        m=(a[0]+(c[0]-a[0])*t,a[1]+(c[1]-a[1])*t);d=D(q,m)
        if d<b[0]:b=(d,CUM[i]+D(a,m),'V' if (c[1]-a[1])*k*(q[0]-a[0])-(c[0]-a[0])*(q[1]-a[1])*k>0 else 'O')
    return b
def at(km):
    m=km*1000
    for i in range(len(CUM)-1):
        if CUM[i+1]>=m:
            t=(m-CUM[i])/((CUM[i+1]-CUM[i]) or 1);a,b=P[i],P[i+1]
            return i,(round(a[0]+(b[0]-a[0])*t,6),round(a[1]+(b[1]-a[1])*t,6))
    return len(P)-1,P[-1]
def ctr(e):
    if 'lat' in e:return e['lat'],e['lon']
    b=e['bounds'];return (b['minlat']+b['maxlat'])/2,(b['minlon']+b['maxlon'])/2
