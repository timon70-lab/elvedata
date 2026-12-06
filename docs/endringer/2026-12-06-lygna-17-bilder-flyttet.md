# Lygna: 17 bilder flyttet til riktig posisjon

**Dato:** 2026-12-06
**Filer:** `data/photos_lygna.json`

## Hva ble endret

17 bilder i Sone 8 Prestegården har fått nye koordinater fra feltpunktene Per Lasse satte med
«📷 Bildeposisjon». Bildene er L-004, L-005, L-016, L-019, L-020, L-021, L-023, L-024, L-025,
L-026, L-027, L-028, L-029, L-030, L-031, L-035 og L-036.

- `lat`/`lon` er hentet fra punktene i `punkter.json` (elvesona-tilbakemeldinger).
- Bildene ble flyttet mellom 9 og 159 m.
- `zone` og `locId` er satt til sonen som ble valgt i skjemaet. Det er Sone 8 for alle, som
  før.
- `soneAvstandM` er regnet ut på nytt mot Sone 8-segmentet, med samme formel som
  `foto_pipeline.py`.
- `autoSone` er satt til `false`, fordi posisjon og sone er satt for hånd.
- `km` er regnet ut på nytt med `python scripts/beregn_km.py lygna`. 14 bilder fikk ny verdi,
  og ingen andre bilder ble endret.

Pipelinens regel om nærmeste sonepunkt ville lagt L-028 og L-029 i Sone 6 og L-027 i Sone 5.
Grunnen er at Sone 8 bare har punkter på østbredden. Valget i feltskjemaet er beholdt.

Feltpunktene er merket som «behandlet» i `punkter.json`.

## Hvorfor

Mange bilder hadde feil koordinater. Dette er første runde med «📷 Bildeposisjon».

## Validering

- Kontrollert at bare de 17 bildene er endret. De 41 andre er byte for byte like.
- `foto_pipeline.py` legger bare til nye bilder, så rettelsene blir stående.

## Kjente mangler / oppfølging

- Flere runder kommer i de andre elvene.
