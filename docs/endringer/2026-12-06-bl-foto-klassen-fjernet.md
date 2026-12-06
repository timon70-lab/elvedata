# bl-foto-klassen er fjernet

**Dato:** 2026-12-06
**Filer:**
- `otra/index.html` (v1.098 → v1.099)
- `mandalselva/index.html` (v1.073 → v1.074)
- `audna/index.html` (v1.175 → v1.176)
- `tovdalselva/index.html` (v1.024 → v1.025)
- `sygna/index.html` (v1.055 → v1.056)
- `lygna/index.html` (v1.078 → v1.079)

## Hva ble endret

- Linja `document.getElementById('map').classList.toggle('bl-foto', id === 'foto');` i
  `setBaseLayer()` er fjernet.
- Klassen ble brukt bare av regelen for den faste kantbredden på 2,5 px, som ble fjernet i
  forrige runde.

## Hvorfor

Per Lasse: «fjern bl-foto-klassen også».

## Validering

- `python scripts/valider.py` på alle seks kart — OK.
- I hvert kart virker bytte til flyfoto som før: flyfotoknappen blir aktiv, og konsollen er uten
  feil.

## Kjente mangler / oppfølging

- Testklonen `otra2/index.html` har fortsatt både klassen og 2,5 px-regelen. Den røres bare når
  Per Lasse ber om det.
