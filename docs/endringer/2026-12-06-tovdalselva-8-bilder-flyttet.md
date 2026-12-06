# Tovdalselva: 8 bilder er flyttet til riktig posisjon

**Dato:** 2026-12-06
**Filer:** `data/photos_tovdalselva.json`

## Hva ble endret

Åtte bilder i Sone 2 har fått nye koordinater fra feltpunkter satt med «📷 Bildeposisjon»:
T-028, T-029, T-030, T-031, T-033, T-034, T-035 og T-036. De er flyttet 66–123 m.

- Feltene er oppdatert som i tidligere runder: `lat`/`lon`, `zone`/`locId` fra skjemaet,
  `soneAvstandM`, `autoSone: false` og `km` (`beregn_km.py tovdalselva`). km endret seg med
  høyst 0,05.
- `beregn_km.py` skrev også om `data/videoer_tovdalselva.json`. Den endringen er holdt utenfor
  denne runden, som for Mandalselva og Sygna.
- Feltpunktene er merket som «behandlet» i `punkter.json`.

## Hvorfor

Sjette runde med bildeflytting fra feltpunkter, første gang i Tovdalselva.

## Validering

- Bare de åtte bildene er endret. De 33 andre er byte for byte like.

## Kjente mangler / oppfølging

- Ingen.
