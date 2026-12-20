# Mandalselva v1.080 — Sone 3 uten sidegreiner

**Dato:** 2026-12-20
**Fil:** `mandalselva/index.html`
**Forrige versjon:** v1.079

## Hva ble endret

- Sone 3 følger nå bare hovedløpet fra Øyslebø ned til Skarpryshølen. To sidegreiner som hang med
  i elveflaten fra OpenStreetMap er tatt ut:
  - greina østover fra Øyslebø langs Brelandsveien (ca. 68 000 m²)
  - armen Skoptet fra Skaue ned mot Nome (ca. 186 000 m²)
- Nytt valg i `scripts/sonepolygoner.py`: `kutt_grein` per sone, en liste med rette linjer over
  munningen til sidegreiner. Sonen deles ved linja, og bitene som ikke berører midtlinja fjernes.
- Bare versjonsnummeret er endret i `mandalselva/index.html`. Polygonet hentes fra
  `data/soner_mandalselva.geojson` i runtime.

Andre filer i samme commit: `data/soner_mandalselva.geojson`, `scripts/sonepolygoner.py`,
`scripts/sonepolygoner_oppsett.json` (Sone 3 med to `kutt_grein`), `docs/ny-elv-sjekkliste.md`.

## Hvorfor

Da Sone 3 ble sammenlignet med sonekartet hos Inatur, viste det seg at Elvesona tok med de to
sidegreinene. Per Lasse bekreftet at de ikke hører til sonen.

## Validering

- `python scripts/valider.py mandalselva/index.html` — OK
- Kart-UX A–C (`docs/kart-ux-standarder.md`): ikke berørt, bare sonepolygonet er endret.
- `sonepolygoner.py mandalselva` kjørt på nytt uten `--hent`. Av de 40 sonene i fila er bare
  Sone 3 endret.
- elvesona.no/mandalselva lastet med den nye fila: Sone 3 tegnes uten greinene, kuttene ligger
  langs bredden av hovedløpet, og siden har ingen JS-feil.

## Oppfølging

- `kutt_grein` kan brukes i andre elver der sideelver eller sidearmer henger med i OSM-flaten.
