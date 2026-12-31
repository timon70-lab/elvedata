# Tovdalselva v1.032 — soneavvik og sesonglinje hentes fra admin

**Dato:** 2026-12-31
**Fil:** `tovdalselva/index.html`
**Forrige versjon:** v1.031

## Hva ble endret

- Ny sesonglinje i banneret: «1. juni – 31. august». Den skjules hvis fila ikke kan leses.
- En sone som får senere startdato enn elva i admin, vises som «Ikke åpnet ennå — åpner …»: grå,
  strek over scoren, og «Åpner …» i topp 3 og på etiketten.
- Ny rad «Stengte dager» i sonepanelet for soner med faste stengte ukedager i admin.

Ingen soner i Tovdalselva har slike avvik i dag, så foreløpig er bare banneret synlig endret.

Andre filer i samme commit: ingen.

## Hvorfor

Samme endring som Otra v1.107: alle soneavvik skal styres fra admin og ikke via kode.

## Validering

- `python scripts/valider.py tovdalselva/index.html` — OK.
- Dagsstatus er uendret mot v1.031 for alle soner og 365 dager (2555 kontroller), og
  forhåndsvisningen i admin gir samme svar som kartet, også med testavvik lagt inn.
- Åpnet i nettleser med testavvik i minnet, ingen JS-feil.
