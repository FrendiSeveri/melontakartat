"""Alustavat retkisuunnitelmat. Paivat: (alku km, alkupaikka, loppu km, loppupaikka, yöpyminen tai lopetus).
Kilometrit ovat kartan kilometrejä. sopii: hyva, varoen, vaativa. Muut luvut build.py laskee kartoista."""
OMA='Valmista yöpaikkaa ei ole kartalla. Sovi paikka etukäteen.'
S={}
def r(k,sopii,ydin,paivat,kulku,avoin):S[k]=dict(sopii=sopii,ydin=ydin,paivat=paivat,kulku=kulku,avoin=avoin)
r('vantaanjoki','varoen','Hyvinkäänkylästä Nurmijärvelle kahden laavun kautta. Kivikoita on paljon, joten kesällä vettä pitää olla riittävästi.',
 [(31.0,'Hyvinkäänkylä, Hyria',45.3,'Nukarinkosken laavu','Laavu on Nukarinkoskien kantomatkan varrella.'),(45.3,'Nukarinkosken laavu',56.0,'Pikkukosken laavu','Laavu joen rannalla. Lyhyt päivä, jonka alussa kannetaan loput Nukarinkoskista.'),(56.0,'Pikkukosken laavu',72.9,'Riipiläntien silta','Rantautumispaikka sillan luona.')],
 'Jätä toinen auto Riipiläntien sillalle.',['Onko vettä tarpeeksi kivikoille?','Saako laavuilla yöpyä teltassa?'])
r('keravanjoki','varoen','Ridasjärveltä Haarajoelle. Ensimmäinen päivä on lyhyt, koska kantoja on monta.',
 [(0,'Ridasjärven lähtöranta',9.0,'Kaukas',OMA),(9.0,'Kaukas',30.0,'Haarajoki','Nouse maihin hyvissä ajoin ennen Haarajoen patoa. Lemmenlaaksoon ei kannata jatkaa.')],
 'Haarajoelta pääsee junalla. Ridasjärvelle tarvitaan auto.',['Yöpaikka: Kaukasin seudulla on suojelualuetta','Onko Haarajoen pato jo purettu?','Joen vesitilanne'])
r('karvianjoki','varoen','Jylliltä Majankosken yläpuolelle. Pitkä ensimmäinen päivä ja yksi voimalaitoksen kierto.',
 [(32.9,'Jyllinkosken alapuoli',61.0,'Santaniemi',OMA),(61.0,'Santaniemi',84.1,'Veneskoski',OMA),(84.1,'Veneskoski',91.0,'Ennen Majankoskea','Nouse maihin hyvissä ajoin. Majankoski on vaarallinen.')],
 'Jätä toinen auto Majankosken yläpuolelle. Reitti on kaukana Helsingistä.',['Yöpaikat Santaniemessä ja Veneskoskella','Koskitiedot ovat vuodelta 1992'])
r('mustijoki','varoen','Nummisista Brasakselle. Päivämatkat ovat lyhyitä, mutta patoja ja kantoja on joka päivä.',
 [(35.6,'Nummisten uimaranta',47.3,'Tulipaikka Pornaisissa','Tulipaikka rannalla. Varmista yöpyminen.'),(47.3,'Tulipaikka Pornaisissa',62.0,'Tulipaikka ennen Vekkoskea','Tulipaikka rannalla. Varmista yöpyminen.'),(62.0,'Tulipaikka ennen Vekkoskea',75.1,'Ennen Brasaksen patoa','Nouse maihin ennen patoa.')],
 'Jätä toinen auto Brasaksen padon lähelle.',['Saako tulipaikoilla yöpyä?','Autopaikka Brasaksella'])
