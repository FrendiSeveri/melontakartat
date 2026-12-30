"""Yhteisen koneiston reitit. Kartat: python3 tee_kartat.py <reitti>

rap = kosket: (nimi, km, taso, ohje, maihinnousun tai kosken alun km, lopun km, lyhyt ohje)
  tasot: carry = kanna ohi, hard = vaikea, ok = laskettava. Merkitse alku mieluummin liian aikaiseksi.
a, b = reitin alku ja loppu. Kilometrit ovat aineiston kilometrejä. Jos a ei ole 0, kartta vähentää sen niistä.
taso = tietojen laatu: opas, osin (puutteellinen) tai linja (vain reitti ja karttatiedot).
"""
K={}

K["koskenkylanjoki"]=dict(
 nimi="Koskenkylänjoki",
 gen="Koskenkylänjoen",
 vali="Lanskinjoki–Pernajanlahti",
 a=0,
 b=66.9,
 vesi=[
  ("Koskenkylänjoki, Niinikoski", "16/q1601100y"),
  ("Pyhäjärvi", "16/l160031001y"),
 ],
 intro="Lanskinjoelta kolmen järven kautta Koskenkylänjokea merelle. <b>Vaativa reitti.</b> Pyhäjärven alapuoliset kosket (km 29–38) sopivat oppaan mukaan vain seikkailumielisille. Osuuden voi ohittaa autolla. Yöpaikkoja: Vuorenmäen leirintäalue (km 14) ja Rumpilan uimaranta (km 54).",
 lahde="Koskitiedot: Koskenkylänjoen melontareitti -opas (Itä-Uudenmaan ja Porvoonjoen vesien- ja ilmansuojeluyhdistys, 2021).",
 taso="opas",
 osat=[
  ("Lanskinjoki", 0, 13.5),
  ("Järvet: Villikkala, Säyhtee ja Pyhäjärvi", 13.5, 28.9),
  ("Pyhäjärvi–Mickelspiltom (kosket)", 28.9, 42.6),
  ("Mickelspiltom–Pernajanlahti", 42.6, 66.9),
 ],
 rap=[
  ("Lanskinjoen alku", 0.15, "ok", "Kivikkoinen alku. Vähällä vedellä venettä pitää uittaa kävellen. Paikka on suuntaa antava.", 0.05, 0.4, "Kivikkoa. Uita vähällä vedellä"),
  ("Ylä-Myllykoski", 7.91, "hard", "Runsaalla vedellä helppo laskea. Vähällä vedellä venettä pitää uittaa kivikossa kävellen.", 7.8, 8.05, "Kivikkoa vähällä vedellä"),
  ("Ala-Myllykosken pato", 8.62, "carry", "HENGENVAARALLINEN: myllypato. Nouse maihin oikealle ja kierrä pato.", 8.45, 8.68, "Nouse maihin oikealle ennen patoa"),
  ("Ala-Myllykosken alaosa", 8.9, "hard", "Koski jatkuu padon jälkeen kivikkoisena noin puoli kilometriä. Laske varovasti tai uita vene.", 8.681, 9.2, "Kivikkoa puoli kilometriä"),
  ("Lapiokoski", 29.14, "hard", "Pyhäjärven luusuan koski. Voi laskea tai kiertää oikean rannan polkua. Vanha pato on heti alempana.", 29.0, 29.22, "Kierrä tarvittaessa oikealta. Pato on heti edessä"),
  ("Lapiokosken vanha pato", 29.36, "carry", "Vanha pato. Opas suosittelee kiertämään vasemman rannan kautta.", 29.221, 29.42, "Nouse maihin vasemmalle ennen patoa"),
  ("Kylmäkoski", 29.65, "hard", "Hankala koski, jota ei voi ohittaa rantaa pitkin, koska rannoilla on sähköaitoja ja pihoja. Uita vene joen reunaa pitkin tai kierrä kauempaa.", 29.55, 29.85, "Hankala. Uita vene reunaa pitkin"),
  ("Kartanonkosken pato", 30.48, "carry", "HENGENVAARALLINEN: pato ja kalatie juuri ennen Myrskyläntien siltaa. Kierrä oikean rannan kautta. Pellolla voi laiduntaa karjaa.", 30.3, 30.62, "Nouse maihin oikealle ennen patoa"),
  ("Seppäläishuopinkoski", 31.05, "hard", "Runsaalla vedellä laskettavissa, mutta ei helppo. Kierrä tarvittaessa vasemman rannan kautta.", 30.92, 31.25, "Vaikea. Kierrä tarvittaessa vasemmalta"),
  ("Käkikoski", 35.74, "carry", "ÄLÄ LASKE: koski ei ole laskettavissa. Kierrä vasemmalta. Alaosalla on yksityinen sauna, joten kunnioita kotirauhaa.", 35.55, 35.95, "Älä laske. Nouse maihin vasemmalle"),
  ("Sahakoski", 37.34, "carry", "Vuolas ja kivinen koski. Opas suosittelee kiertämään vasemman rannan kautta. Varo junia, jos ylität radan tasoristeyksestä.", 37.15, 37.5, "Kierrä vasemmalta"),
  ("Paloaseman koski, Mickelspiltom", 42.35, "carry", "Kivinen koski, joka on kierrettävä maitse. Nouse maihin vasemmalle ennen Kreiviläntien siltaa ja ylitä maantie. Sen jälkeen on vielä kaksi koskikynnystä.", 42.2, 42.75, "Nouse maihin vasemmalle ennen siltaa"),
  ("Kvarnforsen", 47.5, "carry", "ÄLÄ LASKE: koskea ei voi laskea. Ohita joen keskellä olevan saaren kautta. Saaressa on taukopaikka ja WC. Oikeassa haarassa venettä pitää uittaa tai kantaa.", 47.2, 47.75, "Älä laske. Ohita saaren kautta"),
  ("Sävträsketin pohjapato", 50.75, "hard", "Lammen länsireunalla on pohjapato, jonka yli vene uitetaan. Paikka on suuntaa antava.", 50.6, 50.9, "Pohjapato. Uita vene yli"),
  ("Virtapaikka Embomin jälkeen", 55.08, "ok", "Merkitty virtapaikaksi OpenStreetMapiin. Tarkkaa kuvausta ei löytynyt.", 54.95, 55.2, "Virtapaikka. Katso ennen laskua"),
  ("Kuuskosken voimalaitos", 58.62, "carry", "HENGENVAARALLINEN: voimalaitos ja pato. Älä melo sillan alle. Nouse maihin oikealle ennen maantiesiltaa. Vesille pääsee voimalan alapuolella kalatien suulla.", 58.3, 58.85, "Nouse maihin oikealle ennen siltaa"),
  ("Virtapaikka ennen Hammarkoskea", 62.22, "ok", "Merkitty virtapaikaksi OpenStreetMapiin. Tarkkaa kuvausta ei löytynyt.", 62.05, 62.4, "Virtapaikka. Katso ennen laskua"),
  ("Hammarkoski", 63.52, "carry", "Kivinen ja vuolas koski. Nouse maihin vasemmalle kosken niskalla ja ylitä lyhyt maakannas.", 63.35, 63.62, "Nouse maihin vasemmalle kosken niskalla"),
  ("Forsbynkoski", 64.49, "carry", "HENGENVAARALLINEN: pato ja koski, jota ei voi laskea. Nouse maihin oikealle vähintään 50 m ennen Askolinintien siltaa ja kierrä Staffaksen teitä pitkin.", 64.2, 64.75, "Nouse maihin oikealle hyvissä ajoin ennen siltaa"),
 ],
 ranta=[
  ("Piikkistentien silta", 0, "Lähtöpaikka."),
  ("Pyhäjärven uimaranta (Lapinjärvi)", 28.75, "Laituri ja WC. Jätä kosket väliin nousemalla tässä autoon."),
  ("Liljendal", 49.4, "Laituri kivisillan jälkeen."),
 ],
 yo=[
  ("Vuorenmäen leirintäalue", 14.1, "Karavaanarialue Villikkalanjärven rannalla. Maksullinen, nuotiopaikka ja WC."),
  ("Rumpilan uimaranta", 53.65, "Oppaan mukaan yöpyminen on mahdollista. WC ja grillikatos."),
 ],
)

