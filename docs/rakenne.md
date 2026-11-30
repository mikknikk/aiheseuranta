# Instanssirepositorion rakenne

## Tarkoitus ja rajaus

`mikknikk/aiheseuranta` on yhden käyttäjän Aiheseurain-instanssi. Ohjelmiston yhteinen toteutus pidetään repositoriossa `mikknikk/aiheseurain`; tämä repositorio sisältää vain instanssikohtaiset määritykset ja tiedot.

Instanssin perustaminen on aloitettu. Alla erotetaan nykyiset tiedostot myöhemmin lisättävistä rakenteista, jotta suunniteltua toiminnallisuutta ei tulkita jo toteutetuksi.

## Nykyinen rakenne

```text
aiheseuranta/
├── .github/
│   └── workflows/
│       └── start-instance.yml
├── README.md
├── SECURITY.md
├── config/
│   ├── instance.json
│   └── software.json
├── docs/
│   └── rakenne.md
├── scripts/
│   └── validate_software_pin.py
└── tests/
    └── test_software_pin.py
```

## Määritystiedostot

### `config/instance.json`

Sisältää instanssin pysyvän tunnisteen ja perustiedot:

- `schema_version`: tiedoston rakenteen version tunniste.
- `instance_id`: instanssin pysyvä UUIDv4. Se ei muutu repositorion nimen tai Git-revision muuttuessa.
- `name`: instanssin näyttönimi.
- `repository`: GitHub-repositorion omistaja/nimi.
- `timezone`: instanssin IANA-aikavyöhyke.
- `visibility`: repositorion todellinen näkyvyys, joka tarkistetaan GitHub API:sta. Arvo on metatietoa eikä muuta GitHub-asetusta.

Tiedosto validoidaan ohjelmistorepon skeemalla `schemas/definitions/instance.schema.json`. Instanssi ei ylläpidä skeemasta omaa kopiota. Uudelleenkäytettävä työnkulku hakee skeeman täsmälleen `config/software.json`-tiedoston ohjelmistorevisiosta.

### `config/software.json`

Määrittää yhteisen Aiheseurain-ohjelmiston käytettävän revision:

- `schema_version`: tiedoston rakenteen version tunniste.
- `software_repository`: yhteisen ohjelmistorepositorion tunniste.
- `software_revision`: täsmällinen 40-merkkinen, pienaakkosin esitetty Git-commit-SHA.
- `update_policy`: ensimmäisessä versiossa `manual`, eli ohjelmistorevisio päivitetään hallitulla muutoksella.

Tiedoston `software_revision` on ohjelmistorevision kanoninen määritys. Käynnistystyönkulun `uses`-viittauksen SHA-osan ja uudelleenkäytettävän työnkulun `software_revision`-syötteen on oltava täsmälleen sama arvo. Ohjelmistorepon uudelleenkäytettävä työnkulku suorittaa yhteisen tarkistusskriptin ohjelmistorepon kiinnitetystä revisiosta. Tarkistus lukee tämän instanssirepon JSON-määrityksen ja käynnistystyönkulun sekä varmistaa myös, että käynnissä olevan uudelleenkäytettävän työnkulun revisio vastaa JSON-määritystä. Tarkistuslogiikka ja sen testit sijaitsevat yksinomaan ohjelmistorepossa.

Ohjelmistorevision päivitys tehdään yhtenä muutoksena: `config/software.json`, työnkulun `uses`-viittaus ja `software_revision`-syöte päivitetään samaan aikaan. Ohjelmistorevision päivityksen jälkeen testit ja validointi suoritetaan uudelleen.

## Käynnistys ja validointi

`.github/workflows/start-instance.yml` käynnistyy, kun perustietoja, ohjelmistokiinnitystä tai käynnistystarkistusta muuttava pull request avataan tai kun vastaava muutos yhdistetään `main`-haaraan. Työnkulun voi käynnistää myös manuaalisesti. Se kutsuu ohjelmistorepon täsmälliseen commit-SHA:han kiinnitettyä uudelleenkäytettävää `workflow_call`-työnkulkua. Yhteinen työnkulku suorittaa SHA-tarkistuksen ja sen testit ennen instanssin perustietojen validointia.

Uudelleenkäytettävä työnkulku validoi instanssin perustiedot, tarkistaa IANA-aikavyöhykkeen ja vertaa repositorio- sekä näkyvyystiedot GitHub API:n todelliseen tilaan. Molemmat työnkulut käyttävät vain `contents: read`-oikeutta. Käynnistys ei muuta GitHubin asetuksia eikä julkaise instanssin aineistoja.

## Pages-julkaisun tila

GitHubin repositoriometatieto ilmoittaa 30.11.2026 `has_pages: false` ja `homepage: null`; Pages-julkaisu on siten tällä hetkellä pois käytöstä. Aiempi Pages-build ja -deploy -ajo 46488816879 valmistui onnistuneesti ennen nykyisen asetustilan tarkistusta. Käynnistys- ja validointityönkulku ei ota Pagesia käyttöön eikä määritä julkaistavaa aineistoa.

Pages-julkaisua ei oteta uudelleen käyttöön ennen kuin suunnitelman mukainen erikseen muodostetun ja validoidun julkisen aineiston julkaisuketju on toteutettu. Koko instanssirepositoriota tai sen luottamuksellisia tietoja ei saa julkaista.

## Myöhemmin lisättävät rakenteet

Seuraavat hakemistot luodaan vasta, kun niiden sisältö ja skeemat toteutetaan:

- `config/task-types/`: tehtävätyyppien määritykset.
- `config/profiles/`: uudelleenkäytettävät profiilit.
- `config/topics/`: seurattavien aiheiden ja aihe–profiili–tehtävätyyppi-yhdistelmien määritykset.
- `docs/topics/`: aihekohtaiset ohjeet.
- `data/`: tehtäväpyynnöt, seurantatila, lähderekisteri, lähde-ehdotukset, ajot, tapahtumat ja toimitukset.
- `feeds/{topic_id}/{task_type_id}.xml`: erilliset RSS-syötteet kullekin aihe- ja tehtävätyyppiyhdistelmälle.
- `site/`: erikseen muodostettavan Pages-sivuston julkaistavat tiedostot.

Hakemistorakenne ei itsessään määritä tietomuotoja. Varsinaiset tiedostot lisätään vasta, kun niitä vastaavat ohjelmistorepon skeemat ja validoinnit ovat käytettävissä.

## Tunnisteiden ja revisioiden erottelu

- `instance_id` yksilöi instanssin pysyvästi.
- `software_revision` yksilöi ajossa käytettävän yhteisen ohjelmiston commitin.
- `instance_revision` yksilöi ajossa käytetyn instanssirepositorion commitin.

Näitä tunnisteita ei saa käyttää toistensa sijasta. Ajokohtaiset revisiot tallennetaan myöhemmin tehtäväpyyntöön ja ajohistoriaan.