r('karjaanjoki','varoen','Pitkälänkosken laavulta Hiidenvedelle. Yö Vanjärven laavulla. Kaatuneita puita on paljon.',
 [(3.5,'Pitkälänkosken laavu',18.4,'Vanjärven laavu','Laavu ja lintutorni.'),(18.4,'Vanjärven laavu',25.6,'Hiidenvesi','Reitti päättyy järvelle.')],
 'Jätä toinen auto Hiidenveden rantaan.',['Rantautumispaikka Hiidenvedellä','Kaatuneiden puiden määrä'])
r('siuntionjoki','hyva','Helppo päiväretki Pappilasta merelle. Yksi kanto Sjundbyn linnan luona ja kaksi järveä.',
 [(28.52,'Pappila',43.07,'Pikkalan satama','Lopetus sataman ja Störsvikin rannan luona.')],
 'Jätä toinen auto Pikkalaan.',['Tuuli Tjusträskillä ja Vikträskillä'])
r('porvoonjoki','varoen','Orimattilasta Porvooseen. Joka päivälle on melontaoppaan telttapaikka, mutta kantoja on paljon.',
 [(34.21,'Luumyllynkosken alapuoli',56.88,'Savijoen telttapaikka','Telttapaikka ja grillikota oppaan mukaan.'),(56.88,'Savijoen telttapaikka',75.2,'Askolan telttapaikka','Telttapaikka oppaan mukaan. Raskas kantopäivä.'),(75.2,'Askolan telttapaikka',94.33,'Porvoo, vanha silta','Laituri vanhan sillan jälkeen.')],
 'Jätä toinen auto Porvooseen.',['Yöpyminen Pukkilan ja Askolan kunnilta','Kissakosken kantopuoli'])
r('koskenkylanjoki','varoen','Kaksi päivää yläosan järvillä. Vaikeat kosket ohitetaan autolla, ja kolmas päivä melotaan Rumpilasta merelle.',
 [(0,'Piikkistentien silta',14.1,'Vuorenmäen leirintäalue','Maksullinen leirintäalue. Varaa paikka.'),(14.1,'Vuorenmäen leirintäalue',28.75,'Pyhäjärven uimaranta','Aja illaksi Rumpilan uimarannalle, jossa yöpyminen on oppaan mukaan mahdollista.'),(53.65,'Rumpilan uimaranta',66.9,'Pernajanlahti','Reitti päättyy merelle.')],
 'Auto tarvitaan toisen päivän jälkeen koskiosuuden ohi.',['Auton siirto Pyhäjärveltä','Nousupaikka Pernajanlahdella'])
r('taasianjoki','varoen','Kimonkylästä Harsböleen. Harsböle–Tesjoki jätetään väliin, koska se on vaikea. Lopuksi helppo pätkä merelle.',
 [(0,'Kimonkyläntien silta',17.3,'Ennen Lindkoskea',OMA),(17.3,'Ennen Lindkoskea',37.9,'Ennen Harsbölen siltaa',OMA+' Siirry autolla Tesjoelle.'),(46.75,'Tesjoki',52.7,'Krokholmen','Veneluiska ja pysäköinti.')],
 'Auto tarvitaan Harsbölen ja Tesjoen välillä.',['Yöpaikat puuttuvat','Kasvillisuus alkumatkalla kesällä'])
r('tainionvirta','hyva','Hartolasta Sysmään jokea ja järviä pitkin. Ensimmäinen yö laavulla, toinen saaressa. Kolme patoa kannetaan ohi, ja Virtaankosken uusi koski katsotaan ensin rannalta.',
 [(0,'Koskenniska, Hartola',17.4,'Haavistonniemen laavu','Laavu, nuotiopaikka ja puucee. Pisin päivä, joten lähde aamulla.'),(17.4,'Haavistonniemen laavu',30.5,'Rouvasaari','Saari Nuoramoisjärvellä. Nuotiopaikka ja puucee.'),(30.5,'Rouvasaari',43.1,'Camping Sysmä','Leirintäalue. Tänne voi jäädä vielä yöksi.')],
 'Jätä toinen auto Camping Sysmään. Ajomatka Helsingistä on noin 180 km eli pidempi kuin toivomanne 150 km.',['Saako Haavistonniemessä ja Rouvasaaressa yöpyä ja tehdä tulen?','Saako Virtaankosken laskea, ja mistä se kannetaan ohi?','Tuuliennuste Harvalanselälle, Nuoramoisjärvelle ja Sysmän järviosuudelle','Auton yöpysäköinti Koskenniskassa ja Sysmässä'])
