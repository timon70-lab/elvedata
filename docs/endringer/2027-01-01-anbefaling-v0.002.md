# Beste plass i morgen v0.002 — én anbefaling og norsk kalender

**Dato:** 2027-01-01
**Fil:** `anbefaling/index.html`
**Forrige versjon:** v0.001

## Hva ble endret

- «Flest laks» er fjernet. Siden viser én anbefaling: sonen i elva med best forhold.
- «Laks per døgn» og «Tatt» heter nå «Ventet laks» og «Fasit».
- Nivået på ventet laks hentes fra de to siste sesongene. Formen (hva vannføringen gjør) kommer fortsatt fra alle år.
- Egen norsk kalender med dd/mm/åååå. Nettleserens datovelger følger språket i nettleseren.

Andre filer i samme commit: `scripts/anbefaling_modell.py`, `data/anbefaling_modell.json`,
`data/anbefaling_historikk.json`, `docs/scoring-og-kalibrering.md`.

## Hvorfor

Per Lasse forsto ikke tallene for 11.07.2024 (Mandalselva Sone 3: 16 mot 2) og trenger ikke «Flest laks».
Tallet 16 var også for høyt for de siste årene, fordi alle år telte likt.

## Validering

- `python scripts/valider.py anbefaling/index.html` — OK
- Nivå fra siste 1, 2, 3, 5 og alle år er prøvd på 2019–2026. To år ga minst feil samlet.
- Alle 507 dager i historikken vises uten feil. Kalenderen er prøvd på PC- og mobilbredde.

## Oppfølging

- Modellen kjenner ikke til fiskestopp, slik som sommeren 2024.
