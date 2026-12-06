# Feltregistrering: ny type «📷 Bildeposisjon»

**Dato:** 2026-12-06
**Filer:** `felles/registrering.js`, `admin/index.html`

## Hva ble endret

- «➕ Marker punkt» har fått typen **📷 Bildeposisjon**, øverst i lista.
  - Er et bilde åpent i bildepanelet når du starter markeringen, velges typen av seg selv, og
    bilde-ID-en fylles ut.
  - Bildet huskes selv om panelet lukkes før du setter punktet. Det gjelder både «Marker her»,
    GPS og langt trykk.
  - Feltet «Bilde-ID» har en nedtrekksliste med alle bildene i elva, og store eller små
    bokstaver spiller ingen rolle.
  - Under feltet står sone, dato og hvor langt bildet flyttes, for eksempel «Sone 4A ·
    2021-08-07 · flyttes 7 m».
  - Finnes ikke ID-en i elva, lagres ikke punktet, og skjemaet sier fra.
  - Punktet lagres med det nye feltet `bilde` (for eksempel `"bilde": "O-001"`) i `punkter.json`.
- **I kartet** har bildepunkter som ikke er behandlet, en stiplet oransje linje fra der bildet
  ligger i dag til det markerte punktet. Popupen viser «Bilde O-001 · ligger i dag 350 m unna».
- **Uten åpent bilde** er standardtypen fortsatt «🚩 Sonegrense / skilt», og bildefeltet er
  skjult.
- **Adminpanelet → 📍 Feltpunkter:**
  - Typefilteret har fått «📷 Bildeposisjon».
  - Bildepunkter viser «📷 Bilde O-001 skal flyttes hit.»

## Hvorfor

Mange bilder har feil koordinater. Per Lasse markerer riktig posisjon i felt, og Claude flytter
bildene i `data/photos_{elv}.json` etterpå.

## Validering

- `node --check felles/registrering.js` og `python scripts/valider.py admin/index.html` — OK.
- Testet i Otra lokalt med et midlertidig, ugyldig token. Tokenet og køen ble slettet etterpå.
  - Bilde O-001 ble åpnet, markeringen startet og panelet lukket. Skjemaet hadde likevel typen
    Bildeposisjon, ID O-001 og «Sone 4A · 2021-08-07 · flyttes 7 m».
  - «X-999» ble avvist, og skjemaet ble stående åpent.
  - «o-001» ble lagret som `bilde: "O-001"`.
  - Den stiplete linja ble tegnet.
  - Langt trykk uten åpent bilde ga typen «Sonegrense», med bildefeltet skjult.

## Kjente mangler / oppfølging

- Dashbordene laster `registrering.js?v=1`, så nettleseren kan bruke den gamle versjonen i opptil
  cirka 10 minutter etter publisering.
- Flyttingen gjøres for hånd av Claude: punktene leses fra `punkter.json`, og koordinater, sone,
  `soneAvstandM` og `km` oppdateres i `data/photos_{elv}.json`. Punktene merkes deretter som
  behandlet.
