# Otra: fullskjerm på mobil styres med én hånd

**Dato:** 2026-11-28
**Filer:** `otra/index.html` (v1.092 → v1.093)

## Hva ble endret

Gjelder bare fullskjerm på smal skjerm (≤ 520 px). PC, fullskjerm på PC og vanlig visning på
mobil er uendret.

- **Knappestolpe langs tommelsiden**, nederst til høyre. Ovenfra og ned:
  - ✕ avslutt fullskjerm
  - 📍 «Hvor er jeg?»
  - 🗺️ kartlag
  - P parkering
  - desinfeksjon
  - + og −

  Knappene er runde og 44 px store.
  - Kartlagknappen åpner en liten meny (Kart · Topo · Flyfoto) ved siden av stolpen.
  - Leaflets egne knapper («Hvor er jeg?», «Desinfisering», +/−, P og kartlagvelgeren) og
    «✕ Avslutt fullskjerm» oppe til høyre er skjult her. Stolpen trykker på dem, slik at
    oppførselen er den samme.
  - Stolpen speiler tilstanden: 📍 blir blå når kartet følger deg, P blir blå når parkering
    vises, og knappene blekner mens posisjonen søkes.
- **Bunnlinje** med ✋, vannføringsslideren og ◀ ▶.
  - ◀ ▶ flytter slideren ett steg (25 m³/s) og blekner ved ytterpunktene.
  - Bildefilteret («Alle vannføringer») ligger på linja under.
- **✋ speiler alt til venstre side:** stolpen, ◀ ▶ og ✋, og soneinfo og bilder bytter side.
  - Valget huskes i nettleseren (`elvesona_haand`).
  - Første gang vises et tips: «Holder du mobilen i venstre hånd? Trykk ✋ nederst.»
- **Det som bare leses, ligger øverst:** zoomnivået og tegnforklaringen (flyttet fra nede til
  venstre).
- **Soneinfo og bildepanelet** står over bunnlinja og ved siden av stolpen, ikke over den, så
  knappene alltid kan nås.
  - Avvik fra skissen: der lå stolpen over et lavt soneinfo-ark. Side om side gjør at stolpen
    aldri flytter seg opp utenfor tommelen.
- **`kartInnrykk()`** regner nå med bunnlinja og stolpen, også på høyre side (`inn.hoyre`). Når
  kartet zoomer til en sone, havner den derfor ikke under knappene.

## Hvorfor

Per Lasse: «det jeg ønsker er å gjøre det enklere å styre alle knapper med en hånd … og for
ikke å glemme de som er venstrehendte kunne det vært en "hånd" knapp som speiler alle knapper
over på venstre side». Deretter: «bygg det i otra».

## Validering

- `python scripts/valider.py otra/index.html` — OK.
- Mobil 375×812 i fullskjerm:
  - Stolpen står på 326–682 px og bunnlinja på 692–790 px.
  - Kildehenvisningen er synlig under linja.
- Testet: ▶ (100 → 125 m³/s), P av/på, kartlagmenyen (Topo valgt, menyen lukkes), + og −.
- ✋: stolpen flytter til venstre (8–52 px), ◀ til venstre i linja og ✋ til høyre. Valget lagres
  som `v`, og tilbake til høyre fungerer.
- Soneinfo (60–367 px i venstremodus) og bildepanelet (8–315 px i høyremodus) dekker ikke
  stolpen.
- Ut av fullskjerm: Leaflet-knappene og slideren er tilbake som før.
- PC 1024 px fullskjerm: stolpen, ✋ og ◀ ▶ er skjult, og alt annet er som før.
- Konsollen er uten feil.

## Kjente mangler / oppfølging

- Ikke testet på en ekte telefon, bare i nettleserens mobilvisning. Tommelrekkevidden bør prøves
  ute.
- Bare Otra. Når Per Lasse er fornøyd, kan det samme oppsettet porteres til de fem andre kartene
  (P-knappen vises bare der elva har parkering).
