# Flyfoto: den faste kantbredden på 2,5 px er fjernet

**Dato:** 2026-12-06
**Filer:**
- `otra/index.html` (v1.097 → v1.098)
- `mandalselva/index.html` (v1.072 → v1.073)
- `audna/index.html` (v1.174 → v1.175)
- `tovdalselva/index.html` (v1.023 → v1.024)
- `sygna/index.html` (v1.054 → v1.055)
- `lygna/index.html` (v1.077 → v1.078)

## Hva ble endret

- CSS-regelen `#map.bl-foto:not(.lav-zoom) .leaflet-soneflater-pane path { stroke-width:2.5px; }`
  og kommentaren over den er fjernet.
- Kantbredden på sonepolygonene følger nå `bredde` og `breddeValgt` fra adminpanelet på alle
  kartlag, også flyfoto.
- `bl-foto`-klassen settes fortsatt på kartet ved lagbytte, men ingen regler bruker den lenger.

## Hvorfor

Per Lasse: «fjern 2,5 px-låsen på flyfoto». Låsen overstyrte kantbredden fra adminpanelet.

## Validering

- `python scripts/valider.py` på alle seks kart — OK.
- Hvert kart ble testet på flyfoto og zoom 14:
  - Kanten var 2 px, som er `bredde` i `config.json`, satt av Per Lasse i admin.
  - Med `bredde=4` ble kanten 4 px.
- Lagring fra adminkortet er bekreftet i drift: `config.json` har to commits «Oppdater
  sonepolygoner via admin».

## Kjente mangler / oppfølging

- Ingen.
