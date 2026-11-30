# Instanssirepositorion rakenne

## Tarkoitus ja rajaus

mikknikk/aiheseuranta on yhden käyttäjän Aiheseurain-instanssi. Ohjelmiston yhteinen toteutus pidetään repositoriossa mikknikk/aiheseurain; tämä repositorio sisältää vain instanssikohtaiset määritykset ja tiedot.

Vaiheen 3 määritysmalli on lisätty. Määritykset ovat vielä esimerkkejä: seurantoja tai ylläpitotehtäviä ei ole aktivoitu. JSON Schema -skeemat ja yleinen skeemavalidointi toteutetaan vaiheessa 4. Tässä vaiheessa ohjelmistorepon yhteinen tarkistus tarkistaa JSON-tiedostojen perusrakenteen, tunnisteet ja viittaukset.

## Nykyinen rakenne

- .github/workflows/start-instance.yml: instanssin käynnistys- ja validointityönkulku.
- config/instance.json ja config/software.json: instanssin perustiedot ja ohjelmistokiinnitys.
- config/task-types/: tehtävätyyppien esimerkkimääritykset.
- config/profiles/: uudelleenkäytettävät profiilit.
- config/topics/: käytöstä poistettu esimerkkiaihe.
- config/maintenance-tasks/: käytöstä poistettu ylläpitotehtävän esimerkki.
- data/sources/registry.json: yhteinen lähderekisteri.
- docs/task-types/, docs/profiles/, docs/topics/, docs/maintenance/ ja docs/sources/: määrityksiä vastaavat Markdown-ohjeet.

## Tehtävätyypit

config/task-types/{id}.json sisältää tehtävätyypin pysyvän id-tunnisteen, kuvauksen, ohjelmistorepon tulevan asetusskeeman viitteen, oletukset, ylikirjoitettavat JSON Pointer -polut, käsittely- ja raportointivaatimukset, oletuslähteet, pakolliset lähde–kanava-parit ja Markdown-ohjeviittauksen.

Oletusarvot ovat määritystiedostossa, eivät skeemassa. Yleistä aikavyöhykettä, tunnisteita, revisioita tai tehtäväpyynnön rakenteellisia kenttiä ei voi ylikirjoittaa. Oletuslähteet ja pakolliset lähde–kanava-parit ovat nyt tyhjiä. Lähdehaku ja rekisteriin lisääminen ovat esimerkeissä pois käytöstä.

Tehtävätyyppikohtainen asetusskeema sijaitsee yhteisessä ohjelmistorepossa. Vaiheessa 3 määritykset viittaavat suunniteltuun skeemapolkuun; itse skeema lisätään vaiheessa 4.

## Määritysprofiilit

config/profiles/{id}.json sisältää pysyvän profiilitunnisteen, täsmälleen yhden tehtävätyypin, kuvauksen, asetukset ja Markdown-ohjeviittauksen.

Profiilit eivät peri toisiaan. Yksi aihe voi käyttää useita saman tehtävätyypin profiileja; järjestys säilyy aihekohtaisessa määrityksessä. Myöhempi profiili korvaa aiemman saman asetuksen arvon. Profiili ei voi muuttaa järjestelmätason asetuksia tai lisätä tehtävätyypin tuntemattomia asetuksia.

## Aihekohtaiset seurattavat yhdistelmät

config/topics/{topic_id}.json yksilöi aiheen ja seurattavan yhdistelmän:

- topic_id yksilöi aiheen.
- tracking_id on pysyvä, instanssin sisällä yksilöllinen UUIDv4-tunniste yhdistelmälle.
- task_type viittaa olemassa olevaan tehtävätyyppiin.
- profiles on järjestetty luettelo saman tehtävätyypin profiileista.
- enabled määrää, onko yhdistelmä käytössä.
- interval sisältää yhdistelmäkohtaisen suoritusvälin. Tarkka skeema ja yksiköiden lopullinen validointi täsmennetään vaiheessa 4.
- source_registry viittaa yhteiseen lähderekisteriin.
- source_selection määrittää lähteiden inherit-, extend- tai replace-valinnan.
- settings sisältää aihekohtaiset ylikirjoitukset.
- instruction viittaa Markdown-ohjeeseen.

Esimerkkiaihe on pois käytöstä (enabled: false). Sen tunnisteita tai seitsemän päivän esimerkkiväliä ei tule tulkita hyväksytyksi tuotantoasetukseksi. Aihetta ei aktivoida automaattisesti.

## Ylläpitotehtävät

