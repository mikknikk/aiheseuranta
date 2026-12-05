# Instanssirepositorion rakenne

**Päivitetty:** 5.12.2026  
**Tila:** V2-only-migraatio valmis; Muumi- ja Wakaliwood-seurannat aktivoitu.

## Tarkoitus

`mikknikk/aiheseuranta` on Aiheseurainin instanssirepositorio. Se sisältää vain tämän instanssin määritykset, operatiiviset tiedot ja julkaisut. Yhteinen ohjelmistokoodi, skeemat, testit, työnkulut ja promptit sijaitsevat repositoriossa `mikknikk/aiheseurain`.

## Yksi tavoitemalli kaikille tehtäville

Aiheseurain käyttää yhtä V2-tehtäväelinkaarta kaikille tehtäväluokille:

- `tracking`: toistuva aihekohtainen seuranta;
- `production`: erillinen tutkimus- tai sisällöntuotantotehtävä;
- `maintenance`: järjestelmän, määritysten tai lähderekisterin ylläpitotehtävä.

Tehtäväluokka määrittää tehtävän sisällön, ei erillistä jonoa tai tallennusversiota. Kaikki tehtävät käyttävät samaa V2-tehtäväpyyntöä, run-tietuetta, tapahtumahistoriaa, toimituskuorta, vastaanottoa ja terminaaliarkistointia.

