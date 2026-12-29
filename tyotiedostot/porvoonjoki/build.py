import json,html,collections
from lib import *
# Porvoonjoki, Lahti-Porvoo. Lähteet: README.md.
AR=" (Tarkka paikka katsottu satelliittikuvasta.)"
EI="Oppaassa on vain kosken nimi, ei kuvausta eikä varoitusta. Paikka on suuntaa antava. Katso koski silti ennen laskua."
RAP=[("Miekkiön ilmastuspato",7.73,"hard","Sillan kohdalla on siirrettävä pato, joka ei ole aina paikallaan. Katso tilanne ennen siltaa ja kanna tarvittaessa ohi. Rantautumispaikat ovat sillan molemmin puolin."),
("Rautamäen ilmastuspato",18.56,"hard","Sillan luona on siirrettävä pato, joka ei ole aina paikallaan. Katso tilanne ennen siltaa ja kanna tarvittaessa ohi."),
("Myllykulman koski",25.8,"carry","ÄLÄ LASKE: vanhan padon rauniot ja jyrkkä koski, pudotus noin 6 m. Nouse maihin vasemmalle ja kanna polkua pitkin. Rantautumispaikalla on grillikatos."),
("Vääräkosken pato",32.37,"carry","HENGENVAARALLINEN: koko joen poikki kulkeva pato. Nouse maihin oikealle hyvissä ajoin ja kanna oikeaa rantaa pitkin."),
("Tönnönkosken pato",33.69,"carry","HENGENVAARALLINEN: myllypato, pudotus noin 4 m. Nouse maihin vasemmalle kosken yläpuolella, ennen museosiltaa. Kanna samalla kertaa Luumyllynkosken ohi, yhteensä noin 1,1 km."),
("Luumyllynkoski",34.08,"carry","Kanna ohi samalla kertaa Tönnönkosken kanssa. Vesillelaskupaikka on vasemmalla rannalla Helsingintien alapuolella."),
("Luumyllynkosken alaosa",34.25,"hard","Koski jatkuu vesillelaskupaikan jälkeen. Paikoin kivinen: laske huolellisesti tai uita vene köydellä."+AR),
("Hevoskoski",35.7,"hard","Vähällä vedellä melko kivinen, mutta oppaan mukaan laskettavissa muovikanootilla. Pudotus noin 3 m."+AR),
("Hakankoski",37.7,"hard","Oppaan mukaan lasketaan oikeaa laitaa pitkin."+AR),
("Kissakoski",41.98,"carry","ÄLÄ LASKE: lyhyt ja kivinen koski, jota ei voi meloa. Vasemmalla on talon piha, joten kunnioita kotirauhaa. Opas ei kerro, kummalta puolelta kannetaan."+AR),
("Napionkoski",59.1,"hard","Oppaan mukaan melottavissa oikeaa laitaa pitkin. Naarkosken pato on heti tämän jälkeen, joten mene kosken jälkeen vasempaan rantaan."),
("Naarkosken pato ja voimalaitos",59.44,"carry","HENGENVAARALLINEN: pato ja voimalaitos, pudotus noin 7 m. Nouse maihin vasemmalle hyvissä ajoin ja kanna sillan yli. Vesille pääsee suvannosta oikealta rannalta. Matka on noin 500 m."),
("Myllykoski",61.15,"carry","ÄLÄ LASKE: erittäin vaativa ja jyrkkä koski. Opas suosittelee ehdottomasti kiertämään. Nouse maihin vasemmalle."),
("Syvänojankoski (Roipionkoski)",61.74,"carry","Vaativa ja erittäin kivinen koski sillan alla. Nouse maihin vasemmalle ennen siltaa ja kanna tietä pitkin, noin 300 m."),
("Kivikoski",62.3,"hard","Oppaan mukaan melottavissa muovikanootilla. Kivet voivat vahingoittaa puhallettavaa venettä, joten katso ennen laskua."+AR),
("Haudankoski",62.82,"hard","Oppaan mukaan melottavissa muovikanootilla. Kivet voivat vahingoittaa puhallettavaa venettä, joten katso ennen laskua."+AR),
("Ilmarinkoski",68.8,"ok",EI),
("Valkamaankoski",70.4,"ok",EI),
("Rantasenkoski",70.85,"ok",EI),
("Onkimaankoski",71.45,"hard","Noin 220 m pitkä, pudotus noin metri. Melottavissa, mutta varo kiviä vähällä vedellä. Suvannon oikealla rannalla oleva grillikatos on yksityinen, sitä ei saa käyttää."),
("Hiirkoski",72.3,"carry","Erittäin vaativa koski, jonka vasemmalla puolella nousee jyrkkä kallio. Nouse maihin oikealle ja kierrä oikean rannan kautta. Älä häiritse asukkaita."+AR),
("Everstinkoski",73.2,"ok",EI),
("Vakkolankosken pato",76.56,"carry","HENGENVAARALLINEN: vanhan sillan jälkeen on pato ja paljas kallioinen koski. Nouse maihin vasemmalle ennen siltaa. Kantopolku menee vanhan sillan yli ja kevyen liikenteen väylää alas suvantoon oikealle rannalle, noin 700 m. Pihojen poikki ei saa oikaista."),
("Putaankoski",77.35,"ok",EI),
("Henttalankoski",82.5,"hard","Yli puoli kilometriä pitkä ja vaativa koski, pudotus noin 4 m. Vain kokeneille. Muut nousevat maihin vasemmalle ja kantavat maantietä pitkin Tukkilan sillalle, noin 2 km."),
("Strömsbergin pato ja voimalaitos",86.41,"carry","HENGENVAARALLINEN: pato ja kuiva kallioinen koski, pudotus noin 10 m. Nouse maihin oikealle ja kanna oikeaa rantaa, noin 600 m. Kosken alla on grillipaikka ja puucee.")]
# Sijaintinäyttö, yksi rivi jokaista RAP-koskea kohti samassa järjestyksessä:
# (km jossa viimeistään maihin tai kosken alku, km jossa koski loppuu, lyhyt ohje)
NAYTTO=[
(7.65, 7.78, 'Siirrettävä pato. Katso ennen siltaa'),
(18.48, 18.62, 'Siirrettävä pato. Katso ennen siltaa'),
(25.6, 26.1, 'Nouse maihin vasemmalle. Polku kosken ohi'),
(32.1, 32.55, 'Nouse maihin oikealle hyvissä ajoin ennen patoa'),
(33.45, 33.98, 'Nouse maihin vasemmalle ennen museosiltaa'),
(33.981, 34.19, 'Kanna ohi yhdessä Tönnönkosken kanssa'),
(34.191, 34.5, 'Kivinen. Laske varovasti tai uita vene'),
(35.55, 35.95, 'Kivinen vähällä vedellä. Katso ennen laskua'),
(37.5, 37.95, 'Laske oikeaa laitaa'),
(41.82, 42.03, 'Älä laske. Nouse maihin ja kanna ohi'),
(59.03, 59.2, 'Laske oikeaa laitaa. Pato on heti edessä'),
(59.201, 59.6, 'Nouse maihin vasemmalle hyvissä ajoin ennen patoa'),
(60.95, 61.22, 'Nouse maihin vasemmalle. Älä laske'),
(61.62, 61.88, 'Nouse maihin vasemmalle ennen siltaa'),
(62.2, 62.42, 'Kivinen. Katso ennen laskua'),
(62.72, 62.92, 'Kivinen. Katso ennen laskua'),
(68.55, 68.95, 'Lyhyt koski. Katso ennen laskua'),
(70.25, 70.55, 'Lyhyt koski. Katso ennen laskua'),
(70.7, 71.0, 'Lyhyt koski. Katso ennen laskua'),
(71.3, 71.57, 'Varo kiviä vähällä vedellä'),
(72.1, 72.42, 'Nouse maihin oikealle ja kierrä'),
(73.08, 73.35, 'Lyhyt koski. Katso ennen laskua'),
(76.3, 76.78, 'Nouse maihin vasemmalle ennen siltaa'),
(77.15, 77.5, 'Lyhyt koski. Katso ennen laskua'),
(82.3, 82.95, 'Vaativa. Nouse maihin vasemmalle ennen koskea'),
(86.2, 86.88, 'Nouse maihin oikealle hyvissä ajoin ennen patoa')]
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
go('Lahti, Hennala (Peitsikatu)',0.0,"Virallisen reitin lähtöpaikka, pysäköinti.")
go('Ristola',5.7,"Rantautumispaikka kivikautisen asuinpaikan luona.")
go('Miekkiö, yläpuoli',7.6,"Rantautumispaikka ennen siltaa.");go('Miekkiö, alapuoli',7.98,"Rantautumispaikka sillan jälkeen.")
go('Rautamäki',18.4,"Rantautumispaikka ennen siltaa.")
go('Myllykulma, yläpuoli',25.58,"Vasen ranta, grillikatos lähellä.");go('Myllykulma, alapuoli',26.2,"Vasen ranta, vesillelasku kosken jälkeen.")
go('Vääräkoski, yläpuoli',31.85,"Rantautumispaikka Luhtikyläntien sillan jälkeen. Pato on noin 500 m alempana.");go('Vääräkoski, alapuoli',32.75,"Vesillelasku padon jälkeen.")
go('Tönnönkoski, yläpuoli',33.44,"Vasen ranta. Nouse tässä maihin.");go('Luumyllynkoski, alapuoli',34.21,"Vasen ranta. Vesillelasku kahden kosken jälkeen. Hyvä lähtöpaikka kolmen päivän retkelle.")
go('Kissakoski, yläpuoli',41.8,"Rantautumispaikka ennen koskea.");go('Kissakoski, alapuoli',42.08,"Vesillelasku kosken jälkeen.")
go('Savijoki',56.85,"Oikea ranta ennen siltaa. Telttapaikka ja grillikota.")
go('Naarkoski, yläpuoli',59.28,"Vasen ranta. Nouse tässä maihin.");go('Naarkoski, alapuoli',59.65,"Oikea ranta, vesillelasku suvannosta.")
go('Myllykoski, yläpuoli',60.93,"Vasen ranta. Nouse tässä maihin.");go('Myllykoski, alapuoli',61.26,"Vasen ranta, vesillelasku suvannosta.")
go('Syvänojankoski, yläpuoli',61.6,"Vasen ranta ennen siltaa.");go('Syvänojankoski, alapuoli',61.93,"Vasen ranta, vesillelasku suvannosta.")
go('Rahikontien silta',64.85,"Oikea ranta sillan luona.")
go('Kirnukalliot (Askolan hiidenkirnut)',67.5,"Oikea ranta. Hiidenkirnuille on lyhyt kävely.")
go('Vakkola, yläpuoli',76.28,"Vasen ranta ennen siltaa. Nouse tässä maihin.");go('Vakkola, alapuoli',76.87,"Oikea ranta, vesillelasku suvannosta.")
go('Henttalankoski, yläpuoli',82.28,"Vasen ranta. Nouse tässä maihin, jos et laske koskea.")
go('Tukkilan silta',84.03,"Vasen ranta, laituri.")
go('Strömsberg, yläpuoli',86.18,"Oikea ranta. Nouse tässä maihin.");go('Strömsberg, alapuoli',86.91,"Oikea ranta. Grillipaikka ja puucee.")
go('Porvoo, vanha silta',94.33,"Reitti päättyy laiturille vanhan sillan jälkeen.")
def yo(n,k,t,p=None,y='Telttapaikka'):pois.append(dict(c='tauko',y=y,n=n,p=p or list(at(k)[1]),d=0,km=k,t=t))
yo('Savijoen telttapaikka ja grillikota',56.88,"Melontaoppaaseen merkitty telttapaikka, oikea ranta sillan vieressä. Paikka on suuntaa antava. Varmista yöpyminen Pukkilan kunnalta.")
yo('Askolan telttapaikka',75.2,"Melontaoppaaseen merkitty telttapaikka Askolan keskustassa. Paikka on suuntaa antava, ja opas ei kerro tarkempaa kohtaa. Varmista yöpyminen Askolan kunnalta.")
yo('Korttian leirintäalue',66.7,"Maksullinen leirintäalue noin 1,2 km joelta oikealle.",[60.591344,25.57837],'Leirintäalue')
yo('Syvänojankosken laavu',61.95,"Melontaoppaaseen merkitty laavu tai nuotiopaikka, vasen ranta. Paikka on suuntaa antava.",None,'Laavu tai nuotiopaikka')
for o in pois:
    if o['n']=='Korttian leirintäalue':o['d']=1220
    if o['c']=='tauko' and not o['n'] and abs(o['km']-25.8)<.15:o['n']='Myllykulman grillikatos'
    if o['c']=='tauko' and not o['n'] and abs(o['km']-86.9)<.1:o['n']='Strömsbergin grillipaikka';o['t']='Kosken alla, puucee.'
