> **Raportintuottajan toimintamalli:** V2-tuottaja lukee aktiivisen tehtävän suoraan `main`-haaran `data/producer/tehtava.json`-tiedostosta ja sitä vastaavan run-tietueen `data/producer/runs/{run_id}/run.json`-polusta. Runin `task_request.revision` yksilöi tehtävän muuttumattoman version. Tuottaja tarkistaa inboxista saman `run_id`:n duplikaatin, tekee varsinaisen työn ja toimittaa tuloksen atomisesti `inbox`-haaraan. Se ei käytä claim-, lease-, heartbeat- tai handoff-mekanismeja eikä kirjoita run-tilaa. Inbox-haara pysyy data-only-haarana; vastaanotto käynnistetään erillisessä orkestroinnissa eikä inboxiin lisätä workflow-tiedostoja.

# Aiheseuranta

Tämä repositorio on Aiheseurain-ohjelmiston käyttäjäkohtainen instanssi. V2:n aktiivinen tehtävä on suoraan `data/producer/tehtava.json`-tiedostossa, odottavat ehdokkaat `data/producer/tehtavajono/`-hakemistossa ja run-/event-historia `data/producer/runs/`-hakemistossa. Tehtävä ja sen ajohistoria siirretään `arkisto`-haaraan vasta terminaalitilassa. Raportintuottajaa tai ChatGPT:n ajoitettua tehtävää ei ole aktivoitu. Aktiivista V2-tehtävää ei tällä hetkellä ole.

## Yleiskäyttöisyyden tavoite

