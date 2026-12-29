import json,html,collections
from lib import *
AR=" (Paikka arvioitu oppaan kartasta.)"
SAT=" (Paikka päätelty satelliittikuvasta ja oppaan kartasta.)"
RAP=[("Kantinkoski ja pato",9.3,"carry","Pato: nouse maihin oikealle heti vedenkorkeusasteikon jälkeen, kanto noin 300 m. Kosken voi laskea vain, jos olet tarkistanut sen rannalta."),
("Vahokoski",25.9,"hard","Vauhdikas korkealla vedellä, vähällä vedellä vaikea. Sillan jälkeen isoja kiviä keskellä. Tarkista ennen laskua. Kanto noin 600 m."),
("Jyllinkoski",32.6,"hard","Pato purettu 2024 ja vanhan padon yläpuolelle tehty pohjapato. Uudesta koskesta ei ole melontakuvausta. Suunniteltu retki alkaa tämän alapuolelta."),
("Rakennuskoski",34.1,"ok","Aloita keskeltä ja siirry vasempaan laitaan. Varo kiveä oikeassa laidassa ennen kosken loppua. Alueella elää rauhoitettu raakku: älä kahlaa tai raahaa kajakkia pohjaa pitkin."),
("Kamppikoski",41.8,"ok","Helppo laskettava."+AR),
("Stenberginkoski",42.8,"ok","Helppo laskettava."),
("Patokoski",46.0,"ok","Kaksiosainen. Yläosassa vasemmassa haarassa on enemmän vettä. Alaosa on kivinen: aloita oikealta, sitten vasenta laitaa."+AR),
("Kantinkoski (Honkajoki)",47.2,"ok","Lankosken helpohko ja suora yläosa."),
("Lankoski",48.1,"hard","Tarkista ennen siltaa. Aloita keskeltä, siirry oikealle ja takaisin keskelle. Korkealla vedellä vaikea. Ohitus maitse on hankala, kanootin voi uittaa oikeaa rantaa pitkin."),
("Lamminkoski",58.9,"ok","Helpohko."+AR),
("Pitkäkoski",59.4,"ok","Vauhdikas. Laske vasenta laitaa ja varo rantapusikkoa, kun koski kaartuu oikealle."+AR),
("Vatajankosken pato ja voimala",63.0,"carry","ÄLÄ MELO PADOLLE. Nouse vasemmalle rannalle juuri ennen siltaa, kanto noin 550 m tietä pitkin voimalan taakse. Voimala vaihtoi omistajaa 2024, tarkista työt ja reitti."),
("Sikurikoski",79.25,"ok","Oppaan mukaan helppo. Tästä alkaa lähes kilometrin koskijakso, jonka lopussa on Paattikoski. Katso koko jakso rannalta ennen laskua."+SAT),
("Keskikoski",79.5,"ok","Oppaan mukaan helppo: aloita keskeltä ja mene alhaalla oikeaan laitaan. Rantaudu heti kosken jälkeen, koska Paattikoski alkaa pian."+SAT),
("Paattikoski",79.8,"hard","Hankala: paljon kiviä ja lopussa noin 0,5 m pudotus. Tarkista aina rannalta. Ohitus oikealta, nouse maihin ennen kosken niskaa."+SAT),
("Hihkiönkoski",83.3,"ok","Valtatie 23:n sillan kohdalla. Oppaassa ei ole erillistä kuvausta, tarkista tilanne."),
("Veneskoski",84.1,"hard","Noin 600 m. Tarkista ennen laskua. Kapeassa keskiosassa on suuria aaltoja. Ohitus oikeaa rantaa pitkin."),
("Mateenpalonkoski",85.4,"ok","Pienempi koskipaikka. Oppaassa ei ole erillistä kuvausta, tarkista tilanne."),
("Majankoski",91.4,"carry","Vaarallinen stoppari kosken lopussa. Korkealla vedellä oppaan mukaan lähes hengenvaarallinen. Suunniteltu retki päättyy ennen tätä. Ohitus oikean puolen tietä pitkin."),
("Harjakosken säännöstelypato",98.2,"carry","Nouse sillan pielestä vasemmalle rannalle, kanna tien yli ja laske vesille heti padon jälkeen vasemmalta.")]
# Sijaintinäyttö, yksi rivi jokaista RAP-koskea kohti samassa järjestyksessä:
# (km jossa viimeistään maihin tai kosken alku, km jossa koski loppuu, lyhyt ohje)
NAYTTO=[
(9.1, 9.5, 'Nouse maihin oikealle, kanto noin 300 m'),
(25.6, 26.2, 'Vaikea. Tarkista rannalta ennen laskua'),
(32.4, 32.75, 'Uudesta koskesta ei ole kuvausta. Tarkista rannalta ennen laskua'),
(34.0, 34.3, 'Laskettava. Aloita keskeltä, siirry vasempaan laitaan'),
(41.6, 42.0, 'Laskettava'),
(42.6, 43.0, 'Laskettava'),
(45.8, 46.2, 'Laskettava, alaosa kivinen'),
(47.1, 47.4, 'Laskettava. Lankoski on lähellä'),
(47.9, 48.3, 'Vaikea. Tarkista ennen siltaa'),
(58.7, 59.0, 'Laskettava'),
(59.2, 59.6, 'Vauhdikas. Laske vasenta laitaa'),
(62.8, 63.3, 'Nouse maihin vasemmalle ennen siltaa, kanto noin 550 m'),
(79.1, 79.35, 'Katso koko koskijakso rannalta. Paattikoski on lähellä'),
(79.4, 79.6, 'Rantaudu heti tämän jälkeen, Paattikoski alkaa pian'),
(79.65, 79.95, 'Hankala. Nouse maihin oikealle ja tarkista'),
(83.2, 83.4, 'Tarkista rannalta ennen laskua'),
(83.75, 84.45, 'Vaikea. Tarkista rannalta ennen laskua. Ohitus oikealta'),
(85.2, 85.5, 'Tarkista rannalta ennen laskua'),
(91.0, 91.8, 'Vaarallinen. Nouse maihin oikealle'),
(98.0, 98.3, 'Nouse maihin vasemmalle sillan pielestä')]
rap=[dict(n=n,km=k,l=l,t=t,p=at(k)[1]) for n,k,l,t in RAP]
assert len(NAYTTO)==len(rap),"NAYTTO ja RAP eripituiset"
for r_,(a_,b_,s_) in zip(rap,NAYTTO):
    assert a_<b_ and a_<=r_["km"]<=b_+.05,(r_["n"],a_,b_)
    r_.update(a=a_,b=b_,s=s_)
