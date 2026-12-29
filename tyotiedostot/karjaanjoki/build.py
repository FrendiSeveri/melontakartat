import json,html,collections
from lib import *
# Karjaanjoki eli Vanjoki, Karkkilan Pyhäjärvi-Hiidenvesi. Lähteet: README.md.
AR=" (Ranta ja paikka katsottu kartasta ja satelliittikuvasta, ei paikan päällä.)"
RAP=[("Kivistönkoski ja pato",0.34,"carry","Pato ja jyrkkä koski ruukin alueella, pudotus 7,7 m. Ruukin alueella ei melojan mukaan pääse kunnolla maihin, joten nouse maihin jo joen alussa oikealle, ennen Turuntien siltaa."+AR),
("Karkkilankoski",0.45,"carry","Koski ruukin tehtaiden välissä, pudotus noin 4 m. Kanna samalla kertaa Kivistönkosken kanssa. Kapeat rannat ja vähällä vedellä pelkkää kivikkoa."),
("Myllykoski",1.07,"carry","ÄLÄ LASKE: kolmen metrin putous kalliokynnykseltä. Nouse maihin vasemmalle heti Pusulantien sillan jälkeen. Kanto polkua pitkin kosken alla olevalle suvannolle."+AR),
("Massakoski (Nahkionkoski), pato ja vanha voimalaitos",2.24,"carry","HENGENVAARALLINEN: pato ja 9,5 m pudotus. Nouse maihin vasemmalle hyvissä ajoin ennen patoa. Ulkoilureitti jatkuu vasemmalla rannalla Pitkälänkoskelle. Hyvää vesillelaskupaikkaa ei padon alla ole, joten helpointa on kantaa laavulle asti, noin 1,5 km."+AR),
("Pitkälänkoski",3.53,"hard","Noin 400 m kivikkoinen koski, pudotus 3,7 m. Vähällä vedellä pohja ottaa kiinni. Polku kulkee vasemmalla rannalla koko matkan. Laavun vieressä on pieni tyyni poukama, josta on helppo lähteä vesille."),
("Maijalankoski",5.0,"hard","Noin puoli kilometriä loivaa koskea ja virtapaikkoja jyrkkien rantojen välissä. Laavu on oikealla rannalla. Joessa on kaatuneita puita, ja kosken jälkeen on ollut puusuma, joka on kierrettävä maitse. Katso laavulta alavirtaan ennen kuin jatkat."),
("Päivölänkoski",13.23,"hard","Lyhyt virtapaikka Vanjärventien sillan kohdalla. Melojat ovat päässeet tästä läpi, mutta tarkkaa kuvausta ei löytynyt. Katso sillan alus ennen laskua."),
("Vanjärven pohjakynnys",18.86,"hard","Kivikynnys joessa heti Vanjärven jälkeen. Runsaalla vedellä tästä on päästy yli. Vähällä vedellä meloja joutui nousemaan maihin ja kantamaan. Oikealla rannalla on peltotie."+AR),
("Kittiskoski",25.2,"hard","Matala ja kivikkoinen koski, pudotus 0,6 m. Saari jakaa joen kahteen uomaan. Syksyllä 2021 oikean uoman tukki kaatunut puu. Hiidenvesi on noin 450 m päässä.")]
# Sijaintinäyttö, yksi rivi jokaista RAP-koskea kohti samassa järjestyksessä:
# (km jossa viimeistään maihin tai kosken alku, km jossa koski loppuu, lyhyt ohje)
NAYTTO=[
(0.1, 0.365, 'Nouse maihin oikealle ennen Turuntien siltaa'),
(0.366, 0.65, 'Älä laske. Kanna ruukin alueen ohi'),
(0.95, 1.17, 'Nouse maihin vasemmalle heti sillan jälkeen'),
(2.1, 2.45, 'Nouse maihin vasemmalle hyvissä ajoin ennen patoa'),
(3.25, 3.85, 'Tarkista rannalta. Polku vasemmalla'),
(4.9, 5.5, 'Tarkista kaatuneet puut. Laavu oikealla'),
(13.12, 13.34, 'Katso sillan alus ennen laskua'),
(18.75, 18.9, 'Kivikynnys. Vähällä vedellä nouse maihin'),
(25.1, 25.35, 'Matala ja kivinen. Katso kumpi uoma on auki')]
rap=[dict(n=n,km=k,l=l,t=t,p=at(k)[1]) for n,k,l,t in RAP]
assert len(NAYTTO)==len(rap),"NAYTTO ja RAP eripituiset"
for r_,(a_,b_,s_) in zip(rap,NAYTTO):
    assert a_<b_ and a_<=r_["km"]<=b_+.05,(r_["n"],a_,b_)
    r_.update(a=a_,b=b_,s=s_)
