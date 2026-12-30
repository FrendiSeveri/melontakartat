import json,html
from lib import *
LAUNCH=(60.64209,25.00286); LK=D(LAUNCH,P[0])/1000
def at(km):  # km from launch
    m=(km-LK)*1000
    for i in range(len(CUM)-1):
        if CUM[i+1]>=m:
            t=(m-CUM[i])/((CUM[i+1]-CUM[i]) or 1);a,b=P[i],P[i+1]
            return i,(round(a[0]+(b[0]-a[0])*t,6),round(a[1]+(b[1]-a[1])*t,6))
    return len(P)-1,P[-1]
def k(rk):return round(rk+LK,1)
# koski: name, river km, level, text   (level: carry / hard / ok)
B="Virkisty Keravanjoella 2025"
RAP=[("Karankoski",3.54,"hard","30 m, kivinen ja kapea. Vaikeahko korkeallakin vedellä. Ohitus vasemmalta, itärantaa."),
("Siltakoski, Sahakoski, Saunakoski ja Niinikoski",4.44,"carry","Neljä koskea ja Koskenmaan pato. Ei suositella laskettaviksi. Ohitus kerralla länsirannan tietä, 1 000 m."),
("Rieskakoski",5.75,"carry","50 m, laskukelvoton. Rantaudu ennen siltaa oikealle, kanto 100 m."),
("Lehmäkoski",7.13,"carry","30 m, puolen metrin köngäs. Ohitus länsirannalta (oikea), 100 m."),
("Kaukastenkoski ja pato",7.57,"carry","170 m, pudotus 8 m, laskukelvoton. Rantaudu ennen patoa vasemmalle, kanto 500 m tietä pitkin."),
("Seppälänkoski",8.32,"hard","20 m, vaikeahko. Ohitus vasemmalta, 40 m."),
("Santakoski",11.15,"ok","500 m laskettavaa, nopeaa virtaa ja pieniä koskia. Suojelualue."),
("Kellokoski ja pato",20.01,"carry","100 m, pudotus 7 m, laskukelvoton. Rantaudu ennen patoa, kanto noin 150 m tehdasalueen läpi."),
("Kaitarannankoski, Haarajoen pato",29.56,"carry","60 m, pudotus 4 m. Suunniteltu retki päättyy tähän: nouse maihin vasemmalle ennen patoa. Padon purun piti alkaa kesällä 2026. Valmistumisesta ei löytynyt vahvistusta, tarkista tilanne."),
("Keravankoski",40.92,"ok","100 m, helpohko. Varo kiviä loppuosassa. Ohitus etelärannalta (vasen), 100 m. Pohjoisrannalle rantautuminen on kielletty (nuorisovankila)."),
("Jaakkolan pohjapato",44.47,"hard","Melo saaren oikealta puolelta. Matalalla vedellä kajakki nostetaan pohjapadon yli."),
("Matarinkoski",53.35,"hard","500 m, pudotus noin 6 m, vaativa. Rantaudu ennen pohjapatoa oikealle, kanto 500 m."),
("Pikkukoski",54.54,"hard","100 m, vaikea ja vaativa. Rantaudu ennen maantiesiltaa vasemmalle, kanto 150 m."),
("Hanabölenkoski",55.62,"hard","200 m, pudotus 5 m, vaikea ja vaativa. Rantaudu ennen pohjapatoa vasemmalle, kanto 300 m."),
("Virtapaikka (OSM)",57.24,"hard","OpenStreetMapin mukaan erittäin vaikea virtapaikka ja hankala kiertää. Tarkista rannalta."),
("Virtapaikka Hanabölen rantatiellä (OSM)",58.52,"hard","OpenStreetMapin mukaan vaikea virtapaikka. Tarkista rannalta."),
("Tikkurilankoski",61.47,"carry","300 m, pudotus 5 m. Melottavissa, mutta hyvin haastava. Ohitus vasenta rantaa, noin 400 m."),
("Kirkonkylänkoski",65.92,"hard","Noin 130 m. Padosta on purettu 10 metrin osuus, ja rannassa on rantautumispaikkoja melojille (Vantaan kaupunki). Uudesta koskesta ei löytynyt melontakuvausta. Katso rannalta ennen laskua."),
("Vanhankaupunginkosken pato",74.26,"carry","Pato ja noin 6 m pudotus. ÄLÄ MELO PADOLLE. Nouse maihin viimeistään edeltävillä rantautumispaikoilla.")]
# Sijaintinäyttö, yksi rivi jokaista RAP-koskea kohti samassa järjestyksessä:
# (km jossa viimeistään maihin tai kosken alku, km jossa koski loppuu, lyhyt ohje)
NAYTTO=[
(4.57, 4.7, 'Vaikea. Ohitus vasemmalta'),
(5.45, 6.4, 'Nouse maihin oikealle, kanto noin 1 000 m'),
(6.8, 6.96, 'Nouse maihin oikealle ennen siltaa, kanto 100 m'),
(8.1, 8.3, 'Nouse maihin oikealle, kanto 100 m'),
(8.5, 8.9, 'Nouse maihin vasemmalle ennen patoa, kanto 500 m'),
(9.3, 9.5, 'Vaikeahko. Ohitus vasemmalta'),
(12.0, 12.7, 'Laskettava'),
(21.0, 21.25, 'Nouse maihin ennen patoa, kanto noin 150 m'),
(30.6, 30.75, 'Nouse maihin vasemmalle ennen patoa'),
(41.95, 42.15, 'Laskettava. Ohitus vasemmalta'),
(45.5, 45.65, 'Melo saaren oikealta puolelta'),
(54.15, 54.75, 'Vaativa. Nouse maihin oikealle ennen pohjapatoa'),
(55.45, 55.72, 'Vaativa. Nouse maihin vasemmalle ennen maantiesiltaa'),
(56.55, 56.9, 'Vaativa. Nouse maihin vasemmalle ennen pohjapatoa'),
(58.2, 58.5, 'Erittäin vaikea. Tarkista rannalta ennen laskua'),
(59.5, 59.75, 'Vaikea. Tarkista rannalta ennen laskua'),
(62.3, 62.73, 'Nouse maihin vasemmalle, kanto noin 400 m'),
(66.9, 67.15, 'Nouse maihin ennen patoa ja tarkista reitti'),
(75.05, 75.5, 'Nouse maihin ennen patoa')]
rap=[dict(n=n,km=k(r),l=l,t=t,p=at(r+LK)[1]) for n,r,l,t in RAP]
assert len(NAYTTO)==len(rap),"NAYTTO ja RAP eripituiset"
for r_,(a_,b_,s_) in zip(rap,NAYTTO):
    assert a_<b_ and a_<=r_["km"]<=b_+.05,(r_["n"],a_,b_)
    r_.update(a=a_,b=b_,s=s_)
