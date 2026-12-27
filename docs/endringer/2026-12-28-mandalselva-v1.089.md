# Mandalselva v1.089 — 23 nye grensepunkter fra Furuholmen til Sone 4

**Dato:** 2026-12-28
**Fil:** `mandalselva/index.html`
**Forrige versjon:** v1.088

## Hva ble endret

23 grensepunkter registrert i kartet 2026-12-27 er lagt inn i `ZONE_COORDS` og polygonene:
- Furuholmen: øvre grense.
- Smeland / Holmesland A, Holmesland A / B og Holmesland B / P: felles grense.
- Holmesland P: øvre grense. Holmesland C: nedre grense.
- Hauge A / B1, B1 / B2 og B2 / C: felles grense. Hauge C: øvre grense. Hauge D: nedre grense.
- Sone 3: elveløpet vest for punktet ved 58.18054, 7.53508 er tatt ut av sonen.
- Sone 3 / Klevelandsfossen: felles grense, ca. 180 m lenger opp enn før.
- Klevelandsfossen: øvre grense. Steinshylen: nedre grense (på hver side av brua).
- Steinshylen: østsiden slutter ved det nye punktet. De siste ca. 370 m gjelder bare vestsiden.
- Bjåhylen / Nodehylen: felles grense.
- Nodehylen / Strædethylen / Laksehylen ved Storøy: én grenselinje med knekk over øya. Nodehylen
  har nå begge sider av østre løp opp til linja. Før hadde Strædethylen vestsiden der.
- Laksehylen: går nå forbi demningen og opp til brua, ca. 270 m lenger enn før.
- Sone 4: starter ved brua. Sidearmen i vest slutter ved det nye punktet.

Andre filer i samme commit:
- `data/soner_mandalselva.geojson` er generert på nytt.
- `scripts/sonepolygoner_oppsett.json`: 14 nye `grenselinjer`, `kutt_grein` for Sone 3, `kun_side`
  for Steinshylen (fjernet for Nodehylen), `midtlinje_opp` og nye kutt for Sone 4.
- `scripts/sonepolygoner.py`: nytt valg `osm.midtlinje_opp`, `linje` i kuttene til `flate`, og
  `kutt_grein` kan ha knekk.
- Samme koordinater i `scripts/foto_pipeline.py`, `scripts/issue_foto_pipeline.py` og
  `admin/index.html` (`ALL_RIVER_ZONES`).

## Hvorfor

Per Lasse registrerte nye grensepunkter med «➕ Marker punkt».

## Validering

- `python scripts/valider.py mandalselva/index.html` — OK. `admin/index.html` — OK.
- Grensene går gjennom alle 23 punktene (største avvik 1,3 m), og punktene fra v1.086 ligger
  fortsatt på sonegrensene. Kontrollert på flyfoto. Kartet er åpnet på PC og i mobilstørrelse,
  ingen JS-feil.
- De fem andre elvene ble generert på nytt og er uendret.
- `beregn_km.py mandalselva --dry-run`: endringen gir ingen nye km-verdier.

## Oppfølging

- Tre av punktene var registrert på bildene M-238, M-242 og M-252. De er brukt som grenser, slik
  kommentarene sier. Bildene er ikke flyttet.
- Fire bilder ligger nå i nabosonen til den de er merket med: M-238 (merket Nodehylen, ligger i
  Bjåhylen) og M-311, M-312 og M-313 (merket Holmesland A, ligger i Holmesland B). Ikke endret.
