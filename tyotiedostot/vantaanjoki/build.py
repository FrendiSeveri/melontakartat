import json,html,collections
from lib import *
AR=" (Paikka katsottu esitteen kartasta, tarkkuus noin 100 m.)"
O17=" (Melontablogi, tieto vuodelta 2017.)"
RAP=[("Käräjäkoski",6.5,"ok","Pieni, kunnostettu yläjuoksun koski. Esitteessä ei ole laskuohjetta. Joki on täällä kapea."),
("Riihimäen putket ja tehdasalue",9.4,"carry","Joki kulkee monen ahtaan putken läpi. Blogin mukaan kanootti ei enää mahdu tehdasalueen putkeen. Älä melo putkiin, vaan aloita niiden alapuolelta."),
("Arolammin kosket",16.3,"hard","Virtapaikka ennen lampea ja pohjapato sen jälkeen. Lampi on linnustonsuojelualue, jossa suositellaan välttämään liikkumista."),
("Hähäänkoski",19.5,"ok","Virtapaikka. Tarkista ennen laskua."),
("Vaiveronkoski",21.1,"hard","Myllytilan kohdalla. Blogissa läheinen koski on luokkaa I+ ja kaatuneita puita voi joutua väistämään. Tarkista rannalta."),
("Hyvinkään Myllykoski",21.8,"hard","Uomassa suuria kiviä. Esitteen vesillelaskupaikat ovat tämän jälkeen moottoritien molemmin puolin."+AR),
("Vanhanmyllyn Myllykoski",25.7,"hard","Pienehkö kivinen koski. Rantaudu vasemmalle ennen siltaa, kanto noin 200 m. Varo yksityispihoja."),
("Latusillan kivikko",27.0,"hard","Uomassa suuria kiviä sillan kohdalla."+AR),
("Vatvuorenkosket (Kuninkaankoski)",28.0,"ok","Virtapaikka Kytäjoen suun lähellä. Tarkista ennen laskua."),
("Åvikin virtapaikka",30.9,"ok","Virtapaikka Hyvinkäänkylässä."+AR),
("Kittelänvirta",33.5,"hard","Paljon kiviä. Korkealla vedellä laskukelvoton. Ohitus vasenta rantaa, esitteen mukaan noin 1 km."),
("Kivikko valtatie 25:n sillan luona",34.4,"hard","Uomassa suuria kiviä."+AR),
("Kivikot ennen Petäjäskoskea",37.2,"hard","Kaksi kivikkoa noin 200 metrin matkalla."+AR),
("Petäjäskoski",38.2,"ok","Virtapaikka."),
("Pajakoski",39.1,"hard","Uomassa suuria kiviä. Sillan kohdalla."),
("Huhmarinkoski",39.5,"ok","Virtapaikka."),
("Kalliokynnykset",40.1,"hard","Kaksi kynnystä noin 300 metrin matkalla. Tarkista vähällä vedellä."+AR),
("Kivikko",40.8,"hard","Uomassa suuria kiviä, silta heti perässä."+AR),
("Kivikko",42.1,"hard","Uomassa suuria kiviä."+AR),
("Kivikko ennen Nukaria",43.5,"hard","Uomassa suuria kiviä. Nukarinkosken maihinnousu on noin kilometrin päässä."+AR),
("Nukarinkosket ja pato",45.0,"carry","LASKUKELVOTON. 1 300 m, pudotus 25 m. Virta kiihtyy ennen koskea. Nouse maihin vasemmalle ennen jalankulkusiltaa. Kanto noin 1 100 m."),
("Kivikot Nukarin alapuolella",46.4,"hard","Useita kivisiä kohtia peräkkäin."+AR),
("Mahdollinen puusuma",47.1,"hard","Blogin mukaan noin 100 metrin puusuma, ohitus vasemmalta. Se voi olla jo poissa tai siirtynyt, joten ole valppaana. Paikka on arvio."+O17),
("Saviharjanne ja kivikko",48.9,"hard","Saviharjanne ja noin 600 m myöhemmin suuria kiviä ennen Raalantien siltaa."+AR),
("Pohjakynnys",50.9,"ok","Matala kynnys. Tarkista vähällä vedellä."),
("Pikkukoski (Nurmijärvi)",55.8,"ok","Virtapaikka. Laavu ja nuotiopaikka lähellä vasemmalla."),
("Kosket ennen Myllykoskea",56.6,"hard","Kaksi kivistä koskipaikkaa. Myllykosken maihinnousu tulee pian, joten pysy vasemmalla."),
("Myllykoski",57.3,"carry","LASKUKELVOTON, vaarallinen putous. 400 m, pudotus 11 m. Nouse vasemmalle hyvissä ajoin ennen korkeaa maantiesiltaa. Kanto noin 250–400 m."),
("Virtapaikat Myllykosken alapuolella",57.9,"ok","Kaksi lyhyttä virtapaikkaa. Vähällä vedellä kajakkia voi joutua uittamaan."),
("Boffinkoski",60.3,"ok","Virtapaikka Palojoentien sillan jälkeen."),
("Kalliokynnys",62.1,"hard","Uomassa suuria kiviä. Tarkista vähällä vedellä."),
("Rajakoski",66.3,"ok","Virtapaikka."),
("Saviset harjanteet",68.4,"hard","Kaksi harjannetta peräkkäin."+AR),
("Riipilän saviharjanne",72.4,"ok","OpenStreetMapin mukaan helpohko virtapaikka."),
("Königstedtinkoski",77.9,"ok","Virtapaikka kartanon kohdalla."),
("Katriinankoski (Seutulankoski)",79.1,"hard","Vuolas ja hankala. Laske oikeaa laitaa kiviä väistellen. Ohitus: nouse oikealle, ylitä silta ja jatka vasenta rantaa, noin 50 m."),
("Vantaankoski ja vanha pato",86.5,"carry","LASKUKELVOTON. 400 m, pudotus 5 m. Nouse vasemmalle hyvissä ajoin ennen Kehä III:a. Kanto noin 500 m Kehä III:n ali ja Kuninkaantien yli."),
("Mustakoski",87.0,"ok","Virtapaikka heti Vantaankosken alapuolella, sillan kohdalla. Tarkista ennen lähtöä."),
("Pitkäkoski",91.3,"hard","1 100 m, pudotus noin 5 m. Korkealla vedellä vauhdikas, matalalla kivikkoinen. Ohitus: nouse vasemmalle juuri ennen pohjapatoa, noin 1 000 m polkua. Luonnonsuojelualue, pysy poluilla."),
("Pohjapato",93.0,"hard","Uomassa suuria kiviä. Tarkista ennen laskua."),
("Niskalankoski",93.6,"hard","Noin 200 m. Hyvä korkealla vedellä, kivinen matalalla."),
("Ruutinkoski",94.3,"hard","300 m, pudotus 3 m. Joen vaativin laskettava koski: vauhdikas korkealla, kivikkoinen ja hankala matalalla vedellä. Ohitus oikeaa rantaa polkua pitkin."),
("Vanhankaupunginkoski ja pato",103.1,"carry","ÄLÄ MELO PADOLLE. Pudotus noin 6 m. Nouse Lahdenväylän siltojen jälkeen heti oikealle rannalle tai vasemman rannan kanoottilaiturille.")]
# Sijaintinäyttö, yksi rivi jokaista RAP-koskea kohti samassa järjestyksessä:
# (km jossa viimeistään maihin tai kosken alku, km jossa koski loppuu, lyhyt ohje)
NAYTTO=[
(6.4, 6.6, 'Tarkista rannalta ennen laskua'),
(8.7, 10.1, 'Älä melo putkiin. Nouse maihin'),
(16.1, 16.65, 'Tarkista rannalta ennen laskua'),
(19.4, 19.6, 'Tarkista rannalta ennen laskua'),
(21.0, 21.2, 'Tarkista rannalta ennen laskua'),
(21.7, 21.9, 'Suuria kiviä. Tarkista rannalta ennen laskua'),
(25.55, 25.85, 'Nouse maihin vasemmalle ennen siltaa, kanto noin 200 m'),
(26.8, 27.1, 'Suuria kiviä. Tarkista rannalta ennen laskua'),
(27.9, 28.05, 'Tarkista rannalta ennen laskua'),
(30.8, 31.0, 'Tarkista rannalta ennen laskua'),
(33.35, 34.2, 'Kivikkoinen. Ohitus vasemmalta'),
(34.25, 34.5, 'Suuria kiviä. Tarkista rannalta ennen laskua'),
(37.0, 37.5, 'Suuria kiviä. Tarkista rannalta ennen laskua'),
(38.1, 38.25, 'Tarkista rannalta ennen laskua'),
(39.0, 39.2, 'Suuria kiviä. Tarkista rannalta ennen laskua'),
(39.4, 39.6, 'Tarkista rannalta ennen laskua'),
(39.85, 40.4, 'Kalliokynnyksiä. Tarkista rannalta ennen laskua'),
(40.65, 40.95, 'Suuria kiviä. Tarkista rannalta ennen laskua'),
(41.95, 42.25, 'Suuria kiviä. Tarkista rannalta ennen laskua'),
(43.35, 43.65, 'Suuria kiviä. Nukarinkosket ovat lähellä'),
(44.5, 46.1, 'Nouse maihin vasemmalle ennen jalankulkusiltaa, kanto noin 1 100 m'),
(46.15, 46.65, 'Suuria kiviä. Tarkista rannalta ennen laskua'),
(46.9, 47.3, 'Uomassa voi olla puita. Ohitus vasemmalta'),
(48.5, 49.35, 'Suuria kiviä. Tarkista rannalta ennen laskua'),
(50.85, 51.0, 'Matala kynnys'),
(55.7, 55.9, 'Tarkista rannalta ennen laskua'),
(56.4, 56.85, 'Kivinen. Pysy vasemmalla, Myllykoski on lähellä'),
(57.05, 57.45, 'Nouse maihin vasemmalle ennen korkeaa maantiesiltaa'),
(57.7, 58.1, 'Tarkista rannalta ennen laskua'),
(60.2, 60.35, 'Tarkista rannalta ennen laskua'),
(61.95, 62.2, 'Suuria kiviä. Tarkista rannalta ennen laskua'),
(66.25, 66.35, 'Tarkista rannalta ennen laskua'),
(68.1, 68.65, 'Tarkista rannalta ennen laskua'),
(72.3, 72.5, 'Tarkista rannalta ennen laskua'),
(77.75, 78.0, 'Tarkista rannalta ennen laskua'),
(79.0, 79.15, 'Vuolas. Nouse maihin oikealle tai laske oikeaa laitaa'),
(86.15, 86.9, 'Nouse maihin vasemmalle ennen Kehä III:a, kanto noin 500 m'),
(86.91, 87.15, 'Tarkista ennen lähtöä'),
(91.15, 92.4, 'Nouse maihin vasemmalle juuri ennen pohjapatoa ja tarkista'),
(92.9, 93.1, 'Suuria kiviä. Tarkista rannalta ennen laskua'),
(93.45, 93.75, 'Tarkista rannalta ennen laskua'),
(94.05, 94.45, 'Vaativa. Ohitus oikealta'),
(102.85, 103.3, 'Nouse maihin heti Lahdenväylän siltojen jälkeen')]
rap=[dict(n=n,km=k,l=l,t=t,p=at(k)[1]) for n,k,l,t in RAP]
assert len(NAYTTO)==len(rap),"NAYTTO ja RAP eripituiset"
for r_,(a_,b_,s_) in zip(rap,NAYTTO):
    assert a_<b_ and a_<=r_["km"]<=b_+.05,(r_["n"],a_,b_)
    r_.update(a=a_,b=b_,s=s_)
