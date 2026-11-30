# Yhteinen lähderekisteri

Kanoninen rekisteri sijaitsee tiedostossa `data/sources/registry.json`. Rekisterissä säilytetään lähteiden pysyvät perustiedot ja niiden sisältökanavat. Tehtäväkohtaiset valinnat ja ajokohtaiset havainnot eivät kuulu tähän tiedostoon.

## Rekisterin nykytila

Rekisteri on aluksi tyhjä. Tämä on tarkoituksellinen ratkaisu: yhtään seurantaa tai lähdejoukkoa ei ole tässä vaiheessa hyväksytty käyttöön. Lähteitä lisätään vasta, kun niiden soveltuvuus, julkaisija, kanavat ja käyttöehdot on tarkistettu. Vanhan järjestelmän lähdeluetteloa ei siirretä sellaisenaan.

## Lähteen tiedot

Jokaisella lähteellä on pysyvä `id`, nimi, julkaisija, lähdetyyppi, kuvaus, kotisivu, kielet, alueet, luotettavuusluokitus perusteluineen, tekniset käyttötiedot ja vähintään yksi sisältökanava.

Luotettavuusluokat:

- `high`: lähde on toimituksellisesti tai institutionaalisesti vahva kyseiseen käyttötarkoitukseen.
- `medium`: lähde on käyttökelpoinen, mutta sen sisältö tai toimituksellinen prosessi edellyttää tavallista tarkempaa rinnakkaisvarmistusta.
- `low`: lähteeseen liittyy merkittäviä rajoitteita tai epävarmuuksia.
- `unassessed`: lähdettä ei ole vielä arvioitu.

Luokitus kuvaa lähteen yleistä käyttökelpoisuutta, ei yksittäisen väitteen totuutta. Yksittäiset väitteet tarkistetaan erikseen.

## Sisältökanavat

Jokaisella kanavalla on globaalisti yksilöllinen pysyvä `channel_id`, nimi, absoluuttinen HTTP(S)-osoite, kanavatyyppi ja sisältörajauksen kuvaus. Kanavalla voi olla kieli- ja aluetarkennuksia, aikavyöhyke perusteluineen sekä omat tekniset käyttörajoitteensa. Kanava kuuluu täsmälleen yhdelle lähteelle.

Lähdetyypit ovat `news_media`, `official_source`, `social_media`, `forum`, `blog`, `database`, `video_platform`, `event_listing` ja `other`. Kanavatyypit ovat `website`, `rss`, `api`, `social_profile`, `video_channel`, `database_endpoint`, `event_calendar` ja `other`.

Kielet merkitään BCP 47 -tunnisteilla (esimerkiksi `fi` tai `en`). Alueet merkitään ISO 3166-1 alpha-2 -maatunnisteilla tai arvolla `global`. Tyhjä lista tarkoittaa, ettei tietoa ole määritelty.

Aikavyöhyke ja `timezone_basis` annetaan aina yhdessä. Lähdetason aikavyöhyke on lähteen yleinen oletus; kanavatason aikavyöhyke voi tarkentaa sitä. Sisällön oma aikaleima tai tapahtumapaikan luotettavasti tunnettu aikavyöhyke on ensisijainen.

## Lähteiden käyttöasetukset

Tehtävätyyppi määrittelee `default_sources`- ja `required_sources`-luettelot. Oletuslähteen käyttömerkintä viittaa lähteeseen, valitsee kanavat eksplisiittisesti ja sisältää tärkeyden (1–5) sekä roolit (`primary`, `discovery`, `verification`, `official_confirmation`, `context`). Pakollinen lähde määritellään täsmällisenä source_id–channel_id-parina, jonka on oltava myös oletuslähteissä.

Aihekohtainen `source_selection` käyttää toimintatapaa:

- `inherit`: käytä oletuslähteitä sellaisinaan; lisämerkintöjä ei sallita.
- `extend`: säilytä oletuslähteet ja lisää tai tarkenna käyttöasetuksia.
- `replace`: korvaa valinnaiset oletuslähteet; pakolliset parit säilyvät.

Samaa lähde–kanava-paria ei saa esiintyä lopullisessa valinnassa useammin kuin kerran. Lähteen perustietoja ei kopioida tai ylikirjoiteta käyttöasetuksissa.

## Tekniset tiedot ja ajohavainnot

Lähdetason tekniset tiedot kuvaavat julkaisijaa tai verkkopalvelua yleisesti. Kanavatason tiedot kuvaavat yksittäisen sisältövirran muotoa, JavaScript-riippuvuutta, sivutusta ja käyttörajoitteita. Toteutuneet avausyritykset, HTTP-tilat, vasteajat, virheet ja onnistumiset kuuluvat myöhempään ajohistoriaan, eivät lähderekisteriin.

Lähteen tai kanavan nimi ja osoite voivat muuttua ilman pysyvän tunnisteen muuttamista. Poistettua tunnistetta ei käytetä uudelleen.
