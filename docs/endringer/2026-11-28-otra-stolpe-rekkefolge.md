# Otra: ny rekkefølge i knappestolpen

**Dato:** 2026-11-28
**Filer:** `otra/index.html` (v1.094 → v1.095)

## Hva ble endret

Knappestolpen i fullskjerm på mobil har fått ny rekkefølge. Ovenfra og ned:

1. ✕ lukk fullskjerm
2. 📍 «Hvor er jeg?»
3. \+ og − (zoom)
4. desinfeksjon
5. P parkering
6. 🗺️ kartlag

Kartlagmenyen åpner seg fortsatt oppover og til siden fra knappen, så den holder seg innenfor
skjermen nå som knappen står nederst.

## Hvorfor

Per Lasse: «Endre rekkefølgen på knappene i stolpen. Fra toppen. Lukk. Hvor er jeg. Zoom +-.
Desinfisering. Parkering. Kart modus.»

## Validering

- `python scripts/valider.py otra/index.html` — OK.
- Mobil 375×812 i fullskjerm:
  - Knappene står i riktig rekkefølge på 228–584 px.
  - Kartlagmenyen står på 444–584 px, over bunnlinja (692 px).

## Kjente mangler / oppfølging

- Fortsatt bare Otra.
