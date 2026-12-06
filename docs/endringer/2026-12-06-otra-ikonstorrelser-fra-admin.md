# Otra v1.100: ikonstørrelser styres fra admin

**Dato:** 2026-12-06
**Filer:** `otra/index.html`, `admin/index.html`, `data/config.json`

## Hva ble endret

- Ny seksjon `ikon` i `data/config.json`. Den har samme oppbygning som `polygon`: `ikon.default`
  gjelder alle elver, og `ikon.{elv}` kan overstyre enkeltverdier. Alle verdier er i px.

  | Nøkkel | Ikon | Standard |
  |---|---|---|
  | `foto` / `fotoValgt` | Kamera / bildet som vises i panelet | 16 / 24 |
  | `video` | Video | 20 |
  | `sone` / `soneLiten` / `soneValgt` | Sonemarkør med score / på sonelinja / valgt sone | 30 / 24 / 36 |
  | `slutt` | Sonens sluttpunkt | 21 |
  | `sted` | Parkering og andre steder | 24 |
  | `desinf` | Desinfeksjonspost | 22 |
  | `hendelse` | Hendelse (varseltrekant) | 26 |
  | `posisjon` | «Du er her»-prikken (diameter) | 14 |

- **Otra:**
  - `IKON_CFG` har de samme verdiene som reserve. `lesIkonCfg()` leser config, godtar 6–64 px,
    og `tegnIkonerPaaNytt()` gir markørene som allerede er tegnet, ny størrelse.
  - Ikonene tegnes som før i grunnstørrelsen (`viewBox`) og vises i størrelsen fra config, så
    kamerasymbolet, scoretallet og kanten skaleres med.
  - `SPRED_AVSTAND` er nå `let` og følger de største punktikonene (28 px med standardverdiene).
- **Admin:**
  - Nytt kort «📍 Ikoner i kartet» med samme oppsett som «Soner i kartet»: velg standard eller
    én elv, glidebryter og tallfelt per ikon, merket «egen» eller «standard».
  - Knappen «Bruk standard for denne elva» og lagring via `saveConfig('ikonStatus', …)`.
  - Forhåndsvisningen tegner alle elleve ikonene med samme markup som kartet og i valgt størrelse.
- Versjon: Otra v1.099 → v1.100.

## Hvorfor

Per Lasse ville kunne justere ikonstørrelsene for alle elver på ett sted. Størrelsene var
skrevet inn i koden og var like i alle seks elvene.

## Validering

- `valider.py` er OK for `otra/index.html` og `admin/index.html`.
- **I nettleseren:**
  - Standardverdiene gir samme størrelser som før: foto 16, desinfisering 22 og sted 24 px.
  - Med en overstyring for Otra fikk markørene som allerede var tegnet, ny størrelse (foto
    26 px, sonemarkør på linja 32 px, sted 34 px), og spredeavstanden ble 38 px.
  - Ingen feil i konsollen.
- Adminkortet viser 11 felt og 11 ikoner i forhåndsvisningen. En endring for Otra merkes «egen».

## Kjente mangler / oppfølging

- De fem andre elvene leser ikke `ikon` ennå. Patchen er den samme (`p_ikon.py <elv>`).
- Ikonene i legenden, knappestolpen, popupene og soneinfo har fast størrelse med vilje.
