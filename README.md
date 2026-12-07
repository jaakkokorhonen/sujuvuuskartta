# sujuvuuskartta

Sujuvuuskartta Sujuvuusvilkun käyttäjien itse julkaisemista reiteistä: kuljettujen tieosuuksien keskinopeus kulkutavoittain Sujuvuusvilkun tieverkolla. Ei aikaleimoja eikä raakadataa. Data ODbL, kartta CC BY 4.0.

![Sujuvuuskartta](https://jaakkokorhonen.github.io/sujuvuuskartta/sujuvuuskartta.svg)

## Kartan lukeminen

Väri kertoo keskinopeuden samalla asteikolla kuin Sujuvuusvilkun kartassa. Asteikko on käänteinen turbo logaritmisena 3–140 km/h, joten hidas on punainen ja nopea violetti. Kulkutapa erottuu viivatyylistä. Kävely on pisteinä, juoksu katkoviivana, pyöräily viiva-pisteenä ja autoilu yhtenäisenä viivana.

Kuvassa ei ole pohjakarttaa, vain julkaistut viivat. Kuva piirretään automaattisesti data-kansiosta, kun pull request on yhdistetty päähaaraan ja julkaistaan GitHub Pagesissa. Kuvaa ei tallenneta repoon.

## Aineisto

- Kansiossa [data](data) on yksi GeoJSON-tiedosto kutakin hyväksyttyä pull requestia kohden.
- Kohde on yksi kuljettu tieosuus eli segmentti risteyksestä seuraavaan. Sen viiva tulee Sujuvuusvilkun tieverkosta.
- Kohteen ominaisuudet ovat vain `average_speed`, keskinopeus metreinä sekunnissa, `mode`, kulkutapa `walk`, `running`, `bicycle` tai `car`, ja `time_window`, aikaikkuna viitenä merkkinä kuukausi 01–12, viikonpäivä 1–7 maanantaista alkaen ja tunti 00–23, esimerkiksi `12723` on joulukuun sunnuntai kello 23. Keskinopeus on saman tieosuuden, kulkutavan ja aikaikkunan kulkukertojen keskiarvo. Päivämäärää ja vuotta ei julkaista.
- Sallitut kentät on määritelty tiedostossa [schema/visualisointi.schema.json](schema/visualisointi.schema.json).

Visualisoinnit kerätään sovelluksella [Sujuvuusvilkku](https://github.com/jaakkokorhonen/sujuvuusvilkku).

## Lähettäminen

Katso [CONTRIBUTING.md](CONTRIBUTING.md). Ennen lähettämistä lue, mitä visualisointi paljastaa. Tietosuojaseloste on tiedostossa [TIETOSUOJASELOSTE.md](TIETOSUOJASELOSTE.md).

## Lähteet

- Tieverkon geometria © OpenStreetMapin tekijät, lisenssi [ODbL](https://opendatacommons.org/licenses/odbl/1-0/), https://www.openstreetmap.org/copyright.
- Tieverkon ominaisuudet Fintraffic, Digiroad, digitraffic.fi, lisenssi [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), https://tie.digitraffic.fi/roadnetwork/#/digiroad/2026_02/.
- Kevyen liikenteen väylien leveydet Helsingin kaupunki, lisenssi [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Lisenssit

- Kansio [data](data): Open Database License 1.0, [data/LICENSE.txt](data/LICENSE.txt).
- Kansio [kuva](kuva): Creative Commons Nimeä 4.0, [kuva/LICENSE.txt](kuva/LICENSE.txt).
- Koodi eli kansiot [scripts](scripts), [schema](schema) ja [.github](.github): GNU Affero General Public License 3.0 kuten Sujuvuusvilkussa, [LICENSE](LICENSE).