r('vanajavesi','hyva','Leppäkoskelta Hämeenlinnan läpi Vanajavedelle. Osuudella ei ole yhtään merkittyä patoa tai kantoa. Ensimmäinen yö on kunnan laavulla ja toinen leirintäalueella.',
 [(70.9,'Leppäkosken uimaranta',86.9,'Ämmännokan laavu','Kunnan laavu rannalla Harvialassa.'),(86.9,'Ämmännokan laavu',102.1,'Kirstulan Camping','Maksullinen leirintäalue järven toisella rannalla, noin 1 km karttaviivalta.'),(102.1,'Kirstulan Camping',117.8,'Vanajanniemi','Virkistysalue, jossa on laavu ja rantautumispaikka, noin 600 m karttaviivalta.')],
 'Jätä toinen auto Vanajanniemeen. Rannan pysäköintiin ajetaan maksullisen portin kautta. Turengissa ja Hämeenlinnassa on juna-asema lähellä jokea.',['Mahtuuko Kirstulaan teltta, ja mihin rantaan tullaan?','Vanajanniemen portti ja auton yöpysäköinti','Tuuli Vanajavedellä'])
r('loimijoki','varoen','Tammelasta Loimaalle peltomaisemassa. Molemmat yöpaikat ovat kunnan laavuja. Kolme patoa tai putousta kannetaan ohi, eikä kantopuolia tiedetä.',
 [(0.47,'Papinsillantie, Tammela',15.4,'Nirpanpuiston laavu','Kunnan laavu joen lähellä ennen Jokioisia.'),(15.4,'Nirpanpuiston laavu',32.2,'Kurjenmäen laavu, Ypäjä','Kunnan laavu, jonne tuodaan polttopuita.'),(32.2,'Kurjenmäen laavu, Ypäjä',47.7,'Loimaa','Lopeta ennen Loimaan patoja. Juna-asema on lähellä.')],
 'Loimaalta pääsee junalla.',['Kantopuolet Forssassa ja Jokioisissa','Saako laavuilla yöpyä teltassa?','Vedenkorkeus Loimaalla'])
r('paimionjoki','varoen','Somerolta Marttilan yläpuolelle. Vaikea koskisarja ohitetaan autolla, ja kolmas päivä melotaan Marttilasta Juvalle.',
 [(0.1,'Myllylammen uimaranta, Somero',14.65,'Patakosken alapuoli',OMA),(14.65,'Patakosken alapuoli',34.7,'Ennen Purhalankoskea',OMA+' Siirry autolla Marttilaan.'),(37.8,'Marttila',48.0,'Ennen Juvan voimalaitosta','Nouse maihin vasemmalle.')],
 'Auto tarvitaan Purhalan ja Marttilan välillä.',['Yöpaikat puuttuvat','Vesillelasku Marttilassa','Veden määrä: Someron pato on purettu'])
r('aurajoki','hyva','Lyhyt päiväretki Vanhalinnasta Turun keskustaan. Halisten pato kannetaan ohi. Helpoin versio on meloa Halisiin ja takaisin.',
 [(14.9,'Liedon Vanhalinna',22.7,'Turun keskusta','Nousupaikka keskustan laitureilla. Valitse se etukäteen.')],
 'Turusta pääsee bussilla takaisin Lietoon.',['Nousupaikka keskustassa'])
