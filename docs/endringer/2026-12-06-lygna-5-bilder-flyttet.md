# Lygna: 5 bilder til er flyttet til riktig posisjon

**Dato:** 2026-12-06
**Filer:** `data/photos_lygna.json`

## Hva ble endret

Fem bilder har fått nye koordinater fra feltpunkter satt med «📷 Bildeposisjon»:

| Bilde | Sone | Flyttet | km |
|---|---|---|---|
| L-042 | Sone 9 Kvelland | 40 m | 10,91 → 10,95 |
| L-043 | Sone 9 Kvelland | 44 m | 10,91 → 10,95 |
| L-057 | Sone12 Vegge | 8 m | 14,95 → 14,96 |
| L-044 | Sone 18 Kvås | 25 m | 21,52 (uendret) |
| L-002 | Sone 18 Kvås | 684 m | 21,52 (uendret) |

- Feltene er oppdatert på samme måte som i første runde: `lat`/`lon`, `zone`/`locId` fra
  skjemaet, `soneAvstandM`, `autoSone: false` og `km` (`beregn_km.py lygna`).
- L-002 ligger nå nærmere starten av «Kvåsfossen til Gysfossen» enn Sone 18-punktet. Per Lasse
  bekreftet Sone 18 Kvås.
- Feltpunktene er merket som «behandlet» i `punkter.json`.

## Hvorfor

Andre runde med bildeflytting fra feltpunkter.

## Validering

- Bare de fem bildene er endret. De 53 andre er byte for byte like.

## Kjente mangler / oppfølging

- Ingen.
