# Admin: kortene er lukket som standard og husker sist brukte tilstand

**Dato:** 2026-12-06
**Filer:** `admin/index.html` (ingen versjonslinje)

## Hva ble endret

- Alle kortene i adminpanelet er lukket som standard. Før var «Nyheter» og «Media» åpne.
- Hvilke kort som er åpne, lagres i nettleseren (`localStorage`, nøkkel `elvesona_admin_kort`).
  Panelet åpner derfor slik det sist ble brukt.
- «Nyheter» og «Scoringsparametre» har fått id (`newsDetails`, `scoreDetails`), slik at alle
  kortene kan huskes.
- `openSettings()` (chipene øverst) åpner fortsatt «Nøkler og tilgang», og det huskes også.

## Hvorfor

Per Lasse: «i admin panelet skal alle kortene være kollapset som default, men huske innstillingen
jeg sist brukte.»

## Validering

- `python scripts/valider.py admin/index.html` — OK.
- Uten lagret tilstand var alle åtte kortene lukket.
- Etter å ha åpnet «Sonepolygoner» og «Tilbakemeldinger» og lastet siden på nytt, var akkurat de
  to åpne. Det ble også lagret når et kort ble lukket.
- Konsollen er uten feil.

## Kjente mangler / oppfølging

- Tilstanden gjelder per nettleser, så PC og mobil husker hver sin.
