# Tehtävän nouto-ohje

## Tarkoitus

Tämä ohje kuvaa myöhemmin käyttöön otettavan raportintuottajan tehtävän noutamisen periaatteen. Se on erillinen aktiivisen tehtäväpyynnön tietueesta: `data/tehtava.json` sisältää yhden suorituksen tiedot, kun taas tämä ohje kuvaa, mistä ja miten tietue luetaan.

## Kanoninen lähde

- Ainoa aktiivisen tehtäväpyynnön polku on instanssirepositorion `data/tehtava.json`.
- Jos tiedostoa ei ole, aktiivista tehtävää ei ole. Noutaja ei muodosta tehtävää itse eikä etsi vaihtoehtoista tiedostoa.
- Tiedoston on sisällettävä yksi JSON-objekti, joka vastaa ohjelmistorepon `schemas/task/task-request.schema.json`-skeemaa.
- Tehtäväpyyntö validoidaan instanssin käynnistys- ja validointityönkulussa ennen kuin se on noudettavissa. Virheellinen tehtäväpyyntö estää validoinnin.

## Revisiot ja viittaukset

Noutaja lukee tehtäväpyynnön `software_revision`- ja `instance_revision`-arvojen mukaiset repositoriot. Jokainen `inputs`-, `instructions`- ja `profiles`-viittaus sisältää lisäksi repositorion, polun ja saman repositorion muuttumattoman commit-SHA:n. Noutaja ei käytä liikkuvaa `main`-haaraa eikä päättele repositoriota pelkän polun perusteella.

Tracking-tehtävän RSS-historia haetaan erikseen `history.repository`-, `history.path`- ja `history.revision`-arvojen perusteella. RSS-sisältöä ei kopioida tehtäväpyyntöön.

## Yleiskäyttöisyyden tavoite

Tuleva tehtäväpyyntösopimus erottaa tehtävän aiheen, tehtävätyypin, suoritustavan, syöteaineistot ja julkaisut. Se tukee erillistä `production`-tehtäväluokkaa kertaluonteiseen ja tarvittaessa toistuvaan sisällöntuotantoon, jossa raportointijakso tai aiempi RSS-historia ei välttämättä ole tarpeen. Production-tehtävän käynnistystapa voi olla manuaalinen, ajastettu tai tapahtumaperusteinen. Nykyinen nouto-ohje ja nykyinen tehtäväpyyntöskeema eivät vielä toteuta tätä laajennusta. Kun sopimus muuttuu, nouto-ohje päivitetään samassa toteutuskokonaisuudessa; noutaja ei saa päätellä puuttuvia kenttiä tai käsitellä nykyistä tehtäväpyyntöä uuden sopimuksen mukaisena. Katso [yleiskäyttöisen tiedonkeruun ja julkaisemisen tavoite](https://github.com/mikknikk/aiheseurain/blob/main/docs/yleiskayttoinen-tiedonkeruu-ja-julkaiseminen.md).

## Rajaus tässä vaiheessa

Tämä ohje ei vielä toteuta noutajaa, tehtävien muodostusta, varaamista, jonotusta, määräaikojen hallintaa tai raportintuottajan käynnistystä. Näiden toteutus kuuluu myöhempiin vaiheisiin. Instanssissa ei ole tällä hetkellä aktiivista tehtävää, eikä tämä ohje muuta ajastuksia tai automaatioita.
