import json,html,collections
from lib import *
# Siuntionjoki, Poikkipuoliainen-Pikkalanlahti. Lähteet: README.md.
AR=" (Ranta ja paikka katsottu kartasta ja satelliittikuvasta, ei paikan päällä.)"
RAP=[("Myllymäen virtapaikka ja tierummut",5.62,"hard","Lyhyt virtapaikka, jossa joki menee Tervalammentien ali kahdessa rummussa. Katso ennen tietä, ettei rummuissa ole puita ja että mahdut läpi. Tien toisella puolella on merkitty vesillelaskupaikka oikealla rannalla."),
("Huhmarkoski",9.25,"carry","Noin 45 m jyrkkä ja kivikkoinen koski heti Palakoskentien sillan alla, vanhan myllypadon jäänteitä. Meloja kantoi kajakin rantaa pitkin noin 100 m. Rannat ovat pihojen vieressä, joten liiku huomaavaisesti."+AR),
("Palokoski (Palakoski)",13.07,"carry","ÄLÄ LASKE: jyrkkä rotko, pudotus 11 m noin 600 metrin matkalla. Kajakilla laskemista yrittänyt meloja kaatui kahdesti. Nouse maihin oikealle Palojärven lopussa ja kanna Palakoskentietä pitkin sillalle, noin 250 m. Merkitty vesillelaskupaikka on oikealla rannalla sillan jälkeen."),
("Palokosken alaosa",13.3,"hard","Koski jatkuu kapeana ja vuolaana noin 300 m sillan alapuolella. Meloja kaatui täällä joen yli kaatuneeseen puuhun. Katso koko pätkä rannalta ennen kuin lähdet."),
("Karhujärven virtapaikka",16.79,"hard","Lyhyt virtapaikka Annilantien sillan kohdalla ennen Karhujärveä. Tarkkaa kuvausta ei löytynyt. Katso sillan alus ennen laskua."),
("Myllykylän pato ja koski (Sågarsfors)",22.14,"carry","HENGENVAARALLINEN: vanha voimalaitospato ja jyrkkä koski, pudotus noin 10 m 250 metrin matkalla. Nouse maihin oikealle jo noin 150 m ennen koskea ja kanna tietä pitkin myllyn ohi. Koski jatkuu kivikkoisena vielä sillan alapuolella. Pihat ovat yksityisiä, joten pysy tiellä."+AR),
("Muiston virtapaikka",22.83,"hard","Noin 200 m virtapaikkaa metsässä. Helppo verrattuna Myllykylään, mutta kaatuneita puita on paljon."),
("Skogsforsen",24.2,"hard","Vanha betoninen silta- ja patorakenne. Vesi menee vasemmassa laidassa olevasta aukosta, ja sen jälkeen on aalto, joka voi kaataa. Rantaudu ennen rakennetta ja katso paikka. Voit kantaa ohi."),
("Kurkisten vanha pato (Kurkikoski)",25.47,"hard","Vanha patoaukko ja matala silta, pudotus 2,3 m. Aukossa on kova virta, ja meloja on kantanut tästä ohi. Rantaudu ennen siltaa. Alapuolella on pieni suvanto."),
("Passilankoski",26.2,"hard","Joen pisin koski, noin 600 m mutkaista ja kivikkoista jokea metsäisessä laaksossa. Pudotuksesta on kaksi tietoa, 4 tai 10 metriä. Vähällä vedellä pohja ottaa kiinni. Kosken lopussa on ollut kaatunut puu poikittain."),
("Purnuksen virtapaikat",27.0,"hard","Matalia virtapaikkoja mutkaisessa rotkossa ennen Purnuksen siltaa. Uomassa on paljon kaatuneita runkoja."),
("Sjundbyn koski ja voimalaitos",35.49,"carry","KANNA OHI: pato, voimalaitos ja kivikkoinen koski linnan vieressä. Nouse maihin vasemmalle laiturille ennen siltaa ja kanna tietä pitkin noin 150 m kosken alapuoliselle laiturille. Linnan piha on yksityinen."),
("Pikkalanjoen sulkuportti",42.14,"hard","Portti estää meriveden nousun jokeen. Melojien mukaan portin saa auki narusta vetämällä. Lähesty hitaasti ja odota, että portti on kokonaan auki.")]
# Sijaintinäyttö, yksi rivi jokaista RAP-koskea kohti samassa järjestyksessä:
# (km jossa viimeistään maihin tai kosken alku, km jossa koski loppuu, lyhyt ohje)
NAYTTO=[
(5.55, 5.68, 'Katso rummut ennen kuin menet tien ali'),
(9.17, 9.34, 'Nouse maihin ennen siltaa ja kanna ohi'),
(12.95, 13.275, 'Älä laske. Nouse maihin oikealle, kanna tietä'),
(13.276, 13.62, 'Katso rannalta. Kaatuneita puita'),
(16.73, 16.84, 'Katso sillan alus ennen laskua'),
(21.97, 22.62, 'Nouse maihin oikealle hyvissä ajoin ennen patoa'),
(22.78, 23.05, 'Varo kaatuneita puita'),
(24.08, 24.4, 'Rantaudu ja katso vanha pato ennen laskua'),
(25.4, 25.56, 'Rantaudu ennen siltaa ja vanhaa patoa'),
(26.15, 26.82, 'Pitkä koski. Katso kaatuneet puut'),
(26.95, 27.42, 'Varo kaatuneita puita'),
(35.44, 35.59, 'Nouse maihin vasemmalle laiturille'),
(42.05, 42.17, 'Sulkuportti. Lähesty hitaasti')]
rap=[dict(n=n,km=k,l=l,t=t,p=at(k)[1]) for n,k,l,t in RAP]
assert len(NAYTTO)==len(rap),"NAYTTO ja RAP eripituiset"
for r_,(a_,b_,s_) in zip(rap,NAYTTO):
    assert a_<b_ and a_<=r_["km"]<=b_+.05,(r_["n"],a_,b_)
    r_.update(a=a_,b=b_,s=s_)