r('kymijoki-lansi','vaativa','Inkeroisista Hirvikosken yläpuolelle laavulta laavulle. Iso joki. Ahvio ja Hirvivuolle kannetaan ohi, jos kokemusta ei ole.',
 [(0,'Inkeroisten lauttaranta',10.4,'Susikosken laavu','Kunnan laavu, tulisija, wc ja polttopuut, noin 200 m rannasta.'),(10.4,'Susikosken laavu',21.2,'Kultaan laavu','Katos, wc ja puuliiteri. Paikkaa hoitaa yhdistys.'),(21.2,'Kultaan laavu',33.8,'Ennen Hirvikoskea','Nouse maihin oikealle hyvissä ajoin.')],
 'Inkeroisissa on juna-asema. Jätä toinen auto Hirvikoskelle.',['Onko ryhmällä kokemusta virtaavasta vedestä?','Virtaama ennen lähtöä','Saako laavuilla yöpyä teltassa?'])
r('kymijoki-ita','vaativa','Inkeroisista Pernoon koskien yläpuolelle. Pernoon kosket jätetään kokeneille.',
 [(0,'Inkeroisten lauttaranta',16.0,'Kuovinkallio','Tulipaikka ennen Ahviota.'),(16.0,'Kuovinkallio',24.5,'Ennen Pernoon Myllykoskea','Nouse maihin ennen koskea.')],
 'Inkeroisissa on juna-asema. Jätä toinen auto Pernooseen.',['Nousupaikka ennen Pernoota','Virtaama ennen lähtöä'])
r('hauho','hyva','Kolme rauhallista päivää järvillä ja pienillä joilla. Virallisen reittikuvauksen mukaan koskia ei ole, mutta isoilla selillä tuuli ratkaisee.',
 [(0,'Sairialan uimaranta, Tuulos',5.8,'Leheen laavu','Laavu rannassa. Lyhyt aloituspäivä, joten ehditte ajaa paikalle samana päivänä.'),(5.8,'Leheen laavu',18.1,'Iloranta','Maatilamatkailupaikka. Varaa yö etukäteen.'),(18.1,'Iloranta',32.9,'Hauhon venesatama','Reitti päättyy kirkonkylään.')],
 'Jätä auto Hauhon satamaan. Lähtöpaikalle pääsee toisella autolla tai bussilla Hämeenlinnan kautta.',['Saako Leheen laavulla yöpyä ja tehdä tulen?','Saako Ilorantaan teltan, ja mihin rantaan tullaan?','Tuuliennuste Pyhäjärvelle, Iso-Roineelle ja Hauhonselälle','Bussivuorot ja auton yöpysäköinti'])
r('kymenkaanne','varoen','Kukkasjärveltä Vuolenkoskelle järviä ja pieniä jokia. Alkumatkan kapeat purot jätetään väliin. Lopussa Kymijoki melotaan vastavirtaan.',
 [(5.8,'Kukkasjärventie',13.7,'Salajärven saaret','Luonnonsaari ilman rakenteita. Leiriydy jokaisenoikeuksilla, ei tulta ilman lupaa.'),(13.7,'Salajärven saaret',30.1,'Arramajan alue','Leirikeskus. Kysy yöpymisestä etukäteen.'),(30.1,'Arramajan alue',43.5,'Ennen Vuolenkoskea','Kilkkilän farmin laituri. Kylään on noin 1,3 km kannettavaa.')],
 'Jätä toinen auto Vuolenkosken kyläkeskuksen pysäköintialueelle.',['Vesillelasku Kukkasjärventiellä','Yöpyminen Arramajassa','Kymijoen virta ennen Vuolenkoskea'])
