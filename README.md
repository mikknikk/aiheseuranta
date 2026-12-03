> **Raportintuottajan toimintamalli:** instanssi käyttää yhtä raportintuottajaa. Tuottaja lukee aktiivisen tehtävän `main`-haaran manifestista, tarkistaa inboxista saman `run_id`:n duplikaatin, tekee varsinaisen työn ja toimittaa tuloksen atomisesti `inbox`-haaraan. Se ei varaa tehtävää, käytä claim/lease/heartbeat-mekanismeja eikä odota Actions-vastaanottoa, arkistointia tai julkaisua. Inbox-push käynnistää vastaanoton itsenäisesti.

# Aiheseuranta

Tämä repositorio on Aiheseurain-ohjelmiston käyttäjäkohtainen instanssi. Ohjelmistokiinnitys käyttää yksinkertaistettua yhden raportintuottajan mallia. Se sisältää tämän instanssin aiheet, profiilit, tehtävätyypit, lähderekisterin, seurannan tilan, ajotiedot, toimitukset ja julkaisut. Yleiskäyttöisen tiedonkeruun tavoite ei rajoita instanssia uutisiin, tapahtumiin tai RSS:ään. Tavoitemalliin kuuluu myös erillinen `production`-tehtäväluokka. Cron-käynnisteinen yhteinen jono muodostaa nyt production-tehtäväpyyntöjä manuaalisten, ajastettujen ja tapahtumaperusteisten triggerien perusteella. Tehtäväpyynnöt, aktiivinen tehtävä ja kanoninen run-/event-historia tallennetaan `main`-haaraan. Tehtävä ja sen ajohistoria siirretään `arkisto`-haaraan vasta terminaalitilassa. Raportintuottajaa ei ole aktivoitu, joten tehtäväpyynnön muodostuminen ei vielä tuota raporttia.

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

`main` sisältää määritykset, aktiivisen tehtävän manifestin sekä jonossa ja käsittelyssä olevat tehtävät, run-tietueet ja tapahtumat. `arkisto` sisältää vain terminaalitilaan siirretyt tiedot. `inbox` sisältää vain käsittelemättömät toimitukset. Kaikki vanhat tehtäväpyynnöt, ajot, toimitukset ja julkaisut on poistettu nykyisestä haarasisällöstä; aktiivista tehtävää ei ole. Vanhojen suojattujen haarojen nykyinen sisältö on tyhjennetty, mutta niiden Git-historia on edelleen saavutettavissa.

## Käyttöönoton tila

Instanssin perustietojen ja ohjelmistorevision kiinnityksen validointi on toteutettu. Vaiheen 3 määritysmalli sisältää v1-esimerkkien lisäksi uuden v2-tutkimustehtävätyypin, v2-aihemäärityksen sekä yhden käytöstä poistetun production-tehtävän. Uudet esimerkit on lisätty vain sopimusten ja validoinnin testaamiseksi.

Jäkälien ravintokäyttöä koskeva tehtävämääritys säilyy uudelleenkäytettävänä konfiguraationa. Sen vanha tehtäväpyyntö ja ajotiedot on poistettu. Tehtävää ei ole jonossa eikä aktiivista tehtävää ole. Lähderekisterin ja aihekohtaisten määritysten käyttöönotto edellyttää niiden omaa hyväksyntää.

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
- docs/: instanssin toimintaa, tehtävätyyppejä, profiileja, aiheita, ylläpitotehtäviä, tehtävän noutoa ja lähderekisteriä kuvaava dokumentaatio; manuaalisen production-pyynnön ohje on tiedostossa `docs/manuaalinen-production-pyynto.md`.
- feeds/: nykyisen toteutusmallin RSS-syötteet aihe- ja tehtävätyyppikohtaisesti; RSS ei ole yleiskäyttöisen tavoitemallin ainoa julkaisumuoto.
- Muiden tulosaineistojen ja julkaisujen hakemisto- ja tiedostorakenne määritellään vasta yleisen toimitus- ja julkaisusopimuksen toteutuksen yhteydessä.
- site/: myöhemmin erikseen muodostettavat Pages-sivuston julkaistavat tiedostot.

Tyhjät hakemistot luodaan vasta, kun niihin lisätään ensimmäiset varsinaiset tiedostot. Rakenteen tarkempi kuvaus on dokumentissa [docs/rakenne.md](docs/rakenne.md).



**Nollaus 4.12.2026:** vanhat raportit, tehtäväpyynnöt, ajot ja toimitukset poistettiin aktiivisista haarasisällöistä. `data/producer/active-task.json` on tilassa `none`. Uudet operatiiviset haarat ovat `inbox` ja `arkisto`. Aiemmat suojatut haaranimet `raportit-inbox` ja `raportit-arkisto` ovat toistaiseksi jäädytettyjä; niitä ei käytetä uudessa toimintamallissa.


Aiemmat suojatut haaranimet `raportit-inbox` ja `raportit-arkisto` ovat poistuneet käytöstä ja niiden nykyinen sisältö on tyhjennetty. Niiden Git-historia on edelleen julkisesti saavutettavissa, ja haarat säilytetään väliaikaisesti tietoturvaskannauksen piirissä, kunnes niiden suojaus voidaan poistaa ja haarat poistaa GitHubista.
