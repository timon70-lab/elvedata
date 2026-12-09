# Oversiktskartet v1.065: nedtelling til 1. juni 2027

**Dato:** 2026-12-09
**Filer:** `index.html` (roten)

## Hva ble endret

- **Nedtellingsboks:** øverst i kartet står nå en boks med teksten «Laksefisket starter 1. juni
  2027». Den teller ned dager, timer, minutter og sekunder til midnatt 1. juni 2027, norsk
  sommertid (`2027-06-01T00:00:00+02:00`).
- **Plassering:** boksen ligger loddrett midt mellom toppen av kartet (rett under headeren og
  nyhetsbanneret) og toppen av den øverste elvemarkøren med elveside, vannføringsmerket
  medregnet (`plasserNedtelling`).
  - Plasseringen følger kartet ved panorering, zoom og ny vindusstørrelse.
  - Boksen holdes minst 8 px fra toppen av kartet.
- **Klikk og popup:** boksen slipper klikk gjennom (`pointer-events: none`), så elvemarkørene
  under den kan fortsatt trykkes på. Mens en elvepopup er åpen, tones boksen ned til 15 %.
- **Når tiden er ute:** når nedtellingen når 0, fjernes boksen og plasseringslytteren. Etter
  1. juni 2027 lages den ikke i det hele tatt.
- **Telling:** den regnes fra enhetens klokke hvert sekund, så den går riktig også etter at
  fanen har ligget i bakgrunnen.
- **Mobil:** under 480 px er tallene og avstandene mindre.
- **Versjon:** v1.064 → v1.065.

## Hvorfor

Per Lasse ba om en nedtelling til sesongstart på oversiktskartet (eksplisitt forespørsel,
jf. regel 3). Den lå først midt i kartet, men ble flyttet opp mellom headeren og elvene, slik at
den ikke dekker markørene.

## Validering

- `valider.py` er OK.
- **I nettleseren:**
  - 173 dager igjen 9. desember, som er riktig.
  - Et klikk på en elvemarkør åpnet popupen, og boksen ble tonet ned.
  - **PC:** boksen ligger mellom nyhetsbanneret og Tovdalselva, med omtrent like stor luft
    over og under.
  - **Mobil (375 px):** boksens senter er 231 px fra toppen, og midtpunktet mellom
    kartet og elvene er 236 px.
  - Ved panorering flytter boksen seg med elvene. Når elvene er dratt ut av syne oppover, blir den
    liggende 8 px fra toppen.
  - Med klokka satt forbi 1. juni 2027 ble boksen fjernet.
  - Ingen feil i konsollen.

## Kjente mangler / oppfølging

- `staging/index.html` er ikke oppdatert (den ligger langt bak, på v1.035).
