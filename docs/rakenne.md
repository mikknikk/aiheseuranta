# Instanssirepositorion rakenne

## Tarkoitus ja rajaus

`mikknikk/aiheseuranta` on yhden käyttäjän Aiheseurain-instanssi. Ohjelmiston yhteinen toteutus pidetään repositoriossa `mikknikk/aiheseurain`; tämä repositorio sisältää vain instanssikohtaiset määritykset ja tiedot.

Instanssin perustaminen on aloitettu. Alla erotetaan nykyiset tiedostot myöhemmin lisättävistä rakenteista, jotta suunniteltua toiminnallisuutta ei tulkita jo toteutetuksi.

## Nykyinen rakenne

```text
aiheseuranta/
├── README.md
├── SECURITY.md
├── config/
│   ├── instance.json
│   └── software.json
└── docs/
    └── rakenne.md
```

## Määritystiedostot

### `config/instance.json`

Sisältää instanssin pysyvän tunnisteen ja perustiedot:

- `schema_version`: tiedoston rakenteen version tunniste.
- `instance_id`: instanssin pysyvä UUID. Se ei muutu repositorion nimen tai Git-revision muuttuessa.
- `name`: instanssin näyttönimi.
- `repository`: GitHub-repositorion omistaja/nimi.
- `timezone`: instanssin aikavyöhyke.
- `visibility`: repositorion näkyvyys.

### `config/software.json`

Määrittää yhteisen Aiheseurain-ohjelmiston käytettävän revision:

- `schema_version`: tiedoston rakenteen version tunniste.
- `software_repository`: yhteisen ohjelmistorepositorion tunniste.
- `software_revision`: täsmällinen 40-merkkinen Git-commit-SHA.
- `update_policy`: ensimmäisessä versiossa `manual`, eli ohjelmistorevisio päivitetään hallitulla muutoksella.

Tiedoston `software_revision` on ohjelmistorevision kanoninen määritys. Kun instanssin käynnistystyönkulku lisätään, sen staattisen GitHub Actions `uses`-viittauksen on käytettävä täsmälleen samaa SHA:ta. Instanssin CI tarkistaa näiden arvojen vastaavuuden. Ohjelmistorevision päivityksessä JSON-arvo ja työnkulun viittaus muutetaan yhdessä.

Tällä hetkellä ohjelmistorevision SHA on kiinnitetty, mutta instanssissa ei vielä ole käynnistystyönkulkua. Ohjelmistorepositoriossa ei vielä ole instanssin käyttöön tarkoitettua uudelleenkäytettävää käynnistystyönkulkua. Siksi automaatiota ei ole aktivoitu.

## Myöhemmin lisättävät rakenteet

Seuraavat hakemistot luodaan vasta, kun niiden sisältö ja skeemat toteutetaan:

- `config/task-types/`: tehtävätyyppien määritykset.
- `config/profiles/`: uudelleenkäytettävät profiilit.
- `config/topics/`: seurattavien aiheiden ja aihe–profiili–tehtävätyyppi-yhdistelmien määritykset.
- `docs/topics/`: aihekohtaiset ohjeet.
- `data/`: tehtäväpyynnöt, seurantatila, lähderekisteri, lähde-ehdotukset, ajot, tapahtumat ja toimitukset.
- `feeds/{topic_id}/{task_type_id}.xml`: erilliset RSS-syötteet kullekin aihe- ja tehtävätyyppiyhdistelmälle.
- `site/`: Pages-sivuston julkaistavat tiedostot.

Hakemistorakenne ei itsessään määritä tietomuotoja. Varsinaiset tiedostot lisätään vasta, kun niitä vastaavat ohjelmistorepon skeemat ja validoinnit ovat käytettävissä.

## Tunnisteiden ja revisioiden erottelu

- `instance_id` yksilöi instanssin pysyvästi.
- `software_revision` yksilöi ajossa käytettävän yhteisen ohjelmiston commitin.
- `instance_revision` yksilöi ajossa käytetyn instanssirepositorion commitin.

Näitä tunnisteita ei saa käyttää toistensa sijasta. Ajokohtaiset revisiot tallennetaan myöhemmin tehtäväpyyntöön ja ajohistoriaan.
