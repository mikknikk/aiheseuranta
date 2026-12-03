> **Yhden tuottajan toimintamalli (4.12.2026):** Raportintuottaja lukee aktiivisen tehtävän suoraan main-haaran manifestista. Se ei varaa tehtävää eikä käytä claim-, lease- tai heartbeat-mekanismeja. Ennen työtä se tarkistaa, ettei samaa run_id:tä ole jo toimitettu raportit-inbox-haaraan. Tuottaja päättää työn heti varmennetun inbox-commitin jälkeen; inbox-haaran push käynnistää vastaanoton itsenäisesti. Alla olevat mahdolliset varaus- ja odotuskuvaukset ovat vanhentuneita.

# Tehtävän nouto-ohje

## Tarkoitus

Tämä ohje kuvaa myöhemmin käyttöön otettavan raportintuottajan tehtävän noutamisen periaatteen. Se on erillinen aktiivisen tehtäväpyynnön tietueesta: `data/tehtava.json` sisältää yhden suorituksen tiedot, kun taas tämä ohje kuvaa, mistä ja miten tietue luetaan.

## Kanoninen lähde

- Ainoa aktiivisen tehtäväpyynnön polku on instanssirepositorion `data/tehtava.json`.
- Jos tiedostoa ei ole, aktiivista tehtävää ei ole. Noutaja ei muodosta tehtävää itse eikä etsi vaihtoehtoista tiedostoa.
- Tiedoston on sisällettävä yksi JSON-objekti. `schema_version` valitsee täsmällisen skeeman: `1.0.0` käyttää `schemas/task/task-request.schema.json`-skeemaa ja `2.0.0` käyttää `schemas/task/task-request-v2.schema.json`-skeemaa. Tuntematonta versiota ei hyväksytä.
- Tehtäväpyyntö validoidaan instanssin käynnistys- ja validointityönkulussa ennen kuin se on noudettavissa. Virheellinen tehtäväpyyntö estää validoinnin.

## Revisiot ja viittaukset

Noutaja lukee tehtäväpyynnön `software_revision`- ja `instance_revision`-arvojen mukaiset repositoriot. Jokainen `inputs`-, `instructions`- ja `profiles`-viittaus sisältää lisäksi repositorion, polun ja saman repositorion muuttumattoman commit-SHA:n. Noutaja ei käytä liikkuvaa `main`-haaraa eikä päättele repositoriota pelkän polun perusteella.

V1-tracking-tehtävän RSS-historia haetaan erikseen `history.repository`-, `history.path`- ja `history.revision`-arvojen perusteella. V2:ssa yleistä `history`-kenttää ei ole; mahdollinen RSS-adapterin tila välitetään tyypitettynä `inputs`-viittauksena. RSS-sisältöä ei kopioida tehtäväpyyntöön.

## Yleiskäyttöisyyden tavoite

Tehtäväpyynnön v2-sopimus erottaa tehtävän aiheen, tehtävätyypin, tehtäväluokan, käynnistystavan, syöteaineistot ja julkaisut. Se tukee erillistä `production`-luokkaa kertaluonteiseen ja toistuvaan sisällöntuotantoon. V2-skeema ja instanssin toiminnallinen validointi tukevat tracking-, production- ja maintenance-luokkia. Tehtäväpyynnön muodostava jono tuottaa kuitenkin toistaiseksi v1-pyyntöjä. Jos kanoninen tehtäväpyyntö on v2, jonotustyönkulku hylkää sen selkeällä ilmoituksella eikä yritä käsitellä sitä v1-logiikalla. V2-pyynnön muodostus ja production-suoritusohjaus kuuluvat myöhempään vaiheeseen. Noutaja ei saa päätellä puuttuvia kenttiä tai käsitellä v1-pyyntöä v2-sopimuksen mukaisena. Katso [yleiskäyttöisen tiedonkeruun ja julkaisemisen tavoite](https://github.com/mikknikk/aiheseurain/blob/main/docs/yleiskayttoinen-tiedonkeruu-ja-julkaiseminen.md).

## Rajaus tässä vaiheessa

Tämä ohje ei vielä toteuta noutajaa, v2-tehtäväpyyntöjen muodostusta, varaamista, production-jonotusta tai raportintuottajan käynnistystä. Nykyinen jono tuottaa v1-tehtäväpyyntöjä ja kieltäytyy käsittelemästä v2-pyyntöä ennen vaiheen 6 jonotustukea. Instanssissa ei ole tällä hetkellä aktiivista tehtävää, eikä tämä ohje muuta ajastuksia tai automaatioita.
