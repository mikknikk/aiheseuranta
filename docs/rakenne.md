# Instanssirepositorion rakenne

**Päivitetty:** 4.12.2026  
**Tila:** V2-only-migraatio käynnissä; vanhat tracking- ja maintenance-tehtävänmuodostuksen polut poistetaan issueiden #345–#348 mukaisesti.

## Tarkoitus

`mikknikk/aiheseuranta` on Aiheseurainin instanssirepositorio. Se sisältää vain tämän instanssin määritykset, operatiiviset tiedot ja julkaisut. Yhteinen ohjelmistokoodi, skeemat, testit, työnkulut ja promptit sijaitsevat repositoriossa `mikknikk/aiheseurain`.

## Yksi tavoitemalli kaikille tehtäville

Aiheseurain käyttää yhtä V2-tehtäväelinkaarta kaikille tehtäväluokille:

- `tracking`: toistuva aihekohtainen seuranta;
- `production`: erillinen tutkimus- tai sisällöntuotantotehtävä;
- `maintenance`: järjestelmän, määritysten tai lähderekisterin ylläpitotehtävä.

Tehtäväluokka määrittää tehtävän sisällön, ei erillistä jonoa tai tallennusversiota. Kaikki tehtävät käyttävät samaa V2-tehtäväpyyntöä, run-tietuetta, tapahtumahistoriaa, toimituskuorta, vastaanottoa ja terminaaliarkistointia.

**Migraation nykytila:** instanssin ulkoinen cron käynnistää jo V2-orkestrointia. V2:n production-tehtävien jonotus ja vastaanotto-/julkaisuketju on toteutettu. Tracking- ja maintenance-tehtävien tehtävänmuodostus ja run-tietueiden muodostus ovat vielä osin vanhassa sopimusmallissa; tämä korjataan ennen vanhojen polkujen poistamista.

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
- `docs/`: määrityksiä ja toimintaa kuvaavat Markdown-ohjeet.

## Määritysten periaatteet

Aihe, tehtävätyyppi, profiili, suoritustapa, lähdevalinta ja julkaisukohde ovat erillisiä käsitteitä. Aihe ei sisällä tehtävätyypin toteutuslogiikkaa. Profiili kuuluu täsmälleen yhdelle tehtävätyypille. Lähderekisteri on yhteinen, ja aihekohtainen lähdevalinta voi periä, täydentää tai korvata tehtävätyypin oletuslähteitä.

Aktiiviset määritykset validoidaan ohjelmistorepon yhteisillä V2-skeemoilla ja toiminnallisilla tarkistuksilla. V1:n rinnakkaisia määritysskeemoja tai tehtäväpolkuja ei ylläpidetä lopullisessa tilassa.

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

Yhteinen käynnistin ja tuottajaprompti ylläpidetään ohjelmistorepossa. Käynnistimen instanssiasetus on `INSTANCE_REPOSITORY=mikknikk/aiheseuranta`. Tuottajan ajoitettu ChatGPT-tehtävä otetaan käyttöön V2-only-migraation ja E2E-varmennuksen jälkeen.

## V1:n poistaminen

V1:n aktiiviset tehtävä-, ajo-, toimitus-, skeema-, validointi- ja workflow-polut poistetaan migraation yhteydessä. Git-historiaa tai aiemmin julkaistuja RSS-itemeitä ei kirjoiteta uudelleen. Mahdollinen vanha aineisto säilytetään muuttumattomana historiatietona, mutta sitä ei lueta aktiivisen tehtäväjonon tai käyttöliittymien lähteenä.
