"""Tarkistaa data-kansion GeoJSON-tiedostot skeemaa vasten.

Skeema estää ylimääräiset kentät ja rajaa koordinaatit Suomen alueelle.
Käyttö: python3 scripts/tarkista.py [tiedosto ...]. Ilman argumentteja tarkistetaan koko data-kansio.
"""
import json
import pathlib
import sys

from jsonschema import Draft202012Validator

JUURI = pathlib.Path(__file__).resolve().parent.parent

def main(polut):
    skeema = json.loads((JUURI / "schema/visualisointi.schema.json").read_text())
    tarkistin = Draft202012Validator(skeema)
    tiedostot = [pathlib.Path(p) for p in polut] or sorted((JUURI / "data").glob("*.geojson"))
    virheita = 0
    for tiedosto in tiedostot:
        try:
            data = json.loads(tiedosto.read_text(encoding="utf-8"))
        except ValueError as e:
            print(f"{tiedosto}: ei ole JSONia: {e}")
            virheita += 1
            continue
        for v in tarkistin.iter_errors(data):
            polku = "/".join(str(p) for p in v.absolute_path)
            print(f"{tiedosto}: {polku}: {v.message}")
            virheita += 1
    print(f"Tarkistettu {len(tiedostot)} tiedostoa, virheitä {virheita}.")
    return 1 if virheita else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
