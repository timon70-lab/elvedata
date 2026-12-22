# «Les mer» på rekorddag virker i fullskjerm

**Dato:** 2026-12-22
**Filer:** `otra/index.html` (v1.104), `mandalselva/index.html` (v1.083),
`audna/index.html` (v1.181), `tovdalselva/index.html` (v1.030), `sygna/index.html` (v1.061),
`lygna/index.html` (v1.084)

## Hva ble endret

- Rekorddag-kortet (`#rdOverlay`) flyttes inn i `#mapFs` når «Les mer» trykkes mens kartet er i
  fullskjerm, og tilbake til `<body>` når det åpnes utenfor fullskjerm (`openRekorddag`).
- Ny CSS: `#mapFs.fs-on .rd-overlay { z-index:9950; }`, så kortet ligger over kartet,
  knappene og soneinfo.

## Hvorfor

Per Lasse meldte at «Les mer» ikke gjorde noe med kartet i fullskjerm, men at kortet var der når
fullskjerm ble lukket. Kortet lå utenfor kartet i siden. I ekte fullskjerm vises bare kartet og
det som ligger inni det, og i CSS-fullskjerm på mobil lå kartet over kortet (z-index 9500 mot 1200).

## Validering

- `python scripts/valider.py` — OK for alle seks.
- elvesona.no lastet med de lokale filene, alle seks elvene, sone med rekorddag:
  - PC 1280×800 utenfor fullskjerm: kortet åpnes som før.
  - PC i ekte fullskjerm: kortet ligger inni kartet og øverst.
  - PC etter at fullskjerm er lukket: kortet ligger i siden igjen.
  - Mobil 375×667 i CSS-fullskjerm: kortet ligger øverst.
  - Ingen JS-feil.
- Ikke testet på ekte telefon.
