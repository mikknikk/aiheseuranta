# Aiheseuranta

Tämä repositorio on Aiheseurain-ohjelmiston käyttäjäkohtainen instanssi. Se sisältää tämän instanssin aiheet, profiilit, tehtävätyypit, lähderekisterin, seurannan tilan, ajotiedot, toimitukset ja julkaistavat RSS-syötteet.

## Repositorion vastuuraja

- **Tämä repositorio** sisältää instanssikohtaiset määritykset ja tiedot.
- **[Aiheseurain-ohjelmisto](https://github.com/mikknikk/aiheseurain)** sisältää yhteisen ohjelmistokoodin, skeemat, uudelleenkäytettävät työnkulut, yhteiset promptit ja käyttöliittymät.
- Instanssi käyttää ohjelmistorepositoriossa määriteltyä täsmällistä commit-revisiota. Käytettävä revisio määritellään tiedostossa `config/software.json`.
- Instanssin käynnistystyönkulku kutsuu ohjelmistorepon täsmälliseen commit-SHA:han kiinnitettyä uudelleenkäytettävää validointityönkulkua. Yhteinen SHA-tarkistuslogiikka ja sen testit ylläpidetään vain ohjelmistorepossa; tarkistus lukee instanssirepon omat määritystiedostot.

## Käyttöönoton tila

Instanssin perustietojen ja ohjelmistorevision kiinnityksen validointi on nyt toteutettu. Varsinaista aiheiden seurantaa, vastaanottoa, RSS-julkaisua, Valvomoa tai RSS-lukijaa ei ole otettu käyttöön, eikä niitä saa pitää toimivina ennen vastaavien työnkulkujen ja tarkistusten toteutusta ja testausta.

Instanssirepon GitHub-metatieto ilmoittaa 30.11.2026 `has_pages: false` ja `homepage: null`; Pages-julkaisu on siten tällä hetkellä pois käytöstä. Aiempi Pages-build ja -deploy -ajo 46488816879 valmistui onnistuneesti ennen nykyisen asetustilan tarkistusta. Uutta Pages-julkaisua ei oteta käyttöön ennen kuin erikseen muodostetun ja validoidun julkisen aineiston julkaisuketju on toteutettu.

## Tietoturva ja julkisuus

Tämä repositorio on julkinen. Älä koskaan tallenna tänne salasanoja, API-avaimia, käyttöoikeustunnisteita, henkilötietoja tai muuta luottamuksellista aineistoa. Kaikki tänne commitoitu sisältö ja historia ovat julkisia. Katso [SECURITY.md](SECURITY.md).

## Hakemistorakenne

- `.github/workflows/`: instanssin käynnistys- ja validointityönkulku.
- `config/`: instanssin perustiedot ja ohjelmistokiinnitys sekä myöhemmin aiheet, profiilit ja tehtävätyypit.
- `scripts/`: instanssin ohjelmistorevision kiinnityksen tarkistus.
- `tests/`: ohjelmistorevision kiinnityksen testit.
- `docs/`: instanssin toimintaa ja tietorakenteita kuvaava dokumentaatio.
- `data/`: myöhemmin tehtäväpyynnöt, seurantatila, lähderekisteri, ajot, tapahtumat ja toimitukset.
- `feeds/`: hyväksytyt RSS-syötteet aihe- ja tehtävätyyppikohtaisesti.
- `site/`: myöhemmin erikseen muodostettavat Pages-sivuston julkaistavat tiedostot; niitä ei vielä ole. GitHubin repositoriometatiedon mukaan Pages on tällä hetkellä pois käytöstä (`has_pages: false`, `homepage: null`, tarkistettu 30.11.2026).

Tyhjät hakemistot luodaan vasta, kun niihin lisätään ensimmäiset varsinaiset tiedostot. Rakenteen tarkempi kuvaus on dokumentissa [docs/rakenne.md](docs/rakenne.md).
