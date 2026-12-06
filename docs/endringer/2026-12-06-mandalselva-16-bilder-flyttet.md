# Mandalselva: 16 bilder er flyttet til riktig posisjon

**Dato:** 2026-12-06
**Filer:** `data/photos_mandalselva.json`

## Hva ble endret

16 bilder har fått nye koordinater fra feltpunkter satt med «📷 Bildeposisjon»:

| Sone | Bilder | Flyttet |
|---|---|---|
| Fuskeland under Nødingfossen | M-150, M-151, M-152, M-153 | 25–26 m |
| Bringsdal A | M-169 | 4 m |
| Fuskeland B | M-149 | 9 m |
| Grimefossen A | M-063, M-064 | 31–33 m |
| Hauge B1 | M-001, M-340 | 12–18 m |
| Sone 3 | M-283, M-231, M-046, M-047, M-048 | 11–60 m |
| Sone 4 | M-337 | 42 m |

- Feltene er oppdatert som i tidligere runder: `lat`/`lon`, `zone`/`locId` fra skjemaet,
  `soneAvstandM`, `autoSone: false` og `km` (`beregn_km.py mandalselva`). km endret seg med
  høyst 0,04.
- To bilder har fått ny sone fra skjemaet: M-169 (Bringsdal B → Bringsdal A, km 12,35) og
  M-149 (Bringsdal B → Fuskeland B, km 12,63). Begge ligger der sonene overlapper. Valget i
  feltpunktet er beholdt.
- Feltpunktet for M-337 hadde ingen sone, så bildet beholder Sone 4.
- `beregn_km.py` skrev også om `data/videoer_mandalselva.json` (nytt innrykk og km for videoene
  som er lagt inn via admin). Den endringen er holdt utenfor denne runden.
- Feltpunktene er merket som «behandlet» i `punkter.json`.

## Hvorfor

Fjerde runde med bildeflytting fra feltpunkter, første gang i Mandalselva.

## Validering

- Bare de 16 bildene er endret. De 355 andre er byte for byte like.

## Kjente mangler / oppfølging

- Videoene som er lagt inn via admin, mangler trolig km til `beregn_km.py mandalselva` kjøres
  og videofila committes.
