# Tapahtumaseurannan tehtävätyyppi

**Tarkoitus:** esimerkki yleisestä tapahtumaseurannan tehtävätyypistä.

Tämä tiedosto kuvaa tapahtumaseurannan tehtävätyypin yleisen käsittelytarkoituksen. Koneelliset asetukset ovat tiedostossa `config/task-types/event-monitor.json`. Esimerkki ei aktivoi tapahtumaseurantaa eikä valitse tapahtumakategorioita, alueita, lähteitä tai suoritusväliä.

## Määrityksen rajat

- Tehtävätyypin `id` on pysyvä `event-monitor`.
- Oletuslähteet ja pakolliset lähde–kanava-parit ovat tyhjiä.
- Lähdehaku ja rekisteriin lisääminen ovat oletuksena pois käytöstä.
- Asetusskeeman viite osoittaa ohjelmistorepon tulevaan skeematiedostoon; skeema toteutetaan vaiheessa 4.
- Profiilit ja aihekohtaiset määritykset saavat muuttaa vain `overridable_paths)-luettelossa nimettyjä asetuksia.

## Raportointi

Raportti on suomenkielinen RSS-item, joka sisältää koko raportin. RSS-itemissä ei käytetä `link`-elementtiä. Tapahtumien ajankohdat ja aikavyöhykkeet ilmaistaan vain todennettujen tietojen perusteella.

## Käyttöönotto

Tehtävätyyppiä voi käyttää vasta, kun sen asetusskeema, profiilit, lähdevalinta ja käyttäjän hyväksymä aihekohtainen määritys on toteutettu ja validoitu.