K["taasianjoki"]=dict(
 nimi="Taasianjoki",
 gen="Taasianjoen",
 vali="Kimonkylä–Kullanlahti",
 a=16.3,
 b=72.5,
 vesi=[
  ("Taasianjoki, Holmankoski", "15/q1500600y"),
 ],
 intro="Iitistä Lapinjärven kautta merelle. Harsböleen asti reitti on enimmäkseen helppo, ja joessa on paljon pieniä pohjakynnyksiä. <b>Harsböle–Tesjoki on vaikea:</b> pitkiä kivikkoisia koskia, joita ei aina pääse kiertämään. Tesjoelta merelle joki on helppo. Alkumatkalla kasvit voivat tukkia uoman kuivana kesänä.",
 lahde="Koskitiedot: Taasianjoen melontareitti -opas (Itä-Uudenmaan ja Porvoonjoen vesien- ja ilmansuojeluyhdistys, 2021).",
 taso="opas",
 osat=[
  ("Kimonkylä–Lindkoski", 16.3, 34.2),
  ("Lindkoski–Harsböle", 34.2, 54.4),
  ("Harsböle–Tesjoki (vaikea)", 54.4, 63.3),
  ("Tesjoki–Kullanlahti", 63.3, 72.5),
 ],
 rap=[
  ("Kimonkylänkoski", 23.35, "ok", "Pieni virtapaikka uuden sillan jälkeen. Ohita tarvittaessa vasemmalta. Paikka on suuntaa antava.", 23.1, 23.6, "Pieni virtapaikka"),
  ("Kimonkylän pohjakynnys", 25.1, "ok", "Pieni pohjakynnys. Laske, uita tai kierrä. Paikka on suuntaa antava.", 24.8, 25.4, "Pieni pohjakynnys"),
  ("Pukaron kartanon pohjakynnys", 27.0, "ok", "Yleensä melottavissa. Kuivaan aikaan venettä pitää uittaa. Paikka on suuntaa antava.", 26.75, 27.2, "Pieni pohjakynnys"),
  ("Pukaronkoski", 28.28, "carry", "Kierrä: nouse maihin oikealle ennen siltaa, ylitä silta ja laske vene vesille kosken alla.", 28.08, 28.4, "Nouse maihin oikealle ennen siltaa"),
  ("Myllypadonkoski", 29.58, "carry", "ÄLÄ LASKE: koskea ei voi meloa eikä ohittaa rantaa pitkin. Nouse maantielle ennen koskea. Matka on noin 350 m.", 29.35, 29.8, "Älä laske. Nouse maantielle ennen koskea"),
  ("Lindkoski", 33.8, "hard", "Kaksi kynnystä. Ylempi on ennen siltaa: laske keskeltä tai ohita vasemmalta. Sillan jälkeinen isompi kynnys ohitetaan oikealta.", 33.6, 33.98, "Kaksi kynnystä. Katso ennen laskua"),
  ("Brännkärret", 36.36, "ok", "Pieni pohjakynnys.", 36.25, 36.45, "Pieni pohjakynnys"),
  ("Fallforsen", 38.23, "hard", "Vene uitetaan kivien väleistä, tai koski kierretään vasemmalta.", 38.1, 38.4, "Uita tai kierrä vasemmalta"),
  ("Brännskogen", 38.85, "ok", "Pieni virtapaikka.", 38.75, 38.95, "Pieni virtapaikka"),
  ("Baggkärret", 41.2, "ok", "Pieni pohjakynnys.", 41.1, 41.3, "Pieni pohjakynnys"),
  ("Nyfors", 43.09, "hard", "Laske, uita kivien väleistä tai kierrä vasemman rannan kautta.", 42.95, 43.25, "Katso ennen laskua. Kierto vasemmalta"),
  ("Lekstrand ja Hundfors", 45.2, "hard", "Ensin pieni pohjakynnys kivisillan alla, sitten kalliopohjainen virtapaikka. Kierrä tarvittaessa vasemmalta.", 44.95, 45.45, "Kalliopohjainen. Kierto vasemmalta"),
  ("Pekinkylän pohjakynnys", 47.79, "hard", "Riittävällä vedellä laskettavissa oikeasta reunasta. Voit nousta maihin oikealle ennen siltaa ja ohittaa kynnyksen tietä pitkin.", 47.6, 47.9, "Laske oikeasta reunasta tai kierrä oikealta"),
  ("Bondforsen", 49.54, "hard", "Laskettavissa vain korkealla vedellä. Muuten uita tai kanna kivikon yli.", 49.4, 49.7, "Kivikko. Uita tai kanna"),
  ("Lapinkylän koski", 51.12, "hard", "Kaksiosainen louhikkoinen koski sillan alla. Laskettavissa vain korkealla vedellä. Ohita vasemman rannan kautta sillan jälkeen.", 50.85, 51.4, "Louhikkoa. Kierrä vasemmalta"),
  ("Hagmarks", 52.75, "ok", "Pieni pohjakynnys. Paikka on suuntaa antava.", 52.5, 53.0, "Pieni pohjakynnys"),
  ("Harsbölen pohjakynnys", 54.52, "hard", "Kynnys sillan jälkeen. Vene pitää yleensä kantaa tai uittaa yli. Tästä alkaa reitin vaikein osuus.", 54.3, 54.95, "Kanna tai uita. Vaikea osuus alkaa"),
  ("Granuddin virtapaikka", 56.3, "hard", "Merkitty oppaan karttaan ilman kuvausta. Paikka on suuntaa antava.", 56.0, 56.6, "Katso ennen laskua"),
  ("Sahin pohjakynnys", 58.06, "hard", "Muita suurempi kynnys. Jos et voi laskea, uita tai kanna kivikon yli.", 57.85, 58.4, "Suurempi kynnys. Katso ensin"),
  ("Santakoski", 59.81, "ok", "Loiva ja helppo. Vähällä vedellä venettä pitää osin uittaa.", 59.5, 59.95, "Loiva koski"),
  ("Pitkäkoski", 60.38, "hard", "Noin 400 m. Alaosa on vuolas ja rannat ovat hyvin vaikeakulkuiset. Kosken lopussa on jyrkkä mutka: ohita louhikko ja piha vasemman rannan tulvauomaa pitkin.", 59.98, 60.75, "Pitkä koski. Lopussa jyrkkä mutka"),
  ("Viirankoski", 61.6, "hard", "Kolmiosainen koski valtatie 7:n luona. Keskiosa on louhikkoinen, ja venettä pitää yleensä uittaa. Paikka on suuntaa antava.", 61.2, 61.95, "Louhikkoa. Uita vene"),
  ("Holmankoski", 62.25, "carry", "ÄLÄ LASKE: pitkä louhikkoinen koski, jota ei voi laskea missään olosuhteissa. Nouse maihin vasemmalle ja kierrä tietä pitkin. Heti alapuolella on vielä korkea pohjakynnys.", 61.96, 62.85, "Älä laske. Nouse maihin vasemmalle"),
 ],
 ranta=[
  ("Kimonkyläntien silta", 16.3, "Lähtöpaikka."),
  ("Kimonkylä", 22.9, "Rantautumispaikka sillan luona."),
  ("Tesjoki", 63.05, "Poukama oikealla rannalla vanhan sillan yläpuolella. Hyvä lähtöpaikka lapsiperheelle."),
  ("Krokholmen", 69.0, "Veneluiska ja pysäköinti."),
 ],
 yo=[
 ],
)

