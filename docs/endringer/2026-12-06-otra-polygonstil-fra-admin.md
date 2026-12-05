# Otra og admin: utseendet på sonepolygonene styres fra adminpanelet

**Dato:** 2026-12-06
**Filer:** `otra/index.html` (v1.095 → v1.096), `admin/index.html`, `data/config.json`

## Hva ble endret

- **`data/config.json`** har fått seksjonen `polygon`.
  - `polygon.default` har de sju verdiene som har vært hardkodet i alle seks kart: fyll 0,22,
    fyll valgt 0,35, fyll nedtonet/stengt 0,08, kant 0,9, kant nedtonet 0,5, kantbredde 1,5 og
    kantbredde valgt 3.
  - En elv kan overstyre enkeltverdier under sitt eget navn, for eksempel `polygon.otra.fyll`.
- **Otra** leser verdiene når `config.json` lastes (`POLY_CFG`, `lesPolyCfg()`).
  - Rekkefølgen er dagens tall, så `polygon.default`, så `polygon.otra`.
  - Ugyldige verdier (ikke tall, utenfor 0–1, eller bredde utenfor 0–20) ignoreres.
  - Kartet tegnes på nytt når verdiene er hentet.
- **Adminpanelet** har fått kortet «🗺️ Sonepolygoner i kartet».
  - Velg «Standard (alle elver)» eller én elv.
  - Hver verdi har en glider og et tallfelt.
  - Felt som er overstyrt for elva, merkes «egen», og felt som arver, merkes «standard».
  - «Bruk standard for denne elva» fjerner elvas overstyringer.
  - Forhåndsvisningen viser en vanlig, en valgt, en nedtonet og en stengt sone.
  - Kortet lagrer hele `config.json` med samme mekanisme som scoringsparametrene.
  - `saveConfig()` tar nå statusfelt, knapp og commit-melding som parametre.

## Hvorfor

Per Lasse ville ha verdiene som er felles for alle elvene inn i adminpanelet, og bygget først
for Otra.

## Validering

- `python scripts/valider.py` på `otra/index.html` og `admin/index.html` — OK.
- Otra:
  - Uten overstyring får polygonene de samme verdiene som før (0,22 / 0,9 / 1,5).
  - Med `default.fyll=0,5` og `otra.bredde=4` ble polygonene tegnet med 0,5 og 4.
  - En ugyldig `otra.fyll` ble ignorert.
- Admin:
  - Testet å overstyre «fyll» for Otra, med merket «egen», og å tilbakestille.
  - Konsollen er uten feil.
  - Lagring til GitHub er ikke testet lokalt, men den bruker den eksisterende lagringen.

## Kjente mangler / oppfølging

- Bare Otra leser `polygon`. De fem andre kartene bruker fortsatt de hardkodede tallene og må
  få samme endring.
- Etter lagring i admin tar det opptil cirka 10 minutter før Pages-cachen viser endringen.