assert all(x["b"]<=y["a"]+.001 for x,y in zip(rap,rap[1:])),"kosket päällekkäin"
JU={'Siuntio'}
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
def go(n,k,t,p=None):pois.append(dict(c='ranta',y='Rantautumispaikka (melontaopas)',n=n,p=p or list(at(k)[1]),d=0,km=k,t=t))
go('Myllymäki',5.64,"Oikea ranta, heti tien jälkeen.",[60.310244,24.402155])
go('Palokosken alapuoli',13.27,"Oikea ranta, sillan jälkeen. Pysäköinti kosken vieressä.",[60.264848,24.333450])
go('Purnuksen silta',27.45,"Vasen ranta. Kosket päättyvät tähän, ja joki muuttuu helpoksi.",[60.183580,24.223390])
go('Pappila',28.52,"Vasen ranta. Suositeltu lähtöpaikka: tästä alkaa helppo osuus. Pappila on yksityinen, joten jätä auto Pappilantien varteen niin, ettei se haittaa liikennettä.",[60.180940,24.217880])
go('Sjundby, yläpuoli',35.45,"Vasen ranta, laituri ennen siltaa. Nouse tässä maihin.",[60.141160,24.263410])
go('Sjundby, alapuoli',35.58,"Vasen ranta, laituri kosken alapuolella.",[60.140490,24.265170])
go('Pikkalan satama ja Störsvikin ranta',round(CUM[-1]/1000,2),"Oikea ranta. Retken loppupaikka, autolla pääsee lähelle.",[60.080280,24.303000])
for o in pois:
    if o['c']=='ranta':o['y']='Rantautumispaikka'
pois=[o for o in pois if not(o['c']=='ranta' and not o['n'])]
TIET=json.load(open('polut.json'))
for n_,p_ in TIET:PORT.append([[round(a,6),round(b,6)] for a,b in p_])
def seg(a,b):
    i,p=at(a);j,q=at(b);return [p]+[[round(x,6),round(y,6)] for x,y in P[i+1:j+1]]+[q]
