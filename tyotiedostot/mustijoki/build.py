import json,html,collections
from lib import *
AR=" (Paikka katsottu oppaan kartasta, tarkkuus noin 100–200 m.)"
RAP=[("Kalkinkoski",13.55,"ok","Merkitty reitti alkaa tästä, Tikkatie 490. Pysäköinti purkamista varten vasemmalla rannalla, vesille helpommin oikealta."),
("Lontoon pohjapato",15.2,"carry","Kierrä maitse vasemman rannan kautta."),
("Soukkion pohjapato",19.35,"carry","Jyrkkä pohjapato pian Soukkiontien sillan jälkeen. Rantaudu vasemmalle ja kierrä maitse."),
("Kirinkoski",23.5,"ok","Lyhyt ja loiva kivikko. Laskettavissa runsaalla vedellä, muuten uita tai kanna kajakki yli."+AR),
("Hurankoski",26.05,"carry","Louhikkoinen pohjapato pian valtatie 25:n sillan jälkeen. Rantaudu kosken niskalla oikealle hiihtokeskuksen pihalle."),
("Hirvihaarankoski",27.6,"carry","LASKUKELVOTON kaikilla vesillä. Rantaudu ennen kivisiltaa vasemmalle kylän yhteisrannalle. Kanto runsaat 300 m sillan ja pihatien kautta vanhalle myllylle. Reitti kulkee yksityisen pihan läpi, kunnioita kotirauhaa."),
("Lukkokoski",29.15,"carry","Alaosa on LASKUKELVOTON. Yläosan noin 200 m kivikkoa voi laskea oikean reunan tuntumassa. Nouse suvannossa vasemmalle ennen kuin joki kääntyy oikealle. Jos vettä on vähän, nouse vasemmalle jo ennen yläosaa. Vesille rautatiesillan kohdalla."),
("Nummistenkoski ja myllypato",35.5,"carry","Rantaudu oikealle laituriin ennen Nordbon siltaa. Polku vie kosken alla olevalle uimarannalle."),
("Halkiankoski ja voimalaitos",39.95,"carry","HENGENVAARALLINEN: noin 9,5 m suora putous. Rantaudu oikealle laituriin ennen siltaa. Ohitus kesäteatterin pysäköintipaikan kautta."),
("Lahankoski",44.5,"carry","Niskalla on korkea putous. Rantaudu oikealle laituriin ennen koskea. Kanto noin 250 m vanhan myllyn ohi."),
("Lyhyt koski Lahankosken jälkeen",44.9,"hard","Mutkan takana. Ohitus tarvittaessa vasemmalta."),
("Lahantien koski",45.4,"hard","Pieni kivikkoinen koski sillan kohdalla. Opas suosittelee kiertämään oikealta."),
("Karjakoski",47.3,"hard","Laske ensimmäinen virtapaikka suvantoon ja nouse sitten vasemmalle ennen kivikkoista koskea. Vasemmalla rannalla on ohituspolku."),
("Myllykoski (Pornainen)",47.75,"carry","Keskellä on LASKUKELVOTON jyrkänne. Rantaudu vasemmalle kahden pintakiven väliin ennen kalliorantaa. Ohitus polkua pitkin."),
("Kirveskoski",48.8,"hard","Valitse kahdesta uomasta vasen. Laske tai uita. Tarvittaessa nouse vasemmalle ennen pensaikkoa. Älä tallaa viljelyksiä."),
("Vuoteenkoski",51.8,"ok","Pieni koski. Laske keskeltä tai ohita vasemmalta."),
("Laukkoski, Jokimäen voimalaitospato",54.6,"carry","Korkea pato ja voimalaitos. Rantaudu oikealle pian vanhan kivisillan jälkeen. Kierrä oikealta tietä pitkin, ei voimala-alueen läpi."),
("Alikoski (Itälänkoski)",55.25,"carry","Kalliopohjainen, ei sovellu laskettavaksi. Rantaudu oikealle loiville kallioille ennen koskea. Hyvä taukopaikka."),
("Niinikoski",57.9,"hard","Vain kokeneelle sopivalla vedellä, alaosa on matala. Ohitus oikeaa tulvarantaa pitkin. Ylempänä on mökkejä, kunnioita kotirauhaa."),
("Vekkoski",62.15,"carry","Rantaudu oikealle korkean rautatiesillan jälkeen. Lyhyt ohitus uimarannan poikki. Heti perässä on Boenkoski."),
("Boenkoski",62.3,"hard","Lyhyt ja jyrkähkö. Ohita vasemmalta kallion yli. Jos virtaa on paljon, melo Vekkosken alta suoraan joen poikki vasemmalle ja kierrä maitse."),
("Tyysterinkoski ja voimalaitos",70.2,"carry","Rantaudu vasemmalle ennen koskea, Tyysterintien sillan jälkeen. Ohitus ensin tietä, sitten joen ja pellon välistä. Voimalaitosalueella liikkuminen on kielletty."),
("Brasaksen pato",75.2,"carry","Merkitty reitti päättyy tähän, Koskoksentie 110. Rantaudu oikealle veneiden siirtoluiskalle ennen patoa.")]
# Sijaintinäyttö, yksi rivi jokaista RAP-koskea kohti samassa järjestyksessä:
# (km jossa viimeistään maihin tai kosken alku, km jossa koski loppuu, lyhyt ohje)
NAYTTO=[
(13.5, 13.6, 'Reitin lähtöpaikka'),
(15.15, 15.25, 'Nouse maihin vasemmalle'),
(19.25, 19.4, 'Nouse maihin vasemmalle'),
(23.3, 23.7, 'Laskettava runsaalla vedellä, muuten uita tai kanna'),
(26.0, 26.1, 'Nouse maihin oikealle hiihtokeskuksen pihalle'),
(27.45, 27.71, 'Nouse maihin vasemmalle ennen kivisiltaa, kanto noin 300 m'),
(28.88, 29.48, 'Nouse maihin vasemmalle ennen koskea'),
(35.35, 35.65, 'Nouse maihin oikealle laituriin ennen siltaa'),
(39.8, 40.13, 'Nouse maihin oikealle laituriin ennen siltaa'),
(44.33, 44.71, 'Nouse maihin oikealle laituriin, kanto noin 250 m'),
(44.8, 45.0, 'Tarkista rannalta ennen laskua. Ohitus vasemmalta'),
(45.35, 45.46, 'Nouse maihin oikealle'),
(47.24, 47.43, 'Nouse maihin vasemmalle ennen kivikkoa'),
(47.6, 47.86, 'Nouse maihin vasemmalle ennen kalliorantaa'),
(48.65, 48.9, 'Valitse vasen uoma'),
(51.65, 51.9, 'Laske keskeltä tai ohita vasemmalta'),
(54.5, 54.76, 'Nouse maihin oikealle pian vanhan kivisillan jälkeen'),
(55.15, 55.38, 'Nouse maihin ennen koskea. Oppaan mukaan oikealle'),
(57.65, 58.1, 'Vaikea. Ohitus oikealta'),
(62.05, 62.22, 'Nouse maihin oikealle rautatiesillan jälkeen'),
(62.24, 62.35, 'Ohita vasemmalta'),
(70.08, 70.4, 'Nouse maihin vasemmalle ennen koskea'),
(75.1, 75.35, 'Nouse maihin oikealle veneluiskalle ennen patoa')]
rap=[dict(n=n,km=k,l=l,t=t,p=at(k)[1]) for n,k,l,t in RAP]
assert len(NAYTTO)==len(rap),"NAYTTO ja RAP eripituiset"
for r_,(a_,b_,s_) in zip(rap,NAYTTO):
    assert a_<b_ and a_<=r_["km"]<=b_+.05,(r_["n"],a_,b_)
    r_.update(a=a_,b=b_,s=s_)