K["tainionvirta"]=dict(
 nimi="Tainionvirta",
 gen="Tainionvirran",
 vali="Hartola–Sysmä",
 a=0,
 b=43.1,
 vesi=[
  ("Jääsjärvi, Hartola", "14/l148211001y"),
 ],
 intro="Hartolasta Sysmään. Rauhallista jokea, järviä ja kuusi helppoa koskea. Sopii myös aloittelijoille, ja reitillä on useita laavuja. Kolme patoa pitää kantaa ohi. <b>Virtaankosken pato purettiin keväällä 2025</b>, ja tilalla on uusi koski. Katso se rannalta ennen laskua. Järvillä kannattaa meloa rantoja pitkin, jos tuulee.",
 lahde="Koskitiedot: Visit Päijänne, Tainionvirran melontareitti 43 km. Virtaankoski: virtaankoski.fi ja Sukellus-Kotka.",
 taso="opas",
 osat=[
  ("Koskenniska–Kirveskoski", 0, 11.7),
  ("Kirveskoski–Maatiaiskoski", 11.7, 27.2),
  ("Maatiaiskoski–Virtaankoski", 27.2, 35.3),
  ("Virtaankoski–Sysmä", 35.3, 43.1),
 ],
 rap=[
  ("Ekonkoski", 0.55, "hard", "Lähesty oikeanpuoleista väylää ja laske oikeaa laitaa. Korkealla vedellä koski on vuolas, joten tarkista se ennen laskua.", 0.35, 0.75, "Laske oikeaa laitaa"),
  ("Vuoteenkoski", 3.4, "ok", "Leppoisa virtapaikka leirintäalueen kohdalla.", 3.25, 3.55, "Helppo virtapaikka"),
  ("Vanhanmyllynkoski", 5.83, "hard", "Reitin haastavin koski: melko pitkä ja kääntyy vasemmalle. Tutustu koskeen ennen laskua. Voit myös kantaa ohi.", 5.65, 6.3, "Reitin vaikein koski. Katso ensin"),
  ("Hotilankosken pato", 6.88, "carry", "HENGENVAARALLINEN: pato. Nouse maihin padon oikealla puolella ja kanna ohi.", 6.6, 7.12, "Nouse maihin oikealle ennen patoa"),
  ("Keijulankoski", 7.75, "hard", "Melontaväylä kulkee kosken vasenta reunaa. Laavu on ennen koskea oikealla rannalla.", 7.6, 7.95, "Laske vasenta reunaa"),
  ("Kirveskosken pato", 11.67, "carry", "HENGENVAARALLINEN: pato. Nouse maihin oikealle.", 11.3, 11.8, "Nouse maihin oikealle ennen patoa"),
  ("Pintakivet", 12.35, "ok", "Joki näyttää jakautuvan kahtia noin 700 m padon jälkeen. Ohita kivet oikealta. Paikka on suuntaa antava.", 12.2, 12.5, "Ohita kivet oikealta"),
  ("Virtapaikka Pintakivien jälkeen", 12.64, "ok", "Merkitty virtapaikaksi OpenStreetMapiin. Tarkkaa kuvausta ei löytynyt.", 12.51, 12.78, "Virtapaikka. Katso ennen laskua"),
  ("Muitterinkoski", 19.61, "ok", "Merkitty virtapaikaksi OpenStreetMapiin. Tarkkaa kuvausta ei löytynyt.", 19.45, 20.1, "Virtapaikka. Katso ennen laskua"),
  ("Virtapaikka ennen Nuoramoista", 25.12, "ok", "Merkitty virtapaikaksi OpenStreetMapiin. Tarkkaa kuvausta ei löytynyt.", 25.0, 25.25, "Virtapaikka. Katso ennen laskua"),
  ("Nuoramoisten virtapaikka", 26.68, "ok", "Merkitty virtapaikaksi OpenStreetMapiin. Tarkkaa kuvausta ei löytynyt.", 26.55, 26.85, "Virtapaikka. Katso ennen laskua"),
  ("Maatiaiskosken pato", 27.22, "carry", "HENGENVAARALLINEN: pato. Joki jakautuu ennen patoa kaksi kertaa: valitse aina vasen puoli. Nuoramoisten silta alitetaan oikealta. Nouse maihin oikealle aivan padon lähellä.", 27.0, 27.35, "Nouse maihin oikealle ennen patoa"),
  ("Virtapaikka ennen laavua", 33.66, "ok", "Merkitty virtapaikaksi OpenStreetMapiin. Tarkkaa kuvausta ei löytynyt.", 33.5, 33.8, "Virtapaikka. Katso ennen laskua"),
  ("Laavun virtapaikka", 34.44, "ok", "Merkitty virtapaikaksi OpenStreetMapiin. Tarkkaa kuvausta ei löytynyt.", 34.3, 34.6, "Virtapaikka. Katso ennen laskua"),
  ("Virtaankoski", 35.24, "hard", "Pato purettiin keväällä 2025. Tilalla on pohjapato ja uusi, noin 300 m pitkä koski, jossa vesi putoaa noin 4 m. Nouse maihin vasemmalle hyvissä ajoin ja katso koski rannalta. Kanna ohi, jos olet epävarma. Uudelle koskelle ei löytynyt laskuohjetta.", 34.95, 35.6, "Uusi koski. Nouse maihin vasemmalle ja katso ensin"),
  ("Virtapaikka Virtaankosken jälkeen", 36.11, "ok", "Merkitty virtapaikaksi OpenStreetMapiin. Tarkkaa kuvausta ei löytynyt.", 35.95, 36.25, "Virtapaikka. Katso ennen laskua"),
 ],
 ranta=[
  ("Koskenniska, Hartola", 0, "Lähtöpaikka, pysäköinti."),
 ],
 yo=[
  ("Joutsjärven laavu", 20.5, "Mainitaan reittiesitteessä, mutta ei löytynyt liikuntapaikkarekisteristä. Paikka on suuntaa antava."),
 ],
)

K["vanajavesi"]=dict(
 nimi="Teuronjoki, Puujoki ja Vanajavesi",
 gen="Vanajaveden reitin",
 vali="Hämeenkoski–Vanajanselkä",
 a=0,
 b=118.6,
 vesi=[
  ("Mommilanjärvi, Haminanvuolle", "35/l358231007y"),
  ("Kernaalanjärvi", "35/l358111006y"),
 ],
 intro="Pitkä jokien ja järvien reitti Hämeenkoskelta Hämeenlinnan kautta Vanajanselälle. <b>Helpoin aloitus on Mommilanjärvi tai Oitti.</b> Siitä eteenpäin vettä riittää ja virta on rauhallinen. Alussa Teuronjoki on kapea, ja melojat ovat kertoneet kaatuneista puista.",
 lahde="Koskitiedot: Vanajavesikeskus ja Visit Häme, Vanajaveden melontareitti, Janakkalan kunta ja avisuora.com 2014.",
 taso="opas",
 osat=[
  ("Teuronjoki", 0, 32.5),
  ("Mommilanjärvi–Puujaa", 32.5, 46),
  ("Puujoki", 46, 80),
  ("Kernaala–Hämeenlinna", 80, 100),
  ("Hämeenlinna–Vanajanselkä", 100, 118.6),
 ],
 rap=[
  ("Hankalankoski", 1.42, "carry", "Kanna ohi. Matka on noin 50 m. Lähteet eivät kerro, kummalta puolelta.", 1.1, 1.65, "Kanna ohi, noin 50 m"),
  ("Myllykylän pato ja koski", 15.99, "carry", "HENGENVAARALLINEN: pato ja koski. Kanna ohi, noin 100 m. Laavu ja WC ovat vieressä. Lähteet eivät kerro, kummalta puolelta kannetaan.", 15.65, 16.15, "Nouse maihin hyvissä ajoin ennen patoa"),
  ("Vuolteenkosken pato", 42.38, "carry", "HENGENVAARALLINEN: iso pato. Meloja kertoi kiertämisen olevan hieman hankalaa, joten varaa mukaan köysi.", 42.1, 42.5, "Nouse maihin hyvissä ajoin ennen patoa"),
  ("Puujaan kantopaikka", 45.8, "carry", "Karttaan on merkitty kantopaikka vasemmalle rannalle Puujaantien luona.", 45.6, 45.95, "Kanna ohi vasemmalta"),
  ("Leppäkoski", 70.0, "hard", "Noin 300 m koskea, joka alkaa noin kilometri ennen uimarantaa. Vuolas keväällä, kesällä helppo. Alita silta oikealta, missä ei ole isoja kiviä. Paikka on suuntaa antava.", 69.45, 70.3, "Alita silta oikealta"),
 ],
 ranta=[
  ("Koskikaran levähdysalue, Hämeenkoski", 0, "Lähtöpaikka, laituri ja pysäköinti."),
  ("Leppäkosken uimaranta", 70.9, "Rantautumispaikka. Paikka on suuntaa antava."),
 ],
 yo=[
 ],
)