assert all(x["b"]<=y["a"]+.001 for x,y in zip(rap,rap[1:])),"kosket päällekkäin"
els=json.load(open('poi.json'))['elements'];pois=[];areas=[];bridges=[]
def cat(t):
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
    c=cat(t)
    if not c or x[0]>c[2] or any(o['c']==c[0] and D(o['p'],q)<(25 if c[0]!='park' else 60) for o in pois):continue
    o=dict(c=c[0],y=c[1],n=t.get('name',''),p=[round(q[0],6),round(q[1],6)],d=round(x[0]),km=K)
    if t.get('opening_hours'):o['h']=t['opening_hours']
    if c[0]=='ranta':o['s']='vasen ranta' if x[2]=='V' else 'oikea ranta'
    pois.append(o)
OLD="Vuoden 1992 oppaan taukopaikka. Kysy nykytilanne ja lupa ennen yöpymistä."
def old(n,k,t=OLD,p=None):
    p=p or at(k)[1];x=proj(p);pois.append(dict(c='opas',y='Taukopaikka 1992',n=n,p=list(p),d=round(x[0]),km=round(x[1]/1000,1),t=t))
old('Korian kenttä',9.5,OLD+AR)
jy=next(e for e in els if e.get('tags',{}).get('name')=='Jyllinhovin leirikeskus');old('Jyllinhovin leirikeskus',0,OLD,tuple(round(v,6) for v in ctr(jy)))
old('Santaniemi (1. yö)',61.0,OLD+AR);old('Laurin koulun ranta',69.0,OLD+AR)
old('A-koti',0,OLD,(61.8392,22.3154));old('Veneskosken koulu (2. yö)',83.8,OLD+AR);old('Harjakosken padon taukopaikka',98.35,OLD+AR)
def go(n,k,t):pois.append(dict(c='ranta',y='Retken lähtö tai loppu',n=n,p=list(at(k)[1]),d=0,km=k,t=t))
T=" Paikka on suuntaa antava, tarkista rannalta."
go('Lähtö: Jyllinkosken alapuoli',32.9,"Laske vesille rannalta kahlaamatta, koska alueella elää rauhoitettu raakku."+T)
go('Vaihtoehtoinen lähtö: Honkajoki',48.5,"Lankosken alapuolella. Käytä tätä, jos vettä on vähän."+T)
go('Loppu: ennen Majankoskea',91.0,"Nouse maihin hyvissä ajoin ennen koskea. Oikealla rannalla kulkee tie. Lähellä on taloja, joten vältä pihoja."+T)
def seg(a,b):
    i,p=at(a);j,q=at(b);return [p]+[[round(x,6),round(y,6)] for x,y in P[i+1:j+1]]+[q]
