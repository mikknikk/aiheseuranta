# Instanssin eheystarkistuksen ylläpitotehtävä

Tämä tiedosto kuvaa ylläpitotehtävän esimerkin. Tehtävä on pois käytöstä eikä sillä ole ajastusta tai automaattista käynnistystä.

## Pysyvät tunnisteet

- `maintenance_task_id` on UUIDv4 ja yksilöi ylläpitotehtävän määrityksen pysyvästi. Se säilyy suorituksesta toiseen.
- `maintenance_type_id` on slug-muotoinen tunniste, joka kuvaa tehtävätyyppiä.
- Yksittäinen suoritus saa myöhemmin oman `run_id)-tunnisteen. Sitä ei luoda tässä määrityksessä.

## Laajuus

`scope` on aina eksplisiittinen. Tuetut laajuustyypit ovat koko instanssi (`instance`), rajattu joukko seuranta-ID-tunnisteita (`tracking_ids`) tai erikseen tuetut polkukohteet (`paths`). Tyhjää tai epäselvää laajuutta ei päätellä nimestä.

## Käynnistystavat

`trigger.mode` erottaa kolme käynnistystapaa. Jokainen vaatii todennettavan viitteen:

- `scheduled`: `schedule_id` ja suunniteltu erääntymishetki.
- `event`: `event_id), joka viittaa havaittuun tapahtumaan.
- `manual`: `requester_id), joka yksilöi pyynnön tehneen ylläpitäjän.

Esimerkkitiedostossa käytetään vain manuaalisen käynnistyksen paikkamerkkiä. Paikkamerkki ei ole todellinen käyttäjätunniste eikä tehtävää voi käynnistää.

## Toimintataso ja oikeudet

A20:n kolme toimintatasoa ovat:

1. `advisory` (neuvova): analysoi ja raportoi; ei tee pysyviä muutoksia.
2. `preparatory` (valmisteleva): valmistelee ehdotuksen tai muutoksen, joka odottaa ihmisen hyväksyntää.
3. `bounded_autonomous` (rajattu itsenäinen): sallii vain erikseen allowlistatut, rajatut ja turvallisesti palautettavat muutokset pakollisten determinististen tarkistusten onnistuttua.

Oletuksena käytetään neuvovaa tai valmistelevaa tasoa. Esimerkin allowlist on tyhjä. Ylläpitotehtävä ei voi laajentaa omaa allowlistiään tai nostaa toimintatasoaan. Se ei voi itsenäisesti muuttaa seuranta-asetuksia, ohjeita, aikatauluja, käyttöoikeuksia tai tietoturvarajauksia eikä poistaa historiatietoja tai julkaista ohjelmistoa.

Ihmishyväksyntä sidotaan myöhemmin täsmälliseen muutossisältöön ja revisioon. Ylläpitotehtävä ei hyväksy omaa ehdotustaan.
