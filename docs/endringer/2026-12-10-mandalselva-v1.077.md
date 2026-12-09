# Mandalselva v1.077 — Møll, Heia, Nedre Nøding og Holmegård rettet

**Dato:** 2026-12-10
**Fil:** `mandalselva/index.html`
**Forrige versjon:** v1.076

## Hva ble endret

Fire nye «grense»-punkter fra kartet (2026-12-09) retter opp tolkningene fra v1.076:

- **Møll:** øvre grense er tilbake ved 58.09326, 7.52711, nesten der den var før v1.076.
  Punktet ved brua, som v1.076 tolket som Møll sin øvre grense, er Heias nedre grense.
- **Heia:** nedre grense er flyttet til brua (58.09774, 7.53229).
- **Nedre Nøding:** øvre grense er det nordvestlige punktet (58.10099, 7.5334) på vestsiden
  av midtøya. Sonen er nå ett sammenhengende polygon. Den dekker østbredden, nedre del av
  midtøya og vannet mellom øya og østbredden. Fiske kun fra østsiden.
- **Holmegård:** fiske kun fra vestsiden. Skillet mot østsiden går på vestsiden av begge
  øyene. Øyene og vannet øst for dem er ikke lenger med i sonen.
- `data/soner_mandalselva.geojson` er generert på nytt.

Andre filer i samme commit:
- `data/soner_mandalselva.geojson`
- `scripts/sonepolygoner.py`: valgene `uten_øyer` og `med_øyer` fra v1.076 er erstattet av
  `øyer_øst`. Med `øyer_øst` går skillet mellom vest og øst langs vestsiden av de oppgitte
  øyene, ikke langs midtlinja. Skillet regnes som det konvekse hylsteret av øyene og
  midtlinja forbi dem.
- `scripts/sonepolygoner_oppsett.json`: `øyer_øst` for Holmegård og Nedre Nøding.
- De samme koordinatene står i `scripts/foto_pipeline.py`, `scripts/issue_foto_pipeline.py`
  og `admin/index.html`.

## Hvorfor

Per Lasse rettet opp v1.076 med nye punkter i kartet. Nedre Nøding skal henge sammen som
ett polygon, og øyene hører til østsiden.

## Validering

- `python scripts/valider.py mandalselva/index.html`: OK. `admin/index.html`: OK.
- Polygonene er sjekket på flyfoto mot punktene. Holmegård slutter langs vestsiden av øyene,
  og Nedre Nøding er ett polygon.
- `beregn_km.py mandalselva`: ingen bilder fikk ny km.

## Oppfølging

- Mellom Nedre Nødings øvre grense og Fuskeland under Nødingfossen hører østsiden av øyene
  ikke til noen sone.
