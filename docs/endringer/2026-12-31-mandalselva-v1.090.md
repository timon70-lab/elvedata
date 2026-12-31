# Mandalselva v1.090 — soneavvik og sesonglinje hentes fra admin

**Dato:** 2026-12-31
**Fil:** `mandalselva/index.html`
**Forrige versjon:** v1.089

## Hva ble endret

- Ny sesonglinje i banneret: «1. juni – 31. august (7 soner til 15. september)». Den skjules hvis fila ikke kan leses.
- En sone som får senere startdato enn elva i admin, vises som «Ikke åpnet ennå — åpner …»: grå,
  strek over scoren, og «Åpner …» i topp 3 og på etiketten.
- Ny rad «Stengte dager» i sonepanelet for soner med faste stengte ukedager i admin.

Ingen soner i Mandalselva har slike avvik i dag, så foreløpig er bare banneret synlig endret.

Andre filer i samme commit: ingen.

## Hvorfor

Samme endring som Otra v1.107: alle soneavvik skal styres fra admin og ikke via kode.

## Validering

- `python scripts/valider.py mandalselva/index.html` — OK.
- Dagsstatus er uendret mot v1.089 for alle soner og 365 dager (20440 kontroller), og
  forhåndsvisningen i admin gir samme svar som kartet, også med testavvik lagt inn.
- Åpnet i nettleser med testavvik i minnet, ingen JS-feil.

## Oppfølging

- 1.–15. september er bare Sone 4 med delsoner åpen, men de andre sonene vises uten status. Ikke
  endret, ført i `docs/status-og-backlog.md`.