assert all(x["b"]<=y["a"]+.001 for x,y in zip(rap,rap[1:])),"kosket päällekkäin"
# places
seen={};pois=[];areas=[];bridges=[]
els=[e for f in('poi.json','poi2.json') for e in json.load(open(f))['elements']]
rel={e['id']:e for e in json.load(open('rel.json'))['elements']}
uniq={(e['type'],e['id']):(rel.get(e['id'],e) if e['type']=='relation' else e) for e in els}.values()
def ctr(e):
    if 'lat' in e:return e['lat'],e['lon']
    b=e['bounds'];return (b['minlat']+b['maxlat'])/2,(b['minlon']+b['maxlon'])/2
def cat(t):
    if t.get('railway') in('station','halt'):return 'juna','Juna-asema',9999
    if t.get('waterway')=='access_point' or t.get('canoe')=='put_in' or t.get('leisure')=='slipway':return 'ranta','Rantautumispaikka',400
    if t.get('shelter_type')=='lean_to':return 'tauko','Laavu tai katos',700
    if t.get('leisure')=='firepit':return 'tauko','Tulipaikka',700
    if t.get('tourism')=='picnic_site':return 'tauko','Taukopaikka',700
    if t.get('tourism')=='camp_site':return 'tauko','Leirintäalue',700
    if t.get('natural')=='beach' or t.get('leisure') in('bathing_place','swimming_area'):return 'uinti','Uimapaikka',700
    a=t.get('amenity');s=t.get('shop')
    m={'cafe':'Kahvila','restaurant':'Ravintola','fast_food':'Pikaruoka','toilets':'WC','drinking_water':'Juomavesi','pharmacy':'Apteekki','fuel':'Huoltoasema'}
    if a in m:return 'palvelu',m[a],700
    if s in('supermarket','convenience','kiosk'):return 'palvelu',{'supermarket':'Ruokakauppa','convenience':'Lähikauppa','kiosk':'Kioski'}[s],700
    if t.get('tourism') in('museum','attraction','viewpoint') or t.get('leisure')=='bird_hide' or t.get('historic') in('manor','ruins','castle','church','mill'):
        return 'nahta',{'museum':'Museo','viewpoint':'Näköalapaikka'}.get(t.get('tourism'),'Lintutorni' if t.get('leisure')=='bird_hide' else 'Nähtävyys'),700
    if a=='parking' and t.get('access') not in('private','no','customers','permit') :return 'park','Pysäköinti',200
