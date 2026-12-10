# Mandalselva v1.078 — skillet mellom Holmegård og Nedre Nøding midt i kanalen

**Dato:** 2026-12-10
**Fil:** `mandalselva/index.html`
**Forrige versjon:** v1.077

## Hva ble endret

- Versjonsbump. I HTML-en er det ingen andre endringer.
- Polygonene for Holmegård og Nedre Nøding er nye i `data/soner_mandalselva.geojson`.
  - Grensen mellom dem er én sammenhengende linje.
  - Forbi øyene ligger den midt i kanalen mellom vestbredden og øyene, og ellers midt i elva.
  - Nedre Nøding går ikke lenger over på vestsiden.
  - Holmegård går bare ut til midten av kanalen.

Andre filer i samme commit:
- `data/soner_mandalselva.geojson`
- `scripts/sonepolygoner.py`: `øyer_øst` bruker nå en ny skillelinje (`skillelinje_vest_for_øyer`)
  i stedet for et konvekst hylster.
  - Langs øyene måles midten mellom vestbredden og den vestligste øya hver 5. meter, på tvers
    av midtlinja.
  - Over `OVERGANG_M` = 40 m forbi øyspissene glir linja over i midtlinja.
  - `side()` deler sonene langs denne linja.

## Hvorfor

Per Lasse meldte at v1.077 var feiltegnet. Det konvekse hylsteret dro Nedre Nøding diagonalt
over til vestsiden ved Dæliodden. Fiske går bare til midten av elva mellom vestbredden og øya.

## Validering

- `python scripts/valider.py mandalselva/index.html`: OK.
- Sjekket på topokart og flyfoto. Holmegård og Nedre Nøding møtes på én linje midt i kanalen
  vest for øyene, og Heia ligger på østsiden nedenfor.
