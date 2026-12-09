# Mandalselva v1.076 — nye sonegrenser fra feltpunkter

**Dato:** 2026-12-10
**Fil:** `mandalselva/index.html`
**Forrige versjon:** v1.075

## Hva ble endret

- Nye start- og sluttpunkter i `ZONE_COORDS`, tatt fra 9 «grense»-punkter registrert i kartet
  2026-12-09:
  - **Nedre Holum:** ny nedre og øvre grense. Fiske kun fra vestsiden.
  - **Sone 1:** øvre grense flyttet til samme punkt som Nedre Holums nedre grense («grense til
    sone 1»), så sonene møtes.
  - **Møll:** ny nedre grense, og øvre grense flyttet opp til brua der Holmegård og Heia
    starter. Punktet var merket «nedre grense», men ligger oppstrøms, så det er tolket som
    øvre. Fiske kun fra østsiden.
  - **Nedre Nøding:** ny nedre og øvre grense, og sonen omfatter nedre del av den lille
    midtøya (OSM-vei 812946828) opp til øvre grense.
  - **Fuskeland under Nødingfossen:** ny nedre og øvre grense. Det siste punktet hadde
    ingen sone, men ble registrert rett etter nedre grense og ligger ved dagens sluttpunkt,
    så det er tolket som denne sonens øvre grense. Fiske kun fra vestsiden.
  - **Holmegård:** grensene er uendret. Punktet var en merknad om at sonen ikke omfatter
    noen av øyene; begge øyene (OSM-vei 812946745 og 812946828) er tatt ut av polygonet.
- `data/soner_mandalselva.geojson` er generert på nytt.

Andre filer i samme commit:
- `data/soner_mandalselva.geojson`
- `scripts/sonepolygoner.py`: nye valg `uten_øyer` og `med_øyer` per sone.
- `scripts/sonepolygoner_oppsett.json`: `side` for Møll, Nedre Holum og Fuskeland under
  Nødingfossen, og øyvalgene for Holmegård og Nedre Nøding.
- Samme koordinater i `scripts/foto_pipeline.py`, `scripts/issue_foto_pipeline.py` og
  `admin/index.html` (`ALL_RIVER_ZONES`), så bilder og admin bruker de nye grensene.

## Hvorfor

Per Lasse registrerte grensepunkter og bredd-info med «➕ Marker punkt» i kartet.

## Validering

- `python scripts/valider.py mandalselva/index.html` — OK. `admin/index.html` — OK.
- Polygonene er sjekket på flyfoto mot punktene. Bare de seks berørte sonene endret seg;
  Sone 3 og Sone 4 flyttet seg 20–40 m² på grunn av overlapp-ryddingen.
- `beregn_km.py mandalselva`: ingen bilder fikk ny km. Endringene i `videoer_mandalselva.json`
  er holdt utenfor, som i bilderundene.

## Oppfølging

- Øya i Nedre Nøding henger ikke sammen med resten av sonen, fordi vannet mellom øya og
  midtlinja hører til vestsiden (Holmegård). Sier Per Lasse at kanalen også hører til
  Nedre Nøding, må den legges til.
- Bildene beholder sonen de hadde. Bilder fra øyene står fortsatt i Holmegård.
