# Mandalselva v1.088 — skillet rettet tre steder og sju nye grensepunkter

**Dato:** 2026-12-27
**Fil:** `mandalselva/index.html`
**Forrige versjon:** v1.087

## Hva ble endret

Skillet mellom vest- og østsiden er flyttet til midten av elva på tre strekninger:
- Pålshola (Fuskeland B mot Fuskeland A og Bringsdal A): opptil 34 m, ca. 210 m langs elva.
- Nedre del av Holmesland A mot Hauge A: opptil 21 m, ca. 320 m langs elva. Målt fra den lille
  øya, ikke fra bredden bak den.
- Kulpen øverst i Strædethylen mot Laksehylen: opptil 22 m, ca. 140 m langs elva.

Sju grensepunkter registrert i kartet 2026-12-27 er lagt inn i `ZONE_COORDS` og polygonene:
- Fossefjellene syd: nedre og øvre grense. Sonen starter nå ca. 80 m lenger opp enn før.
- Fossefjellene: øvre grense. Nedre grense er satt lik øvre grense for Fossefjellene syd, ellers
  ville de to sonene overlappet.
- Grimefossen A: nedre og øvre grense.
- Grimefossen B: nedre grense.
- Stoveland: øvre grense.

Andre filer i samme commit:
- `data/soner_mandalselva.geojson` er generert på nytt.
- `scripts/sonepolygoner_oppsett.json`: tre nye `skille`-linjer og sju `grenselinjer`.
- `scripts/sonepolygoner.py`: `kun_side` bruker nå også `skille` (Laksehylen).
- Samme koordinater i `scripts/foto_pipeline.py`, `scripts/issue_foto_pipeline.py` og
  `admin/index.html` (`ALL_RIVER_ZONES`).

## Hvorfor

Per Lasse ba om at skillet ble rettet de tre stedene som ble funnet da resten av elva ble sjekket
etter v1.087, og registrerte nye grensepunkter med «➕ Marker punkt».

## Validering

- `python scripts/valider.py mandalselva/index.html` — OK. `admin/index.html` — OK.
- Grensene går gjennom punktene (avvik under 0,5 m), og punktene fra v1.086 ligger fortsatt på
  sonegrensene. Kontrollert på flyfoto og kart på PC, og siden lastet i mobilstørrelse. Ingen JS-feil.
- De fem andre elvene ble generert på nytt og er uendret.
- `beregn_km.py mandalselva --dry-run`: endringen gir ingen nye km-verdier.

## Oppfølging

- Vestbredden av Fuskelandshølen, nedenfor Fossefjellene syd, hører ikke til noen sone.
