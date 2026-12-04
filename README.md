# Aiheseuranta

Tämä repositorio on Aiheseurainin käyttäjäkohtainen instanssi. Yhteinen ohjelmisto, skeemat, uudelleenkäytettävät työnkulut ja promptit ylläpidetään repositoriossa [mikknikk/aiheseurain](https://github.com/mikknikk/aiheseurain).

## Toimintamalli

Aiheseurain siirtyy kokonaan V2-only-toimintamalliin. Instanssin ulkoinen cron käynnistää jo ainoastaan `.github/workflows/orchestrate-v2.yml`-työnkulkua. Ohjelmiston V2-vastaanotto-, arkistointi- ja julkaisuketju on toteutettu.

Migraatio on vielä kesken: tracking- ja maintenance-tehtävien muodostus käyttää ohjelmistossa osin vanhaa sopimusmallia. Se siirretään V2-tehtäväpyyntöön ja V2-run-tietueeseen ennen vanhojen koodipolkujen poistamista. Seuraa [V2-only-migraation pääissuea](https://github.com/mikknikk/aiheseurain/issues/345) ja [tracking-/maintenance-siirron tikettiä](https://github.com/mikknikk/aiheseurain/issues/346).

Tavoitemallissa kaikki tehtäväluokat käyttävät samaa tehtäväjonoa ja elinkaarta:
- aktiivinen tehtävä: `data/producer/tehtava.json`;
- jonottavat ehdokkaat: `data/producer/tehtavajono/`;
- run- ja tapahtumatiedot: `data/producer/runs/{run_id}/`;
- käsittelemättömät toimitukset: `inbox`-haara;
- terminaalitilaan päätyneet ajot ja toimitukset: `arkisto`-haara;
- julkaistut sisällöt: `publications/{topic}/{task_type}/{publication-id}/`.

Aktiivista V2-tehtävää ei tällä hetkellä ole. ChatGPT-tuottajan käyttöönotto ja Muumi-seurannan ensimmäinen todellinen pilotti tehdään migraation valmistuttua issueessa [#342](https://github.com/mikknikk/aiheseurain/issues/342).

## Repositorion vastuuraja

- **Tämä repositorio** sisältää vain instanssikohtaiset määritykset ja tiedot.
- **[Aiheseurain-ohjelmisto](https://github.com/mikknikk/aiheseurain)** sisältää yhteisen ohjelmistokoodin, skeemat, uudelleenkäytettävät työnkulut, yhteiset promptit ja käyttöliittymät.
- Instanssin työnkulut käyttävät ohjelmistorepon `main`-haaraa. Erillistä ohjelmistokiinnitystä ei ylläpidetä.
- Yhteinen käynnistin ja yleinen tuottajaprompti luetaan ohjelmistorepon `main`-haarasta.

## Raportintuottajan instanssiasetus

Käynnistyspromptin instanssiasetus on:

`INSTANCE_REPOSITORY=mikknikk/aiheseuranta`

Käynnistin ja ajantasaiset ohjeet löytyvät [ohjelmistorepon promptihakemistosta](https://github.com/mikknikk/aiheseurain/tree/main/prompts). Tuottajan ajoitettu ChatGPT-tehtävä otetaan käyttöön migraation ja testauksen jälkeen.

## Ulkoinen cron

Ulkoinen Linux-cron käynnistää yhden `workflow_dispatch`-pyynnön instanssin `orchestrate-v2.yml`-työnkululle 15 minuutin välein. Cronin rytmiä tai palvelimen aikavyöhykettä ei muuteta V2-migraation yhteydessä. Orkestrointi hoitaa jonotuksen, vastaanoton, julkaisun ja terminaaliarkistoinnin järjestyksessä.

## Hakemistorakenne

- `.github/workflows/`: instanssin ohuet käynnistys- ja validointityönkulut.
- `config/instance.json`: instanssin perustiedot ja jonopolitiikka.
- `config/task-types/`: tehtävätyyppimääritykset.
- `config/profiles/`: uudelleenkäytettävät profiilit.
- `config/topics/`: aihekohtaiset seurantamääritykset.
- `config/maintenance-tasks/`: ylläpitotehtävien määritykset.
- `config/production-tasks/`: erilliset sisällöntuotantotehtävät.
- `data/sources/registry.json`: yhteinen lähderekisteri.
- `data/producer/`: aktiivinen V2-tehtävä, jonoehdokkaat sekä run- ja tapahtumatiedot.
- `data/production-requests/` ja `data/maintenance-requests/`: muuttumattomat manuaalipyynnöt.
- `publications/`: julkaistut artefaktit niiden aihe- ja tehtävätyypin mukaisissa hakemistoissa.
- `docs/`: instanssin määrityksiä, tehtäviä ja toimintaa kuvaavat ohjeet.

Tarkempi kuvaus on dokumentissa [docs/rakenne.md](docs/rakenne.md).

## Tietoturva ja julkisuus

Tämä repositorio on julkinen. Älä koskaan tallenna tänne salasanoja, API-avaimia, käyttöoikeustunnisteita, henkilötietoja tai muuta luottamuksellista aineistoa. Kaikki tänne commitoitu sisältö ja historia ovat julkisia. Katso [SECURITY.md](SECURITY.md).