**Nykytila:** kaikki kolme tehtäväluokkaa muodostetaan V2-tehtäväpyynnöiksi ja V2-run-tietueiksi. V1:n runtime-skeemat, aktiiviset koodipolut ja rinnakkaiset workflow-polut on poistettu. Ohjelmiston testit, päästä päähän -testi sekä nykyisen instanssin määritysten ja V2-viittausten validointi läpäisivät CI-ajon [47383941279](https://github.com/mikknikk/aiheseurain/actions/runs/47383941279).

## Hakemistorakenne

- `.github/workflows/orchestrate-v2.yml`: ulkoisen cronin käynnistämä ohut orkestrointikutsu.
- `.github/workflows/start-instance.yml`: manuaalinen instanssin validointi.
- `config/instance.json`: instanssin tunniste, nimi, aikavyöhyke ja jonopolitiikka.
- `config/task-types/{id}.json`: tehtävätyyppien oletukset, asetusskeema, käsittelyvaatimukset ja ohjeviitteet.
- `config/profiles/{id}.json`: tehtävätyyppiin sidotut uudelleenkäytettävät profiilit.
- `config/topics/{topic_id}.json`: aihekohtaiset tracking-määritykset.
- `config/maintenance-tasks/{id}.json`: ylläpitotehtävien triggerit, scope ja toimintarajat.
- `config/production-tasks/{id}.json`: erilliset tuotantotehtävien määritykset.
- `data/sources/registry.json`: yhteinen lähderekisteri.
- `data/producer/tehtava.json`: ainoa aktiivinen tehtäväpyyntö.
- `data/producer/tehtavajono/{candidate}.json`: jonottavat tehtäväehdokkaat.
- `data/producer/runs/{run_id}/run.json`: ajon kanoninen nykytila.
- `data/producer/runs/{run_id}/events.jsonl`: ajon append-only-tapahtumahistoria.
- `data/production-requests/{request_id}.json`: muuttumattomat manuaaliset production-pyynnöt.
- `data/maintenance-requests/{request_id}.json`: muuttumattomat manuaaliset maintenance-pyynnöt.
- `inbox`-haara: vain käsittelemättömät toimituspaketit polussa `deliveries/{delivery_id}/`.
- `arkisto`-haara: terminaalitilaan päätyneet tehtävät, ajot, tapahtumat ja käsitellyt toimitukset.
- `publications/{topic}/{task_type}/{publication-id}/`: julkaistut sisällöt.
- `feeds/{topic_id}/{task_type_id}.xml`: pysyvä RSS-syöte aihe–tehtävätyyppi-yhdistelmälle.
- `docs/`: määrityksiä ja toimintaa kuvaavat Markdown-ohjeet.

## Määritysten periaatteet

Aihe, tehtävätyyppi, profiili, suoritustapa, lähdevalinta ja julkaisukohde ovat erillisiä käsitteitä. Aihe ei sisällä tehtävätyypin toteutuslogiikkaa. Profiili kuuluu täsmälleen yhdelle tehtävätyypille. Lähderekisteri on yhteinen, ja aihekohtainen lähdevalinta voi periä, täydentää tai korvata tehtävätyypin oletuslähteitä.

Aktiiviset aiheet ja tehtävätyypit validoidaan ohjelmistorepon V2-skeemoilla. Profiilit, maintenance-tehtävät ja production-tehtävät käyttävät omia ajantasaisia määritysskeemojaan. V1:n rinnakkaisia runtime-skeemoja tai tehtäväpolkuja ei ylläpidetä.

## Operatiiviset haarat ja käsittely

Ulkoinen Linux-cron lähettää 15 minuutin välein yhden `workflow_dispatch`-pyynnön `orchestrate-v2.yml`-työnkululle. Cronin rytmi ja palvelimen aikavyöhyke säilyvät migraatiossa ennallaan.

Orkestrointi suorittaa samassa järjestyksessä:
1. tehtäväjonon tarkistus ja enintään yhden tehtävän muodostus;
2. inbox-toimitusten vastaanotto ja validointi;
3. hyväksyttyjen artefaktien arkistointi;
4. pyydettyjen julkaisujen muodostus ja varmennus;
5. terminaalitilan saavuttaneen ajon arkistointi.

Aktiivinen tehtävä vapautetaan vasta, kun terminaaliarkistointi on varmennettu. Tuottaja ei muuta run-tietuetta tai tapahtumahistoriaa; se toimittaa tuloksen atomisesti inbox-haaraan.

## Tuottajan käynnistys

Yhteinen käynnistin ja tuottajaprompti ylläpidetään ohjelmistorepossa. Käynnistimen instanssiasetus on `INSTANCE_REPOSITORY=mikknikk/aiheseuranta`. Ajoitettu ChatGPT-raportintuottaja on jo käytössä päivittäin noin klo 18 Suomen aikaa; sen ajastusta tai kohdekeskustelua ei muutettu eikä rinnakkaista tehtävää luotu.

## Ensimmäinen V2-pilotti: Muumit

Muumit-seuranta on aktivoitu V2-mallissa. Aiheen määritys on `config/topics/muumit.json`, profiili `config/profiles/muumit-global-news.json` ja tehtävätyyppi `news-report`. Seuranta kattaa maailmanlaajuisen uutisoinnin kaikilla kielillä, raportoi suomeksi ja julkaisee uuden RSS-syötteen osoitteeseen `https://mikknikk.github.io/aiheseuranta/feeds/muumit/news-report.xml`. Vanhaa RSS-syötettä tai vanhoja ajo- ja arkistotietoja ei siirretä.

Ensimmäinen raportointijakso alkaa 1.12.2026 ilman ennalta määrättyä päättymispäivää. Raportointiväli on yksi päivä. Ensimmäisen raportin jakso alkaa 1.12.2026 ja on avoin päättymishetkeen asti. Seuraavan raportin alku johdetaan edellisen hyväksytyn toimituksen toteutuneesta päättymishetkestä.

Lähdehaku voi käyttää rekisterin ulkopuolisia lähteitä kyseisessä ajossa. Pysyvät lähderekisterimuutokset ovat pois käytöstä, kunnes ihmisen hyväksyntään perustuva ylläpitoketju (#334) on toteutettu.

## V1:n poistaminen

V1:n aktiiviset tehtävä-, ajo-, toimitus-, skeema-, validointi- ja workflow-polut on poistettu. Git-historiaa ei kirjoiteta uudelleen. Vanhat RSS-syötteet, arkistoidut ajot, toimitustiedot ja jonotarkistusten historia voidaan poistaa; 4.12.2026 vanhat instanssin ajo- ja arkistotiedot tyhjennettiin ennen Muumi-pilottia. Uudet V2-ajot alkavat puhtaalta pöydältä.


## Toinen V2-seuranta: Wakaliwood

Wakaliwood-seuranta on aktivoitu samoilla perusasetuksilla kuin Muumi-seuranta. Aiheen määritys on `config/topics/wakaliwood.json`, profiili `config/profiles/wakaliwood-global-news.json` ja tehtävätyyppi `news-report`. Seuranta kattaa Wakaliwoodin, Wakaligan elokuvayhteisön ja ugandalaisen toimintaelokuvakulttuurin maailmanlaajuisesti ja kaikilla kielillä. Raportit laaditaan suomeksi, raportointiväli on yksi päivä ja julkaisukohteena on RSS-syöte osoitteessa `https://mikknikk.github.io/aiheseuranta/feeds/wakaliwood/news-report.xml`.

Ensimmäinen raportointijakso alkaa 1.12.2026 ilman ennalta määrättyä päättymispäivää. Lähdehaku voi käyttää rekisterin ulkopuolisia lähteitä kyseisessä ajossa. Pysyvät lähderekisterimuutokset ovat pois käytöstä, kunnes ihmisen hyväksyntään perustuva ylläpitoketju (#334) on toteutettu.
