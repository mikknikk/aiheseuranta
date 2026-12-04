> **Raportintuottajan toimintamalli:** V2-tuottaja lukee aktiivisen tehtävän suoraan `main`-haaran `data/producer/tehtava.json`-tiedostosta ja sitä vastaavan run-tietueen `data/producer/runs/{run_id}/run.json`-polusta. Runin `task_request.revision` yksilöi tehtävän muuttumattoman version. Tuottaja tarkistaa inboxista saman `run_id`:n duplikaatin, tekee varsinaisen työn ja toimittaa tuloksen atomisesti `inbox`-haaraan. Se ei käytä claim-, lease-, heartbeat- tai handoff-mekanismeja eikä kirjoita run-tilaa. Inbox-haara pysyy data-only-haarana; vastaanotto käynnistetään erillisessä orkestroinnissa eikä inboxiin lisätä workflow-tiedostoja.

# Aiheseuranta

Tämä repositorio on Aiheseurain-ohjelmiston käyttäjäkohtainen instanssi. V2:n aktiivinen tehtävä on suoraan `data/producer/tehtava.json`-tiedostossa, odottavat ehdokkaat `data/producer/tehtavajono/`-hakemistossa ja run-/event-historia `data/producer/runs/`-hakemistossa. Tehtävä ja sen ajohistoria siirretään `arkisto`-haaraan vasta terminaalitilassa. Yksi manuaalinen jäkälätutkimuksen tehtävä on tällä hetkellä aktiivinen; sen toimitus on `inbox`-haarassa ja odottaa vastaanottoa. Raportintuottajaa tai ChatGPT:n ajoitettua tehtävää ei ole aktivoitu.

## Yleiskäyttöisyyden tavoite