END=CUM[-1]/1000
segs=[dict(t=t,c=c,g=seg(a,b),k=b-a) for t,c,a,b in[("Poikkipuoliainen–Palojärvi","#ffffff",0,9.64),("Palojärvi–Karhujärvi","#22e0ff",9.64,17.17),("Karhujärvi–Pappila (kosket)","#ff7ad9",17.17,28.52),("Pappila–Sjundby","#ffe81f",28.52,35.45),("Sjundby–Pikkalanlahti","#ff9d2e",35.45,END)]]
CAR=[seg(a,b) for a,b in[(9.24,9.32),(13.03,13.265),(22.1,22.6),(35.47,35.58)]]
# Vedenkorkeuden mittausasemat (nimi, osoite). Ensimmäinen aukeaa kartan napista.
VESI=[('Siuntionjoki', 'https://wwwi2.ymparisto.fi/i2/22/q2200620y/wqfi.html'), ('Tjusträsk (kosket: katso tulovirtaama)', 'https://wwwi2.ymparisto.fi/i2/22/l220021001y/wqfi.html'), ('Poikkipuoliainen (yläosa: katso lähtövirtaama)', 'https://wwwi2.ymparisto.fi/i2/22/l220041008y/wqfi.html')]
areas=[a for a in areas if any(proj(q)[0]<1000 for r in a['r'] for q in r[::5])]
data=dict(vesi=VESI,port=PORT,carry=CAR,rap=rap,pois=pois,areas=areas,bridges=sorted(bridges,key=lambda b:b['km']),segs=segs,kms=[[n,at(n)[1]] for n in range(5,int(END)+1,5)],total=round(END,1))
print('total',END,len(rap),'port',len(PORT),collections.Counter(o['c'] for o in pois),len(areas),len(bridges))
e=html.escape
g='<?xml version="1.0" encoding="UTF-8"?>\n<gpx version="1.1" creator="Siuntionjoki-kartta" xmlns="http://www.topografix.com/GPX/1/1">\n'
for r in rap:g+=f'<wpt lat="{r["p"][0]}" lon="{r["p"][1]}"><name>{e(r["n"])}</name><desc>{e(r["t"])}</desc></wpt>\n'
for o in pois:
    if o['c'] in('ranta','tauko','juna'):g+=f'<wpt lat="{o["p"][0]}" lon="{o["p"][1]}"><name>{e(o["n"] or o["y"])}</name><desc>{e(o.get("t",""))}</desc></wpt>\n'
for n,q in enumerate(PORT,1):g+=f'<trk><name>Ohituspolku {n}</name><trkseg>'+''.join(f'<trkpt lat="{a}" lon="{b}"/>' for a,b in q)+'</trkseg></trk>\n'
for s in segs:g+=f'<trk><name>{e(s["t"])}</name><trkseg>'+''.join(f'<trkpt lat="{a}" lon="{b}"/>' for a,b in s['g'])+'</trkseg></trk>\n'
open('Siuntionjoki.gpx','w').write(g+'</gpx>\n')
t=open('../pohja.html').read()
def rp(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
rp('Keravanjoen melontakartta','Siuntionjoen melontakartta');rp('<h1>Keravanjoki</h1>','<h1>Siuntionjoki</h1>')
rp('Ridasjärven lähtörannalta Vanhankaupunginlahdelle on kartan mukaan <b id="tot"></b>.','Poikkipuoliaisen järveltä Pikkalanlahdelle mereen, <b id="tot"></b>.</p><p><b>Helppo retki: Pappila–Pikkala, noin 15 km.</b> Osuudella on yksi kanto Sjundbyn linnalla ja kaksi järveä, Tjusträsk ja Vikträsk. Ylitä järvet vain, kun tuuli on heikko.</p><p><b>Pappilan yläpuoli on vaikea.</b> Sitä melotaan lähinnä keväällä tai runsaiden sateiden jälkeen. Joessa on patoja, jyrkkiä koskia ja hyvin paljon kaatuneita puita. Älä melo oksistoon virtapaikassa. Koskissa kutee uhanalainen meritaimen, joten vältä syksyllä kahlaamista koskissa.</p><p>Punainen kohta joessa on kannettava ohi, ja vaaleanpunainen katkoviiva on tie tai polku, jota pitkin kosken voi kiertää.')
rp('Koskitiedot: VHVSY, Virkisty Keravanjoella 2025.','Koskitiedot: ELY-keskuksen koski- ja virta-alueet 2024, Koskimelonta.com 2014, avisuora.com 2017, melojien retkikertomukset 2012–2026, LUVY ja Wikipedia. Yhtenäistä virallista melontaopasta ei löytynyt.')
rp("A.kms.forEach(","A.carry.forEach(g=>L.polyline(g,{color:'#ff3d3d',weight:6}).bindPopup('<b>Kanna ohi</b>').addTo(G.river));\nA.port.forEach(g=>L.polyline(g,{color:'#ff2fd0',weight:4,dashArray:'7 6'}).bindPopup('<b>Kosken ohituspolku</b><br>OpenStreetMapista. Tarkista kulku paikan päällä.').addTo(G.river));\nA.kms.forEach(")
rp("Math.round(s.k)+' km'","(s.k<2?Math.round(s.k*20)*50+' m':Math.round(s.k)+' km')")
rp('/*DATA*/',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
open('Siuntionjoki-kartta.html','w').write(t)
