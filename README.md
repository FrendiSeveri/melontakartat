# Melontakartat

Satelliittikartat Vantaanjoesta, Keravanjoesta, Karvianjoesta, Mustijoesta, Karjaanjoesta, Siuntionjoesta, Porvoonjoesta ja 16 muusta Etelä-Suomen reitistä: kosket, padot, rantautumispaikat ja ohitukset.

Sivu: https://frendiseveri.github.io/melontakartat/

## Näin muutat karttoja

Tarvitset vain Python 3:n. Lisäkirjastoja ei ole.

1. Lataa projekti: `git clone https://github.com/FrendiSeveri/melontakartat.git`
2. Muokkaa tiedostoja kansiossa `tyotiedostot/`.
3. Tee kartat: `python3 tee_kartat.py` (tai vain yksi: `python3 tee_kartat.py vantaanjoki`)
4. Katso tulos: `python3 -m http.server 8000` ja avaa http://localhost:8000
5. Tallenna muutos (`git add`, `git commit`, `git push`). Sivu päivittyy `main`-haarasta muutamassa minuutissa.

**Älä muokkaa juuren karttoja (`vantaanjoki.html` jne.) tai GPX-tiedostoja käsin.** `tee_kartat.py` kirjoittaa ne aina uudelleen. `index.html` on tavallinen käsin muokattava sivu. Sen kartan viivat ovat tiedostossa `reitit.js`, jonka `tee_kartat.py` tekee listassa olevista reiteistä.

## Mitä missäkin on

| Tiedosto | Sisältö |
|---|---|
| `tyotiedostot/pohja.html` | Kaikkien karttojen yhteinen ulkoasu ja toiminnot (Leaflet), myös Näytä sijaintini |
| `tyotiedostot/<joki>/build.py` | Joen kosket ja ohjeet (`RAP`), osuudet (`segs`) ja rantautumispaikat |
| `tyotiedostot/<joki>/lib.py` | Jokilinja ja kilometrien laskeminen |
| `tyotiedostot/<joki>/*.json` | OpenStreetMapista haettu aineisto |
| `tyotiedostot/suunnitelmat/suunnitelmat.py` | Retkisuunnitelmat: päivät, yöpaikat ja selvitettävät asiat. `suunnitelmat.html` tehdään näistä |
| `tyotiedostot/suunnitelmat/tarkat.py` | Tarkemmat suunnitelmat reitti kerrallaan (nyt Hauho ja Tainionvirta) |
| `tyotiedostot/suunnitelmat/maa.json` | Maanomistus reiteittäin (Maanmittauslaitoksen kiinteistörajat ja suojelualueet, katsottu 29.12.2026) |
| `tyotiedostot/suunnitelmat/tausta.py`, `tausta.js` | Päiväkirjan taustakartta: maakunnat (Tilastokeskus, CC BY 4.0), järvet ja paikat (OpenStreetMapin tekijät, ODbL) |
| `tyotiedostot/suunnitelmat/pohja.html`, `muistio.js` | Suunnitelmasivun ulkoasu. `muistio.js` on vain yksityisessä päiväkirjassa |
| `tyotiedostot/yleinen/reitit.py` | 16 muun reitin kosket, osuudet, tekstit ja vedenkorkeuden linkit |
| `tyotiedostot/yleinen/build.py` | Tekee kartan yhdestä `reitit.py`:n reitistä |
| `tyotiedostot/yleinen/<reitti>_*.json` | Reitin linja, kohteet ja ohituspolut |

Kosken rivi on muotoa `(nimi, joen kilometri, taso, ohje)`. Tasot: `carry` = kanna ohi, `hard` = vaikea, `ok` = laskettava.

Jokaisella koskella on lisäksi rivi `NAYTTO`-listassa, samassa järjestyksessä: `(maihinnousun tai kosken alun km, kosken lopun km, lyhyt ohje)`. Seuraavan kosken näyttö laskee matkan ensimmäiseen kilometriin, joten merkitse se mieluummin liian aikaiseksi kuin liian myöhäiseksi. Jos lisäät kosken, lisää rivi molempiin listoihin.

Vedenkorkeuden linkit ovat jokaisen joen `build.py`:n `VESI`-listassa. Ensimmäinen aukeaa kartan Vedenkorkeus-napista. Etusivun linkki on erikseen tiedostossa `index.html`.

Karvianjoen, Vantaanjoen, Mustijoen, Karjaanjoen, Siuntionjoen ja Porvoonjoen `build.py` korvaa `pohja.html`:n Keravanjoki-tekstejä omillaan (`rp(...)`). Jos muutat niitä tekstejä pohjassa, päivitä myös korvaukset. Muuten skripti pysähtyy virheeseen.

## Turvallisuus

Kartan mukaan melotaan oikeasti. Tarkista erityisesti patojen maihinnousupaikat ja se, kummalla rannalla ne ovat. Osa paikoista on arvioitu opaskartoista, ja se lukee kohteen tekstissä. Karvianjoen koskitiedot ovat vuodelta 1992.

## Lähteet

