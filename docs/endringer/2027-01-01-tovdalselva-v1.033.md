# Tovdalselva v1.033 — tydeligere vannføringsgraf i banneret

**Dato:** 2027-01-01
**Fil:** `tovdalselva/index.html`
**Forrige versjon:** v1.032

## Hva ble endret

- Samme graf for siste 7 døgn som i Otra v1.108. Tegnekoden er identisk.
- Høyeste målte verdi vises på toppen av kurven («maks … m³/s»). Før sto skalataket der.
- Den stiplede linja er merket «normal 24» (fra `sparkline.tovdalselva.normal` i `data/config.json`).
- Ukedager under grafen erstatter teksten «Vannføring siste 7 dager».
- Avlesning med mus eller finger: dag, klokkeslett og vannføring.
- Stasjon og NVE-status står på én linje. Banneret er derfor like høyt som før.
- Grafen tegnes på nytt når `config.json` er lastet og når vinduet endrer bredde.

Andre filer i samme commit: ingen.

## Hvorfor

Per Lasse syntes grafen var vanskelig å lese, særlig tallet for maks vannføring. Løsningen ble
lagt inn i Otra først og rulles nå ut til de andre elvene.

## Validering

- `python scripts/valider.py tovdalselva/index.html` — OK
- Kart-UX A–C (`docs/kart-ux-standarder.md`) — ikke berørt, kartkoden er uendret
- Sett i 375 px bredde med ekte data. 140 konstruerte uker fra lav vannføring til flom: «maks»
  dekker ikke annen tekst i grafen.
