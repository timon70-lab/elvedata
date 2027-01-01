# Beste plass i morgen v0.001 — testside

**Dato:** 2027-01-01
**Fil:** `anbefaling/index.html` (ny)
**Forrige versjon:** ingen

## Hva ble endret

- Ny testside som anbefaler elv og sone for neste dag i alle seks elver. `noindex`, TEST-stripe,
  ingen GoatCounter og ikke lenket fra noe sted.
- Vannføring neste dag anslås i Audna, Lygna, Sygna og Tovdalselva fra vannføring, utvikling siste døgn,
  falt regn og varslet regn. Mandalselva og Otra bruker dagens vannføring.
- «Tidligere dag» spiller av 2021–2025 og viser hva som faktisk ble tatt.

Andre filer i samme commit: `scripts/anbefaling_modell.py`, `data/anbefaling_modell.json`,
`data/anbefaling_historikk.json`, `robots.txt`, `docs/scoring-og-kalibrering.md`.

## Hvorfor

Ønske fra Per Lasse: foreslå beste fiskeplass i morgen på tvers av elvene, ut fra vannføring og fangst,
med anslått vannføring neste dag fra historikk og regn.

## Validering

- `python scripts/valider.py anbefaling/index.html` — OK
- Vannføringsmodellen er prøvd år for år på 2016–2025 og mot ekte varsler august–desember 2026: bedre enn
  uendret vannføring i alle fire elvene.
- Prøvd i nettleser på PC- og mobilbredde: utenfor sesong, tidligere dag og simulert sesongdag.

## Oppfølging

- «I morgen» er bare prøvd med simulert sesong. Følges fra 1. juni 2027.
- Sesongdatoene for 2027 må bekreftes i `data/sesong.json`.
- Siden henter hele `data/logg/nedbor_vf_{år}.csv` for regnet siste døgn. Bør få en liten egen fil før go-live.