assert all(x["b"]<=y["a"]+.001 for x,y in zip(rap,rap[1:])),"kosket päällekkäin"
JU={'Mäntsälä'}
els=list({(e['type'],e['id']):e for f in('poi.json',) for e in json.load(open(f))['elements']}.values());PORT=[];pois=[];areas=[];bridges=[]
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
    if t.get('bridge') and t.get('highway') and x[0]<25 and not any(abs(b['km']-K)<.15 for b in bridges):bridges.append(dict(n=t.get('name','Silta'),km=K,p=at(x[1]/1000)[1]))
    if t.get('canoe')=='portage' and e['type']=='way':PORT.append([[round(p['lat'],6),round(p['lon'],6)] for p in e['geometry']])
    c=cat(t)
    if not c or x[0]>c[2] or any(c[0]!='juna' and o['c']==c[0] and D(o['p'],q)<(25 if c[0]!='park' else 60) for o in pois):continue
    o=dict(c=c[0],y=c[1],n=t.get('name',''),p=[round(q[0],6),round(q[1],6)],d=round(x[0]),km=K)
    if t.get('opening_hours'):o['h']=t['opening_hours']
    if c[0]=='ranta':o['s']='vasen ranta' if x[2]=='V' else 'oikea ranta'
    pois.append(o)
