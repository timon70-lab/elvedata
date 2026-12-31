# Admin — alle soneavvik styres fra adminpanelet

**Dato:** 2026-12-31
**Fil:** `admin/index.html` (har ingen versjonslinje)

## Hva ble endret

- Skjemaet for soneavvik har fått «Stengt hele sesongen» og «Faste stengte ukedager» (flere sett
  per sone, stengt eller delvis stengt, med forklaring). Gjelder alle seks elver.
- Lista viser alle soner med avvik, også de som bare har ukedager. For Otra: 9 soner, før 2.
- «Fjern» tar bort alle avvik for sonen og ber om bekreftelse.
- Forhåndsvisningen viser dagsstatus på simulert dato og bruker samme regler som elvekartene.
  Stengte soner vises ikke lenger med elvas datoer.
- Nye avvik starter med elvas datoer og tillegg.
- Lagring til GitHub stoppes hvis et soneskjema er åpent, en regel mangler ukedag, eller samme
  dag er valgt to ganger.

Andre filer i samme commit: `data/sesong.json` (bare forklaringen i `_meta`),
`docs/admin-brukerveiledning.md`, `docs/datamodell.md`.

## Hvorfor

Per Lasse vil at alle soneavvik skal styres fra admin og ikke via kode. `stengt` og `ukedager`
kunne før bare endres direkte i `data/sesong.json`. «Fjern» på Otra Sone 5B Øst slettet dessuten
stengt-merket, slik at sonen ville blitt vist som åpen.

## Validering

- `python scripts/valider.py admin/index.html` — OK.
- Alle eksisterende avvik åpnet og lagret uendret: dataene er identiske.
- Forhåndsvisningen sammenlignet med funksjonene i `otra/index.html` for alle 11 soner og 365
  dager: ingen forskjeller.
- Lagring er testet med simulert GitHub-kall. Ikke testet mot GitHub.

## Oppfølging

- Elvekartene er ikke endret. I Otra står grunneierdagene fortsatt som fast tekst i merknadene,
  og «5B Rød fra 1. juli» står fast i banneret.
- En sone som åpner senere enn elva (Otra 5B Rød 15.–30. juni), vises uten dagsstatus i kartet.
