# Lukkeknappen på sonekortet følger med til venstre i venstrehåndsmodus

**Dato:** 2026-12-24
**Filer:** `otra/index.html` (v1.105), `mandalselva/index.html` (v1.084),
`audna/index.html` (v1.182), `tovdalselva/index.html` (v1.031), `sygna/index.html` (v1.062),
`lygna/index.html` (v1.085)

## Hva ble endret

- I fullskjerm på mobil med venstrehåndsmodus (`.fs-venstre`) står × på sonekortet øverst til
  venstre, med sonenavnet rett til høyre for den. Bare CSS: toppfeltet `.zi-hdr` speiles.
- Høyrehåndsmodus, vanlig visning og PC er uendret.

## Hvorfor

Per Lasse ba om det: ✋ flyttet knappene og kortet til venstre, men × ble stående øverst til høyre,
lengst unna tommelen.

## Validering

- `python scripts/valider.py` — OK for alle seks.
- elvesona.no lastet med de lokale filene, mobil 375×667 i fullskjerm, alle seks elvene, sonen med
  lengst navn:
  - Venstrehånd: × ligger 4 px fra venstre kant, dekker ikke sonenavnet, og lukker kortet.
  - Tilbake til høyrehånd: × ligger 4 px fra høyre kant, som før.
  - Utenfor fullskjerm, og i PC-fullskjerm med venstrehånd lagret: × til høyre, som før.
  - Ingen JS-feil.
- Ikke testet på ekte telefon.
