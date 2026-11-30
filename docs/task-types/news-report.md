# Uutisraportin tehtävätyyppi

**Tarkoitus:** esimerkki yleisestä uutisraportin tehtävätyypistä.

Tämä tiedosto kuvaa tehtävätyypin toimituksellista ja käsittelytarkoitusta. Koneelliset asetukset ovat tiedostossa `config/task-types/news-report.json`. Esimerkki ei ole aktiivinen tehtävä eikä määritä käyttäjän aiheita, hakusanoja, lähteitä tai suoritusvälejä.

## Määrityksen rajat

- Tehtävätyypin `id` on pysyvä `news-report`.
- Oletuslähteet ja pakolliset lähde–kanava-parit ovat tyhjiä, kunnes lähdevalinta hyväksytään.
- Lähdehaku ja rekisteriin lisääminen ovat oletuksena pois käytöstä.
- Tehtävätyypin asetusskeeman viite osoittaa ohjelmistorepon tulevaan skeematiedostoon. Skeema toteutetaan vaiheessa 4.
- Profiilit ja aihekohtaiset määritykset saavat muuttaa vain `overridable_paths`-luettelossa nimettyjä asetuksia.
- Yleinen aikavyöhyke, tunnisteet, revisiot ja tehtäväpyynnön rakenteelliset kentät eivät ole ylikirjoitettavissa.

## Raportointi

Raportti on suomenkielinen RSS-item, joka sisältää koko raportin. RSS-itemissä ei käytetä `link`-elementtiä. Varsinainen raportointijakso tulee seurattavan yhdistelmän tehtäväpyynnöstä; tämä tehtävätyyppiesimerkki ei aseta aktiivista aikataulua.

## Käyttöönotto

Tehtävätyyppiä voi käyttää vasta, kun sen asetusskeema, profiilit, lähdevalinta ja käyttäjän hyväksymä aihekohtainen määritys on toteutettu ja validoitu.
