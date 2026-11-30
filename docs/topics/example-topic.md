# Esimerkkiaihe

Tämä on vain tietomallin eheyttä testaava esimerkkiaihe. Se ei edusta käyttäjän hyväksymää aihetta eikä saa aktivoitua automaattisesti.

- `topic_id` yksilöi aiheen.
- `tracking_id` yksilöi pysyvästi tämän aihe–profiili–tehtävätyyppi-yhdistelmän. Se ei muutu nimen tai asetusten muuttuessa eikä sitä käytetä uudelleen.
- `profiles` on järjestetty luettelo; kaikki profiilit kuuluvat samaan tehtävätyyppiin. Esimerkissä käytetään kahta uutisraportin profiilia järjestyksessä, jotta myöhemmän profiilin korvaava vaikutus on näkyvä.
- `interval` sijaitsee yhdistelmän omassa määrityksessä. Tässä käytetty seitsemän päivän arvo on esimerkkidata, ei hyväksytty suoritusväli.
- `source_registry` viittaa instanssin yhteiseen lähderekisteriin.
- `source_selection.mode` voi olla `inherit`, `extend` tai `replace`. Pakollisia lähde–kanava-pareja ei voi poistaa.

JSON-määritys on koneellisesti käsiteltävän tiedon ensisijainen lähde. Tämä Markdown-tiedosto sisältää vain toimituksellisen ohjeen.