K["hauho"]=dict(
 nimi="Hauhon reitti",
 gen="Hauhon reitin",
 vali="Suolijärvi–Hauho",
 a=0,
 b=32.9,
 vesi=[
  ("Iso-Roine", "35/l357731001y"),
  ("Hauhonselkä", "35/l357721001y"),
 ],
 intro="Järviä ja niiden välisiä pieniä jokia Tuuloksesta Hauhon kirkonkylään. Rauhallinen reitti, jonka kokenut meloja meloo päivässä. Varaa 2–3 päivää, jos haluat nauttia maisemista. <b>Isot järvenselät ovat hankalia tuulella.</b>",
 lahde="Reitti: Visit Häme, Hauhon melontareitti. Virallisen reittikuvauksen mukaan koskia ei ole, mutta muutama pieni virtapaikka on.",
 taso="opas",
 osat=[
  ("Suolijärvi–Pyhäjärvi", 0, 10),
  ("Pyhäjärvi–Iso-Roine", 10, 20),
  ("Iso-Roine–Hauho", 20, 32.9),
 ],
 rap=[
  ("Kapea kohta sillan luona", 2.8, "hard", "Joki kapenee sillan luona, ja rannalla on vanhoja rakennuksia. Virallisen reittikuvauksen mukaan koskia ei ole. Paikka on katsottu satelliittikuvasta.", 2.6, 3.0, "Kapea kohta. Katso ennen siltaa"),
 ],
 ranta=[
  ("Sairialan uimaranta, Tuulos", 0, "Lähtöpaikka. Kirkkokuja 27, pysäköinti."),
  ("Rouvinranta", 9.1, "Pysäköinti ja venevalkama. Reitin voi lopettaa tähän."),
  ("Hauhon venesatama", 32.9, "Reitin loppu. Porrinahde, pysäköinti."),
 ],
 yo=[
 ],
)

K["kymijoki-lansi"]=dict(
 nimi="Kymijoki, läntinen haara",
 gen="Kymijoen läntisen haaran",
 vali="Inkeroinen–Ruotsinpyhtää",
 a=0,
 b=51.7,
 vesi=[
  ("Hirvikoski", "14/q1410840y"),
  ("Anjalankosken voimalaitos", "14/q1410050y"),
 ],
 intro="Inkeroisten lauttarannasta Strömforsin ruukille. Iso ja voimakas joki, jossa on vettä myös kesällä. <b>Ahvionkosket ja Hirvikoski vaativat kokemusta</b>, mutta molemmat voi kantaa ohi. Reitti sopii 2–3 päivään, ja taukopaikkoja on noin 5 km välein.",
 lahde="Koskitiedot: Seikkailuviikari (Hirvikoskenhaaran reitti), Koskimelonta.com, Retkipaikka ja OpenStreetMap.",
 taso="osin",
 osat=[
  ("Inkeroinen–Ahvio", 0, 16.9),
  ("Ahvio–Hirvivuolle", 16.9, 28.2),
  ("Hirvivuolle–Hirvikoski", 28.2, 34.5),
  ("Hirvikoski–Strömfors", 34.5, 51.7),
 ],
 rap=[
  ("Virtapaikat Inkeroisten jälkeen", 2.99, "ok", "Merkitty virtapaikaksi OpenStreetMapiin. Tarkkaa kuvausta ei löytynyt.", 2.85, 3.4, "Virtapaikka. Katso ennen laskua"),
  ("Susikosken virtapaikat", 10.65, "ok", "Useita helppoja virtapaikkoja noin 4 km matkalla. Merkitty OpenStreetMapiin ilman vaikeusluokkaa.", 10.2, 14.5, "Helppoja virtapaikkoja"),
  ("Kuovinkoski", 16.4, "ok", "Pieni koski ennen Ahviota. Kuovinkallion laavu on lähellä.", 16.25, 16.75, "Pieni koski. Ahvio on edessä"),
  ("Ahvionkosket (Kotokoski ja Martinkoski)", 17.25, "hard", "Noin kilometrin koskialue, vaikeusluokka I–II. Vasen haara on Martinkoski, jossa on isompia aaltoja. Toinen haara, Kotokoski, on pienempi. Molemmat voi kantaa ohi vasemman rannan kautta.", 16.95, 17.8, "Katso rannalta tai kanna ohi vasemmalta"),
  ("Kultaankoski", 20.9, "hard", "Koski noin 3 km Ahvion jälkeen. Katso ennen laskua.", 20.6, 21.3, "Katso ennen laskua"),
  ("Hirvivuolteen pato", 28.29, "carry", "HENGENVAARALLINEN: säännöstelypato, jonka lähellä on voimakas virta. Pysy hyvissä ajoin aivan oikeassa rannassa ja mene saaren oikealta puolelta. Siellä on helppo nostopaikka.", 27.7, 28.45, "Mene oikeaan rantaan hyvissä ajoin"),
  ("Virtapaikka", 33.1, "ok", "Pieni virtapaikka ennen Hirvikoskea.", 32.95, 33.3, "Pieni virtapaikka"),
  ("Hirvikoski", 34.18, "hard", "VAATIVA: vaikeusluokka I–II, korkealla vedellä III. Suositeltu linja kulkee oikealla. Kokemattoman kannattaa kantaa ohi. Kantoreitti on oikealla rannalla.", 33.85, 34.35, "Vaativa. Nouse maihin oikealle ja katso"),
  ("Suomenkylänkoski", 49.41, "hard", "Merkitty koskeksi OpenStreetMapiin. Tarkkaa kuvausta ei löytynyt.", 49.2, 49.6, "Katso ennen laskua"),
  ("Strömforsin pato", 51.7, "carry", "HENGENVAARALLINEN: ruukin padot. Reitti päättyy tähän. Nouse maihin ennen patoa.", 51.4, 51.75, "Reitti päättyy. Nouse maihin ennen patoa"),
 ],
 ranta=[
  ("Inkeroisten lauttaranta", 0, "Lähtöpaikka voimalaitoksen alapuolella."),
 ],
 yo=[
 ],
 lisa="Pysy merkityllä reitillä. Kymijoen muissa läntisissä haaroissa on voimalaitoksia (Ahvenkoski ja Klåsarö).",
)

