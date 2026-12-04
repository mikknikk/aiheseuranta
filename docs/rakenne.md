> **Yhden tuottajan toimintamalli (4.12.2026):** Raportintuottaja lukee aktiivisen V2-tehtävän suoraan main-haaran `data/producer/tehtava.json`-tiedostosta ja run-tietueen sen `run_id`:n perusteella. `task_request.revision` yksilöi tehtävän muuttumattoman version. Tuottaja tarkistaa inbox-duplikaatin ja toimittaa paketin atomisesti inbox-haaraan. Se ei käytä claim-, lease-, heartbeat- tai handoff-mekanismeja eikä kirjoita run-tilaa. Inbox-haara pysyy data-only-haarana; vastaanotto käynnistetään erillisessä orkestroinnissa.

# Instanssirepositorion rakenne

## Tarkoitus ja rajaus

mikknikk/aiheseuranta on yhden käyttäjän Aiheseurain-instanssi. Ohjelmiston yhteinen toteutus pidetään repositoriossa mikknikk/aiheseurain; tämä repositorio sisältää vain instanssikohtaiset määritykset ja tiedot.

Vaiheiden 3–5 nykyinen v1-määritysmalli on säilytetty. Sen rinnalle on lisätty passiiviset v2-tehtävätyypin ja aiheen sekä production-tehtävän määritysesimerkit. Mikään seuranta-, production- tai ylläpitotehtävä ei ole aktivoitu, eikä instanssissa ole aktiivista tehtäväpyyntöä.

## Yleiskäyttöisyyden tavoite ja nykyinen sopimusraja

