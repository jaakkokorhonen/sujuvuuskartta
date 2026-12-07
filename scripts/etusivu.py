"""Tekee README.md:stä GitHub Pagesin etusivun _site/index.html.

Etusivulla on sama sisältö kuin README:ssä, joten kuvan metatiedot, kuten keräävä sovellus,
lähteet ja lisenssit, kulkevat kuvan mukana. Repon sisäiset suhteelliset linkit osoittavat
GitHubiin, ja kuva näytetään samasta Pages-kansiosta.
"""
import pathlib
import re
import sys

import markdown

JUURI = pathlib.Path(__file__).resolve().parent.parent
REPO = "https://github.com/jaakkokorhonen/sujuvuuskartta/blob/main/"
KUVA = "https://jaakkokorhonen.github.io/sujuvuuskartta/sujuvuuskartta.svg"


def main(kohde):
    teksti = (JUURI / "README.md").read_text(encoding="utf-8").replace(KUVA, "sujuvuuskartta.svg")
    runko = markdown.markdown(teksti)
    runko = re.sub(r'href="(?!https?:|#|mailto:)([^"]+)"', lambda m: f'href="{REPO}{m.group(1)}"', runko)
    sivu = f"""<!DOCTYPE html>
<html lang="fi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sujuvuuskartta</title>
<style>body{{font-family:system-ui,sans-serif;max-width:60rem;margin:2rem auto;padding:0 1rem;line-height:1.5}}img{{max-width:100%}}</style>
</head>
<body>
{runko}
</body>
</html>
"""
    pathlib.Path(kohde).write_text(sivu, encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "_site/index.html")
