# Aiheseuranta

Tämä repositorio on Aiheseurain-ohjelmiston käyttäjäkohtainen instanssi. Se sisältää tämän instanssin aiheet, profiilit, tehtävätyypit, lähderekisterin, seurannan tilan, ajotiedot, toimitukset ja julkaistavat RSS-syötteet.

## Repositorion vastuuraja

- **Tämä repositorio** sisältää instanssikohtaiset määritykset ja tiedot.
- **[Aiheseurain-ohjelmisto](https://github.com/mikknikk/aiheseurain)** sisältää yhteisen ohjelmistokoodin, skeemat, uudelleenkäytettävät työnkulut, yhteiset promptit ja käyttöliittymät.
- Instanssi käyttää ohjelmistorepositoriossa määriteltyä täsmällistä commit-revisiota. Käytettävä revisio määritellään tiedostossa `config/software.json`.
- Instanssin käynnistystyönkulku kutsuu ohjelmistorepon uudelleenkäytettävää validointityönkulkua; ohjelmistorevision SHA, kutsun syöte ja `uses`-viittaus tarkistetaan CI:ssä.

## Käyttöönoton tila

Instanssin perustietojen ja ohjelmistorevision kiinnityksen validointi on nyt toteutettu. Varsinaista aiheiden seurantaa, vastaanottoa, RSS-julkaisua, Valvomoa tai RSS-lukijaa ei ole otettu käyttöön, eikä niitä saa pitää toimivina ennen vastaavien työnkulkujen ja tarkistusten toteutusta ja testausta.

Tavoitteena on, ettei koko instanssirepositoriota julkaista Pages-sivustona. Käynnistystyönkulku ei ota Pages-julkaisua käyttöön. GitHubin repositoriometadata ilmoittaa tällä hetkellä `has_pages: true`, joten Pages-asetuksen ja todellisen julkaistavan sisällön tila on vielä tarkistettava erikseen ennen vaiheen 2 hyväksyntää.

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
- `site/`: myöhemmin erikseen muodostettavat Pages-sivuston julkaistavat tiedostot; niitä ei vielä ole. GitHubin repositoriometadata ilmoittaa tällä hetkellä `has_pages: true`, joten Pages-asetuksen poistamista ja julkaisutilan tarkistamista ei ole vielä vahvistettu.

Tyhjät hakemistot luodaan vasta, kun niihin lisätään ensimmäiset varsinaiset tiedostot. Rakenteen tarkempi kuvaus on dokumentissa [docs/rakenne.md](docs/rakenne.md).
