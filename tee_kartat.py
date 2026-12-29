#!/usr/bin/env python3
"""Tekee kaikki kartat uudelleen. Käyttö: python3 tee_kartat.py [joki ...]"""
import subprocess, sys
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

KAIKKI = list(JOET) + REITIT
valitut = sys.argv[1:] or KAIKKI
vaarat = [j for j in valitut if j not in KAIKKI]
if vaarat:
    sys.exit(f"Tuntematon joki: {', '.join(vaarat)}. Vaihtoehdot: {', '.join(KAIKKI)}")
with ThreadPoolExecutor() as ex:
    tulokset = list(ex.map(tee, valitut))
print("\n".join(tulokset))
sys.exit(any(t.startswith("VIRHE") for t in tulokset))