def go(n,k,t):pois.append(dict(c='ranta',y='Rantautumispaikka (melontaopas)',n=n,p=list(at(k)[1]),d=0,km=k,t=t+" Paikka on suuntaa antava."))
go('Kirinkoski',round(23.5-.1,1),"Rantautumispaikka kosken yläpuolella.");go('Vuoteenkoski',51.7,"Ohitus vasemmalta.");go('Niinikoski',57.7,"Ohitus oikealta.")
NM=[('Lähtö: Kalkinkoski',0)]
for n in('Lontoon pohjapato',):NM+=[(n,'Y'),(n,'A')]
NM+=[('Hurankoski','Y'),('Hurankoski','A'),('Hirvihaarankoski','Y'),('Hirvihaarankoski','A'),('Lukkokoski','Y'),('Lukkokoski','A'),('Lukkokoski, rautatiesillan puoli','A'),('Nummistenkoski','Y'),('Nummistenkoski','A'),('Halkiankoski','Y'),('Halkiankoski','A'),('Lahankoski','Y'),('Lahankoski','A'),('Lahantien koski','Y'),('Lahantien koski','A'),('Karjakoski','Y'),('Karjakoski','A'),('Myllykoski','Y'),('Myllykoski','A'),('Rantalantien silta',0),('Laukkosken pato','Y'),('Laukkosken pato','A'),('Alikoski','Y'),('Alikoski','A'),('Vekkoski','Y'),('Vekkoski','A'),('Tyysterinkoski','Y'),('Tyysterinkoski','A'),('Loppu: Brasaksen pato, yläpuoli',0),('Brasaksen veneluiska',0)]
R_=sorted([o for o in pois if o['c']=='ranta' and not o['n']],key=lambda o:proj(o['p'])[1])
assert len(R_)==len(NM),(len(R_),len(NM))
last={}
for o,(n,w) in zip(R_,NM):
    o['n']=n+{0:'','Y':', maihinnousu ennen koskea','A':', vesillelasku kosken jälkeen'}[w]
    if n=='Alikoski':o['t']='OpenStreetMapissa ranta ja polku ovat vasemmalla, mutta oppaan mukaan maihin noustaan oikealle loiville kallioille. Katso tilanne ennen koskea.'
    print(round(proj(o['p'])[1]),o['s'],o['n'])
def seg(a,b):
    i,p=at(a);j,q=at(b);return [p]+[[round(x,6),round(y,6)] for x,y in P[i+1:j+1]]+[q]