for e in uniq:
    t=e.get('tags',{});q=ctr(e)
    if t.get('leisure')=='nature_reserve' or t.get('boundary')=='protected_area':
        rings=[]
        if e['type']=='way':rings=[e['geometry']]
        elif e['type']=='relation':
            segs=[[(p['lat'],p['lon']) for p in m['geometry']] for m in e.get('members',[]) if m.get('role')!='inner' and m.get('geometry')]
            while segs:
                r=segs.pop()
                while r[0]!=r[-1]:
                    j=next((i for i,s in enumerate(segs) if r[-1] in(s[0],s[-1])),None)
                    if j is None:break
                    s=segs.pop(j);r+=s[1:] if s[0]==r[-1] else s[::-1][1:]
                rings.append([dict(lat=a,lon=b) for a,b in r])
        areas.append(dict(n=t.get('name','Suojelualue'),r=[[[round(p['lat'],5),round(p['lon'],5)] for p in r] for r in rings]))
    if t.get('bridge') and t.get('name') and t.get('highway'):
        x=proj(q)
        if x[0]<25 and not any(b['n']==t['name'] and abs(b['km']-k(x[1]/1000))<.3 for b in bridges):bridges.append(dict(n=t['name'],km=k(x[1]/1000),p=at(x[1]/1000+LK)[1]))
    c=cat(t)
    if not c:continue
    x=proj(q); far=x[0]
    if far>c[2] and q[0]<60.632:continue
    if c[0]=='ranta' and far>300 and q[0]<60.632:continue
    if any(o['c']==c[0] and D(o['p'],q)<(25 if c[0]!='park' else 60) for o in pois):continue
    o=dict(c=c[0],y=c[1],n=t.get('name',''),p=[round(q[0],6),round(q[1],6)],d=round(far))
    o['km']=k(x[1]/1000) if q[0]<60.632 else 0
    if c[0]=='ranta':o['s']='vasen ranta' if x[2]=='V' else 'oikea ranta';o['t']=t.get('description','')
    if t.get('opening_hours'):o['h']=t['opening_hours']
    pois.append(o)
for o in pois:
    if o['c']=='ranta' and D(o['p'],LAUNCH)<5:o['n']='Ridasjärven lähtöranta';o['s']=''
def seg(a,b):
    i,p=at(k(a));j,q=at(k(b));return [p]+[[round(x,6),round(y,6)] for x,y in P[i+1:j+1]]+[q]
segs=[dict(t="Päivä 1: Ridasjärvi–Kaukas",c="#22e0ff",g=[list(LAUNCH)]+seg(0,7.85)),
dict(t="Päivä 2: Kaukas–Haarajoki",c="#ffe81f",g=seg(7.85,29.52)),
dict(t="Ei suositella: Haarajoen pato ja Lemmenlaakso",c="#ff3d3d",g=seg(29.52,32.91)),
dict(t="Lemmenlaakso–Keravan kivisilta (ei suunnitelmassa)",c="#ffffff",g=seg(32.91,43.22)),
dict(t="Lisäpäivä: Kerava–Tikkurila",c="#ff9d2e",g=seg(43.22,61.22)),
dict(t="Tikkurila–Vanhankaupunginlahti",c="#ff7ae0",g=seg(61.22,74.33))]
for s in segs:s['a']=0
kms=[[n,at(n)[1]] for n in range(5,int(k(74.3))+1,5)]
# Vedenkorkeuden mittausasemat (nimi, osoite). Ensimmäinen aukeaa kartan napista.
VESI=[('Hanala, Vantaa', 'https://wwwi2.ymparisto.fi/i2/21/q2101520y/wqfi.html')]
data=dict(vesi=VESI,rap=rap,pois=pois,areas=areas,bridges=sorted(bridges,key=lambda b:b['km']),segs=segs,kms=kms,total=k(74.33),lake=round(LK,1))
print('launch-outlet',LK,'total',data['total'],'pois',len(pois),'areas',len(areas),'bridges',len(bridges))
import collections;print(collections.Counter(o['c'] for o in pois)); print([ (s['t'],round(sum(D(a,b) for a,b in zip(s['g'],s['g'][1:]))/1000,1)) for s in segs])
esc=html.escape
g='<?xml version="1.0" encoding="UTF-8"?>\n<gpx version="1.1" creator="Keravanjoki-kartta" xmlns="http://www.topografix.com/GPX/1/1">\n'
for r in rap:g+=f'<wpt lat="{r["p"][0]}" lon="{r["p"][1]}"><name>{esc(r["n"])}</name><desc>{esc(r["t"])}</desc></wpt>\n'
for o in pois:
    if o['c'] in('ranta','tauko','juna'):g+=f'<wpt lat="{o["p"][0]}" lon="{o["p"][1]}"><name>{esc(o["n"] or o["y"])}</name></wpt>\n'
for s in segs:g+=f'<trk><name>{esc(s["t"])}</name><trkseg>'+''.join(f'<trkpt lat="{a}" lon="{b}"/>' for a,b in s['g'])+'</trkseg></trk>\n'
open('Keravanjoki.gpx','w').write(g+'</gpx>\n')
t=open('../pohja.html').read().replace('/*DATA*/',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
open('Keravanjoki-kartta.html','w').write(t);print(len(t))