Yhteisen ohjelmistorepon [yleiskäyttöisen tiedonkeruun ja julkaisemisen dokumentti](https://github.com/mikknikk/aiheseurain/blob/main/docs/yleiskayttoinen-tiedonkeruu-ja-julkaiseminen.md) määrittelee tavoitteen: aihe, tehtävätyyppi, suoritustapa, tulosaineisto ja julkaisu ovat toisistaan riippumattomia käsitteitä. Instanssi voi myöhemmin sisältää myös erillisen `production`-tehtäväluokan kertaluonteisille tai toistuville tutkimus- ja sisällöntuotantotehtäville sekä muita julkaisuformaatteja kuin RSS.

V2-määritysskeemat, tehtäväpyynnön v2-skeema ja production-tehtävien manuaalinen, ajastettu sekä tapahtumaperusteinen jonotus on toteutettu. Aktiivinen V2-tehtävä on suoraan `data/producer/tehtava.json`-tiedostossa ja odottavat ehdokkaat `data/producer/tehtavajono/`-hakemistossa. Run-/event-tila säilyy `data/producer/runs/`-hakemistossa. `data/production-requests/`-polun manuaalinen pyyntö käynnistää jonotarkistuksen push-tapahtumalla. Inbox-pushin ei oleteta käynnistävän vastaanottoa: vastaanotto käynnistyy erillisessä orkestroinnissa tai manuaalisella dispatchilla. ChatGPT:n ajoitettua tehtävää ei ole vielä luotu.

## Nykyinen rakenne

- .github/workflows/start-instance.yml: instanssin käynnistys- ja validointityönkulku.
- .github/workflows/receive-v2.yml: `inbox`-haaran toimituspushista käynnistyvä vastaanottotyönkulku.
- config/instance.json: instanssin perustiedot.
- config/task-types/: tehtävätyyppien esimerkkimääritykset.
- config/profiles/: uudelleenkäytettävät profiilit.
- config/topics/: käytöstä poistettu esimerkkiaihe.
- config/production-tasks/: käytöstä poistettu production-tehtävän esimerkki.
- config/maintenance-tasks/: käytöstä poistettu ylläpitotehtävän esimerkki.
- data/sources/registry.json: yhteinen lähderekisteri.
- data/tehtava.json: v1-jonon ainoa aktiivisen tehtäväpyynnön tiedosto `main`-haarassa; puuttuminen tarkoittaa, ettei aktiivista v1-tehtävää ole.
- docs/task-types/, docs/profiles/, docs/topics/, docs/maintenance/ ja docs/sources/: määrityksiä vastaavat Markdown-ohjeet.


### V2:n operatiiviset haarat

Instanssin operatiiviset haarat ovat:

- `inbox`: vain käsittelemättömät toimituspaketit polussa `deliveries/{delivery_id}/`.
- `arkisto`: vain terminaalitilaan päätyneiden tehtävien, ajojen, tapahtumien ja käsiteltyjen toimitusten säilytyspaikka.

`main` sisältää määritykset, V2:n aktiivisen tehtävän vakionimisessä `data/producer/tehtava.json`-tiedostossa, jonottavat ehdokkaat `data/producer/tehtavajono/`-hakemistossa ja V2:n run-/event-tietueet `data/producer/runs/`-hakemistossa. `arkisto` sisältää vain terminaalitilaan siirretyt tiedot. `inbox` sisältää käsittelemättömät toimitukset; tällä hetkellä yksi jäkälätutkimuksen toimitus odottaa vastaanottoa. Erillistä aktiivisen tehtävän manifestia ei ole.

## Tehtävätyypit

config/task-types/{id}.json sisältää nykyisessä sopimusversiossa tehtävätyypin pysyvän id-tunnisteen, kuvauksen, ohjelmistorepon asetusskeeman viitteen, oletukset, ylikirjoitettavat JSON Pointer -polut, käsittely- ja raportointivaatimukset, oletuslähteet, pakolliset lähde–kanava-parit ja Markdown-ohjeviittauksen. V1-määritys säilyttää nykyisen raportointilohkon. V2-määritys poistaa julkaisumuodon tehtävätyypistä ja määrittää käsittelyn periodivaatimuksen erikseen. Production-tehtävät käyttävät v2-tehtävätyyppiä.

Oletusarvot ovat määritystiedostossa, eivät skeemassa. Yleistä aikavyöhykettä, tunnisteita, revisioita tai tehtäväpyynnön rakenteellisia kenttiä ei voi ylikirjoittaa. Oletuslähteet ja pakolliset lähde–kanava-parit ovat nyt tyhjiä. Lähdehaku ja rekisteriin lisääminen ovat esimerkeissä pois käytöstä.

Tehtävätyyppikohtainen asetusskeema sijaitsee yhteisessä ohjelmistorepossa. Vaiheen 4 JSON Schema -skeemat validoivat tehtävätyyppien ja muiden instanssimääritysten rakenteen. Ohjelmistorepon toiminnallinen validointi tarkistaa lisäksi viittausten, asetusten ja tehtäväpyyntöjen keskinäisen eheyden.

## Määritysprofiilit

config/profiles/{id}.json sisältää pysyvän profiilitunnisteen, täsmälleen yhden tehtävätyypin, kuvauksen, asetukset ja Markdown-ohjeviittauksen.

Profiilit eivät peri toisiaan. Yksi aihe voi käyttää useita saman tehtävätyypin profiileja; järjestys säilyy aihekohtaisessa määrityksessä. Myöhempi profiili korvaa aiemman saman asetuksen arvon. Profiili ei voi muuttaa järjestelmätason asetuksia tai lisätä tehtävätyypin tuntemattomia asetuksia.

## Aihekohtaiset seurattavat yhdistelmät

config/topics/{topic_id}.json yksilöi aiheen ja seurattavan yhdistelmän. V2-määrityksessä on lisäksi `publication_targets`-luettelo, joka voi olla tyhjä tai sisältää useita kohteita:

- topic_id yksilöi aiheen.
- tracking_id on pysyvä, instanssin sisällä yksilöllinen UUIDv4-tunniste yhdistelmälle.
- task_type viittaa olemassa olevaan tehtävätyyppiin.
- profiles on järjestetty luettelo saman tehtävätyypin profiileista.
- enabled määrää, onko yhdistelmä käytössä.
- interval sisältää yhdistelmäkohtaisen suoritusvälin. Sen rakenne ja arvot validoidaan ohjelmistorepon yhteisillä skeemoilla.
- source_registry viittaa yhteiseen lähderekisteriin.
- source_selection määrittää lähteiden inherit-, extend- tai replace-valinnan.
- settings sisältää aihekohtaiset ylikirjoitukset.
- instruction viittaa Markdown-ohjeeseen.

Esimerkkiaihe on pois käytöstä (enabled: false). Sen tunnisteita tai seitsemän päivän esimerkkiväliä ei tule tulkita hyväksytyksi tuotantoasetukseksi. Aihetta ei aktivoida automaattisesti.

## Production-tehtävät

config/production-tasks/{id}.json sisältää erillisen sisällöntuotantotehtävän. Se viittaa v2-tehtävätyyppiin; aihe ja profiilit ovat valinnaisia. Määritys sisältää tehtäväkohtaiset asetukset, mahdolliset syöteaineistot, valinnaisen lähdevalinnan, julkaisukohteet, ohjeen ja suoritustavan (manual, scheduled tai event).

Kertaluonteinen manuaalinen pyyntö ei edellytä pysyvää ajastusmääritystä. Esimerkin production-tehtävä on pois käytöstä, eikä tehtäväpyynnön v2-sopimusta tai production-suoritusohjausta ole vielä otettu käyttöön.

## Ylläpitotehtävät

config/maintenance-tasks/{id}.json sisältää pysyvän UUIDv4-maintenance_task_id-tunnisteen, slug-muotoisen maintenance_type_id-tunnisteen, eksplisiittisen laajuuden, käynnistystavan, asetukset ja Markdown-ohjeviittauksen.

Käynnistystavat ovat scheduled (aikataulun tunniste ja todennettava erääntymishetki), event (tapahtuman tunniste) ja manual (pyytäjän tunniste). Käynnistystapa ei laajenna toimintaoikeuksia. A20:n toimintatasot ovat advisory, preparatory ja bounded_autonomous. Oletuksena käytetään neuvovaa tai valmistelevaa tasoa. Rajattu itsenäinen toiminta edellyttää täsmällistä allowlistiä ja onnistuneita pakollisia deterministisiä tarkistuksia. Esimerkin taso on neuvova, allowlist on tyhjä ja tehtävä on pois käytöstä.

## Yhteinen lähderekisteri

data/sources/registry.json sisältää schema_version- ja sources-kentät. Lähteen perustiedot ja sisältökanavat ylläpidetään yhdessä paikassa. Lähdetunnisteet ovat pysyviä ja yksilöllisiä; kanavatunnisteet ovat globaalisti yksilöllisiä.

Rekisteri on tällä hetkellä tyhjä. Lähteitä ei lisätä ennen kuin niiden soveltuvuus ja kanavat on tarkistettu ja hyväksytty. Lähteen luotettavuusluokitus kuvaa lähteen yleistä käyttökelpoisuutta, ei yksittäisen väitteen oikeellisuutta. Katso [lähderekisterin ohje](sources/registry.md).

## Aktiivinen tehtäväpyyntö

`data/tehtava.json` on V1-jonon ainoa aktiivisen tehtäväpyynnön lähde. V2 käyttää erillistä tiedostoa `data/producer/tehtava.json`; sen jonottavat ehdokkaat ovat `data/producer/tehtavajono/`-hakemistossa ja run-/event-historia `data/producer/runs/`-hakemistossa.

Tehtävän nouto-ohje on erillinen Markdown-tiedosto [tehtävän nouto-ohje](tehtavan-nouto.md); se ei sisällä yksittäisen tehtävän tietoja. V1- ja v2-tehtäväpyyntöjen esimerkit sijaitsevat ohjelmistorepon skeemaesimerkeissä, eivät instanssin aktiivisen tehtävän polussa. V2-pyynnön validointi ei vielä tarkoita, että nykyinen jono voisi muodostaa tai suorittaa sen; jonotustyönkulku pysäyttää v2-pyynnön ennen vanhaa v1-käsittelyä.

## Käynnistys ja validointi

.github/workflows/start-instance.yml on vain manuaalisesti käynnistettävä tarkistus; tiedosto- tai hakemistomuutokset eivät käynnistä sitä. Se kutsuu ohjelmistorepon uudelleenkäytettävää työnkulkua `@main`-viittauksella. Tehtävän `software_revision` voi säilyä informatiivisena luontitietona; sitä ei verrata nykyiseen ohjelmistorevisioon eikä sillä estetä tehtävän käsittelyä. Ohjelmistokoodi ja skeemat luetaan aina ohjelmistorepon `main`-haarasta. A16-tarkistus sallii `@main`-viittauksen vain Aiheseuraimen omille reusable-workflow-kutsuille; kolmannen osapuolen Actions- ja reusable workflow -viittaukset pysyvät SHA-kiinnitettyinä.

Ohjelmistorepon yhteinen työnkulku hakee ohjelmiston `main`-haarasta ja tarkistaa instanssin perustiedot, määritysten eheyden sekä mahdollisen kanonisen tehtäväpyynnön. Jos `data/tehtava.json` on olemassa, se validoidaan ensin tehtäväpyynnön JSON Schemaa ja sen jälkeen toiminnallisia viittaus-, revisio-, aikavyöhyke- ja snapshot-sääntöjä vasten. Tehtäväpyyntöä ei tarjota raportintuottajalle, jos instanssimääritysten, instanssirevision tai muun tehtäväsopimuksen tarkistus epäonnistuu. Ohjelmistorevision yhteensopivuutta ei tarkisteta.

## Pages-julkaisun tila

GitHub Pages on pois käytöstä (has_pages: false, homepage: null, tarkistettu 30.11.2026). Käynnistys- ja validointityönkulku ei ota Pagesia käyttöön eikä määritä julkaistavaa aineistoa.

Pages-julkaisua ei oteta uudelleen käyttöön ennen kuin suunnitelman mukainen erikseen muodostetun ja validoidun julkisen aineiston julkaisuketju on toteutettu. Koko instanssirepositoriota tai sen luottamuksellisia tietoja ei saa julkaista.

## Myöhemmin lisättävät rakenteet

Seuraavat hakemistot luodaan vasta, kun niiden sisältö toteutetaan:

- data/: `tehtava.json` on aktiivisen tehtäväpyynnön ainoa lähde; muut tila-, ajo-, tapahtuma- ja toimitusaineistot lisätään myöhemmissä vaiheissa omien tietosopimustensa mukaisesti.
- feeds/{topic_id}/{task_type_id}.xml: erilliset RSS-syötteet kullekin aihe- ja tehtävätyyppiyhdistelmälle.
- site/: erikseen muodostettavan Pages-sivuston julkaistavat tiedostot.
- Tulosaineistojen ja muiden julkaisujen mahdolliset hakemistot ja polut määritellään yleisen toimitus- ja julkaisusopimuksen yhteydessä; niitä ei lukita ennen skeemojen ja tietoturvarajojen suunnittelua.

Vaiheiden 4–5 JSON Schema -skeemat, yleinen rakenteellinen validointi ja tehtäväpyynnön toiminnallinen validointi ylläpidetään ohjelmistorepossa; instanssirepo ei sisällä yhteisiä skeemoja tai yhteisiä testejä. Käynnistystyönkulku valitsee v1- tai v2-tehtäväpyyntöskeeman version perusteella. Jonotuksen v2-tuki ja tuotantotehtävien suoritus kuuluvat myöhempään vaiheeseen.

## Tunnisteiden ja revisioiden erottelu

- instance_id yksilöi instanssin pysyvästi.
- topic_id yksilöi aiheen.
- tracking_id yksilöi seurattavan aihe–profiili–tehtävätyyppi-yhdistelmän.
- maintenance_task_id yksilöi pysyvän ylläpitotehtävän.
- software_revision yksilöi ajossa käytettävän yhteisen ohjelmiston commitin.
- instance_revision yksilöi ajossa käytetyn instanssirepositorion commitin.

Näitä tunnisteita ei saa käyttää toistensa sijasta. Ajokohtaiset revisiot tallennetaan myöhemmin tehtäväpyyntöön ja ajohistoriaan.

## Ulkoinen cron -ajastus

Ulkoinen Linux-palvelimen cron on Aiheseuraimen ainoa automaattinen käsittelykierroksen käynnistäjä. Palvelin lähettää GitHub API:n `workflow_dispatch`-pyynnön instanssin `orchestrate-v2.yml`-työnkululle. Se kutsuu yhtä orkestrointia, joka hoitaa jonotuksen, vastaanoton, julkaisun ja arkistoinnin.

Cron lähettää yhden `workflow_dispatch`-pyynnön orkestrointityönkululle. Jonotus, vastaanotto, julkaisu ja arkistointi tapahtuvat saman orkestroinnin sisällä. Hakemistomuutokset eivät käynnistä käsittelyä erikseen. Ohjelmistorepon [ulkoisen cron-ajastuksen ohje](https://github.com/mikknikk/aiheseurain/blob/main/docs/external-cron-trigger.md) sisältää asennettavan skriptin, ympäristötiedoston mallin, käyttöoikeudet ja crontab-esimerkin.


Aiemmat suojatut haaranimet `raportit-inbox` ja `raportit-arkisto` on poistettu GitHubista. Niitä ei käytetä uudessa toimintamallissa; vanha Git-historia voi silti olla saavutettavissa.
