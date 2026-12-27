# Mandalselva v1.086 — nye grenser for Fuskeland og Bringsdal

**Dato:** 2026-12-27
**Fil:** `mandalselva/index.html`
**Forrige versjon:** v1.085

## Hva ble endret

Ti grensepunkter registrert i kartet 2026-12-27 er lagt inn. `ZONE_COORDS` og polygonene er
oppdatert for:

- Fuskeland under Nødingfossen: nedre grense. Den går nå rett over fra punktet til midt i elva,
  så bukta nedenfor (ca. 4 200 m²) ikke lenger er med.
- Fuskeland A: nedre og øvre grense.
- Fuskeland B: nedre og øvre grense.
- Fuskeland C: nedre grense.
- Fuskeland D: øvre grense.
- Bringsdal A: øvre grense. Østbredden nedenfor punktet hører nå til A, ikke B.
- Bringsdal B: nedre grense.
- Bringsdal B/C: felles grense.

Andre filer i samme commit:
- `data/soner_mandalselva.geojson` er generert på nytt.
- `scripts/sonepolygoner_oppsett.json`: én grenselinje per punkt (`grenselinjer`). Vinkelrette kutt
  havnet opptil 25 m fra punktene, fordi elva svinger mye her.
- Samme koordinater i `scripts/foto_pipeline.py`, `scripts/issue_foto_pipeline.py` og
  `admin/index.html` (`ALL_RIVER_ZONES`).

## Hvorfor

Per Lasse registrerte nye grensepunkter med «➕ Marker punkt» i kartet.

## Validering

- `python scripts/valider.py mandalselva/index.html` — OK. `admin/index.html` — OK.
- Grensene går gjennom punktene (avvik under 0,5 m, Bringsdal B nede 1,6 m). Kontrollert i kartet
  på PC, og siden lastet i mobilstørrelse. Ingen JS-feil.
- De andre sonene i Mandalselva er uendret, bortsett fra avrundede hjørnepunkter i Sone 3 og
  Sone 4. De fem andre elvene ble generert på nytt og er uendret.
- `beregn_km.py mandalselva --dry-run`: endringen gir ingen nye km-verdier.

## Oppfølging

- Punktet for øvre grense Bringsdal A var registrert som type «bilde» for M-168. Kommentaren sier
  grense, så det er brukt som grense. Bildet M-168 er ikke flyttet.
- Punktparene Fuskeland A/B, Fuskeland B/C og Bringsdal A/B ligger 7–10 m fra hverandre. Mellom
  Fuskeland A og B, og mellom B og C, er det derfor en smal stripe uten sone.
