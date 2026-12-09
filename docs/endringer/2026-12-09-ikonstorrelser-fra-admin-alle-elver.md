# Ikonstørrelser fra admin i de fem andre elvene

**Dato:** 2026-12-09
**Filer:** `mandalselva/index.html` (v1.075), `audna/index.html` (v1.177),
`tovdalselva/index.html` (v1.026), `sygna/index.html` (v1.057), `lygna/index.html` (v1.080),
`admin/index.html`

## Hva ble endret

- **Elvene:** Mandalselva, Audna, Tovdalselva, Sygna og Lygna har fått samme patch som Otra
  fikk i v1.100 (se `2026-12-06-otra-ikonstorrelser-fra-admin.md`):
  - `IKON_CFG`, `lesIkonCfg()` og `tegnIkonerPaaNytt()`.
  - Alle markørikoner vises i størrelsen fra `config.json` → `ikon`.
  - `SPRED_AVSTAND` følger de største punktikonene.
  - Hver elv leser `ikon.default` og sin egen nøkkel (`ikon.mandalselva` osv.).
- **Admin:** «📍 Ikoner i kartet» sier nå at verdiene gjelder alle seks elvekart. Merknaden om at
  bare Otra leste dem, er fjernet.

## Hvorfor

Per Lasse ville ha ikonstørrelsene fra admin i alle elvene, etter at Otra var testet.

## Validering

- `valider.py` er OK for alle fem elvene og for `admin/index.html`.
- **I nettleseren,** med alle fem elvene lastet samtidig:
  - Standardverdiene gir samme størrelser som før: foto 16, video 20, sonemarkør på linja 24,
    desinfisering 22 og sted 24 px.
  - En overstyring for elva ga ny størrelse på markørene som allerede var tegnet (foto 26,
    video 30, sonemarkør 32, desinfisering 30 og sted 34 px), og spredeavstanden ble 38 px.
  - En overstyring for Otra i samme config ble ignorert.
  - Ingen JS-feil.

## Kjente mangler / oppfølging

- Ingen.
