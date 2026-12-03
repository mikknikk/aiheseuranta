# Tehtävän nouto-ohje

## Kanoninen lähde

Ainoa aktiivisen tehtävän osoitin on instanssirepositorion `main`-haaran `data/producer/active-task.json`.

- Kun `status=none`, tuottaja päättää ajon normaalina no-op-suorituksena.
- Kun `status=active`, `readiness`-arvon on oltava `ready` ja `blockers`-taulukon tyhjä.
- Tuottaja noutaa tehtäväsnapshotin ja run-tietueen manifestin täsmällisistä repository-, branch-, path- ja revision-viitteistä. Se tarkistaa viitteiden tunnisteet ja tiivisteet.
- Tehtäväpyyntö, syötteet, ohjeet ja tuottajaprompti noudetaan niiden omista muuttumattomista revisioista. Uusinta versiota ei käytetä vanhan viitteen korvikkeena.

## Yhden tuottajan toimintamalli

Tuottajia on yksi. Varaus-, claim-, lease-, heartbeat- tai rinnakkaisuudenhallintaa ei käytetä. Ennen tutkimusta tuottaja tarkistaa `inbox`-haarasta, onko sama `run_id` jo toimitettu.

Tuottaja tekee tehtävän mukaisen tutkimuksen tai tuotantotyön, muodostaa toimituspaketin ja kirjoittaa sen yhtenä atomisena commitina `inbox`-haaraan. Se varmistaa commitin ja lopettaa heti. Se ei käynnistä eikä odota Actions-vastaanottoa, arkistointia tai julkaisua.

## Tehtävien säilytys

Jonossa ja käsittelyssä oleva tehtävä, sen run-tietue ja tapahtumat säilyvät `main`-haarassa. Tehtävä siirretään `arkisto`-haaraan vasta terminaalitilassa, kuten onnistuneen valmistumisen tai lopullisen epäonnistumisen jälkeen. `inbox` sisältää vain käsittelemättömiä toimituspaketteja.

Tuottaja ei muuta tehtävän tai runin tilaa, tehtäväpyyntöä, ajastuksia, aikavyöhykettä, promptin käyttöönottoa eikä kohdekeskustelua. Jos manifestin viitteet ovat ristiriidassa tai turvallinen toimitus ei onnistu, tuottaja pysähtyy ja ilmoittaa täsmällisen esteen.
