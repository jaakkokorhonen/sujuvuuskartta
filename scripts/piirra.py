"""Piirtää data-kansion visualisoinnit README:n kuvaksi kuva/sujuvuuskartta.svg.

Väriasteikko ja viivatyylit ovat samat kuin Sujuvuusvilkun kartassa, app/map.ts:
käänteinen turbo logaritmisena 3–140 km/h, kävely pisteinä, juoksu katkoviivana,
pyöräily viiva-pisteenä ja autoilu yhtenäisenä viivana.
"""
import json
import math
import pathlib

JUURI = pathlib.Path(__file__).resolve().parent.parent
ASKELEET = [3, 6, 8, 12, 15, 18, 25, 30, 40, 50, 60, 70, 80, 100, 120, 140]
VARIT = ["#9d1000", "#b11b06", "#cd310d", "#ed5215", "#fb6719", "#ff811d", "#ff9e22", "#fabf29",
         "#d7e135", "#b9f140", "#7dfd5e", "#5efc74", "#3ff293", "#25cdd0", "#2ca5f1", "#463699"]
# Sovelluksen dasharray-arvot ovat viivan leveyden kerrannaisia.
LEVEYS = 3
TYYLIT = {
    "walk": 'stroke-dasharray="0 6" stroke-linecap="round"',
    "running": f'stroke-dasharray="{2 * LEVEYS} {1.2 * LEVEYS}" stroke-linecap="butt"',
    "bicycle": f'stroke-dasharray="{3 * LEVEYS} {1.5 * LEVEYS} 0 {1.5 * LEVEYS}" stroke-linecap="round"',
    "car": 'stroke-linecap="round"',
}
NIMET = {"walk": "kävely", "running": "juoksu", "bicycle": "pyöräily", "car": "autoilu"}

def hex_rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))

def vari(kmh):
    """Sama kuin kartan interpolate ln-asteikolla askelten välillä."""
    x = math.log(max(0.1, kmh))
    if x <= math.log(ASKELEET[0]):
        return VARIT[0]
    for i in range(len(ASKELEET) - 1):
        a, b = math.log(ASKELEET[i]), math.log(ASKELEET[i + 1])
        if x <= b:
            t = (x - a) / (b - a)
            c0, c1 = hex_rgb(VARIT[i]), hex_rgb(VARIT[i + 1])
            return "#" + "".join(f"{round(p + (q - p) * t):02x}" for p, q in zip(c0, c1))
    return VARIT[-1]

def main():
    kohteet = []
    for tiedosto in sorted((JUURI / "data").glob("*.geojson")):
        kohteet += json.loads(tiedosto.read_text(encoding="utf-8"))["features"]
    W, H, REUNA, SELITE = 800, 600, 20, 70
    osat = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H + SELITE}" viewBox="0 0 {W} {H + SELITE}" font-family="sans-serif" font-size="12">',
            f'<rect width="{W}" height="{H + SELITE}" fill="#000"/>']
    if kohteet:
        pisteet = [c for k in kohteet for c in k["geometry"]["coordinates"]]
        lat0 = sum(p[1] for p in pisteet) / len(pisteet)
        kx = math.cos(math.radians(lat0))
        xs = [p[0] * kx for p in pisteet]
        ys = [p[1] for p in pisteet]
        leveys, korkeus = max(max(xs) - min(xs), 1e-9), max(max(ys) - min(ys), 1e-9)
        s = min((W - 2 * REUNA) / leveys, (H - 2 * REUNA) / korkeus)
        def proj(c):
            return (REUNA + (c[0] * kx - min(xs)) * s, H - REUNA - (c[1] - min(ys)) * s)
        # Sama tieosuus ja kulkutapa eri aikaikkunoissa piirretään yhtenä viivana,
        # jonka väri on aikaikkunoiden keskinopeuksien keskiarvo.
        ryhmat = {}
        for k in kohteet:
            avain = (json.dumps(k["geometry"]["coordinates"]), k["properties"]["mode"])
            ryhmat.setdefault(avain, []).append(k["properties"]["average_speed"])
        for (koordinaatit, mode), nopeudet in ryhmat.items():
            kmh = sum(nopeudet) / len(nopeudet) * 3.6
            d = " ".join(f"{x:.1f},{y:.1f}" for x, y in map(proj, json.loads(koordinaatit)))
            osat.append(f'<polyline points="{d}" fill="none" stroke="{vari(kmh)}" stroke-width="{LEVEYS}" {TYYLIT[mode]}/>')
    else:
        osat.append(f'<text x="{W / 2}" y="{H / 2}" fill="#fff" text-anchor="middle">Ei vielä julkaistuja visualisointeja.</text>')
    # Selite: väriasteikko askelineen ja kulkutapojen viivatyylit.
    y0, x0, x1 = H + 10, REUNA, W - REUNA
    osat.append('<defs><linearGradient id="asteikko">' + "".join(
        f'<stop offset="{(math.log(a) - math.log(3)) / (math.log(140) - math.log(3)):.4f}" stop-color="{c}"/>' for a, c in zip(ASKELEET, VARIT)) + '</linearGradient></defs>')
    osat.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="10" fill="url(#asteikko)"/>')
    for a in ASKELEET:
        x = x0 + (x1 - x0) * (math.log(a) - math.log(3)) / (math.log(140) - math.log(3))
        osat.append(f'<text x="{x:.1f}" y="{y0 + 24}" fill="#fff" text-anchor="middle">{a}</text>')
    osat.append(f'<text x="{x1}" y="{y0 + 38}" fill="#fff" text-anchor="end">km/h</text>')
    for i, (m, nimi) in enumerate(NIMET.items()):
        x = x0 + i * 120
        osat.append(f'<line x1="{x}" y1="{y0 + 50}" x2="{x + 40}" y2="{y0 + 50}" stroke="#fff" stroke-width="{LEVEYS}" {TYYLIT[m]}/>')
        osat.append(f'<text x="{x + 46}" y="{y0 + 54}" fill="#fff">{nimi}</text>')
    osat.append("</svg>")
    (JUURI / "kuva").mkdir(exist_ok=True)
    (JUURI / "kuva/sujuvuuskartta.svg").write_text("\n".join(osat) + "\n", encoding="utf-8")
    print(f"Piirretty {len(kohteet)} kohdetta.")

if __name__ == "__main__":
    main()
