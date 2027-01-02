# Kvotene styres fra admin — alle seks elver

**Dato:** 2027-01-02
**Filer og versjoner:** Audna v1.189 · Lygna v1.088 · Mandalselva v1.092 · Otra v1.109 ·
Sygna v1.065 · Tovdalselva v1.034 · `admin/index.html` (har ingen versjonslinje)

## Hva ble endret

- Ny `data/kvoter.json` med kvotene for alle seks elver: linjene i banneret, sesong, «sist bekreftet»
  og kilde. Tekstene er flyttet uendret fra elvekartene.
- Banneret i elvekartene henter kvotene derfra (`fetchKvoter()`, `tegnKvoter()`). De faste linjene i
  HTML-en er fjernet.
- Ny linje i banneret: «Kvotene gjelder: sesongen 2026».
- Kan fila ikke leses, står det «Kvoter: ikke tilgjengelig nå – sjekk reglene hos elveeierlaget».
- I Sygna står sesongkvoten nå før sesongdatoene, som i de andre elvene.
- Nytt kort «📏 Kvoter» i admin med redigering, forhåndsvisning og oversikt over sesong og sist
  bekreftet per elv.

Andre filer i samme runde: `CLAUDE.md`, `docs/datamodell.md`, `docs/admin-brukerveiledning.md`,
`docs/elver.md`, `docs/arkitektur.md`, `docs/ny-elv-sjekkliste.md`, `docs/kvoter-2026.md`.

## Hvorfor

Kvotene sto fast i HTML-en i hver elv og kunne ikke endres fra admin, heller ikke etter en
midtsesongevaluering. Siden viste heller ikke hvilken sesong kvotene gjaldt. Ønsket av Per Lasse.

## Validering

- `python scripts/valider.py` på alle sju filer — OK.
- Gammel og ny bannertekst sammenlignet maskinelt for alle seks elver: identiske.
- Testet i nettleser: alle seks bannere, feil ved henting av fila, PC- og mobilbredde.
- Admin testet med simulert GitHub-kall: lagring uten endring gir identiske data, og tom linje og
  ugyldig kilde stoppes. Ikke testet mot GitHub.

## Oppfølging

- «Sist bekreftet» er bare satt for Mandalselva (2026-09-20). Kilde mangler for alle.
- Priser og soneregler ligger fortsatt fast i `PRICES` og `ZONE_INFO`.