assert all(x["b"]<=y["a"]+.001 for x,y in zip(rap,rap[1:])),"kosket päällekkäin"
JU={'Riihimäki','Hyvinkää','Jokela','Vantaankoski','Vehkala','Martinlaakso','Louhela','Myyrmäki','Malminkartano','Malmi','Pukinmäki','Oulunkylä','Käpylä'}
els=list({(e['type'],e['id']):e for f in('poi.json','st.json') for e in json.load(open(f))['elements']}.values());PORT=[];pois=[];areas=[];bridges=[]
def cat(t):
    if t.get('railway')=='station' and t.get('station') not in('light_rail','subway') and not t.get('light_rail') and not t.get('subway') and t.get('name') in JU:return 'juna','Juna-asema',9999
    if t.get('waterway')=='access_point' or t.get('canoe')=='put_in' or t.get('leisure')=='slipway':return 'ranta','Rantautumispaikka',400
    if t.get('shelter_type') in('lean_to','basic_hut'):return 'tauko','Laavu tai kota',800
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
def go(n,k,t):pois.append(dict(c='ranta',y='Rantautumispaikka (esite 2025)',n=n,p=list(at(k)[1]),d=0,km=k,t=t))
T=" Paikka on suuntaa antava, tarkista rannalta."
go('Hyvinkään Myllykoski, moottoritien itäpuoli',21.95,"Vesillelasku ja pysäköinti."+T)
go('Hyvinkään Myllykoski, moottoritien länsipuoli',22.3,"Vesillelasku ja pysäköinti."+T)
go('Vanhamylly, yläpuoli',25.6,"Maihinnousu vasemmalle ennen siltaa."+T);go('Vanhamylly, alapuoli',26.0,"Vesillelasku kosken jälkeen."+T)
go('Kytäjoen suu',27.7,"Rantautumispaikka Kytäjoen puolella."+T)
go('Hyvinkäänkylä, yläpuoli',29.9,"Rantautumispaikka."+T);go('Hyvinkäänkylä, Hyria',31.0,"Esitteen mukaan oiva lähtöpaikka, myös pysäköinti."+T)
go('Kalteva',35.6,"Rantautumispaikka Kaltevantien sillan luona."+T);go('Raalantien silta',49.6,"Vesillelaskupaikka sillan luona."+T)
go('Nurmijärvi, Myllykosken yläpuoli',55.4,"Vesillelasku ja pysäköinti."+T);go('Metsäkyläntien silta',62.7,"Rantautumispaikka sillan luona."+T)
go('Riipiläntien silta',72.9,"Vesillelaskupaikka sillan luona."+T)
def seg(a,b):
    i,p=at(a);j,q=at(b);return [p]+[[round(x,6),round(y,6)] for x,y in P[i+1:j+1]]+[q]