Yhteisen ohjelmistorepon [yleiskäyttöisen tiedonkeruun ja julkaisemisen dokumentti](https://github.com/mikknikk/aiheseurain/blob/main/docs/yleiskayttoinen-tiedonkeruu-ja-julkaiseminen.md) määrittelee tavoitteen. Aihe, tehtävätyyppi, suoritustapa, tulosaineisto ja julkaisu erotetaan toisistaan. Määritysten v2-skeemat ja passiivinen production-esimerkki on lisätty. V1:n aktiivisen tehtävän sopimus säilyy erillisenä. V2:n production-tehtävien jonotus ja toimitusten vastaanotto-/julkaisuketju ovat toteutettuja; raportintuottajan aktivointi on erillinen myöhempi vaihe.

## Repositorion vastuuraja

- **Tämä repositorio** sisältää instanssikohtaiset määritykset ja tiedot.
- **[Aiheseurain-ohjelmisto](https://github.com/mikknikk/aiheseurain)** sisältää yhteisen ohjelmistokoodin, skeemat, uudelleenkäytettävät työnkulut, yhteiset promptit ja käyttöliittymät.
- Instanssi käyttää ohjelmistorepositoriossa määriteltyä täsmällistä commit-revisiota. Käytettävä revisio määritellään tiedostossa config/software.json.
- Instanssin käynnistystyönkulku kutsuu ohjelmistorepon täsmälliseen commit-SHA:han kiinnitettyä uudelleenkäytettävää validointityönkulkua. Yhteinen tarkistuslogiikka ja sen testit ylläpidetään vain ohjelmistorepossa; tarkistus lukee instanssirepon omat määritystiedostot.


### V2:n operatiiviset haarat

Instanssirepon operatiiviset haarat ovat:

- `inbox`: vain käsittelemättömät toimituspaketit polussa `deliveries/{delivery_id}/`.
- `arkisto`: terminaalitilaan päätyneiden tehtävien, ajojen, tapahtumien ja käsiteltyjen toimitusten säilytyspaikka.

`main` sisältää määritykset, V2:n aktiivisen tehtävän vakionimisessä tiedostossa `data/producer/tehtava.json`, odottavat ehdokkaat `data/producer/tehtavajono/`-hakemistossa sekä V2:n run-tietueet ja tapahtumat. `arkisto` sisältää terminaalitilaan siirretyt tiedot. `inbox` sisältää vain käsittelemättömät toimitukset; tällä hetkellä siellä on yksi jäkälätutkimuksen toimitus. Vanha aktiivisen tehtävän manifesti ja run-kohtainen main-snapshot on poistettu. Aiemmat suojatut legacy-haarat on poistettu GitHubista; niiden historia voi edelleen näkyä main-haaran aiemmissa commit-objekteissa.

## Käyttöönoton tila

Instanssin perustietojen ja ohjelmistorevision kiinnityksen validointi on toteutettu. Vaiheen 3 määritysmalli sisältää v1-esimerkkien lisäksi uuden v2-tutkimustehtävätyypin, v2-aihemäärityksen sekä yhden käytöstä poistetun production-tehtävän. Uudet esimerkit on lisätty vain sopimusten ja validoinnin testaamiseksi.

Jäkälien ravintokäyttöä koskeva tehtävämääritys säilyy uudelleenkäytettävänä konfiguraationa. Sen pohjalta muodostettu V2-production-tehtävä on aktiivinen tiedostossa `data/producer/tehtava.json`; sen run-tietue on `data/producer/runs/20261204-014945-p0200-production-lichen-nutrition-research/`-hakemistossa. Tehtävän toimitus on inboxissa, mutta vastaanottoa ja arkistointia ei ole vielä vahvistettu. Lähderekisterin ja aihekohtaisten määritysten laajempi käyttöönotto edellyttää niiden omaa hyväksyntää.

V2-tehtäväpyyntöjen muodostus on toteutettu cron-käynnisteisessä jonotarkistuksessa. Production-tehtävien manuaalinen, ajastettu ja tapahtumaperusteinen jonotus on tuettu. Raportintuottajan automaattinen käynnistys on edelleen toteuttamatta/aktivoimatta. RSS-julkaisun ja käyttöliittymäkomponenttien tila on arvioitava niiden omien toteutus- ja hyväksymiskriteerien perusteella.

Instanssirepon Pages-julkaisu on pois käytöstä (has_pages: false, homepage: null, tarkistettu 30.11.2026). Uutta Pages-julkaisua ei oteta käyttöön ennen kuin erikseen muodostetun ja validoidun julkisen aineiston julkaisuketju on toteutettu.

## Tietoturva ja julkisuus

Tämä repositorio on julkinen. Älä koskaan tallenna tänne salasanoja, API-avaimia, käyttöoikeustunnisteita, henkilötietoja tai muuta luottamuksellista aineistoa. Kaikki tänne commitoitu sisältö ja historia ovat julkisia. Katso [SECURITY.md](SECURITY.md).

## Hakemistorakenne

- .github/workflows/: instanssin käynnistys- ja validointityönkulku sekä manuaalinen v2-vastaanoton käynnistys.
- config/instance.json ja config/software.json: instanssin perustiedot ja ohjelmistokiinnitys.
- config/task-types/: esimerkinomaiset tehtävätyyppimääritykset.
- config/profiles/: uudelleenkäytettävät esimerkkiprofiilit.
- config/topics/: käytöstä poistettu esimerkkiaihe ja seurattavan yhdistelmän pysyvä tracking_id.
- config/production-tasks/: käytöstä poistettu production-tehtävän esimerkki.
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



**Nollaus ja ensimmäinen V2-production-tehtävä 4.12.2026:** vanhat raportit, tehtäväpyynnöt, ajot ja toimitukset poistettiin aktiivisista haarasisällöistä. Uudessa mallissa V2:n aktiivinen tehtävä on `data/producer/tehtava.json`, ei erillinen manifesti. Ensimmäinen manuaalinen jäkälätutkimuksen tehtävä on aktiivinen, ja sen toimitus odottaa vastaanottoa `inbox`-haarassa.


Aiemmat suojatut haaranimet `raportit-inbox` ja `raportit-arkisto` on poistettu GitHubista. Niitä ei käytetä uudessa toimintamallissa; aiempi Git-historia voi edelleen olla saavutettavissa muiden commitien kautta.