Yhteisen ohjelmistorepon [yleiskäyttöisen tiedonkeruun ja julkaisemisen dokumentti](https://github.com/mikknikk/aiheseurain/blob/main/docs/yleiskayttoinen-tiedonkeruu-ja-julkaiseminen.md) määrittelee tavoitteen. Aihe, tehtävätyyppi, suoritustapa, tulosaineisto ja julkaisu erotetaan toisistaan. Määritysten v2-skeemat ja passiivinen production-esimerkki on lisätty. V1:n aktiivisen tehtävän sopimus säilyy erillisenä. V2:n production-tehtävien jonotus ja toimitusten vastaanotto-/julkaisuketju ovat toteutettuja; raportintuottajan aktivointi on erillinen myöhempi vaihe.

## Repositorion vastuuraja

- **Tämä repositorio** sisältää instanssikohtaiset määritykset ja tiedot.
- **[Aiheseurain-ohjelmisto](https://github.com/mikknikk/aiheseurain)** sisältää yhteisen ohjelmistokoodin, skeemat, uudelleenkäytettävät työnkulut, yhteiset promptit ja käyttöliittymät.
- Instanssin työnkulut käyttävät yhteisen ohjelmistorepositorion `main`-haaraa. Jonotustyönkulku kirjaa tehtävän muodostamisessa käyttämänsä ohjelmistorevision SHA:n tehtävän ja ajon `software_revision`-arvoksi. Erillistä `config/software.json`-tiedostoa tai ohjelmistokiinnityksen päivitystyönkulkua ei ole. Tehtävän ja ajon `software_revision` on silti säilytetty alkuperäisen käytetyn ohjelmistorevision jäljitettävyystietona, ei päivitettävänä asetuksena.
- Instanssin käynnistystyönkulku kutsuu ohjelmistorepon `main`-haaraan sidottua uudelleenkäytettävää validointityönkulkua. Yhteinen tarkistuslogiikka ja sen testit ylläpidetään vain ohjelmistorepossa; tarkistus lukee instanssirepon omat määritystiedostot.


### Raportintuottajan instanssiasetus

Yhteinen raportintuottajan käynnistysprompti ylläpidetään ohjelmistorepositoriossa. Kun se otetaan myöhemmin käyttöön tämän instanssin ajoitetussa ChatGPT-tehtävässä, kopioitavaan käynnistyspromptiin asetetaan:

`INSTANCE_REPOSITORY=mikknikk/aiheseuranta`

Tämä on instanssikohtainen asetus; sitä ei tallenneta yhteiseen ohjelmistorepoon. Yhteinen käynnistinmalli ja ajantasaiset ohjeet löytyvät [ohjelmistorepon promptihakemistosta](https://github.com/mikknikk/aiheseurain/tree/main/prompts). Ajoitettua ChatGPT-tehtävää ei ole vielä luotu eikä sen asetuksia ole muutettu.

## V2:n operatiiviset haarat

Instanssirepon operatiiviset haarat ovat:

- `inbox`: vain käsittelemättömät toimituspaketit polussa `deliveries/{delivery_id}/`.
- `arkisto`: terminaalitilaan päätyneiden tehtävien, ajojen, tapahtumien ja käsiteltyjen toimitusten säilytyspaikka.

`main` sisältää määritykset, V2:n aktiivisen tehtävän vakionimisessä tiedostossa `data/producer/tehtava.json`, odottavat ehdokkaat `data/producer/tehtavajono/`-hakemistossa sekä V2:n run-tietueet ja tapahtumat. `arkisto` sisältää terminaalitilaan siirretyt tiedot. `inbox` sisältää vain käsittelemättömät toimitukset; tällä hetkellä haara on tyhjä. Vanha aktiivisen tehtävän manifesti ja run-kohtainen main-snapshot on poistettu. Aiemmat suojatut legacy-haarat on poistettu GitHubista; niiden historia voi edelleen näkyä main-haaran aiemmissa commit-objekteissa.

## Käyttöönoton tila

Instanssin perustietojen ja ohjelmistorevision kiinnityksen validointi on toteutettu. Vaiheen 3 määritysmalli sisältää v1-esimerkkien lisäksi uuden v2-tutkimustehtävätyypin, v2-aihemäärityksen sekä yhden käytöstä poistetun production-tehtävän. Uudet esimerkit on lisätty vain sopimusten ja validoinnin testaamiseksi.

Jäkälien ravintokäyttöä koskeva kokeellinen tehtävä, sen aktiivinen tehtäväpyyntö, run-tietue, pyyntö, aihe- ja tehtävämääritykset sekä inbox-toimitus on poistettu. Aiempi tutkimus ei kuulu enää aktiiviseen tai odottavaan tehtäväkantaan.

V2-tehtäväpyyntöjen muodostus on toteutettu cron-käynnisteisessä jonotarkistuksessa. Production-tehtävien manuaalinen, ajastettu ja tapahtumaperusteinen jonotus on tuettu. Raportintuottajan automaattinen käynnistys on edelleen toteuttamatta/aktivoimatta. RSS-julkaisun ja käyttöliittymäkomponenttien tila on arvioitava niiden omien toteutus- ja hyväksymiskriteerien perusteella.

Instanssirepon Pages-julkaisu on pois käytöstä (has_pages: false, homepage: null, tarkistettu 30.11.2026). Uutta Pages-julkaisua ei oteta käyttöön ennen kuin erikseen muodostetun ja validoidun julkisen aineiston julkaisuketju on toteutettu.

## Tietoturva ja julkisuus

Tämä repositorio on julkinen. Älä koskaan tallenna tänne salasanoja, API-avaimia, käyttöoikeustunnisteita, henkilötietoja tai muuta luottamuksellista aineistoa. Kaikki tänne commitoitu sisältö ja historia ovat julkisia. Katso [SECURITY.md](SECURITY.md).

## Hakemistorakenne

- .github/workflows/: instanssin käynnistys- ja validointityönkulku sekä manuaalinen v2-vastaanoton käynnistys.
- config/instance.json: instanssin perustiedot.
- config/task-types/: esimerkinomaiset tehtävätyyppimääritykset.
- config/profiles/: uudelleenkäytettävät esimerkkiprofiilit.
- config/topics/: aihekohtaiset määritykset.
- config/production-tasks/: kertaluonteiset tuotantotehtävien määritykset.
- config/maintenance-tasks/: käytöstä poistettu ylläpitotehtävän esimerkki.
- data/sources/registry.json: yhteinen lähderekisteri; tällä hetkellä tyhjä.
- data/tehtava.json: v1-jonon ainoa aktiivisen tehtäväpyynnön tiedosto `main`-haarassa; sitä ei ole luotu, koska aktiivista v1-tehtävää ei ole.
- data/producer/tehtava.json: V2:n ainoa aktiivinen tehtäväpyyntö; sen muuttumaton versio yksilöidään runin task_request.revision-kentässä.
- data/producer/tehtavajono/: odottavat ehdokkaat, yksi skeeman mukainen JSON-tiedosto kutakin ehdokasta kohti.
- data/producer/runs/{run_id}/: V2-run-tietue ja append-only-tapahtumahistoria.
- docs/: instanssin toimintaa, tehtävätyyppejä, profiileja, aiheita, ylläpitotehtäviä, tehtävän noutoa ja lähderekisteriä kuvaava dokumentaatio; manuaalisen production-pyynnön ohje on tiedostossa `docs/manuaalinen-production-pyynto.md`.
- feeds/: nykyisen toteutusmallin RSS-syötteet aihe- ja tehtävätyyppikohtaisesti; RSS ei ole yleiskäyttöisen tavoitemallin ainoa julkaisumuoto.
- Muiden tulosaineistojen ja julkaisujen hakemisto- ja tiedostorakenne määritellään vasta yleisen toimitus- ja julkaisusopimuksen toteutuksen yhteydessä.
- site/: myöhemmin erikseen muodostettavat Pages-sivuston julkaistavat tiedostot.

Tyhjät hakemistot luodaan vasta, kun niihin lisätään ensimmäiset varsinaiset tiedostot. Rakenteen tarkempi kuvaus on dokumentissa [docs/rakenne.md](docs/rakenne.md).



**Nollaus 4.12.2026:** vanhat raportit, tehtäväpyynnöt, ajot ja toimitukset poistettiin aktiivisista haarasisällöistä. Kokeellinen jäkälätutkimuksen tehtävä ja siihen liittyvä inbox-toimitus poistettiin myöhemmin kokonaan.


Aiemmat suojatut haaranimet `raportit-inbox` ja `raportit-arkisto` on poistettu GitHubista. Niitä ei käytetä uudessa toimintamallissa; aiempi Git-historia voi edelleen olla saavutettavissa muiden commitien kautta.