END=CUM[-1]/1000
segs=[dict(t=t,c=c,g=seg(a,b),k=b-a) for t,c,a,b in[("Latva–Kalkinkoski (ennen merkittyä reittiä)","#ffffff",0,13.5),("Kalkinkoski–Nummistenkoski","#22e0ff",13.5,35.4),("Nummistenkoski–Pornainen","#ffe81f",35.4,47.25),("Pornainen–Vekkoski","#ff9d2e",47.25,62.1),("Vekkoski–Brasaksen pato","#ff8df0",62.1,75.15),("Brasaksen pato–meri","#ffffff",75.15,END)]]
CAR=[seg(a,b) for a,b in[(15.15,15.27),(19.3,19.4),(26.0,26.1),(27.46,27.71),(29.05,29.3),(35.38,35.6),(39.82,40.13),(44.33,44.71),(47.64,47.86),(54.56,54.76),(55.18,55.38),(62.1,62.22),(70.1,70.4),(75.15,75.32)]]
# Vedenkorkeuden mittausasemat (nimi, osoite). Ensimmäinen aukeaa kartan napista.
VESI=[('Vekkoski, joen alaosa', 'https://wwwi2.ymparisto.fi/i2/19/q1900100y/wqfi.html'), ('Hirvihaara, joen yläosa', 'https://wwwi2.ymparisto.fi/i2/19/q1900400y/wqfi.html')]
data=dict(vesi=VESI,port=PORT,carry=CAR,rap=rap,pois=pois,areas=areas,bridges=sorted(bridges,key=lambda b:b['km']),segs=segs,kms=[[n,at(n)[1]] for n in range(5,int(END)+1,5)],total=round(END,1))
print('total',END,len(rap),'port',len(PORT),collections.Counter(o['c'] for o in pois),len(areas),len(bridges))
e=html.escape
g='<?xml version="1.0" encoding="UTF-8"?>\n<gpx version="1.1" creator="Mustijoki-kartta" xmlns="http://www.topografix.com/GPX/1/1">\n'
for r in rap:g+=f'<wpt lat="{r["p"][0]}" lon="{r["p"][1]}"><name>{e(r["n"])}</name><desc>{e(r["t"])}</desc></wpt>\n'
for o in pois:
    if o['c'] in('ranta','tauko','juna'):g+=f'<wpt lat="{o["p"][0]}" lon="{o["p"][1]}"><name>{e(o["n"] or o["y"])}</name><desc>{e(o.get("t",""))}</desc></wpt>\n'
for n,q in enumerate(PORT,1):g+=f'<trk><name>Ohituspolku {n}</name><trkseg>'+''.join(f'<trkpt lat="{a}" lon="{b}"/>' for a,b in q)+'</trkseg></trk>\n'
for s in segs:g+=f'<trk><name>{e(s["t"])}</name><trkseg>'+''.join(f'<trkpt lat="{a}" lon="{b}"/>' for a,b in s['g'])+'</trkseg></trk>\n'
open('Mustijoki.gpx','w').write(g+'</gpx>\n')
t=open('../pohja.html').read()
def rp(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
rp('Keravanjoen melontakartta','Mustijoen melontakartta');rp('<h1>Keravanjoki</h1>','<h1>Mustijoki</h1>')
rp('Ridasjärven lähtörannalta Vanhankaupunginlahdelle on kartan mukaan <b id="tot"></b>.','Kartalla on joki latvoilta mereen, <b id="tot"></b>. Merkitty melontareitti on Kalkinkoski–Brasaksen pato, noin 62 km. Kilometrit on laskettu latvasta. Punainen kohta joessa on kannettava ohi, ja vaaleanpunainen katkoviiva on ohituspolku.')
rp('Koskitiedot: VHVSY, Virkisty Keravanjoella 2025.','Koskitiedot: Itä-Uudenmaan ja Porvoonjoen vesien- ja ilmansuojeluyhdistys, Mustijoen melontareitti (2021), sekä OpenStreetMap.')
rp("A.kms.forEach(","A.carry.forEach(g=>L.polyline(g,{color:'#ff3d3d',weight:6}).bindPopup('<b>Kanna ohi</b>').addTo(G.river));\nA.port.forEach(g=>L.polyline(g,{color:'#ff2fd0',weight:4,dashArray:'7 6'}).bindPopup('<b>Kosken ohituspolku</b><br>OpenStreetMapista. Tarkista kulku paikan päällä.').addTo(G.river));\nA.kms.forEach(")
rp("Math.round(s.k)+' km'","(s.k<2?Math.round(s.k*20)*50+' m':Math.round(s.k)+' km')")
rp('/*DATA*/',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
open('Mustijoki-kartta.html','w').write(t)
