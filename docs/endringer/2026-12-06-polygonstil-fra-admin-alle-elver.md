# Polygonstil fra adminpanelet i alle seks elver

**Dato:** 2026-12-06
**Filer:**
- `mandalselva/index.html` (v1.070 → v1.071)
- `audna/index.html` (v1.172 → v1.173)
- `tovdalselva/index.html` (v1.021 → v1.022)
- `sygna/index.html` (v1.052 → v1.053)
- `lygna/index.html` (v1.075 → v1.076)
- `admin/index.html`

## Hva ble endret

- De fem kartene leser nå utseendet på sonepolygonene fra `data/config.json`, slik Otra har
  gjort siden v1.096.
  - Den felles standarden ligger i `polygon.default`, og elva kan overstyre enkeltverdier
    (for eksempel `polygon.sygna`).
  - Koden er den samme som i Otra (`POLY_CFG`, `lesPolyCfg()`), bare med elvas eget navn.
  - Dagens tall brukes hvis `config.json` ikke kan hentes, og ugyldige verdier ignoreres.
- Adminkortet «🗺️ Sonepolygoner i kartet» sier nå at verdiene gjelder alle seks elvekart.

## Hvorfor

Per Lasse: «bygg polygonstilen i de fem andre elvene også».

## Validering

- `python scripts/valider.py` på alle fem kartene og `admin/index.html` — OK.
- Hvert kart ble lastet i nettleseren og zoomet til 14:
  - Uten overstyring var stilen 0,22 / 0,9 / 1,5, som før.
  - Med `default.fyll=0,5` og `{elv}.bredde=4` ble stilen 0,5 / 0,9 / 4.
  - Antall polygoner per kart: Mandalselva 40, Lygna 19, Audna 10, Tovdalselva 7 og Sygna 1.

## Kjente mangler / oppfølging

- Ingen kjente.