END=CUM[-1]/1000
segs=[dict(t=t,c=c,g=seg(a,b),k=b-a) for t,c,a,b in[("Erkylänjärvi–Hyvinkää (kapea latva)","#ffffff",0,21.95),("Hyvinkää–Nukari","#22e0ff",21.95,44.55),("Kanna: Nukarinkosket","#ff3d3d",44.55,46.1),("Nukari–Myllykoski","#ffe81f",46.1,57.05),("Kanna: Myllykoski","#ff3d3d",57.05,57.45),("Myllykoski–Vantaankoski","#ff9d2e",57.45,86.2),("Kanna: Vantaankoski","#ff3d3d",86.2,86.9),("Vantaankoski–Vanhankaupunginkoski","#ff8df0",86.9,102.9),("Kanna: Vanhankaupunginkoski","#ff3d3d",102.9,END)]]
# Vedenkorkeuden mittausasemat (nimi, osoite). Ensimmäinen aukeaa kartan napista.
VESI=[('Myllymäki, Vantaankosken vieressä', 'https://wwwi2.ymparisto.fi/i2/21/q2101220y/wqfi.html'), ('Ylikylä, Nurmijärvi', 'https://wwwi2.ymparisto.fi/i2/21/q2101500y/wqfi.html')]
data=dict(vesi=VESI,port=PORT,rap=rap,pois=pois,areas=areas,bridges=sorted(bridges,key=lambda b:b['km']),segs=segs,kms=[[n,at(n)[1]] for n in range(5,int(END)+1,5)],total=round(END,1))
print('total',END,len(rap),'port',len(PORT),collections.Counter(o['c'] for o in pois),len(areas),len(bridges))
e=html.escape
g='<?xml version="1.0" encoding="UTF-8"?>\n<gpx version="1.1" creator="Vantaanjoki-kartta" xmlns="http://www.topografix.com/GPX/1/1">\n'
for r in rap:g+=f'<wpt lat="{r["p"][0]}" lon="{r["p"][1]}"><name>{e(r["n"])}</name><desc>{e(r["t"])}</desc></wpt>\n'
for o in pois:
    if o['c'] in('ranta','tauko','juna'):g+=f'<wpt lat="{o["p"][0]}" lon="{o["p"][1]}"><name>{e(o["n"] or o["y"])}</name><desc>{e(o.get("t",""))}</desc></wpt>\n'