- Joet ja kohteet: © [OpenStreetMapin tekijät](https://www.openstreetmap.org/copyright), ODbL
- Vantaanjoki ja Keravanjoki: VHVSY, Virkisty Vantaanjoella / Keravanjoella (2025)
- Mustijoki: Itä-Uudenmaan ja Porvoonjoen vesien- ja ilmansuojeluyhdistys, Mustijoen melontareitti (2021)
- Karvianjoki: Karvianjoen vesistön melontareitit (1992)
- Karjaanjoki (Vanjoki): virallista melontaopasta ei löytynyt. Tiedot on koottu melojien kertomuksista 2019–2022 ([kohinaa.com](http://www.kohinaa.com/keskustelu/viewtopic.php?t=4982), melontareitit.com, [patikalla.com](https://patikalla.com/2021/05/13/vanjoki-hiidenvesi-18-4-19-4-tulvapeltoa-ja-esterataa/), [Katiskan foorumi](https://foorumi.katiska.eu/t/pyhajarvi-karjaanjoki-vanjoki-hiidenvesi/1333)), [Karkkilan kaupungilta](https://karkkila.fi/ruukkimuseo/karkkilan-koskireitti/), [Virholta](https://virho.fi/karkkilan-maijalankoskea-elvytetaan-saadaanko-isot-vaelluslohikalat-takaisin/), LUVYn julkaisusta 264/2016 ja [Wikipediasta](https://fi.wikipedia.org/wiki/Karjaanjoen_vesist%C3%B6alueen_kosket_ja_padot). Maihinnousurannat on katsottu kartasta ja satelliittikuvasta.
- Siuntionjoki: yhtenäistä virallista melontaopasta ei löytynyt. Koskien paikat [ELY-keskuksen päätösluonnoksesta 2024](https://www.sipoo.fi/wp-content/uploads/2024/07/Paatosluonnos-pdf.pdf), kuvaukset [Koskimelonta.comista](https://koskimelonta.com/kosket/siuntionjoki-myllykyla-evitskogintie/), [avisuora.comista](https://avisuora.com/2017/03/31/paakaupunkiseudun-jokireittiopas-15-jokea/), [Retkipaikasta](https://retkipaikka.fi/voivatko-nama-maisemat-olla-suomesta-siuntionjoen-reitti-melojan-silmin/), [Henri Korhosen blogista](https://henrikorhonen.wordpress.com/2014/05/06/siuntionjoki-paasta-paahan-melonta-2012/), [Avokanoottiyhdistykseltä](https://avokanoottiyhdistys.nettisivut.fi/tapahtumat/siuntionjoki-nummenjoki/), LUVYn raportista 626/2017 ja [Wikipediasta](https://fi.wikipedia.org/wiki/Siuntionjoki). Pappilan alapuoliset maihinnousupaikat OpenStreetMapista. Osa yläosan rannoista on katsottu vain satelliittikuvasta.
- Porvoonjoki: [Porvoonjoen melontareitti -opas](https://vesi-ilma.fi/wp-content/uploads/2026/10/PorvoonjoenMelontareitti.pdf) (Itä-Uudenmaan ja Porvoonjoen vesien- ja ilmansuojeluyhdistys, 2021), Wikipedia ja joen kalataloudellinen yhteistarkkailu. Osa koskien paikoista on katsottu satelliittikuvasta.
- 16 muuta reittiä: reittilinjat [LIPAS-palvelusta](https://www.lipas.fi/) (Jyväskylän yliopisto) ja OpenStreetMapista. Koskitietojen lähde lukee jokaisen kartan alareunassa ja `reitit.py`:n `lahde`-kentässä. Tärkeimmät:
  - Koskenkylänjoki ja Taasianjoki: Itä-Uudenmaan ja Porvoonjoen vesien- ja ilmansuojeluyhdistyksen melontaoppaat ([Koskenkylänjoki](https://vesi-ilma.fi/wp-content/uploads/2026/10/Koskenkylanjoen_melontareitti.pdf), [Taasianjoki](https://vesi-ilma.fi/wp-content/uploads/2026/07/Taasianjoen_melontareitti.pdf))
  - Tainionvirta: [Visit Päijänne](https://visitpaijanne.fi/aktiviteetit/retkeilyreitit/tainionvirran-melontareitti-43-km/)
  - Vanajavesi ja Hauho: [Visit Häme](https://visithame.fi/lipas_kohde/vanajaveden-melontareitti/) ja [Vanajavesikeskus](https://www.vanajavesi.fi/2018/wp-content/uploads/2019/09/vanajaveden_melontareitti.pdf)
  - Loimijoki: [Vanajavesikeskus](https://www.vanajavesi.fi/2018/wp-content/uploads/2020/04/loimijokireitti.pdf)
  - Paimionjoki: [paimionjoki.fi](https://paimionjoki.fi/paimionjoki/koskialueet) ja [Retki ja reissu](https://retkijareissu.com/2025/06/04/paimionjoki-melontavaellus/)
  - Aurajoki: [Tammireitit](https://tammireitit.fi/aurajoenmelonta)
  - Kymenkäänne: [Visit Lahti](https://visitlahti.fi/wp-content/uploads/2026/05/kymenkaanteen_melontareitit_a3.pdf)
- Satelliittikuva: Esri, Maxar, Earthstar Geographics
