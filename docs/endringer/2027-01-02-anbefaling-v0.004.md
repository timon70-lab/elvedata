# Beste plass i morgen v0.004 — laks per døgn ved vannføringen

**Dato:** 2027-01-02
**Fil:** `anbefaling/index.html`
**Forrige versjon:** v0.003

## Hva ble endret

- Hovedinnholdet er en liste over de ti sonene med flest laks per døgn ved vannføringen den dagen, på tvers
  av elvene. Den erstatter «Anbefaling», som valgte elv etter forhold.
- Tidligere dager bruker målt vannføring. Anslaget fra dagen før vises til sammenligning.
- Elvekortene viser fem soner og sorteres etter laks per døgn. «Bedre/dårligere enn normalt» er beholdt der.
- «Ventet laks» heter «Laks per døgn», og «Fasit» heter «Tatt denne dagen».
- Historikken har 535 dager, mot 507 før. Sygna er nå med i september.

Andre filer i samme commit: `scripts/anbefaling_modell.py`, `data/anbefaling_modell.json`,
`data/anbefaling_historikk.json`, `docs/scoring-og-kalibrering.md`.

## Hvorfor

Ønske fra Per Lasse: siden skal vise fangst per døgn for den gitte vannføringen.

## Validering

- `python scripts/valider.py anbefaling/index.html` — OK
- Alle 535 dager vises uten feil. Prøvd på PC- og mobilbredde og med simulert sesongdag.

## Oppfølging

- Mandalselva Sone 3 (13 km) ligger øverst de aller fleste dagene. Laks per kilometer er ikke prøvd.
