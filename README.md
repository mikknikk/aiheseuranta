# Aiheseuranta

Tämä repositorio on Aiheseuraimen käyttäjäkohtainen instanssi. Yhteinen ohjelmisto, skeemat, uudelleenkäytettävät työnkulut ja promptit ylläpidetään repositoriossa [mikknikk/aiheseurain](https://github.com/mikknikk/aiheseurain).

## Toimintamalli

Aiheseurain käyttää nyt yksinomaan V2-toimintamallia. Kaikki tehtäväluokat — tracking, production ja maintenance — käyttävät samaa tehtäväpyyntöä, jonoa, run-tietuetta, tapahtumahistoriaa, vastaanottoa, arkistointia ja julkaisuketjua.

V1:n aktiiviset tehtävä-, ajo-, toimitus-, skeema-, validointi- ja workflow-polut on poistettu. Git-historia säilyy, mutta vanhoja RSS-syötteitä ja vanhentuneita ajo- ja arkistotietoja ei siirretä V2:n aktiiviseen käyttöön.

V2-only-toteutus ja nykyisen instanssin määritykset validoitiin onnistuneesti CI-ajossa [47383941279](https://github.com/mikknikk/aiheseurain/actions/runs/47383941279). V2-only-migraation työpaketit #346–#348 on suljettu. Ensimmäinen todellinen käyttöönotto- ja pilottiajo on issueessa [#342](https://github.com/mikknikk/aiheseurain/issues/342).

## Muumi-seuranta

Muumi-seuranta on aktivoitu V2-mallissa. Ensimmäisen tehtävän muodostaa ulkoinen V2-orkestrointi seuraavassa normaalissa cron-käsittelyssä:

- maailmanlaajuinen seuranta, kaikki kielet ja alueet;
- raportointijakson ensimmäinen alku 1.12.2026, ei ennalta määrättyä päättymispäivää;
- raportointiväli yksi päivä;
- raportit suomeksi;
- RSS-julkaisukohde on määritetty.

Aihekohtainen määritys on `config/topics/muumit.json`, profiili `config/profiles/muumit-global-news.json` ja tehtävätyyppi `news-report`. Uusi RSS-syöte julkaistaan automaattisesti osoitteeseen `https://mikknikk.github.io/aiheseuranta/feeds/muumit/news-report.xml`. Vanhaa RSS-syötettä tai aiempia ajo- ja arkistotietoja ei siirretä uuteen syötteeseen. Seuraava raportointijakso alkaa aina edellisen hyväksytyn toimituksen toteutuneesta päättymishetkestä.

Lähdehaku saa käyttää myös lähderekisterin ulkopuolisia lähteitä kyseisessä ajossa. Pysyvät lähderekisterimuutokset eivät ole käytössä ennen erillisen hyväksyntäketjun valmistumista (#334).

## Wakaliwood-seuranta

Wakaliwood-seuranta on aktivoitu V2-mallissa samoilla perusasetuksilla kuin Muumi-seuranta:

- maailmanlaajuinen seuranta, kaikki kielet ja alueet;
- raportointijakson ensimmäinen alku 1.12.2026, ei ennalta määrättyä päättymispäivää;
- raportointiväli yksi päivä;
- raportit suomeksi;
- RSS-julkaisukohde on määritetty.

Aihekohtainen määritys on `config/topics/wakaliwood.json`, profiili `config/profiles/wakaliwood-global-news.json` ja tehtävätyyppi `news-report`. RSS-syöte julkaistaan osoitteeseen `https://mikknikk.github.io/aiheseuranta/feeds/wakaliwood/news-report.xml`. Seuranta kattaa Wakaliwoodin, Wakaligan elokuvayhteisön ja ugandalaisen toimintaelokuvakulttuurin. Lähdehaku saa käyttää myös lähderekisterin ulkopuolisia lähteitä kyseisessä ajossa; pysyvät lähderekisterimuutokset eivät ole käytössä ennen erillisen hyväksyntäketjun valmistumista (#334).

## Repositorion vastuuraja

- **Tämä repositorio** sisältää vain instanssikohtaiset määritykset ja tiedot.
- **[Aiheseurain-ohjelmisto](https://github.com/mikknikk/aiheseurain)** sisältää yhteisen ohjelmistokoodin, skeemat, uudelleenkäytettävät työnkulut, yhteiset promptit ja käyttöliittymät.
- Instanssin työnkulut käyttävät ohjelmistorepon `main`-haaraa. Erillistä ohjelmistokiinnitystä ei ylläpidetä.
- Yhteinen käynnistin ja yleinen tuottajaprompti luetaan ohjelmistorepon `main`-haarasta.

## Raportintuottajan instanssiasetus

Käynnistyspromptin instanssiasetus on:

`INSTANCE_REPOSITORY=mikknikk/aiheseuranta`

Ajoitettu ChatGPT-raportintuottaja on jo käytössä päivittäin noin klo 18 Suomen aikaa. Se käyttää ohjelmistorepon nykyistä V2-käynnistyspromptia ja yleistä tuottajapromptia. Ajastusta tai kohdekeskustelua ei muutettu eikä rinnakkaista ajastettua tehtävää luotu.

## Ulkoinen cron

Ulkoinen Linux-cron käynnistää yhden `workflow_dispatch`-pyynnön instanssin `orchestrate-v2.yml`-työnkululle 15 minuutin välein. Cronin rytmiä tai palvelimen aikavyöhykettä ei muutettu V2-migraation yhteydessä. Orkestrointi hoitaa jonotuksen, vastaanoton, julkaisun ja terminaaliarkistoinnin järjestyksessä.

## Hakemistorakenne

- `.github/workflows/`: instanssin ohuet käynnistys- ja validointityönkulut.
- `config/instance.json`: instanssin perustiedot ja jonopolitiikka.
- `config/task-types/`: tehtävätyyppimääritykset.
- `config/profiles/`: uudelleenkäytettävät profiilit.
- `config/topics/`: aihekohtaiset seurantamääritykset.
- `config/maintenance-tasks/`: ylläpitotehtävien määritykset.
- `config/production-tasks/`: erilliset tuotantotehtävät.
- `data/sources/registry.json`: yhteinen lähderekisteri.
- `data/producer/`: aktiivinen V2-tehtävä, jonoehdokkaat sekä run- ja tapahtumatiedot.
- `data/production-requests/` ja `data/maintenance-requests/`: muuttumattomat manuaalipyynnöt.
- `publications/`: julkaistut artefaktit niiden aihe- ja tehtävätyypin mukaisissa hakemistoissa.
- `docs/`: instanssin määrityksiä, tehtäviä ja toimintaa kuvaavat ohjeet.

Tarkempi kuvaus on dokumentissa [docs/rakenne.md](docs/rakenne.md).

## Tietoturva ja julkisuus

Tämä repositorio on julkinen. Älä koskaan tallenna tänne salasanoja, API-avaimia, käyttöoikeustunnisteita, henkilötietoja tai muuta luottamuksellista aineistoa. Kaikki tänne commitoitu sisältö ja historia ovat julkisia. Katso [SECURITY.md](SECURITY.md).
