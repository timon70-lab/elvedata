# Sygna: 7 bilder er flyttet til riktig posisjon

**Dato:** 2026-12-06
**Filer:** `data/photos_sygna.json`

## Hva ble endret

Sju bilder i «Alle åpne soner» har fått nye koordinater fra feltpunkter satt med
«📷 Bildeposisjon»: S-009, S-014, S-015, S-016, S-017, S-018 og S-019. De er flyttet 5–23 m.

- Feltene er oppdatert som i tidligere runder: `lat`/`lon`, `zone`/`locId` fra skjemaet,
  `soneAvstandM`, `autoSone: false` og `km` (`beregn_km.py sygna`). km endret seg med
  høyst 0,01.
- `beregn_km.py` skrev også om `data/videoer_sygna.json`. Den endringen er holdt utenfor
  denne runden, som for Mandalselva.
- Feltpunktene er merket som «behandlet» i `punkter.json`.

## Hvorfor

Femte runde med bildeflytting fra feltpunkter, første gang i Sygna.

## Validering

- Bare de sju bildene er endret. De 12 andre er byte for byte like.

## Kjente mangler / oppfølging

- Ingen.
