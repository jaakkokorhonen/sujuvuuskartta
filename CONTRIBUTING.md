# Visualisoinnin lähettäminen

## Mitä visualisointi paljastaa

Visualisointi julkaistaan avoimessa repossa kaikkien nähtäväksi. Lue tämä ennen lähettämistä.

- **Reitit.** Toistuvat tieosuudet näyttävät, missä kuljet, esimerkiksi työmatkan ja harrastusten paikat.
- **Kodin alue.** Sujuvuusvilkku ei tallenna ensimmäistä tieosuutta, mutta monen matkan tieosuudet kasautuvat kodin ympärille ja näyttävät kodin alueen. Rajaa kodin alue pois ennen lähettämistä.
- **Nopeudet.** Autoilun keskinopeus voi näyttää ylinopeuden tieosuudella, jonka nopeusrajoitus tiedetään.
- **Kulkutapa.** Näkyy, kävelitkö, juoksitko, pyöräilitkö vai ajoitko.
- **Aikaikkuna.** Jokaisessa kohteessa on kenttä `time_window`, joka kertoo kuukauden, viikonpäivän ja tunnin, esimerkiksi `12723` on joulukuun sunnuntai kello 23–24 Suomen aikaa. Päivämäärää ja vuotta ei julkaista, joten kohde ei yksilöi kulkukertaa, mutta toistuva aikaikkuna näyttää, mihin aikaan kuljet tietyllä tieosuudella.
- **Lähettäjä.** Pull request näyttää GitHub-tilisi, joten visualisointi yhdistyy tiliisi.

Aikaleimoja ja kulkukertojen määrää ei julkaista. Tarkistus hylkää tiedoston, jossa ne ovat.

## Lähettäminen

1. Valitse Sujuvuusvilkun ⋮-valikosta "Vie visualisointi" ja valitse kartalta mukaan tulevat postinumeroalueet. Sovellus tallentaa Lataukset-kansioon tiedoston `sujuvuus-<8 merkkiä>.geojson`, jonka nimi ei kerro aikaa, ja avaa selaimessa tämän repon lataussivun https://github.com/jaakkokorhonen/sujuvuuskartta/upload/main/data.
2. Valitse lataussivulla tallennettu tiedosto. Koska sinulla ei ole repoon kirjoitusoikeutta, GitHub forkkaa repon tilillesi.
3. Ehdota muutosta pull requestina. Lähettämällä julkaiset visualisoinnin repon lisenssillä, [GitHubin käyttöehtojen kohta D.6](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service#6-contributions-under-repository-license).
4. Tarkistus ajetaan automaattisesti. Se tarkistaa skeeman, ylimääräiset kentät ja että geometria on Suomen alueella. Tiedoston koolle ei ole rajaa. Käyttäjä 7.12.2026: "jos tulee liikaa dataa, rendataan readmen kuva pipelinessä. mutta ei se ole syy olla ottamatta dataa vastaan".
5. Repon ylläpitäjä katselmoi ja yhdistää pull requestin. Yhdistämisen jälkeen README:n kuva piirretään uudelleen.

Paikallinen tarkistus:

```sh
pip install jsonschema==4.25.1
python3 scripts/tarkista.py data/sujuvuus-1a2b3c4d.geojson
```

Kansiossa [esimerkki](esimerkki) on keksitty esimerkkitiedosto. Se ei ole oikeaa reittidataa eikä se näy kartalla.

## Poisto

Voit pyytää visualisointisi poistoa, katso [TIETOSUOJASELOSTE.md](TIETOSUOJASELOSTE.md). Poisto poistaa tiedoston repon nykyisestä versiosta ja kartasta. **Poisto ei poista tietoa Gitin historiasta.** Aiemmat commitit, forkit ja muiden tekemät kopiot säilyttävät tiedoston.