assert all(x["b"]<=y["a"]+.001 for x,y in zip(rap,rap[1:])),"kosket päällekkäin"
JU=set()
els=list({(e['type'],e['id']):e for f in('poi.json',) for e in json.load(open(f))['elements']}.values());PORT=[];els.sort(key=lambda e:'shelter_type' not in e.get('tags',{}));pois=[];areas=[];bridges=[]
def cat(t):
    if t.get('railway')=='station' and t.get('station') not in('light_rail','subway') and not t.get('light_rail') and not t.get('subway') and t.get('name') in JU:return 'juna','Juna-asema',9999
    if t.get('waterway')=='access_point' or t.get('canoe')=='put_in' or t.get('leisure')=='slipway':return 'ranta','Rantautumispaikka',400
    if t.get('shelter_type') in('lean_to','basic_hut','picnic_shelter'):return 'tauko','Laavu tai kota',800
    if t.get('leisure')=='firepit':return 'tauko','Tulipaikka',800
    if t.get('tourism') in('camp_site','picnic_site'):return 'tauko','Leirintä- tai taukopaikka',800
    if t.get('natural')=='beach' or t.get('leisure') in('bathing_place','swimming_area'):return 'uinti','Uimapaikka',800
    m={'cafe':'Kahvila','restaurant':'Ravintola','fast_food':'Pikaruoka','toilets':'WC','drinking_water':'Juomavesi','pharmacy':'Apteekki','fuel':'Huoltoasema'}
    if t.get('amenity') in m:return 'palvelu',m[t['amenity']],800
    if t.get('tourism') in('hotel','hostel','guest_house','chalet'):return 'palvelu','Majoitus',800
    if t.get('shop') in('supermarket','convenience','kiosk'):return 'palvelu','Ruokakauppa',800
    if t.get('tourism') in('museum','attraction','viewpoint') or t.get('leisure')=='bird_hide' or t.get('historic'):return 'nahta','Museo' if t.get('tourism')=='museum' else 'Nähtävyys tai historiallinen paikka',800
    if t.get('amenity')=='parking' and t.get('access') not in('private','no','customers','permit'):return 'park','Pysäköinti',250
for e in els:
    if 'lat' not in e and 'bounds' not in e:continue
    t=e.get('tags',{});q=ctr(e);x=proj(q);K=round(x[1]/1000,1)
    if t.get('leisure')=='nature_reserve' or t.get('boundary')=='protected_area':
        rings=[]
        if e['type']=='way':rings=[[(p['lat'],p['lon']) for p in e['geometry']]]
        elif e['type']=='relation':
            segs=[[(p['lat'],p['lon']) for p in m['geometry']] for m in e.get('members',[]) if m.get('role')!='inner' and m.get('geometry')]
            while segs:
                r=segs.pop()
                while r[0]!=r[-1]:
                    j=next((i for i,s in enumerate(segs) if r[-1] in(s[0],s[-1])),None)
                    if j is None:break
                    s=segs.pop(j);r+=s[1:] if s[0]==r[-1] else s[::-1][1:]
                rings.append(r)
        areas.append(dict(n=t.get('name','Suojelualue'),r=[[[round(a,5),round(b,5)] for a,b in r] for r in rings]));continue
    if t.get('bridge') and t.get('bridge')!='boardwalk' and t.get('highway') and x[0]<25 and not any(abs(b['km']-K)<.15 for b in bridges):bridges.append(dict(n=t.get('name','Silta'),km=K,p=at(x[1]/1000)[1]))
    if t.get('canoe')=='portage' and e['type']=='way':PORT.append([[round(p['lat'],6),round(p['lon'],6)] for p in e['geometry']])
    c=cat(t)
    if not c or x[0]>c[2] or any(c[0]!='juna' and o['c']==c[0] and D(o['p'],q)<(25 if c[0]!='park' else 60) for o in pois):continue
    o=dict(c=c[0],y=c[1],n=t.get('name',''),p=[round(q[0],6),round(q[1],6)],d=round(x[0]),km=K)
    if t.get('opening_hours'):o['h']=t['opening_hours']
    if c[0]=='ranta':o['s']='vasen ranta' if x[2]=='V' else 'oikea ranta'
    pois.append(o)
