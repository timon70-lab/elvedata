# Mandalselva v1.085 — ny nedre grense for Sone 1

**Dato:** 2026-12-27
**Fil:** `mandalselva/index.html`
**Forrige versjon:** v1.084

## Hva ble endret

- Nedre grense for Sone 1 går nå i rett linje mellom to «grense»-punkter registrert i kartet
  2026-12-27: Sjøsanden i vest (58.020885, 7.453451) og Østerland i øst (58.018691, 7.456756).
  Før stoppet sonen ved piren. Nå er munningen utenfor piren med.
- `ZONE_COORDS`: startpunktet for Sone 1 er flyttet til midt på den nye linja (58.01966, 7.455296).

Andre filer i samme commit:
- `data/soner_mandalselva.geojson` er generert på nytt.
- `scripts/sonepolygoner.py`: nytt valg `osm.midtlinje_ut`, som forlenger midtlinja fra munningen
  og ut i sjøen når sonen går lenger ut enn OSM-elvelinja.
- `scripts/sonepolygoner_oppsett.json`: sjøflate, forlenget midtlinje og grenselinja for Mandalselva.
- `data/raw/osm_mandalselva.json`: hentet på nytt med kystlinja ved munningen. Elvedataene er like.
- Samme startpunkt i `scripts/foto_pipeline.py`, `scripts/issue_foto_pipeline.py` og
  `admin/index.html` (`ALL_RIVER_ZONES`).

## Hvorfor

Per Lasse registrerte nye grensepunkter for Sone 1 med «➕ Marker punkt» i kartet.

## Validering

- `python scripts/valider.py mandalselva/index.html` — OK. `admin/index.html` — OK.
- Grensen går gjennom begge punktene (avvik under 0,5 m). Kontrollert i kartet på PC, og siden
  lastet i mobilstørrelse. Ingen JS-feil.
- De andre sonene i Mandalselva er uendret, bortsett fra avrundede hjørnepunkter (rundt en meter)
  i «Fuskeland under Nødingfossen» og Sone 3. De fem andre elvene ble generert på nytt og er uendret.
- `beregn_km.py mandalselva --dry-run`: endringen gir ingen nye km-verdier for bilder eller videoer.