r('valivayla','varoen','Kannuskoskelta Käyrälammelle. Ensimmäinen yö laavulla, toinen autiotuvalla. Vaikeat kosket ja padot kannetaan ohi.',
 [(1.95,'Ruokokosken alapuoli',10.2,'Taikinakosken laavu','Kunnan laavu, tulisija, laituri, wc ja polttopuut.'),(10.2,'Taikinakosken laavu',23.6,'Mankin autiotupa','Avoin tupa, laituri ja wc. Tuvassa on kahden hengen laveri.'),(23.6,'Mankin autiotupa',38.3,'Käyrälampi','Uimaranta. Leirintäalue on noin 800 m päässä.')],
 'Jätä toinen auto Käyrälammelle. Ajomatka Helsingistä on noin 170 km.',['Kyykosken ja Paaskosken kantoreitit','Saako teltan pystyttää Taikinakoskelle ja Mankkiin?','Rantautuminen Käyrälammella'])
r('mantyharju-repovesi','hyva','Mäntyharjun asemalta Voikoskelle. Järviä ja pari virtapaikkaa. Voikosken pitkää kantoa ei tarvita, koska retki päättyy ennen sitä.',
 [(0,'Mäntyharjun rautatieasema',10.8,'Pyhäkosken laavu','Kunnan laavu, noin 450 m reitistä.'),(10.8,'Pyhäkosken laavu',20.8,'Pieni Linnasaari','Reittioppaan yöpymispaikka saaressa. Keittokatos, laituri ja puucee.'),(20.8,'Pieni Linnasaari',37.1,'Ennen Voikosken patoa','Nouse maihin ennen patoa.')],
 'Lähtöön pääsee junalla. Jätä auto Voikoskelle. Ajomatka Helsingistä on noin 200 km.',['Pienen Linnasaaren tarkka paikka','Tuuli isoilla selillä','Auton jättäminen Voikoskelle'])
r('repovesi-verla','varoen','Repovedeltä Verlan tehdaskylään. Siikakosken voimalaitos kannetaan ohi.',
 [(0,'Repoveden Kuutinlahti',14.0,'Puoliväli ennen Siikakoskea',OMA+' Kansallispuistossa saa yöpyä vain merkityillä paikoilla.'),(14.0,'Puoliväli ennen Siikakoskea',26.8,'Verla, ennen patoa','Nouse maihin kylän rannassa ennen patoa.')],
 'Jätä toinen auto Verlaan. Reitti on yli 150 km Helsingistä.',['Yöpaikka puolivälissä','Siikakosken kantoreitti'])
r('kimola','varoen','Vuolenkoskelta Hiidensaareen ja Voikkaan yläpuolelle. Leveää vettä ja yksi itsepalvelusulku, josta pääsee kajakilla.',
 [(0,'Huutotöyryn veneluiska',21.2,'Hiidensaaren virkistysalue','Virkistysalue ja rantautumispaikka.'),(21.2,'Hiidensaaren virkistysalue',30.3,'Pohjanmäen veneluiska','Älä jatka Voikkaan voimalaitokselle.')],
 'Jätä toinen auto Pohjanmäen veneluiskalle.',['Sulun aukioloajat lähtöpäivänä','Saako Hiidensaaressa yöpyä teltassa?'])
r('suolajarvi-karijarvi','varoen','Karijärveltä Niskajärvelle alavirtaan, pieniä jokia ja suojaisia järviä. Yö Huhdasjärven kylätalolla. Alussa on vaikea Myllyjoki, ja vähällä vedellä kiviä on paljon.',
 [(0,'Aurantola, Karijärvi',11.6,'Huhdasjärven kylätalo','Telttailu pihassa, laituri ja kuivakäymälät. Soita etukäteen.'),(11.6,'Huhdasjärven kylätalo',20.0,'Niskajärvi, Lehtisaari','Käänny tässä länteen Repojotoksen melontasatamaan, vielä noin 3–4 km.')],
 'Jätä auto Repojotoksen melontasatamaan, jossa on turvallinen pysäköinti. Sieltä saa kuljetuksen lähtöpaikalle.',['Veden määrä alkumatkan joissa','Teltta kylätalon pihaan','Kuljetus ja sen hinta'])