config/maintenance-tasks/{id}.json sisältää pysyvän UUIDv4-maintenance_task_id-tunnisteen, slug-muotoisen maintenance_type_id-tunnisteen, eksplisiittisen laajuuden, käynnistystavan, asetukset ja Markdown-ohjeviittauksen.

Käynnistystavat ovat scheduled (aikataulun tunniste ja todennettava erääntymishetki), event (tapahtuman tunniste) ja manual (pyytäjän tunniste). Käynnistystapa ei laajenna toimintaoikeuksia. A20:n toimintatasot ovat advisory, preparatory ja bounded_autonomous. Oletuksena käytetään neuvovaa tai valmistelevaa tasoa. Rajattu itsenäinen toiminta edellyttää täsmällistä allowlistiä ja onnistuneita pakollisia deterministisiä tarkistuksia. Esimerkin taso on neuvova, allowlist on tyhjä ja tehtävä on pois käytöstä.

## Yhteinen lähderekisteri

data/sources/registry.json sisältää schema_version- ja sources-kentät. Lähteen perustiedot ja sisältökanavat ylläpidetään yhdessä paikassa. Lähdetunnisteet ovat pysyviä ja yksilöllisiä; kanavatunnisteet ovat globaalisti yksilöllisiä.

Rekisteri on tällä hetkellä tyhjä. Lähteitä ei lisätä ennen kuin niiden soveltuvuus ja kanavat on tarkistettu ja hyväksytty. Lähteen luotettavuusluokitus kuvaa lähteen yleistä käyttökelpoisuutta, ei yksittäisen väitteen oikeellisuutta. Katso [lähderekisterin ohje](sources/registry.md).

## Käynnistys ja validointi

.github/workflows/start-instance.yml käynnistyy määritysten ja niiden ohjeiden muutoksista sekä manuaalisesti. Se kutsuu ohjelmistorepon täsmälliseen commit-SHA:han kiinnitettyä uudelleenkäytettävää työnkulkua.

Ohjelmistorepon yhteinen työnkulku tarkistaa ohjelmistokiinnityksen ja instanssin perustiedot sekä suorittaa vaiheen 3 määritysten eheyden tarkistuksen. Tarkistus varmistaa tunnisteiden yksilöllisyyden, tehtävätyyppi- ja profiiliviittaukset, lähde–kanava-parit, ohjetiedostojen olemassaolon ja esimerkkien pois käytöstä olemisen. Yleinen JSON Schema -validointi toteutetaan vaiheessa 4.

## Pages-julkaisun tila

GitHub Pages on pois käytöstä (has_pages: false, homepage: null, tarkistettu 30.11.2026). Käynnistys- ja validointityönkulku ei ota Pagesia käyttöön eikä määritä julkaistavaa aineistoa.

Pages-julkaisua ei oteta uudelleen käyttöön ennen kuin suunnitelman mukainen erikseen muodostetun ja validoidun julkisen aineiston julkaisuketju on toteutettu. Koko instanssirepositoriota tai sen luottamuksellisia tietoja ei saa julkaista.

## Myöhemmin lisättävät rakenteet

Seuraavat hakemistot luodaan vasta, kun niiden sisältö toteutetaan:

- data/: tehtäväpyynnöt, seurantatila, lähde-ehdotukset, ajot, tapahtumat ja toimitukset.
- feeds/{topic_id}/{task_type_id}.xml: erilliset RSS-syötteet kullekin aihe- ja tehtävätyyppiyhdistelmälle.
- site/: erikseen muodostettavan Pages-sivuston julkaistavat tiedostot.

Vaiheen 4 JSON Schema -skeemat ja yleinen validointikerros ylläpidetään ohjelmistorepossa; instanssirepo ei sisällä yhteisiä skeemoja tai yhteisiä testejä.

## Tunnisteiden ja revisioiden erottelu

- instance_id yksilöi instanssin pysyvästi.
- topic_id yksilöi aiheen.
- tracking_id yksilöi seurattavan aihe–profiili–tehtävätyyppi-yhdistelmän.
- maintenance_task_id yksilöi pysyvän ylläpitotehtävän.
- software_revision yksilöi ajossa käytettävän yhteisen ohjelmiston commitin.
- instance_revision yksilöi ajossa käytetyn instanssirepositorion commitin.

Näitä tunnisteita ei saa käyttää toistensa sijasta. Ajokohtaiset revisiot tallennetaan myöhemmin tehtäväpyyntöön ja ajohistoriaan.
