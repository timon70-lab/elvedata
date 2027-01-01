# Beste plass i morgen v0.003 — vannføring i alle elvene øverst

**Dato:** 2027-01-01
**Fil:** `anbefaling/index.html`
**Forrige versjon:** v0.002

## Hva ble endret

- Toppfeltet viser vannføringen i alle seks elvene for valgt dag, også elver som er stengt den dagen.
  Tidligere dag: målt. I morgen: anslått i sesong, vannføringen nå utenfor sesong.
- Data hentes med `cache: 'no-cache'`, så siden og datafilene alltid passer sammen.

Andre filer i samme commit: `scripts/anbefaling_modell.py`, `data/anbefaling_modell.json`,
`data/anbefaling_historikk.json` (nytt format: `{dager, vf}`).

## Hvorfor

Ønske fra Per Lasse.

## Validering

- `python scripts/valider.py anbefaling/index.html` — OK
- Prøvd i nettleser på PC- og mobilbredde, for tidligere dag, utenfor sesong og simulert sesongdag.

## Oppfølging

- Audna og Lygna mangler målt vannføring i september i rådataene, og vises med «–».