for o in pois:
    if o['c']=='ranta':o['y']='Rantautumispaikka'
pois=[o for o in pois if not(o['c']=='ranta' and not o['n'])]
PORT=[p for p in PORT if proj(p[0])[0]<500]
TIET=json.load(open('polut.json'))
for n_,p_ in TIET:PORT.append([[round(a,6),round(b,6)] for a,b in p_])
def seg(a,b):
    i,p=at(a);j,q=at(b);return [p]+[[round(x,6),round(y,6)] for x,y in P[i+1:j+1]]+[q]
END=CUM[-1]/1000
segs=[dict(t=t,c=c,g=seg(a,b),k=b-a) for t,c,a,b in[("Lahti–Orimattila (Luumyllynkoski)","#22e0ff",0,34.2),("Orimattila–Savijoki","#ffe81f",34.2,56.88),("Savijoki–Askola","#ff7ad9",56.88,75.2),("Askola–Porvoo","#ff9d2e",75.2,END)]]
CAR=[seg(a,b) for a,b in[(25.76,26.05),(32.35,32.5),(33.66,33.75),(34.02,34.19),(41.95,42.02),(59.43,59.56),(61.12,61.21),(61.7,61.87),(72.18,72.41),(76.45,76.77),(86.4,86.8)]]
# Vedenkorkeuden mittausasemat (nimi, osoite). Ensimmäinen aukeaa kartan napista.
VESI=[('Vakkola, Askola', 'https://wwwi2.ymparisto.fi/i2/18/q1800500y/wqfi.html'), ('Strömsberg, Porvoo (virtaama)', 'https://wwwi2.ymparisto.fi/i2/18/q1800650y/wqfi.html'), ('Patomäenkoski, Lahti', 'https://wwwi2.ymparisto.fi/i2/18/q1800300y/wqfi.html')]
areas=[a for a in areas if any(proj(q)[0]<1000 for r in a['r'] for q in r[::5])]
data=dict(vesi=VESI,port=PORT,carry=CAR,rap=rap,pois=pois,areas=areas,bridges=sorted(bridges,key=lambda b:b['km']),segs=segs,kms=[[n,at(n)[1]] for n in range(5,int(END)+1,5)],total=round(END,1))
print('total',END,len(rap),'port',len(PORT),collections.Counter(o['c'] for o in pois),len(areas),len(bridges))
e=html.escape
g='<?xml version="1.0" encoding="UTF-8"?>\n<gpx version="1.1" creator="Porvoonjoki-kartta" xmlns="http://www.topografix.com/GPX/1/1">\n'
for r in rap:g+=f'<wpt lat="{r["p"][0]}" lon="{r["p"][1]}"><name>{e(r["n"])}</name><desc>{e(r["t"])}</desc></wpt>\n'
for o in pois:
    if o['c'] in('ranta','tauko','juna'):g+=f'<wpt lat="{o["p"][0]}" lon="{o["p"][1]}"><name>{e(o["n"] or o["y"])}</name><desc>{e(o.get("t",""))}</desc></wpt>\n'