K["kymijoki-ita"]=dict(
 nimi="Kymijoki, Pernoonhaara",
 gen="Kymijoen Pernoonhaaran",
 vali="Inkeroinen–Kotka",
 a=0,
 b=34.4,
 vesi=[
  ("Koivukoski, Kotka", "14/q1410651y"),
  ("Anjalankosken voimalaitos", "14/q1410050y"),
 ],
 intro="Inkeroisista Kotkaan. Iso ja voimakas joki, jossa on vettä myös kesällä. <b>Ahvionkosket ja Pernoon kosket vaativat kokemusta.</b> Pernoo on suosittu koskimelontapaikka.",
 lahde="Koskitiedot: OpenStreetMap, Koskimelonta.com ja Seikkailuviikari.",
 taso="osin",
 osat=[
  ("Inkeroinen–Ahvio", 0, 16.9),
  ("Ahvio–Pernoo", 16.9, 24.5),
  ("Pernoo–Kotka", 24.5, 34.4),
 ],
 rap=[
  ("Virtapaikat Inkeroisten jälkeen", 2.99, "ok", "Merkitty virtapaikaksi OpenStreetMapiin. Tarkkaa kuvausta ei löytynyt.", 2.85, 3.4, "Virtapaikka. Katso ennen laskua"),
  ("Susikosken virtapaikat", 10.65, "ok", "Useita helppoja virtapaikkoja noin 4 km matkalla. Merkitty OpenStreetMapiin ilman vaikeusluokkaa.", 10.2, 14.5, "Helppoja virtapaikkoja"),
  ("Kuovinkoski", 16.3, "ok", "Pieni koski ennen Ahviota. Kuovinkallion laavu on lähellä.", 16.15, 16.6, "Pieni koski. Ahvio on edessä"),
  ("Ahvionkosket (Martinkoski ja Kotokoski)", 17.5, "hard", "Noin kilometrin koskialue, vaikeusluokka I–II. Vasen haara on Martinkoski, jossa on isompia aaltoja. Voi kantaa ohi.", 17.2, 18.1, "Katso rannalta tai kanna ohi"),
  ("Kultaankoski", 21.2, "hard", "Koski noin 3 km Ahvion jälkeen. Katso ennen laskua.", 20.9, 21.6, "Katso ennen laskua"),
  ("Pernoon Myllykoski", 24.89, "hard", "Vaativa koski Pernoon koskialueella. Karttaan on merkitty kantopaikka vasemmalle rannalle.", 24.6, 25.15, "Vaativa. Kantopaikka vasemmalla"),
  ("Karkuukoski, Ruhankoski ja Pykinkoski", 25.75, "hard", "Pernoon muut kosket peräkkäin. Kantopaikkoja on merkitty molemmille rannoille. Katso jokainen ennen laskua.", 25.35, 26.35, "Useita koskia. Katso ennen laskua"),
  ("Virtapaikka", 31.2, "ok", "Virtapaikka, josta ei löytynyt tarkkaa kuvausta.", 31.0, 31.4, "Virtapaikka"),
  ("Korkeakosken haara", 33.83, "hard", "VAROITUS: tästä erkanee haara Korkeakosken voimalaitokselle. Pysy merkityllä reitillä.", 33.5, 33.95, "Älä mene voimalaitoksen haaraan"),
 ],
 ranta=[
  ("Inkeroisten lauttaranta", 0, "Lähtöpaikka voimalaitoksen alapuolella."),
 ],
 yo=[
 ],
)

K["paimionjoki"]=dict(
 nimi="Paimionjoki",
 gen="Paimionjoen",
 vali="Somero–Paimionlahti",
 a=0,
 b=73.4,
 vesi=[
  ("Juntola", "27/q2700350y"),
  ("Juvankoski", "27/q2700250y"),
  ("Hovirinnankoski, Somero", "27/q2700160y"),
 ],
 intro="Someron Pitkäjärveltä Paimionlahteen. Syvä savilaakso ja rauhallinen virta, mutta matkalla on kolme voimalaitosta ja paljon kantoja. Lyhyet osuudet sopivat aloittelijoille, koko joki kokeneille. <b>Vaikein kohta on Marttilan koskisarja</b> (km 35–38). Someron Hovirinnan pato purettiin syksyllä 2025, joten veden määrä voi nyt vaihdella enemmän kuin ennen.",
 lahde="Koskitiedot: paimionjoki.fi, Retki ja reissu -blogi 2025 ja Salon Seudun Melamogulit 2013. Yksityiskohtaisen opasvihkon saa Silver Riveristä Marttilasta.",
 taso="osin",
 osat=[
  ("Somero–Koski Tl", 0, 14.6),
  ("Koski Tl–Marttila", 14.6, 38),
  ("Marttila–Juva", 38, 48.6),
  ("Juva–Askala", 48.6, 61.6),
  ("Askala–Paimionlahti", 61.6, 73.4),
 ],
 rap=[
  ("Karjakoski", 12.96, "carry", "Vanha pato on muutettu loivemmaksi, mutta se on edelleen este. Nouse maihin vasemmalle ennen patoa.", 12.7, 13.1, "Nouse maihin vasemmalle"),
  ("Tuimalankoski", 14.08, "hard", "Entinen myllypato, nyt kivinen pohjapato. Koski on kunnostettu ja kiviä on lisätty.", 13.85, 14.21, "Kivinen. Katso ennen laskua"),
  ("Patakoski", 14.31, "carry", "ÄLÄ LASKE: koskea ei voi laskea. Käänny vanhan kivisillan jälkeen heti jyrkästi oikealle rantaan. Kantomatka on noin 200 m.", 14.211, 14.65, "Älä laske. Heti sillan jälkeen oikealle"),
  ("Raunionkoski (Koivukylänkoski)", 26.86, "carry", "VAARALLINEN koski sahan kohdalla. Nouse maihin vasemmalle, missä on selvä rantautumispaikka.", 26.6, 27.15, "Nouse maihin vasemmalle"),
  ("Ollilankoski", 30.51, "ok", "Pieni koski.", 30.4, 30.65, "Pieni koski"),
  ("Purhalankoski", 35.0, "carry", "Opas neuvoo nousemaan maihin vasemmalle ja kantamaan samalla myös Krouvinkosken ohi, noin 800 m.", 34.8, 35.2, "Nouse maihin vasemmalle"),
  ("Krouvinkoski", 35.4, "carry", "Voimakas virta. Kanna ohi yhdessä Purhalankosken kanssa.", 35.201, 35.65, "Kanna ohi yhdessä Purhalankosken kanssa"),
  ("Rounanpato", 36.96, "carry", "HENGENVAARALLINEN: korkea pato. Nouse maihin vasemmalle sillan kupeeseen ja kanna sillan yli oikealle rannalle. Maasto on hankala.", 36.7, 37.1, "Nouse maihin vasemmalle sillan viereen"),
  ("Koskenpäänkoski", 37.45, "hard", "Nouse maihin oikealle ennen koskea ja katso. Vene on laskettu, uitettu tai kannettu ohi vedestä riippuen.", 37.3, 37.75, "Nouse maihin oikealle ja katso"),
  ("Juvan voimalaitos", 48.43, "carry", "HENGENVAARALLINEN: voimalaitos ja pato. Pysy kaukana patoluukuista. Nouse maihin vasemmalle ennen patoa. Alas pääsee jyrkkiä portaita.", 48.1, 48.65, "Nouse maihin vasemmalle ennen patoa"),
  ("Tapanaisenkoski (Eurankoski)", 50.08, "hard", "Kolmiosainen koski. Vene on uitettu tai kannettu ohi.", 49.9, 50.4, "Kolmiosainen koski. Katso ensin"),
  ("Killalankoski", 53.49, "hard", "Melojat ovat laskeneet vasenta linjaa tai kantaneet ohi. Oikeanpuoleinen reitti on väärä.", 53.3, 53.7, "Laske vasenta linjaa tai kanna"),
  ("Juntolan voimalaitos", 57.39, "carry", "HENGENVAARALLINEN: voimalaitos ja pato. Nouse maihin vasemmalle hiekkarannalle ja kanna tietä pitkin.", 57.05, 57.6, "Nouse maihin vasemmalle ennen patoa"),
  ("Askalan voimalaitos", 61.18, "carry", "HENGENVAARALLINEN: voimalaitos ja pato. Pitkä kantomatka tietä pitkin. Lähteet eivät kerro, kummalle puolelle noustaan.", 60.85, 61.6, "Nouse maihin hyvissä ajoin ennen patoa"),
  ("Kajanojankoski (Orellinkoski)", 63.62, "ok", "Joen alin koski. Sen jälkeen on vielä muutama pieni virtapaikka.", 63.45, 63.8, "Pieni koski"),
 ],
 ranta=[
  ("Myllylammen uimaranta, Somero", 0.15, "Lähtöpaikka Hovirinnan entisen padon alapuolella. Paikka on suuntaa antava."),
 ],
 yo=[
 ],
)

