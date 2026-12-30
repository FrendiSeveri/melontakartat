#!/usr/bin/env python3
"""Tekee kaikki kartat uudelleen. Käyttö: python3 tee_kartat.py [joki ...]"""
import json, math, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

JUURI = Path(__file__).resolve().parent
TYO = JUURI / "tyotiedostot"
JOET = {"keravanjoki": "Keravanjoki", "karvianjoki": "Karvianjoki", "vantaanjoki": "Vantaanjoki", "mustijoki": "Mustijoki", "karjaanjoki": "Karjaanjoki", "siuntionjoki": "Siuntionjoki", "porvoonjoki": "Porvoonjoki"}
YLEINEN = TYO / "yleinen"  # näiden reittien tiedot ovat tiedostossa yleinen/reitit.py
REITIT = sorted(p.name[:-len("_linja.json")] for p in YLEINEN.glob("*_linja.json"))
VIEWPORT = '<meta name="viewport"'
NOINDEX = '<meta name="robots" content="noindex">'

def tee(joki):
    tulos = rakenna(joki)
    if tulos.startswith("valmis"):  # Päiväkirja-nappi avaa päiväkirjan saman reitin kohdalta
        p = JUURI / f"{joki}.html"
        p.write_text(p.read_text("utf-8").replace("/*SLUG*/", joki), "utf-8")
    return tulos

def rakenna(joki):
    if joki in REITIT:
        r = subprocess.run([sys.executable, "-X", "utf8", "build.py", joki], cwd=YLEINEN, capture_output=True, text=True, encoding="utf-8")
        return f"VIRHE {joki}:\n{r.stderr}" if r.returncode else f"valmis: {joki}"
    kansio = TYO / joki
    r = subprocess.run([sys.executable, "-X", "utf8", "build.py"], cwd=kansio, capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        return f"VIRHE {joki}:\n{r.stderr}"
    for paate in ("html", "gpx"):
        lahde = kansio / (f"{JOET[joki]}-kartta.html" if paate == "html" else f"{JOET[joki]}.gpx")
        teksti = lahde.read_text("utf-8")
        if paate == "html":
            teksti = teksti.replace(VIEWPORT, NOINDEX + VIEWPORT, 1)
        (JUURI / f"{joki}.{paate}").write_text(teksti, "utf-8")
    return f"valmis: {joki}"

def etusivun_reitit():
    """Kirjoittaa reitit.js:n: jokaisen reitin karkea viiva ja numeron paikka etusivun karttaan."""
    slugit = re.findall(r'<a class="k" href="([a-z-]+)\.html"', (JUURI / "index.html").read_text("utf-8"))
    xy = lambda p: (p[1] * math.cos(math.radians(61)) * 111.2, p[0] * 111.2)  # km
    viivat = {}
    for slug in slugit:
        data = json.loads(re.search(r"^const A=(.*);$", (JUURI / f"{slug}.html").read_text("utf-8"), re.M).group(1))
        viivat[slug] = []
        for osuus in data["segs"]:
            harva = osuus["g"][:1]
            for p in osuus["g"]:
                if math.dist(xy(p), xy(harva[-1])) > 0.25:
                    harva.append(p)
            viivat[slug].append([[round(z, 4) for z in p] for p in harva + osuus["g"][-1:]])
    # Numerot reitin varrelle mahdollisimman kauas toisistaan
    ehdokkaat = {s: [p for v in vs for p in v] for s, vs in viivat.items()}
    paikka = {s: e[len(e) // 2] for s, e in ehdokkaat.items()}
    for _ in range(6):
        for s, e in ehdokkaat.items():
            muut = [xy(p) for t, p in paikka.items() if t != s]
            paikka[s] = max(e[::4], key=lambda p: min(min(math.dist(xy(p), m) for m in muut), 30))
    tulos = {s: {"v": viivat[s], "p": paikka[s]} for s in slugit}
    (JUURI / "reitit.js").write_text("const REITIT=" + json.dumps(tulos, separators=(",", ":")) + ";\n", "utf-8")

KAIKKI = list(JOET) + REITIT
valitut = sys.argv[1:] or KAIKKI
vaarat = [j for j in valitut if j not in KAIKKI]
if vaarat:
    sys.exit(f"Tuntematon joki: {', '.join(vaarat)}. Vaihtoehdot: {', '.join(KAIKKI)}")
with ThreadPoolExecutor() as ex:
    tulokset = list(ex.map(tee, valitut))
print("\n".join(tulokset))
if not any(t.startswith("VIRHE") for t in tulokset):
    etusivun_reitit()
    r = subprocess.run([sys.executable, "-X", "utf8", "build.py"], cwd=TYO / "suunnitelmat", capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        sys.exit("VIRHE suunnitelmat:\n" + r.stderr)
sys.exit(any(t.startswith("VIRHE") for t in tulokset))
