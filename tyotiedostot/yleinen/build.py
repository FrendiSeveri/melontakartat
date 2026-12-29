"""Tekee yhden kartan reitit.py-tiedoston tiedoista. Käyttö: python3 build.py <reitti>"""
import sys,json,html,math
from pathlib import Path
from reitit import K
k=sys.argv[1];c=K[k];T=Path(__file__).resolve().parent;JUURI=T.parent.parent
lue=lambda n:json.loads((T/f'{k}_{n}.json').read_text('utf-8'))
def D(a,b):
    la=math.radians((a[0]+b[0])/2);return 6371000*math.hypot(math.radians(a[0]-b[0]),math.radians(a[1]-b[1])*math.cos(la))
P=lue('linja');C=[0]
for a,b in zip(P,P[1:]):C.append(C[-1]+D(a,b))
END=C[-1]/1000;A0=c['a']
def at(km):
    m=max(0,min(km*1000,C[-1]))
    i=next(i for i in range(1,len(C)) if C[i]>=m or i==len(C)-1);t=(m-C[i-1])/((C[i]-C[i-1]) or 1);a,b=P[i-1],P[i]
    return i,[round(a[z]+(b[z]-a[z])*t,6) for z in(0,1)]
def seg(a,b):
    i,p=at(a);j,q=at(b);return[p]+P[i:j]+[q]
# Kilometrit reitit.py:ssä ovat koko joen kilometrejä; kartalla lasketaan reitin alusta.
r2=lambda x:round(x-A0,3)
rap=[]
for n,km,l,t,a,b,s in c['rap']:
    assert l in('carry','hard','ok') and a<b and a<=km<=b+.05,(k,n)
    rap.append(dict(n=n,km=round(r2(km),2),l=l,t=t,p=at(r2(km))[1],a=max(0,r2(a)),b=min(r2(b),round(END,3)+.05),s=s))
assert all(x['b']<=y['a']+.002 for x,y in zip(rap,rap[1:])),(k,'kosket päällekkäin')
def cat(t):
    if t.get('railway')=='station':return'juna','Juna-asema',900
    if t.get('waterway')=='access_point' or t.get('canoe')=='put_in':return'ranta','Rantautumispaikka',400
    if t.get('leisure')=='slipway' and t.get('access') not in('private','no','customers'):return'ranta','Veneluiska',300
    if t.get('shelter_type') in('lean_to','basic_hut','picnic_shelter','weather_shelter') and t.get('access')!='private':return'tauko','Laavu tai katos',800
    if t.get('leisure')=='firepit' and t.get('access')!='private':return'tauko','Tulipaikka',800
    if t.get('tourism') in('camp_site','camp_pitch','picnic_site','wilderness_hut') and t.get('access')!='private':return'tauko',{'camp_site':'Leirintäalue','camp_pitch':'Telttapaikka','picnic_site':'Taukopaikka','wilderness_hut':'Autiotupa'}[t['tourism']],800
    if (t.get('natural')=='beach' or t.get('leisure') in('bathing_place','swimming_area')) and t.get('access')!='private':return'uinti','Uimapaikka',800
    m={'cafe':'Kahvila','restaurant':'Ravintola','fast_food':'Pikaruoka','toilets':'WC','drinking_water':'Juomavesi','pharmacy':'Apteekki','fuel':'Huoltoasema'}
    if t.get('amenity') in m:return'palvelu',m[t['amenity']],800
    if t.get('tourism') in('hotel','hostel','guest_house','chalet'):return'palvelu','Majoitus',800
    if t.get('shop') in('supermarket','convenience','kiosk'):return'palvelu','Ruokakauppa',800
    if t.get('tourism') in('museum','attraction','viewpoint') or t.get('leisure')=='bird_hide':return'nahta','Museo' if t.get('tourism')=='museum' else 'Nähtävyys',800
pois=[];bridges=[]
for n,km,t in c['ranta']:pois.append(dict(c='ranta',y='Rantautumispaikka',n=n,p=at(r2(km))[1],d=0,km=round(r2(km),1),t=t+('' if 'suuntaa antava' in t else ' Paikka on suuntaa antava.')))
for n,km,t in c['yo']:pois.append(dict(c='tauko',y='Yöpaikka' if 'laavu' not in n.lower() else 'Laavu',n=n,p=at(r2(km))[1],d=0,km=round(r2(km),1),t=t+('' if 'suuntaa antava' in t else ' Paikka on suuntaa antava.')))
for e in sorted(lue('kohteet'),key=lambda e:('name' not in e['t'],e['d'])):
    t,q=e['t'],e['p']
    if t.get('highway'):
        if e['d']<30 and not any(abs(b['km']-e['km'])<.12 for b in bridges):bridges.append(dict(n=t.get('name','Silta'),km=round(e['km'],1),p=at(e['km'])[1]))
        continue
    x=cat(t)
    if not x or e['d']>x[2] or any(o['c']==x[0] and D(o['p'],q)<30 for o in pois):continue
    o=dict(c=x[0],y=x[1],n=t.get('name',''),p=q,d=e['d'],km=round(e['km'],1))
    if t.get('opening_hours'):o['h']=t['opening_hours']
    if o['c']=='ranta':o['s']='vasen ranta' if e['s']=='V' else 'oikea ranta'
    pois.append(o)