for n,q in enumerate(PORT,1):g+=f'<trk><name>Ohituspolku {n}</name><trkseg>'+''.join(f'<trkpt lat="{a}" lon="{b}"/>' for a,b in q)+'</trkseg></trk>\n'
for s in segs:g+=f'<trk><name>{e(s["t"])}</name><trkseg>'+''.join(f'<trkpt lat="{a}" lon="{b}"/>' for a,b in s['g'])+'</trkseg></trk>\n'
open('Porvoonjoki.gpx','w').write(g+'</gpx>\n')
t=open('../pohja.html').read()
def rp(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
rp('Keravanjoen melontakartta','Porvoonjoen melontakartta');rp('<h1>Keravanjoki</h1>','<h1>Porvoonjoki</h1>')
rp('Ridasjärven lähtörannalta Vanhankaupunginlahdelle on kartan mukaan <b id="tot"></b>.','Lahdesta Orimattilan, Pukkilan ja Askolan kautta Porvooseen, <b id="tot"></b>.</p><p><b>Kolmen päivän retki: Orimattila–Porvoo, noin 60 km.</b> Lähtö Luumyllynkosken alapuolelta. Yöpaikat: Savijoki (23 km) ja Askola (41 km). Melontaoppaaseen on merkitty molempiin telttapaikka.</p><p><b>Matkalla on monta kantoa.</b> Joessa on viisi patoa, joista pitää aina kantaa ohi. Kolmen päivän retkellä kantoja on noin kahdeksan, ja pisin on noin 2 km. Lahden puolella joki on pusikoiden ja kaatuneiden puiden takia paikoin vaikea. Joki on helpoin keväällä tai sateiden jälkeen. Vähällä vedellä kosket ovat kivisiä.</p><p>Punainen kohta joessa on kannettava ohi, ja vaaleanpunainen katkoviiva on tie tai polku, jota pitkin kosken voi kiertää. Viiva on suuntaa antava eikä aina ulotu rantaan asti.')
rp('Koskitiedot: VHVSY, Virkisty Keravanjoella 2025.','Koskitiedot: Porvoonjoen melontareitti -opas (Itä-Uudenmaan ja Porvoonjoen vesien- ja ilmansuojeluyhdistys, 2021) ja Wikipedia. Koskien tarkat paikat on osin katsottu satelliittikuvasta.')
rp("A.kms.forEach(","A.carry.forEach(g=>L.polyline(g,{color:'#ff3d3d',weight:6}).bindPopup('<b>Kanna ohi</b>').addTo(G.river));\nA.port.forEach(g=>L.polyline(g,{color:'#ff2fd0',weight:4,dashArray:'7 6'}).bindPopup('<b>Kosken ohituspolku</b><br>OpenStreetMapista. Tarkista kulku paikan päällä.').addTo(G.river));\nA.kms.forEach(")
rp("Math.round(s.k)+' km'","(s.k<2?Math.round(s.k*20)*50+' m':Math.round(s.k)+' km')")
rp('/*DATA*/',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
open('Porvoonjoki-kartta.html','w').write(t)
