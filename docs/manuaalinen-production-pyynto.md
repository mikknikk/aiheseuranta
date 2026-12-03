# Manuaalisen production-tehtävän lisääminen jonoon

Tämä ohje koskee ihmiskäyttäjää, joka haluaa pyytää yhden käytössä olevan V2-production-tehtävän jonoon. Pyyntö ei muuta tehtävän määritystä eikä käynnistä raportintuottajaa.

## Edellytykset

- Production-tehtävän määritys löytyy hakemistosta `config/production-tasks/`, sen `enabled` on `true` ja `execution.mode` on `manual`.
- Tehtävätyyppi ja mahdolliset profiilit ovat olemassa ja yhteensopivia.
- Jos tehtävä laajentaa aiempaa aihekohtaista tutkimusta, production-määrityksessä on oltava oikea `topic_id`, ja vastaavan aiheen on oltava määriteltynä samalla tehtävätyypillä. Otsikon samankaltaisuudesta ei päätellä tutkimuksen identiteettiä.
- Käyttäjällä on oikeus tehdä commit instanssirepositorion `main`-haaraan.

## Pyynnön luominen

Suorita komento Aiheseurain-ohjelmistorepositorion juuressa. Vaihda pyytäjän tunniste ja perustelu tilanteeseen sopiviksi:

```bash
python scripts/create_production_request.py \
  --instance-root /polku/aiheseuranta \
  --production-task-id lichen-nutrition-research \
  --requester-id oma-tunniste \
  --reason "Tutkimuksen uusi laajennus"
```

Työkalu tarkistaa tehtävän määrityksen, tehtävätyypin, profiilit, mahdollisen aiheen ja aikavälivaatimuksen. Se luo UUIDv4-tunnisteisen, instanssin aikavyöhykkeen mukaisen pyynnön hakemistoon `data/production-requests/`. Työkalu ei tee Git-committia.

Tarkista luotu JSON-tiedosto ja commitoi se instanssirepositorion ``main`-haaraan. Commit on varsinainen jonoon lisääminen. `data/production-requests/`-polkuun tehty push käynnistää jonotarkistuksen automaattisesti `main`-haarassa. Sama työnkulku voidaan käynnistää myös manuaalisesti.

## Mitä sen jälkeen tapahtuu

- Jos jono on vapaa ja pyyntö on kelvollinen, jonotarkistus muodostaa V2-production-tehtäväpyynnön ja run-/event-historian `main`-haaraan. Tehtävä ja sen ajohistoria siirretään `arkisto`-haaraan vasta terminaalitilassa.
- Jos jokin muu tehtävä on aktiivinen, pyyntö jää odottamaan seuraavaa jonotarkistusta.
- Pyyntö säilytetään muuttumattomana myös kulutuksen jälkeen. Samaa `request_id`-tunnistetta ei voi käyttää kahden ajon luomiseen.
- Tehtäväpyynnön muodostuminen ei vielä käynnistä raportintuottajaa. Tuottajan käynnistys on erillinen vaihe. Aktiivinen tehtävä näkyy manifestissa, josta tuottaja lukee sen.

``requester_id` on auditointiin tarkoitettu tunniste, ei käyttöoikeustarkistus. Varsinainen kirjoitusoikeus määräytyy GitHubin käyttöoikeuksista ja commitin tekijätiedoista. Älä tallenna pyyntöön salaisuuksia tai tarpeettomia henkilötietoja.

Yhteinen tekninen sopimus ja CLI:n tarkempi kuvaus: [Aiheseurain / docs/task-queue.md](https://github.com/mikknikk/aiheseurain/blob/main/docs/task-queue.md#production-triggerit-333).
