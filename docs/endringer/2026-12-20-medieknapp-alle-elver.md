# Bilder og video av/på i alle elvene

**Dato:** 2026-12-20
**Filer:** `otra/index.html` (v1.102), `mandalselva/index.html` (v1.081),
`audna/index.html` (v1.179), `tovdalselva/index.html` (v1.028), `sygna/index.html` (v1.059),
`lygna/index.html` (v1.082)

## Hva ble endret

- Ny kameraknapp i kartet som slår bilde- og videomarkørene i valgt sone av og på. Den ser ut
  som P-knappen for parkering:
  - På PC står den rett til høyre for P, eller rett til høyre for +/− der P er skjult (alle
    elvene unntatt Otra). I fullskjerm på PC står den under P.
  - I fullskjerm på mobil er den med i knappestolpen, under P.
  - Mørkeblå når markørene vises, og grå med strek over når de er skjult.
- Knappen er på som standard, så alt er som før til brukeren slår den av. Valget huskes i
  `localStorage` (`elvesona_medier`) på tvers av elvene, på samme måte som parkeringen.
- `_visMedier` styrer synligheten i `updateMap()`, sammen med valgt sone og «Kun flue» og
  vannføringsfilteret som før.
- Knappestolpen i fullskjerm på mobil står nå midt i det ledige feltet over bunnlinja, ikke midt
  på hele kartet. På lave skjermer (under 640 px) er knappene 40 px i stedet for 44 px, med
  kortere avstand. Uten dette havnet kartlag-knappen oppå ‹ › på en 568 px høy telefon i Otra,
  som har flest knapper.

## Hvorfor

Per Lasse ønsket å kunne slå av bilde- og videoikonene for en sone, som parkeringen. I soner med
mange bilder dekker ikonene elva, for eksempel 132 bilder og 8 videoer i Mandalselva Sone 3.

## Validering

- `python scripts/valider.py` — OK for alle seks.
- elvesona.no lastet med de lokale filene, PC 1280×800, alle seks elvene: markørene vises i
  sonen med flest bilder, forsvinner med knappen, er fortsatt av etter omlasting og kommer
  tilbake med et nytt trykk. Knappen står ved P i Otra og ved +/− i de andre.
- Mobil 375×667 i fullskjerm, alle seks: kameraknappen i stolpen slår markørene av og på og
  viser riktig tilstand.
- Stolpen i Otra og Mandalselva på 375×568, 375×667 og 390×844: den nederste knappen står over
  bunnlinja.
- Ingen JS-feil.

## Oppfølging

- Ikke testet på ekte telefon.
