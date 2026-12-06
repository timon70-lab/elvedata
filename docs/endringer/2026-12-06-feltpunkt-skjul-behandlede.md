# Feltregistrering: behandlede punkter vises ikke lenger i kartet

**Dato:** 2026-12-06
**Filer:** `felles/registrering.js`

## Hva ble endret

- Feltpunkter med status «behandlet» tegnes ikke lenger i elvekartene. Det gjelder alle typer.
- Bare nye punkter (oransje) og punkter i kø på enheten (grå) vises.
- Den grønne prikkstilen (`.reg-pin.behandlet`) og teksten «· behandlet» i popupen er fjernet.
- Behandlede punkter finnes fortsatt i `punkter.json` og i adminpanelet under
  «📍 Feltpunkter», med filteret «Behandlet».

## Hvorfor

Per Lasse: «de grønne prikkene i kartet trenger vi ikke når punktene er behandlet. De bare
forstyrrer og legger seg over bilde ikonene.»

## Validering

- `node --check felles/registrering.js` — OK.
- Testet i Lygna lokalt med et midlertidig, ugyldig token og en stubbet `punkter.json` med ett
  behandlet og ett nytt punkt. Bare det nye punktet ble tegnet. Tokenet ble slettet etterpå.

## Kjente mangler / oppfølging

- Dashbordene laster `registrering.js?v=1`, så det kan ta opptil cirka 10 minutter før
  endringen når mobilen.