END=CUM[-1]/1000
segs=[dict(t=t,c=c,g=seg(a,b),k=b-a) for t,c,a,b in[("Karvia–Jylli (ei suunnitelmassa)","#ffffff",0,32.9),("Päivä 1: Jylli–Santaniemi","#22e0ff",32.9,61.0),("Päivä 2: Santaniemi–Veneskoski","#ffe81f",61.0,84.1),("Päivä 3: Veneskoski–Majankoski","#ff9d2e",84.1,91.0),("Vaarallinen: Majankoski","#ff3d3d",91.0,91.8),("Majankoski–Inhottujärvi (ei suunnitelmassa)","#ffffff",91.8,END)]]
# Vedenkorkeuden mittausasemat (nimi, osoite). Ensimmäinen aukeaa kartan napista.
VESI=[('Veneskoski', 'https://wwwi2.ymparisto.fi/i2/36/q3601000y/wqfi.html')]
data=dict(vesi=VESI,rap=rap,pois=pois,areas=areas,bridges=sorted(bridges,key=lambda b:b['km']),segs=segs,kms=[[n,at(n)[1]] for n in range(5,int(END)+1,5)],total=round(END,1))
print('total',END,collections.Counter(o['c'] for o in pois),len(areas),len(bridges))
e=html.escape
g='<?xml version="1.0" encoding="UTF-8"?>\n<gpx version="1.1" creator="Karvianjoki-kartta" xmlns="http://www.topografix.com/GPX/1/1">\n'
for r in rap:g+=f'<wpt lat="{r["p"][0]}" lon="{r["p"][1]}"><name>{e(r["n"])}</name><desc>{e(r["t"])}</desc></wpt>\n'
for o in pois:
    if o['c'] in('ranta','tauko','opas'):g+=f'<wpt lat="{o["p"][0]}" lon="{o["p"][1]}"><name>{e(o["n"] or o["y"])}</name><desc>{e(o.get("t",""))}</desc></wpt>\n'
for s in segs:g+=f'<trk><name>{e(s["t"])}</name><trkseg>'+''.join(f'<trkpt lat="{a}" lon="{b}"/>' for a,b in s['g'])+'</trkseg></trk>\n'
open('Karvianjoki.gpx','w').write(g+'</gpx>\n')
t=open('../pohja.html').read()
def rp(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
rp('Keravanjoen melontakartta','Karvianjoen melontakartta');rp('<h1>Keravanjoki</h1>','<h1>Karvianjoki</h1>')
rp('Ridasjärven lähtörannalta Vanhankaupunginlahdelle on kartan mukaan <b id="tot"></b>.','Kartalla on joki Karvian Kirkkojärveltä Inhottujärvelle, <b id="tot"></b>. Suunniteltu retki on Jylli–Majankoski, noin 58 km. Kilometrit on laskettu Karviasta.')
rp('Koskitiedot: VHVSY, Virkisty Keravanjoella 2025.','Koskitiedot: Karvianjoen vesistön melontareitit, 1992. Tiedot ovat vanhoja, joten tarkista jokainen koski rannalta.')
rp("juna:['#6a2bc2','J']","opas:['#6a2bc2','O']");rp("'tauko','juna',","'tauko','opas',");rp("[dot('juna','Juna-asemat')]:G.juna","[dot('opas','Oppaan taukopaikat 1992')]:G.opas")
rp('/*DATA*/',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
open('Karvianjoki-kartta.html','w').write(t)
