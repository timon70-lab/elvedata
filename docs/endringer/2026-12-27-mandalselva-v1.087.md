# Mandalselva v1.087 — skillet ved Fuskeland C flyttet til midten av elva

**Dato:** 2026-12-27
**Fil:** `mandalselva/index.html`
**Forrige versjon:** v1.086

## Hva ble endret

- Versjonsbump. I HTML-en er det ingen andre endringer.
- Skillet mellom vest- og østsiden er flyttet opptil 24 m mot Bringsdal-siden på en strekning på
  ca. 440 m. Fuskeland C går nå til midten av elva. Øvre del av Fuskeland B og nedre del av
  Fuskeland D er også blitt bredere, og Bringsdal C (og litt av Bringsdal B) smalere.

Andre filer i samme commit:
- `data/soner_mandalselva.geojson` er generert på nytt.
- `scripts/sonepolygoner.py`: nytt valg `skille`, en egen linje mellom vest- og østsiden på en
  strekning der OSM-midtlinja ikke ligger midt i elva.
- `scripts/sonepolygoner_oppsett.json`: linja for Mandalselva.

## Hvorfor

Per Lasse meldte at Fuskeland C ikke gikk til midten av elva. OpenStreetMap har sandbanken på
Bringsdal-siden tegnet som land, så midtlinja fulgte den smale renna på Fuskeland-siden.
Den nye linja ligger midt mellom breddene, lest av på flyfoto (Esri).

## Validering

- `python scripts/valider.py mandalselva/index.html` — OK.
- Linja ligger like langt fra begge bredder (avvik høyst ca. 2 m), og glir inn i midtlinja i
  begge ender. Kontrollert på flyfoto og kart på PC, og siden lastet i mobilstørrelse. Ingen JS-feil.
- Grensepunktene fra v1.086 ligger fortsatt på sonegrensene.
- Bare Fuskeland B, C og D og Bringsdal B og C er endret. De fem andre elvene ble generert på
  nytt og er uendret.

## Oppfølging

- I kartlaget «Kart» ser det ut som Fuskeland C dekker litt av sandbanken, fordi den er tegnet
  som land der. På «Flyfoto» er det vann.
- Andre soner i Mandalselva er ikke sjekket for samme feil ved sandbanker.
