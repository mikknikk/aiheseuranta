# Uutisraportoinnin tehtävätyyppi

Tehtävätyyppi määrittelee yleisen uutisraportoinnin käsittelyn. Se ei määritä seurattavaa aihetta, alueellista rajausta, hakusanoja, raportointiväliä eikä julkaisukanavaa; ne kuuluvat aihekohtaiseen määritykseen ja profiileihin.

Koneelliset asetukset ovat tiedostossa `config/task-types/news-report.json`. Asetusskeema on ohjelmistorepossa `schemas/configuration/task-type-config/news-report.schema.json`.

## Asetukset

- `search_terms`: aihekohtaiset hakutermit.
- `content_scope`: profiilin tai aiheen toimituksellinen rajaus.
- `date_scope`: raportointijakson ja vanhempien, aiemmin raportoimattomien tapahtumien käsittely.
- `source_discovery.mode`: `disabled`) käyttää vain rekisterin lähteitä; `use_unregistered`) sallii lähteiden etsimisen ja käytön myös rekisterin ulkopuolelta kyseisessä ajossa.
- `source_registry_addition.mode`: `disabled`) ei ehdota pysyviä rekisterimuutoksia; `propose`) muodostaa ylläpitäjän tarkistettavan ehdotuksen; `automatic`) sallii validoinnin jälkeen automaattisen lisäyksen. Oletus on disabled.

Lähdehaku ja rekisteriin lisääminen ovat erillisiä asetuksia. Rekisterin ulkopuolista lähdettä voi käyttää yksittäisessä ajossa ilman pysyvää rekisterimuutosta.

## Raportointi

Tehtävätyypin periodivaatimus on `required). Tuottaja lukee raportointijakson tehtäväpyynnöstä ja kirjaa toteutuneen päättymishetken toimituksen periodiin. Aihekohtainen määritys ratkaisee, julkaistaanko tulos esimerkiksi RSS- tai HTML-kohteeseen.

Jos raportoitavaa sisältöä ei löydy, käytetään tulostilaa `no_report); tyhjää julkaisua ei muodosteta.
