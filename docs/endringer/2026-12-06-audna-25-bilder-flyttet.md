# Audna: 25 bilder er flyttet til riktig posisjon

**Dato:** 2026-12-06
**Filer:** `data/photos_audna.json`

## Hva ble endret

25 bilder har fått nye koordinater fra feltpunkter satt med «📷 Bildeposisjon»:

| Sone | Bilder | Flyttet |
|---|---|---|
| Sone4 | A-093, A-094, A-095, A-096, A-097, A-098 | 31–86 m |
| Sone 5A | A-101–A-107, A-112–A-116, A-118, A-127–A-129 | 13–107 m |
| Sone 5B | A-148, A-149, A-150 | 35–46 m |

- Feltene er oppdatert som i Lygna-rundene: `lat`/`lon`, `zone`/`locId` fra skjemaet,
  `soneAvstandM`, `autoSone: false` og `km` (`beregn_km.py audna`). km endret seg med
  høyst 0,12.
- To bilder har fått ny sone fra skjemaet: A-093 (Sone 5A → Sone4, km 10,68) og A-150
  (Sone 5A → Sone 5B, km 14,47). Begge ligger der sonene overlapper, og
  nærmeste-punkt-regelen i pipelinen ville valgt 5A. Valget i feltpunktet er beholdt.
- Flytteskriptet tar nå elva som argument (det var låst til Lygna).
- Feltpunktene er merket som «behandlet» i `punkter.json`.

## Hvorfor

Tredje runde med bildeflytting fra feltpunkter, første gang i Audna.

## Validering

- Bare de 25 bildene er endret. De 160 andre er byte for byte like.

## Kjente mangler / oppfølging

- Ingen.