def go(n,k,t):pois.append(dict(c='ranta',y='Rantautumispaikka (melontaopas)',n=n,p=list(at(k)[1]),d=0,km=k,t=t+" Paikka on suuntaa antava."))
go('Pyhäjärven lähtöranta',0.11,"Oikea ranta, vieressä pysäköinti. Heti alavirrassa on kannettava ruukin alue.")
go('Myllykosken alapuoli',1.2,"Vasen ranta. Tästä on lähdetty melomaan. Alempana on Massakosken pato.")
go('Pitkälänkosken laavu',3.5,"Vasen ranta. Suositeltu lähtöpaikka: tyyni poukama laavun vieressä, wc lähellä ja pysäköinti noin 300 m päässä.")
go('Puhdistamontie',3.86,"Vasen ranta. Lähtöpaikka Pitkälänkosken jälkeen, pysäköinti lähellä.")
go('Maijalankosken laavu',5.05,"Oikea ranta. Metsätie vie laavun lähelle, mutta tiellä on ollut puomi.")
go('Vanjärven laavu ja lintutorni',18.42,"Vasen ranta. Autolla pääsee lähelle.")
for o in pois:
    if o['c']=='ranta':o['y']='Rantautumispaikka'
pois=[o for o in pois if not(o['c']=='ranta' and not o['n'])]
NIMI={'Maijalankosken laavu':'Kosken niskalla, tulipaikka.','Pitkälänkosken laavu':'Tulipaikka, puuvaja ja wc.'}
for o in pois:
    if o['c']=='tauko' and o['n'] in NIMI:o['t']=NIMI[o['n']]
    if o['c']=='tauko' and not o['n'] and abs(o['km']-18.4)<.15 and o['y']=='Laavu tai kota':o['n']='Vanjärven laavu';o['t']='Tulipaikka. Laavussa on vain penkit, ei makuupaikkoja. Vieressä on lintutorni.'
for e_ in json.load(open('hiidenvesi.json'))['elements']:
    t_=e_['tags'];c_=e_.get('center',e_);q_=[round(c_['lat'],6),round(c_['lon'],6)]
    if t_.get('leisure')=='firepit' and q_[0]<60.3925 and not any(o['c']=='tauko' and D(o['p'],q_)<30 for o in pois):pois.append(dict(c='tauko',y='Tulipaikka Hiidenvedellä',n='',p=q_,d=0,km=0))
    if t_.get('name')=='Hiidenpirtin veneluiska':pois.append(dict(c='ranta',y='Rantautumispaikka',n=t_['name'],p=q_,d=0,km=0,t='Noin 4,5 km joen suulta järven yli. Ylitä järvi vain tyynellä ja kulje rantoja pitkin.'))
for n_,p_ in json.load(open('polut.json')):
    if n_ in('Ruukki','Myllykoski','Massakoski-laavu','Pitkälänkoski'):PORT.append([[round(a,6),round(b,6)] for a,b in p_])
def seg(a,b):
    i,p=at(a);j,q=at(b);return [p]+[[round(x,6),round(y,6)] for x,y in P[i+1:j+1]]+[q]
