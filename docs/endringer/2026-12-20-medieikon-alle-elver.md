# Nytt ikon på medieknappen i alle elvene

**Dato:** 2026-12-20
**Filer:** `otra/index.html` (v1.103), `mandalselva/index.html` (v1.082),
`audna/index.html` (v1.180), `tovdalselva/index.html` (v1.029), `sygna/index.html` (v1.060),
`lygna/index.html` (v1.083)

## Hva ble endret

- Medieknappen fra `2026-12-20-medieknapp-alle-elver.md` har fått nytt ikon. Kameraet er
  byttet mot markørene på kartet i miniatyr: en blå bildeprikk med kamera og en rød videoprikk
  med avspillingstegn (`KAMERA_SVG`, samme navn som før).
- Knappen er hvit i begge tilstander. Når den er av, er ikonet i gråtone med strek over.
- I knappestolpen på mobil vises «på» med en blå ring rundt knappen, ikke blå bakgrunn, fordi den
  blå bildeprikken forsvinner på blå bakgrunn.

## Hvorfor

Per Lasse syntes kameraet så ut som en knapp for å ta bilde. Han fikk seks forslag og valgte
kartmarkørene i miniatyr, deretter variant A av tre («større prikker»).

## Validering

- `python scripts/valider.py` — OK for alle seks.
- elvesona.no lastet med de lokale filene, alle seks elvene:
  - PC 1280×800: av, fortsatt av etter omlasting, og på igjen.
  - Mobil 375×667 i fullskjerm: av og på fra stolpen, og riktig tilstand på knappen.
  - Ingen JS-feil.
- Ikke testet på ekte telefon.