for n,q in enumerate(PORT,1):g+=f'<trk><name>Ohituspolku {n}</name><trkseg>'+''.join(f'<trkpt lat="{a}" lon="{b}"/>' for a,b in q)+'</trkseg></trk>\n'
for s in segs:g+=f'<trk><name>{e(s["t"])}</name><trkseg>'+''.join(f'<trkpt lat="{a}" lon="{b}"/>' for a,b in s['g'])+'</trkseg></trk>\n'
open('Vantaanjoki.gpx','w').write(g+'</gpx>\n')
t=open('../pohja.html').read()
def rp(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
rp('Keravanjoen melontakartta','Vantaanjoen melontakartta');rp('<h1>Keravanjoki</h1>','<h1>Vantaanjoki</h1>')
rp('Ridasjärven lähtörannalta Vanhankaupunginlahdelle on kartan mukaan <b id="tot"></b>.','Kartalla on joki Erkylänjärveltä Vanhankaupunginkoskelle, <b id="tot"></b>. Merkitty melontareitti alkaa Hyvinkäältä, josta matkaa on noin 81 km. Kilometrit on laskettu Erkylänjärveltä. Vaaleanpunainen katkoviiva on kosken ohituspolku.')
rp('Koskitiedot: VHVSY, Virkisty Keravanjoella 2025.','Koskitiedot: VHVSY, Virkisty Vantaanjoella 2025, sekä OpenStreetMap ja melontablogi (2017).')
rp("A.kms.forEach(","A.port.forEach(g=>L.polyline(g,{color:'#ff2fd0',weight:4,dashArray:'7 6'}).bindPopup('<b>Kosken ohituspolku</b><br>OpenStreetMapista. Tarkista kulku paikan päällä.').addTo(G.river));\nA.kms.forEach(")
rp("Math.round(s.k)+' km'","(s.k<2?Math.round(s.k*20)*50+' m':Math.round(s.k)+' km')")
rp('/*DATA*/',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
open('Vantaanjoki-kartta.html','w').write(t)