END=CUM[-1]/1000
segs=[dict(t=t,c=c,g=seg(a,b),k=b-a) for t,c,a,b in[("Pyhäjärvi–Pitkälänkosken laavu (enimmäkseen kantamista)","#ffffff",0,3.5),("Pitkälänkoski–Maijalankoski","#22e0ff",3.5,5.5),("Maijalankoski–Vanjärvi","#ffe81f",5.5,18.42),("Vanjärvi–Hiidenvesi","#ff9d2e",18.42,END)]]
CAR=[seg(a,b) for a,b in[(.31,.63),(1.0,1.15),(2.2,2.42)]]
# Vedenkorkeuden mittausasemat (nimi, osoite). Ensimmäinen aukeaa kartan napista.
VESI=[('Jokikunta, joen alaosa', 'https://wwwi2.ymparisto.fi/i2/23/q2300100y/wqfi.html'), ('Kutin silta, Vanjärvi', 'https://wwwi2.ymparisto.fi/i2/23/q2300110y/wqfi.html'), ('Nahkionkoski, Karkkila (virtaama)', 'https://wwwi2.ymparisto.fi/i2/23/q2300250y/wqfi.html')]
data=dict(vesi=VESI,port=PORT,carry=CAR,rap=rap,pois=pois,areas=areas,bridges=sorted(bridges,key=lambda b:b['km']),segs=segs,kms=[[n,at(n)[1]] for n in range(5,int(END)+1,5)],total=round(END,1))
print('total',END,len(rap),'port',len(PORT),collections.Counter(o['c'] for o in pois),len(areas),len(bridges))
e=html.escape
g='<?xml version="1.0" encoding="UTF-8"?>\n<gpx version="1.1" creator="Karjaanjoki-kartta" xmlns="http://www.topografix.com/GPX/1/1">\n'
for r in rap:g+=f'<wpt lat="{r["p"][0]}" lon="{r["p"][1]}"><name>{e(r["n"])}</name><desc>{e(r["t"])}</desc></wpt>\n'
for o in pois:
    if o['c'] in('ranta','tauko','juna'):g+=f'<wpt lat="{o["p"][0]}" lon="{o["p"][1]}"><name>{e(o["n"] or o["y"])}</name><desc>{e(o.get("t",""))}</desc></wpt>\n'
for n,q in enumerate(PORT,1):g+=f'<trk><name>Ohituspolku {n}</name><trkseg>'+''.join(f'<trkpt lat="{a}" lon="{b}"/>' for a,b in q)+'</trkseg></trk>\n'
for s in segs:g+=f'<trk><name>{e(s["t"])}</name><trkseg>'+''.join(f'<trkpt lat="{a}" lon="{b}"/>' for a,b in s['g'])+'</trkseg></trk>\n'
open('Karjaanjoki.gpx','w').write(g+'</gpx>\n')
t=open('../pohja.html').read()
def rp(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
rp('Keravanjoen melontakartta','Karjaanjoen melontakartta');rp('<h1>Keravanjoki</h1>','<h1>Karjaanjoki (Vanjoki)</h1>')
rp('Ridasjärven lähtörannalta Vanhankaupunginlahdelle on kartan mukaan <b id="tot"></b>.','Karkkilan kosket ja joki Pyhäjärveltä Hiidenvedelle, <b id="tot"></b>. Alun kosket Kivistönkoskesta Massakoskeen kannetaan ohi, joten <b>hyvä lähtöpaikka on Pitkälänkosken laavu</b>. Siitä on Hiidenvedelle noin 22 km.</p><p><b>Joessa on paljon kaatuneita puita.</b> Varaudu nousemaan maihin ja kantamaan vene niiden ohi. Älä melo oksistoon virtapaikassa. Vähällä vedellä koskien kivet ottavat kiinni.</p><p>Punainen kohta joessa on kannettava ohi, ja vaaleanpunainen katkoviiva on ulkoilureitti, jota pitkin kosken voi kiertää.')
rp('Koskitiedot: VHVSY, Virkisty Keravanjoella 2025.','Koskitiedot: melojien retkikertomukset 2019–2022 (kohinaa.com, melontareitit.com, patikalla.com, foorumi.katiska.eu), Karkkilan kaupunki, Virho, Hiidenveden kunnostushanke ja Wikipedia. Virallista melontaopasta tästä joesta ei löytynyt.')
rp("A.kms.forEach(","A.carry.forEach(g=>L.polyline(g,{color:'#ff3d3d',weight:6}).bindPopup('<b>Kanna ohi</b>').addTo(G.river));\nA.port.forEach(g=>L.polyline(g,{color:'#ff2fd0',weight:4,dashArray:'7 6'}).bindPopup('<b>Kosken ohituspolku</b><br>OpenStreetMapista. Tarkista kulku paikan päällä.').addTo(G.river));\nA.kms.forEach(")
rp("Math.round(s.k)+' km'","(s.k<2?Math.round(s.k*20)*50+' m':Math.round(s.k)+' km')")
rp('/*DATA*/',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
open('Karjaanjoki-kartta.html','w').write(t)
