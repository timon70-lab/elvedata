# Enhåndsbetjening i alle elvene, forhåndslasting av bilder i Otra

**Dato:** 2026-12-19
**Filer:** `otra/index.html` (v1.101), `mandalselva/index.html` (v1.079),
`audna/index.html` (v1.178), `tovdalselva/index.html` (v1.027), `sygna/index.html` (v1.058),
`lygna/index.html` (v1.081)

## Hva ble endret

- **Mandalselva, Audna, Tovdalselva, Sygna og Lygna** har fått det Otra fikk i v1.093–v1.095
  (se `2026-11-28-otra-enhandsbetjening.md` og de to notatene etter):
  - Fullskjerm på mobil med knappestolpe, bunnlinje med ‹ › for vannføring, og ✋ som speiler
    alt til venstre side. Valget huskes på tvers av elvene.
  - Sonekortet åpner i halv høyde i fullskjerm på mobil.
  - Lukkeknappen på sonekortet er 40×40 px på mobil (før cirka 9×16).
- **Otra** har fått `_preloadNeighborImages()` fra de andre elvene: forrige og neste bilde hentes
  på forhånd, så pilene i bildevisningen virker med en gang.
- **Alle seks:** desinfeksjonsknappen i stolpen vises bare når elva har desinfeksjonsposter. Otra
  sjekket før bare om knappen fantes, men i de andre elvene finnes den og er skjult.

PC er uendret.

## Hvorfor

Per Lasse ba om en sammenligning av de seks kartene for å finne oppdateringer som ikke var kommet
med i alle. Disse tre manglet. Forskjeller som er gjennomgått og skal bli stående: fiskemelding
bare i uregulerte elver, ulik beregning av elvescore, «Kun laks» bare i Tovdalselva og Sygna,
knapper som bare vises der det finnes data, og ren rate i Mandalselva-scoren.

## Validering

- `python scripts/valider.py` — OK for alle seks.
- Mobil 375×812, alle seks elvene i fullskjerm:
  - Stolpen viser riktige knapper per elv: desinfeksjon i Otra, Mandalselva og Lygna, parkering
    bare i Otra.
  - ‹ ›, zoom, kartlagmeny og ✋ virker, og sonekortet dekker verken stolpen eller bunnlinja.
  - Lukkeknappen treffes og lukker kortet. Ut av fullskjerm er alt som før.
- PC 1280×800, alle seks: fullskjerm som før, uten stolpe.
- Otra: et bilde i Sone 3A hentet bildet før og etter på forhånd.
- Ingen JS-feil.

## Oppfølging

- Ikke testet på en ekte telefon i de fem nye elvene, bare i nettleserens mobilstørrelse.