VARI=['#22e0ff','#ffe81f','#ff7ad9','#ff9d2e','#b6ff5c']
assert c['osat'][0][1]==A0 and all(x[2]==y[1] for x,y in zip(c['osat'],c['osat'][1:]))
segs=[dict(t=n,c=VARI[i%5],g=seg(r2(a),END if i==len(c['osat'])-1 else r2(b))) for i,(n,a,b) in enumerate(c['osat'])]
carry=[seg(r['a'],min(r['b'],END)) for r in rap if r['l']=='carry']
port=lue('polut')
data=dict(vesi=[[n,f'https://wwwi2.ymparisto.fi/i2/{u}/wqfi.html'] for n,u in c['vesi']],port=port,carry=carry,rap=rap,pois=pois,areas=[],bridges=sorted(bridges,key=lambda b:b['km']),segs=segs,kms=[[n,at(n)[1]] for n in range(5,int(END)+1,5)],total=round(END,1))
e=html.escape
g=f'<?xml version="1.0" encoding="UTF-8"?>\n<gpx version="1.1" creator="Melontakartat" xmlns="http://www.topografix.com/GPX/1/1">\n'
for r in rap:g+=f'<wpt lat="{r["p"][0]}" lon="{r["p"][1]}"><name>{e(r["n"])}</name><desc>{e(r["t"])}</desc></wpt>\n'
for o in pois:
    if o['c'] in('ranta','tauko','juna'):g+=f'<wpt lat="{o["p"][0]}" lon="{o["p"][1]}"><name>{e(o["n"] or o["y"])}</name><desc>{e(o.get("t",""))}</desc></wpt>\n'
for n,G in [(f'Ohituspolku {i}',q) for i,q in enumerate(port,1)]+[(s['t'],s['g']) for s in segs]:
    g+=f'<trk><name>{e(n)}</name><trkseg>'+''.join(f'<trkpt lat="{a}" lon="{b}"/>' for a,b in G)+'</trkseg></trk>\n'
(JUURI/f'{k}.gpx').write_text(g+'</gpx>\n','utf-8')
t=(T.parent/'pohja.html').read_text('utf-8')
def rp(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
TASO={'opas':'Kosket ja maihinnousut ovat melontaoppaasta. Niitä ei ole tarkistettu paikan päällä.',
 'osin':'<b>Koskitiedot ovat osin puutteellisia.</b> Ne on koottu useasta lähteestä, eikä kaikille paikoille löytynyt kuvausta tai kantopuolta.',
 'linja':'<b>Tästä reitistä on vähän tietoa.</b> Kartalla on reitti ja OpenStreetMapista löytyneet padot. Muitakin esteitä voi olla.'}[c['taso']]
rp('Keravanjoen melontakartta',c['gen']+' melontakartta');rp('<h1>Keravanjoki</h1>',f"<h1>{c['nimi']}</h1>")
rp('Ridasjärven lähtörannalta Vanhankaupunginlahdelle on kartan mukaan <b id="tot"></b>.',f"{c['vali']}, <b id=\"tot\"></b>.</p><p>{c['intro']}</p><p>{TASO}{' '+c['lisa'] if c.get('lisa') else ''}</p><p>"+('Punainen kohta on kannettava ohi, tai siinä pitää olla jo rannassa. ' if carry else '')+('Vaaleanpunainen katkoviiva on kosken ohituspolku. ' if port else '')+'Järvillä viiva on suuntaa antava: melo rantoja pitkin, jos tuulee. Suojelualueet eivät näy tällä kartalla.')
rp('Koskitiedot: VHVSY, Virkisty Keravanjoella 2025.',c['lahde'])
rp("A.kms.forEach(","A.carry.forEach(g=>L.polyline(g,{color:'#ff3d3d',weight:6}).bindPopup('<b>Kanna ohi</b>').addTo(G.river));\nA.port.forEach(g=>L.polyline(g,{color:'#ff2fd0',weight:4,dashArray:'7 6'}).bindPopup('<b>Kosken ohituspolku</b><br>OpenStreetMapista. Tarkista kulku paikan päällä.').addTo(G.river));\nA.kms.forEach(")
rp("Math.round(s.k)+' km'","(s.k<2?Math.round(s.k*20)*50+' m':Math.round(s.k)+' km')")
rp(",'Suojelualueet':G.areas","")
rp("t:'Kartalla ei ole koskia tästä alavirtaan.'","t:'Kartalla ei ole koskia tästä alavirtaan. Katso silti itse.'")
if not rap:
    rp("h:'Ei enää koskia',t:'Kartalla ei ole koskia tästä alavirtaan. Katso silti itse.'","h:'Koskista ei ole tietoa',t:'Lähteissä ei mainita koskia. Katso kapeat kohdat itse.'")
    rp('<div id="raps"></div>','<div id="raps"></div><p>Lähteissä ei mainita koskia eikä patoja tällä reitillä.</p>')
rp('/*DATA*/',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
rp('<meta name="viewport"','<meta name="robots" content="noindex"><meta name="viewport"')
(JUURI/f'{k}.html').write_text(t,'utf-8')
from collections import Counter
print(k,round(END,1),'km','kosket',len(rap),'polut',len(port),dict(Counter(o['c'] for o in pois)),'sillat',len(bridges))
