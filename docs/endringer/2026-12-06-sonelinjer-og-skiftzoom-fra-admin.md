# Sonelinjer og zoomnivå for skifte styres fra adminpanelet

**Dato:** 2026-12-06
**Filer:**
- `otra/index.html` (v1.096 → v1.097)
- `mandalselva/index.html` (v1.071 → v1.072)
- `audna/index.html` (v1.173 → v1.174)
- `tovdalselva/index.html` (v1.022 → v1.023)
- `sygna/index.html` (v1.053 → v1.054)
- `lygna/index.html` (v1.076 → v1.077)
- `admin/index.html`
- `data/config.json`

## Hva ble endret

- **`config.json` → `polygon`** har fått sju nye verdier. Det er de samme tallene som har vært
  hardkodet i alle seks kart:

  | Nøkkel | Standard | Hva |
  |---|---|---|
  | `linjeBredde` | 6 | sonelinje i oversikten (px) |
  | `linjeBreddeValgt` | 9 | sonelinje, valgt sone (px) |
  | `linjeSynlig` | 1 | gjennomsiktighet, vanlig |
  | `linjeDempet` | 0,6 | gjennomsiktighet, nedtonet sone |
  | `hvitKantBredde` | 10 | den hvite kanten under linjene (px) |
  | `hvitKant` | 0,95 | gjennomsiktighet for den hvite kanten |
  | `skiftZoom` | 13 | zoomnivået der kartet går fra linjer til polygoner og sonenavn |

- **Alle seks kart:**
  - `LABEL_ZOOM_THRESHOLD` er nå `let` og settes fra `skiftZoom`.
  - Når verdiene er hentet, kjøres zoomhåndtererne på nytt (`map.fire('zoomend')`). Da følger
    oversiktsmodus, sonenavn, desinfeksjonsposter, steder og hendelser den nye terskelen også
    når kartet allerede er tegnet.
  - Linjebredde og den hvite kanten settes ved hver omtegning, ikke bare når linjene lages.
  - Gyldighetssjekk (`polyGyldig()`):
    - Gjennomsiktighet må være 0–1.
    - Bredder må være 0–30 px.
    - `skiftZoom` må være et heltall fra 8 til 18.
- **Adminkortet** heter nå «🗺️ Soner i kartet». Det har tre grupper: «Polygoner
  (nærvisning)», «Sonelinjer (oversikt)» og «Skifte mellom visningene».
  - Zoomfeltet går fra 10 til 16 og tar bare hele tall.
  - Forhåndsvisningen har fått en nedre del med sonelinjene (vanlig, valgt og nedtonet) og den
    hvite kanten.

## Hvorfor

Per Lasse: «legg sonelinjene og zoomnivået inn i admin».

## Validering

- `python scripts/valider.py` på alle seks kart og `admin/index.html` — OK.
- Hvert kart ble testet i nettleseren på zoom 12:
  - Uten overstyring: terskel 13, oversiktsmodus, linje 6 px / 1 og hvit kant 10 px / 0,95,
    som før.
  - Med `linjeBredde=3`, `hvitKant=0,5` og `{elv}.hvitKantBredde=14` ble linja 3 px og kanten
    14 px / 0,5.
  - Med `skiftZoom=12` gikk kartet over til polygoner på zoom 12 og tilbake til linjer på
    zoom 11.
- Admin:
  - 14 felt i tre grupper.
  - Et desimaltall i zoomfeltet (12,5) ble avvist, og 12 ble tatt imot.
  - Forhåndsvisningen ble oppdatert.

## Kjente mangler / oppfølging

- På flyfoto tvinger CSS polygonkanten til 2,5 px i nærvisning
  (`#map.bl-foto:not(.lav-zoom) .leaflet-soneflater-pane path`). Kantbredden fra admin gjelder
  derfor bare på kart- og topolaget.
