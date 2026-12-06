# otra2: bl-foto og 2,5 px-regelen er fjernet

**Dato:** 2026-12-06
**Filer:** `otra2/index.html` (v0.081 → v0.082)

## Hva ble endret

- CSS-regelen `#map.bl-foto:not(.lav-zoom) .leaflet-soneflater-pane path { stroke-width:2.5px; }`
  og kommentaren over den er fjernet.
- Linja i `setBaseLayer()` som satte `bl-foto`-klassen på kartet, er fjernet.
- Testklonen er dermed lik de seks elvekartene på dette punktet. Den henter likevel ikke
  polygonstilen fra `config.json`, siden otra2 ikke holdes i takt med otra.

## Hvorfor

Per Lasse: «fjern bl-foto og 2,5 px-regelen i otra2 også».

## Validering

- `python scripts/valider.py otra2/index.html` — OK.

## Kjente mangler / oppfølging

- Ingen.