K["aurajoki"]=dict(
 nimi="Aurajoki",
 gen="Aurajoen",
 vali="Leinakkala–Turku",
 a=0,
 b=25.3,
 vesi=[
  ("Halinen", "28/q2800700y"),
  ("Hypöistenkoski", "28/q2800300y"),
 ],
 intro="Liedon rajalta Turun keskustaan. Koko reitti sopii kokeneille, koska kantoja on monta. <b>Aloittelijalle sopii Vanhalinna–Halinen</b>, 5 km suuntaansa. Liedon kaupunki ei enää hoida koskien rantautumispaikkoja.",
 lahde="Koskitiedot: Tammireitit.fi, Lieto.fi ja Aurajokisäätiö.",
 taso="opas",
 osat=[
  ("Leinakkala–Nautelankoski", 0, 2.8),
  ("Nautelankoski–Vanhalinna", 2.8, 14.9),
  ("Vanhalinna–Halinen", 14.9, 20),
  ("Halinen–Turku", 20, 25.3),
 ],
 rap=[
  ("Nautelankoski", 2.9, "carry", "ÄLÄ LASKE: Aurajoen suurin koski, pudotus 17 m. Nouse maihin vasemmalle ennen patoa ja kulje luontopolkua tai maantietä. Kantomatka on reilu 700 m.", 2.5, 3.6, "Älä laske. Nouse maihin vasemmalle"),
  ("Lakokoski", 4.0, "hard", "Pieni koski, jonka voi laskea runsaalla vedellä. Muuten nouse maihin vasemmalle ja kanna noin 70 m. Polkua ei ole. Paikka on suuntaa antava.", 3.8, 4.2, "Katso ensin. Kierto vasemmalta"),
  ("Vierunkoski", 10.75, "carry", "Yläosaa ei voi laskea. Nouse maihin vasemmalle ennen myllyä laakealle kalliolle ja kulje kivivallin polkua, reilu 200 m.", 10.45, 11.0, "Nouse maihin vasemmalle ennen myllyä"),
  ("Vääntelänkoski", 12.0, "carry", "Koskella on ohituspolku. Lähteistämme ei selvinnyt, kummalta puolelta. Katso viitoitus rannalta.", 11.6, 12.3, "Kanna ohituspolkua pitkin"),
  ("Halistenkosken pato", 19.92, "carry", "HENGENVAARALLINEN: pato, pudotus 7 m. Nouse maihin oikealle laiturille ennen patoa. Merkkiköyttä ei saa ylittää. Alas pääsee pyörätietä sillan ali.", 19.5, 20.2, "Nouse maihin oikealle laiturille ennen patoa"),
 ],
 ranta=[
  ("Leinakkalankoski", 0, "Lähtöpaikka kosken alapuolella. Paikka on suuntaa antava."),
  ("Liedon Vanhalinna", 14.9, "Laituri. Paikka on suuntaa antava."),
  ("Halinen, alapuoli", 20.3, "Laituri padon alapuolella. Paikka on suuntaa antava."),
 ],
 yo=[
 ],
)

K["loimijoki"]=dict(
 nimi="Loimijoki",
 gen="Loimijoen",
 vali="Tammela–Loimaa",
 a=0,
 b=62.9,
 vesi=[
  ("Forssa", "35/q3510800y"),
  ("Kuhalankoski, Forssa", "35/q3509150y"),
 ],
 intro="Tammelan Pyhäjärveltä Forssan, Jokioisten ja Ypäjän kautta Loimaalle. Rauhallista peltomaiseman jokea. <b>Joessa on monta patoa</b>, ja lähteet kertovat vain osasta, kummalta puolelta kannetaan. Kartta päättyy ennen Vuolteen voimalaitosta Alastarolla.",
 lahde="Koskitiedot: Vanajavesikeskus, Loimijoen melontareitti, OpenStreetMap ja Wikipedia.",
 taso="osin",
 osat=[
  ("Tammela–Forssa", 0, 8),
  ("Forssa–Jokioinen", 8, 16.7),
  ("Jokioinen–Loimaa", 16.7, 49.2),
  ("Loimaa", 49.2, 62.9),
 ],
 rap=[
  ("Kuhalankosken pato ja voimalaitos (Kehräämö)", 5.46, "carry", "HENGENVAARALLINEN: pato ja voimalaitos Forssan keskustassa. Kanna ohi. Lähteet eivät kerro puolta.", 5.15, 5.65, "Nouse maihin hyvissä ajoin ennen patoa"),
  ("Vieremänkoski", 7.72, "carry", "VAARALLINEN kivinen pudotus vanhan myllyn kohdalla. Kanna ohi.", 7.4, 7.85, "Kanna ohi. Vaarallinen pudotus"),
  ("Jokioisten pato ja voimalaitos", 16.4, "carry", "HENGENVAARALLINEN: pato ja voimalaitos vanhan lankatehtaan luona. Ohitus on noin 400 m.", 16.0, 16.75, "Nouse maihin hyvissä ajoin. Kanto noin 400 m"),
  ("Nahinkoski", 49.36, "hard", "Koski Loimaalla. Laavu on lähellä. Kuvausta ei löytynyt.", 49.2, 49.5, "Katso ennen laskua"),
  ("Vesikosken pato", 50.27, "carry", "HENGENVAARALLINEN: pato Loimaan keskustassa. Kanna ohi.", 49.95, 50.42, "Nouse maihin hyvissä ajoin ennen patoa"),
  ("Nopolankoski", 50.59, "hard", "Koski pian Vesikosken jälkeen. Kuvausta ei löytynyt.", 50.45, 50.75, "Katso ennen laskua"),
  ("Hirvikosken pato", 51.71, "carry", "HENGENVAARALLINEN: pato. Kanna ohi.", 51.4, 51.95, "Nouse maihin hyvissä ajoin ennen patoa"),
 ],
 ranta=[
 ],
 yo=[
 ],
)

K["kymenkaanne"]=dict(
 nimi="Kymenkäänne",
 gen="Kymenkäänteen",
 vali="Kymijärvi–Vuolenkoski",
 a=0,
 b=45.0,
 vesi=[
  ("Vuolenkoski", "14/q1406950y"),
  ("Konnivesi", "14/l141311001y"),
 ],
 intro="Järvien ja pienten jokien reitti Lahden Kymijärveltä Vuolenkoskelle. Pieniä jokia on oppaan mukaan noin 11 km, ja alkumatkan purot ovat hyvin kapeita. Matkalla on laavuja ja merkittyjä kantoreittejä. Järvillä tuuli voi yllättää. <b>Loppumatka Kymijoella melotaan vastavirtaan</b>, joten varaa siihen aikaa.",
 lahde="Reitti: Visit Lahti, Kymenkäänteen melontareitti -kartta 2026. Kantopaikat OpenStreetMapista.",
 taso="osin",
 osat=[
  ("Kymijärvi–Kukkasjärvi", 0, 5.6),
  ("Kukkasjärvi–Ruuhijärvi", 5.6, 17.9),
  ("Ruuhijärvi–Arrajärvi", 17.9, 27.5),
  ("Arrajärvi–Vuolenkoski", 27.5, 45),
 ],
 rap=[
  ("Kapea puro ennen Kalliojärventietä", 2.28, "hard", "Kapea puro tai oja, joka näkyy satelliittikuvassa huonosti. Lähteet eivät kerro, mahtuuko siitä melomaan. Varaudu kahlaamaan tai kantamaan venettä.", 2.1, 2.45, "Kapea puro. Varaudu kantamaan"),
  ("Kapea puro metsässä", 3.5, "hard", "Kapea puro tai oja, joka näkyy satelliittikuvassa huonosti. Lähteet eivät kerro, mahtuuko siitä melomaan. Varaudu kahlaamaan tai kantamaan venettä.", 2.9, 4.1, "Kapea puro. Varaudu kantamaan"),
  ("Kukkasjärventien kantopaikka", 5.61, "carry", "Merkitty kantopaikka tien yli.", 5.15, 5.78, "Kanna tien yli"),
  ("Kantopaikka kahden järven välissä", 11.7, "carry", "Kantopaikka Iso-Kukkasen ja Salajärven välissä, noin 250–300 m. Kärryt ovat Iso-Kukkasen rannassa. Tie ylitetään, joten ole varovainen.", 11.5, 11.92, "Nouse maihin. Kanto noin 300 m"),
  ("Immilän ja Viikarin kantopaikat", 25.15, "carry", "Immilän mylly. Nouse maihin oikealle ennen Vehkosillantietä. Kärryt ovat tien toisella puolella myllylle vievän polun luona. Kanto noin 500 m Kunniatietä Sylvöjärven rantaan.", 24.7, 25.45, "Kanna ohi merkittyjä reittejä pitkin"),
  ("Vuolenkosken kantoreitti", 44.0, "carry", "Vuolenkosken voimalaitoksen alue. ÄLÄ MELO VOIMALAITOKSEN SUUNTAAN. Nouse maihin Kilkkilän farmin laiturille. Kärryt ovat mäen päällä, ja kylään on noin 1,3 km.", 43.5, 45.05, "Nouse maihin ja kanna merkittyä reittiä"),
 ],
 ranta=[
  ("Kymijärvi, Lahti", 0, "Lähtöpaikka."),
 ],
 yo=[
 ],
)

