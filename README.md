# Aiheseuranta

Tämä repositorio on Aiheseurain-ohjelmiston käyttäjäkohtainen instanssi. Se sisältää tämän instanssin aiheet, profiilit, tehtävätyypit, lähderekisterin, seurannan tilan, ajotiedot, toimitukset ja julkaisut. Yleiskäyttöisen tiedonkeruun tavoite ei rajoita instanssia uutisiin, tapahtumiin tai RSS:ään. Tavoitemalliin kuuluu myös erillinen `production`-tehtäväluokka kertaluonteiselle ja tarvittaessa toistuvalle sisällöntuotannolle; instanssiin on nyt lisätty myös passiivinen, pois käytöstä oleva production-tehtävän esimerkki ja rinnakkainen v2-määritysmalli. Tehtäväpyynnön v2-skeema ja instanssin v2-validointi tukevat kolmea tehtäväluokkaa, mutta nykyinen jono muodostaa edelleen v1-tehtäväpyyntöjä. Production-tehtävien jonotus, suoritus, vastaanotto ja julkaisu eivät ole käytössä.

## Yleiskäyttöisyyden tavoite

Yhteisen ohjelmistorepon [yleiskäyttöisen tiedonkeruun ja julkaisemisen dokumentti](https://github.com/mikknikk/aiheseurain/blob/main/docs/yleiskayttoinen-tiedonkeruu-ja-julkaiseminen.md) määrittelee tavoitteen. Aihe, tehtävätyyppi, suoritustapa, tulosaineisto ja julkaisu erotetaan toisistaan. Määritysten v2-skeemat ja passiivinen production-esimerkki on lisätty. Nykyinen aktiivisen tehtäväpyynnön muodostus ja toimituksen sopimus ovat silti v1; v2:n skeema- ja instanssivalidointi eivät vielä tarkoita production-tehtävien suoritus-, vastaanotto- tai julkaisuketjua.

## Repositorion vastuuraja

- **Tämä repositorio** sisältää instanssikohtaiset määritykset ja tiedot.
- **[Aiheseurain-ohjelmisto](https://github.com/mikknikk/aiheseurain)** sisältää yhteisen ohjelmistokoodin, skeemat, uudelleenkäytettävät työnkulut, yhteiset promptit ja käyttöliittymät.
- Instanssi käyttää ohjelmistorepositoriossa määriteltyä täsmällistä commit-revisiota. Käytettävä revisio määritellään tiedostossa config/software.json.
- Instanssin käynnistystyönkulku kutsuu ohjelmistorepon täsmälliseen commit-SHA:han kiinnitettyä uudelleenkäytettävää validointityönkulkua. Yhteinen tarkistuslogiikka ja sen testit ylläpidetään vain ohjelmistorepossa; tarkistus lukee instanssirepon omat määritystiedostot.


### V2:n operatiiviset haarat

Instanssirepoon on luotu kaksi erillistä, aluksi tyhjää v2-haaraa:

- `raportit-inbox`: vain käsittelemättömät toimituspaketit polussa `deliveries/{delivery_id}/`.
- `raportit-arkisto`: v2:n kanoninen operatiivisen tilan haara. Ennen tuottajan käynnistymistä sinne tallennetaan `tasks/{run_id}/task.json`, `runs/{run_id}/run.json` ja `runs/{run_id}/events.jsonl`. Käsitellyt toimitukset ja niiden artefaktit arkistoidaan samaan haaraan.

`main` säilyttää nykyisen instanssisisällön ja v1-jonotuksen. V2:n toimituksia, run-tietueita tai tapahtumahistoriaa ei kirjoiteta `main`-haaraan. V2-tuottajaa tai automaattista vastaanoton käynnistystä ei ole aktivoitu. Instanssirepossa on manuaalisesti käynnistettävä vastaanottotyönkulku (`.github/workflows/receive-v2.yml`), mutta sitä ei ole vielä ajettu. Operatiiviset haarat ovat tässä vaiheessa tyhjiä lukuun ottamatta Gitin vaatimaa `.gitkeep`-paikkamerkkiä.

## Käyttöönoton tila

Instanssin perustietojen ja ohjelmistorevision kiinnityksen validointi on toteutettu. Vaiheen 3 määritysmalli sisältää v1-esimerkkien lisäksi uuden v2-tutkimustehtävätyypin, v2-aihemäärityksen sekä yhden käytöstä poistetun production-tehtävän. Uudet esimerkit on lisätty vain sopimusten ja validoinnin testaamiseksi.

**Yhtään varsinaista seurantaa, production-tehtävää tai ylläpitotehtävää ei ole aktivoitu.** Esimerkkiaiheen ja ylläpitotehtävän enabled-arvo on false. Lähderekisteri on tarkoituksella tyhjä, koska käyttäjän hyväksymiä lähdejoukkoja ei ole vielä määritelty. Esimerkkien suoritusvälejä tai paikkamerkkitietoja ei tule tulkita käyttöön hyväksytyiksi asetuksiksi.

Varsinaista v2-tehtäväpyyntöjen muodostusta, ajastusta tai raportintuotantoa ei ole otettu käyttöön. Manuaalinen v2-vastaanottotyönkulku on lisätty mutta sitä ei ole ajettu. RSS-julkaisua, Valvomoa tai RSS-lukijaa ei ole otettu käyttöön. Niitä ei saa pitää toimivina ennen vastaavien työnkulkujen ja tarkistusten toteutusta ja testausta.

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
- docs/: instanssin toimintaa, tehtävätyyppejä, profiileja, aiheita, ylläpitotehtäviä, tehtävän noutoa ja lähderekisteriä kuvaava dokumentaatio.
- feeds/: nykyisen toteutusmallin RSS-syötteet aihe- ja tehtävätyyppikohtaisesti; RSS ei ole yleiskäyttöisen tavoitemallin ainoa julkaisumuoto.
- Muiden tulosaineistojen ja julkaisujen hakemisto- ja tiedostorakenne määritellään vasta yleisen toimitus- ja julkaisusopimuksen toteutuksen yhteydessä.
- site/: myöhemmin erikseen muodostettavat Pages-sivuston julkaistavat tiedostot.

Tyhjät hakemistot luodaan vasta, kun niihin lisätään ensimmäiset varsinaiset tiedostot. Rakenteen tarkempi kuvaus on dokumentissa [docs/rakenne.md](docs/rakenne.md).
