# Otra: justeringer av enhåndsbetjeningen

**Dato:** 2026-11-28
**Filer:** `otra/index.html` (v1.093 → v1.094)

## Hva ble endret

- **Knappestolpen er sentrert rundt midten av skjermen** (fullskjerm på mobil).
  - Før sto den rett over bunnlinja. På en skjerm på 812 px står den nå på 228–584 px.
  - Den speiles fortsatt med ✋.
- **Sonekortet åpner i halv høyde** (fullskjerm på mobil): høyst `21vh + 31px`, cirka 200 px.
  Før var grensen `42vh + 62px`.
  - Resten ruller inne i kortet.
  - Overskriften med lukkeknappen står fast øverst i kortet mens du ruller.
- **Større lukkeknapp på sonekortet** på mobil, både i og utenfor fullskjerm.
  - Knappen er en rund flate på 40×40 px med tydelig × (grønn på lys grønn).
  - Negative marger holder overskriften like lav som før.
  - Den har fått `aria-label` «Lukk soneinfo».

## Hvorfor

Per Lasse etter å ha prøvd v1.093: «knappestolpen kan flyttes litt opp, sentrert rundt midten av
skjermen. sonekortet kan åpnes i halve størrelsen. Lukk knappen på sonekortet må gjøres større,
den er vanskelig å treffe.»

## Validering

- `python scripts/valider.py otra/index.html` — OK.
- Mobil 375×812 i fullskjerm:
  - Stolpen står på 228–584 px (midten 406 px), og bunnlinja på 692–790 px.
  - Sonekortet står på 482–684 px (202 px høyt), og sonen vises over kortet.
- Lukkeknappen er 40×40 px, og et trykk midt på treffer den.
  - Den står fast øverst når kortet er rullet.
  - Den lukker kortet, også utenfor fullskjerm.
- PC er uendret: reglene ligger under `max-width: 520px`.

## Kjente mangler / oppfølging

- Fortsatt bare Otra. Porteres til de fem andre kartene når oppsettet er prøvd ferdig.