K["valivayla"]=dict(
 nimi="Väliväylä",
 gen="Väliväylän",
 vali="Kannuskoski–Kouvola",
 a=98.6,
 b=156.0,
 vesi=[
  ("Kannuskoski", "14/q1408950y"),
  ("Jyräänkosken pato", "14/q1409120y"),
 ],
 intro="Vanha uittoreitti Kannuskoskelta Kouvolan Kuusaanlammelle: kapeita järviä, lyhyitä jokia ja useita koskia. Sopii 3–4 päivään. <b>Vaikeimmat kosket ovat Kyykoski ja Jyräänjoen Paaskoski. Ennen Tirvaa melotaan pohjoista haaraa Pajukosken kautta, ei Ruunakoskelle.</b> Koko Väliväylä alkaa Lappeenrannasta, mutta se osuus on yli 150 km Helsingistä. <b>Muuttunut:</b> Jaakonniemen taukopaikka ei ole enää käytössä, ja Röllänrannan taukokatos on palanut.",
 lahde="Koskitiedot ja vaikeusluokat: OpenStreetMap. Reitti: Kouvolan kaupunki, Kaakon melontareitti ja Seikkailuviikari.",
 taso="osin",
 osat=[
  ("Kannuskoski–Pajukoski", 98.6, 114.7),
  ("Pajukoski–Mankki", 114.7, 123.367),
  ("Mankki–Jyräänkoski", 123.367, 134.867),
  ("Jyräänkoski–Kouvola", 134.867, 156.0),
 ],
 rap=[
  ("Kannuskosken myllypato", 99.5, "carry", "HENGENVAARALLINEN: vanha myllypato. Merkitty kantoreitti Sarkalahdentien yli.", 99.2, 99.65, "Kanna ohi merkittyä reittiä"),
  ("Ruokokosken pato", 100.29, "carry", "HENGENVAARALLINEN: pato. Merkitty kantoreitti Kannuskoskentien luona.", 99.95, 100.42, "Kanna ohi merkittyä reittiä"),
  ("Niskakoski", 105.3, "hard", "Vaikeusluokka II.", 105.15, 105.42, "Luokka II. Katso ennen laskua"),
  ("Kyykoski", 105.6, "hard", "VAATIVA: vaikeusluokka III. Katso rannalta. Kanna, jos et ole kokenut.", 105.421, 105.75, "Vaativa, luokka III. Katso ensin"),
  ("Sulunkoski", 106.0, "hard", "Vaikeusluokka II, kaksi osaa.", 105.85, 106.4, "Luokka II. Katso ennen laskua"),
  ("Pajukosken niva", 113.67, "hard", "Valitse ennen Tirvaa pohjoinen haara eli Pajukoski, ei Ruunakoskea. Oppaan ohje: mene hirsisillan oikeanpuoleisesta aukosta, siirry sitten etuvasemmalle ja melo kahden ison kiven välistä. Varo laakeita pohjakiviä.", 113.45, 113.95, "Hirsisillan oikea aukko. Varo kiviä"),
  ("Pajukosken voimalaitos", 114.6, "carry", "HENGENVAARALLINEN: voimalaitos. Nouse maihin maantiesillan vasemmalla puolella olevalle laiturille. Kanto noin 250 m, ja vesille lähdetään vasemmalta alavirran laiturilta.", 114.42, 114.7, "Nouse maihin vasemmalle laiturille sillan luona"),
  ("Kiurinvirta", 118.097, "ok", "Vaikeusluokka I, virtapaikkoja noin 2 km matkalla.", 117.967, 120.167, "Helppoja virtapaikkoja"),
  ("Mankinvirta (Auvosenkoski)", 123.277, "ok", "Virtapaikka ilman vaikeusluokkaa.", 123.167, 123.417, "Virtapaikka"),
  ("Kepsunvirta", 124.267, "ok", "Vaikeusluokka I.", 124.067, 124.467, "Helppo virtapaikka"),
  ("Jyräänkosken pato", 134.667, "carry", "HENGENVAARALLINEN: pato. Ohitus on kaksiosainen. Nouse ensin vasemmalle, missä on vetolaite. Melo sitten sillan alle oikealle puolelle, vedä vene noin 10 m ja kanna portaat alas laiturille.", 134.367, 134.887, "Nouse maihin ennen patoa"),
  ("Jyräänjoen virta", 134.937, "ok", "Vaikeusluokka I padon jälkeen.", 134.888, 135.167, "Helppo virtapaikka"),
  ("Paaskoski", 135.867, "hard", "VAATIVA: vaikeusluokka III, sen jälkeen II. Katso rannalta. Opas neuvoo kiertämään keskellä olevat kaksi isoa kiveä oikealta.", 135.717, 136.317, "Vaativa, luokka III. Katso ensin"),
  ("Immastenkoski", 136.587, "hard", "Vaikeusluokka II.", 136.467, 136.767, "Luokka II. Katso ennen laskua"),
  ("Käyräjoen Myllykosken pato", 139.327, "carry", "HENGENVAARALLINEN: pato. Merkitty kantoreitti vasemmalla rannalla.", 139.067, 139.467, "Nouse maihin vasemmalle ennen patoa"),
  ("Kuusaanlammen virtapaikka", 152.717, "hard", "Merkitty virtapaikaksi. Reitti päättyy Kuusaanlammelle. Älä jatka Kymijoelle: siellä on voimalaitoksia.", 152.517, 152.917, "Reitti loppuu pian. Älä jatka Kymijoelle"),
 ],
 ranta=[
  ("Kannuskoski", 98.7, "Lähtöpaikka ennen myllypatoa. Paikka on suuntaa antava."),
 ],
 yo=[
 ],
)

K["mantyharju-repovesi"]=dict(
 nimi="Mäntyharju–Repovesi",
 gen="Mäntyharju–Repovesi-reitin",
 vali="Mäntyharju–Repovesi",
 a=0,
 b=50,
 vesi=[
  ("Pyhävesi, Mäntyharju", "14/l149721001y"),
  ("Juolasvesi, Voikoski", "14/l149131001y"),
 ],
 intro="Järvien ja kapeiden vuolteiden reitti Mäntyharjun rautatieasemalta Repoveden kansallispuistoon. Alkuosa sopii aloittelijoille, ja laavuja on useita. <b>Isot selät ovat raskaita tuulella.</b> Voikoskella on noin 700 m kantomatka.",
 lahde="Reitti: Mäntyharjun kunta ja Visit Mikkeli. Kosket ja kantopaikat OpenStreetMapista.",
 taso="osin",
 osat=[
  ("Mäntyharju–Miekankoski", 0, 12.7),
  ("Miekankoski–Voikoski", 12.7, 37.3),
  ("Voikoski–Repovesi", 37.3, 50),
 ],
 rap=[
  ("Pyhäkoski", 10.85, "ok", "Kapea virtapaikka, laavu vieressä. Vaikeudesta ei löytynyt tietoa.", 10.7, 11.0, "Virtapaikka. Katso ennen laskua"),
  ("Miekankoski", 12.7, "ok", "Virtapaikka sillan luona. Vaikeudesta ei löytynyt tietoa.", 12.5, 12.85, "Virtapaikka. Katso ennen laskua"),
  ("Voikosken pato", 37.5, "carry", "HENGENVAARALLINEN: pato ja koski. Kanna merkittyä reittiä, noin 700 m.", 37.12, 37.9, "Nouse maihin. Kanto noin 700 m"),
 ],
 ranta=[
  ("Mäntyharjun rautatieasema", 0, "Lähtöpaikka. Tänne pääsee junalla."),
 ],
 yo=[
 ],
 lisa="Repoveden kansallispuistossa saa yöpyä vain merkityillä paikoilla. Tarkista säännöt osoitteesta luontoon.fi.",
)

