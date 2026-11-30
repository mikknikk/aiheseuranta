# Aiheseuranta

Tämä repositorio on Aiheseurain-ohjelmiston käyttäjäkohtainen instanssi. Se sisältää tämän instanssin aiheet, profiilit, tehtävätyypit, lähderekisterin, seurannan tilan, ajotiedot, toimitukset ja julkaistavat RSS-syötteet.

## Repositorion vastuuraja

- **Tämä repositorio** sisältää instanssikohtaiset määritykset ja tiedot.
- **[Aiheseurain-ohjelmisto](https://github.com/mikknikk/aiheseurain)** sisältää yhteisen ohjelmistokoodin, skeemat, uudelleenkäytettävät työnkulut, yhteiset promptit ja käyttöliittymät.
- Instanssi käyttää ohjelmistorepositoriossa määriteltyä täsmällistä commit-revisiota. Käytettävä revisio määritellään tiedostossa `config/software.json`.

## Käyttöönoton tila

Instanssin perusrakenne on alustettu, mutta automaatiota, vastaanottoa, RSS-julkaisua, Valvomoa tai RSS-lukijaa ei ole vielä otettu käyttöön. Niitä ei saa pitää toimivina ennen kuin vastaavat työnkulut ja tarkistukset on toteutettu ja testattu.

## Tietoturva ja julkisuus

Tämä repositorio on julkinen. Älä koskaan tallenna tänne salasanoja, API-avaimia, käyttöoikeustunnisteita, henkilötietoja tai muuta luottamuksellista aineistoa. Kaikki tänne commitoitu sisältö ja historia ovat julkisia. Katso [SECURITY.md](SECURITY.md).

## Hakemistorakenne

- `config/`: instanssin perustiedot, ohjelmistokiinnitys ja myöhemmin aiheet, profiilit sekä tehtävätyypit.
- `docs/`: instanssin toimintaa ja tietorakenteita kuvaava dokumentaatio.
- `data/`: myöhemmin tehtäväpyynnöt, seurantatila, lähderekisteri, ajot, tapahtumat ja toimitukset.
- `feeds/`: hyväksytyt RSS-syötteet aihe- ja tehtävätyyppikohtaisesti.
- `site/`: myöhemmin Pages-sivuston julkaistavat tiedostot.

Tyhjät hakemistot luodaan vasta, kun niihin lisätään ensimmäiset varsinaiset tiedostot. Rakenteen tarkempi kuvaus on dokumentissa [docs/rakenne.md](docs/rakenne.md).