K["repovesi-verla"]=dict(
 nimi="Repovesi–Verla",
 gen="Repovesi–Verla-reitin",
 vali="Repovesi–Verla",
 a=0,
 b=27.2,
 vesi=[
  ("Verla", "14/q1408450y"),
  ("Vuohijärvi", "14/l149121001y"),
 ],
 intro="Puun tie: Repoveden kansallispuistosta Verlan vanhalle puupahvitehtaalle, joka on maailmanperintökohde. Enimmäkseen järviä. <b>Siikakosken ja Verlan voimalaitokset ovat vaarallisia.</b>",
 lahde="Reitti: Tervarumpu ja LIPAS. Padot OpenStreetMapista.",
 taso="linja",
 osat=[
  ("Repovesi–Siikakoski", 0, 20.4),
  ("Siikakoski–Verla", 20.4, 27.2),
 ],
 rap=[
  ("Pytinkikoski", 19.2, "hard", "Kapea kohta, joka on kartassa nimetty koskeksi. Kuvausta ei löytynyt.", 19.0, 19.4, "Kapea kohta. Katso ennen laskua"),
  ("Siikakosken voimalaitos", 20.38, "carry", "HENGENVAARALLINEN: voimalaitos ja pato. Nouse maihin hyvissä ajoin. Kantoreittiä ei ole merkitty lähteisiin, mutta tie kulkee aivan padon vieressä.", 19.95, 20.55, "Nouse maihin hyvissä ajoin ennen patoa"),
  ("Verlan pato ja voimalaitos", 27.2, "carry", "HENGENVAARALLINEN: pato ja voimalaitos. Reitti päättyy tähän. Nouse maihin kylän rannassa ennen patoa.", 26.85, 27.25, "Reitti päättyy. Nouse maihin ennen patoa"),
 ],
 ranta=[
 ],
 yo=[
 ],
 lisa="Repoveden kansallispuistossa saa yöpyä vain merkityillä paikoilla. Tarkista säännöt osoitteesta luontoon.fi.",
)

K["suolajarvi-karijarvi"]=dict(
 nimi="Karijärvi–Suolajärvi",
 gen="Karijärvi–Suolajärvi-reitin",
 vali="Jaala",
 a=0,
 b=25.4,
 vesi=[
  ("Pyhäjärvi, Jaala (lähin mittauspaikka)", "14/l141211004y"),
 ],
 intro="Jaalan järvien ja pienten jokien reitti alavirtaan. Alkuosa Karijärveltä Niskajärvelle on Jaalan Jaloisten melontareitti, jolla on laitureita ja kaksi taukopaikkaa. <b>Vaikein kohta on Myllyjoki</b> heti alkumatkalla. Vähällä vedellä alun joissa on paljon kiviä.",
 lahde="Koskitiedot: Jaalan Jaloisten Karijärvi–Niskajärvi-melontaopas. Reitin viiva: Kouvolan kaupunki, LIPAS.",
 taso="osin",
 osat=[
  ("Karijärvi–Hartola", 0, 7.0),
  ("Hartola–Huhdasjärven kylä", 7.0, 11.6),
  ("Huhdasjärvi–Suolajärvi", 11.6, 25.4),
 ],
 rap=[
  ("Välijoki", 2.95, "hard", "Lyhyt joki, jossa on virtaa ja kiviä. Heti sillan jälkeen pääsee maihin oikealle.", 2.8, 3.1, "Virtaa ja kiviä. Maihin pääsee sillan jälkeen oikealle"),
  ("Myllyjoki ja Myllykoski", 4.6, "carry", "Reitin vaikein kohta. Heti tien alituksen ja mutkan jälkeen on Myllykosken pohjapato: nouse maihin oikealle ja uita vene narulla pientä sivu-uomaa pitkin. Ennen Lapjärveä on matala silta, joka ohitetaan maitse oikealta, alle 20 m. Se on mökin pihassa, joten kulje rauhallisesti.", 4.1, 5.0, "Tien alituksen jälkeen oikealle rantaan"),
  ("Hartolanjoki, yläosa", 6.2, "ok", "Mutkainen joki. Varo kaatuneita ja matalalla olevia puita.", 5.7, 6.5, "Varo kaatuneita puita"),
  ("Hartolanjoki, alaosa", 6.95, "ok", "Rauhallinen joki. Korkealla vedellä yhden sillan alla pitää kumartua.", 6.55, 7.35, "Varo matalaa siltaa ja puita"),
  ("Huhdasjoki", 11.7, "ok", "Helppo jokiosuus. Kylätalon laituri on Sulansalmentien sillan jälkeen.", 11.05, 12.35, "Helppo jokiosuus"),
  ("Vesalanjoki", 15.08, "ok", "Lyhyt ja helppo, rannoilla jonkin verran kiviä.", 14.7, 15.45, "Helppo. Varo rannan kiviä"),
 ],
 ranta=[
  ("Aurantola", 0, "Melojien laituri ja pysäköinti, Herransaarentie 39."),
  ("Hartola", 7.0, "Melojien laituri kyläkaupan lähellä, Mäntyharjuntie 1265."),
  ("Huhdasjärven kylätalo", 11.6, "Melojien laituri. Pihassa saa yöpyä teltassa, kysy ensin."),
 ],
 yo=[
 ],
)

K["kimola"]=dict(
 nimi="Kimolan kanava–Voikkaa",
 gen="Kimolan kanavareitin",
 vali="Vuolenkoski–Voikkaa",
 a=0,
 b=30.3,
 vesi=[
  ("Pyhäjärvi, Jaala", "14/l141211004y"),
  ("Vuolenkoski", "14/q1406950y"),
  ("Voikkaa", "14/q1408650y"),
 ],
 intro="Vuolenkoskelta Kimolan kanavan ja Pyhäjärven kautta Voikkaalle. Leveitä vesiä, joilla liikkuu myös veneitä. Kanavassa on itsepalvelusulku, josta pääsee kajakilla.",
 lahde="Reitti: Kouvolan kaupunki, LIPAS. Sulun ohjeet: Kouvolan kaupunki ja Iitin rinki -reittiopas.",
 taso="linja",
 osat=[
  ("Vuolenkoski–Kimolan sulku", 0, 6.6),
  ("Kimola–Voikkaa", 6.6, 30.3),
 ],
 rap=[
  ("Kimolan sulku", 6.6, "hard", "Itsepalvelusulku, putous 12 m, ja kanavassa on myös tunneli. Odota laiturilla, vedä narusta ja melo sulkuun, kun vihreä valo palaa. Pidä kiinni laiturista ja pysy kaukana etuporteista. Kesto noin 30 minuuttia. Tarkista aukioloajat.", 6.2, 6.8, "Sulku. Odota laiturilla vihreää valoa"),
  ("Voikkaan voimalaitos", 30.3, "carry", "HENGENVAARALLINEN: Voikkaan voimalaitos on reitin lopun alapuolella. Älä jatka alavirtaan. Paikka on suuntaa antava.", 29.8, 30.32, "Reitti päättyy. Älä jatka voimalaitokselle"),
 ],
 ranta=[
 ],
 yo=[
 ],
)
