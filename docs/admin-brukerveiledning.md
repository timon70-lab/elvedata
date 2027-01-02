# Admin-brukerveiledning

Praktisk veiledning for `admin/index.html`. Fungerer både på PC og mobil; tokenet må
legges inn separat i hver nettleser.

Seksjoner (i rekkefølge på siden): 📰 Nyheter · 🎬 Media · 📅 Sesong · 💬 Tilbakemeldinger ·
📍 Feltpunkter · ⚖️ Scoringsparametre · 🔑 Nøkler og tilgang.

---

## Førstegangsoppsett: GitHub-token

Uten token kan du se skjemaene, men ikke lagre noe. Tokenet lagres **lokalt i nettleseren
din** — PC og mobil trenger hvert sitt.

**Opprette token:**

1. Gå til **`github.com/settings/tokens?type=beta`** i nettleseren
   (på mobil: ikke GitHub-appen — den støtter ikke opprettelse av fine-grained tokens)
2. **Generate new token**
3. Fyll ut:
   - **Token name:** f.eks. `elvedata-admin-mobil`
   - **Resource owner:** `timon70-lab`
   - **Expiration:** velg selv, f.eks. 90 dager — sett en påminnelse i kalenderen
   - **Repository access:** «Only select repositories» → **elvedata** og
     **elvesona-tilbakemeldinger** (begge)
   - **Permissions** → **Repository permissions** → **Contents** → **Read and write**
4. **Generate token** nederst
5. **Kopier verdien med en gang** — den vises kun denne ene gangen

**Legge inn i admin:**

1. Åpne `admin/index.html`
2. Åpne seksjonen **🔑 Nøkler og tilgang**
3. Lim inn i GitHub-token-feltet → **Lagre**

Feltet viser deretter «Token er lagret ✓». Skal du bytte, lim bare inn et nytt.

**Legge til et repo på et eksisterende token:** `github.com/settings/personal-access-tokens`
→ klikk tokenet → **Edit** → *Select repositories* → huk av repoet → **Update** nederst.
Tokenverdien endres ikke, så den trenger ikke limes inn i admin på nytt.

**Hvilket token bruker admin?** Listen på GitHub viser bare grovt «Last used». Har du flere
admin-tokens (f.eks. ett per enhet), gi alle de samme repoene — da spiller det ingen rolle.

Samme seksjon har et felt for **NVE HydAPI-nøkkel**. Den brukes til å slå opp vannføring
automatisk når du registrerer en video, og lagres også kun i `localStorage`.

---

## 📰 Nyheter

Ligger øverst på siden, med to faner.

### Legge inn en nyhet

1. **Kilde** — velg fra nedtrekket. Elv og tilgangstype fylles automatisk, men kan
   overstyres.
2. **Overskrift** — dette er teksten som ruller i banneret. Hold den kort; lange
   overskrifter tar lang tid å rulle forbi.
3. **Lenke** — direkte til artikkelen eller innlegget, ikke til forsiden av kilden.
4. **Vis fra dato** — forhåndsutfylt med dagens dato. Nyheten blir aktiv med en gang hvis
   du lar den stå.
5. **Vis til dato** — valgfritt. La stå tom for «vis til jeg sletter den».
6. **➕ Legg til nyhet**

Nyheten dukker opp i banneret innen ca. 10 minutter (GitHub Pages-cache).

### Redigere en nyhet

Trykk **Rediger** på raden. Skjemaet fylles ut, overskriften endres til «Rediger nyhet»,
og knappen blir **💾 Oppdater nyhet**. ID-en beholdes — det opprettes ingen duplikat.

**Avbryt** i den blå linjen går ut av redigeringsmodus uten å lagre.

### Status-merker

| Merke | Betyr |
|---|---|
| **AKTIV** | Vises i banneret nå |
| **KOMMENDE** | Vis fra-dato ligger frem i tid |
| **UTLØPT** | Vis til-dato er passert |

Banneret viser nyheter sortert med **nyeste først**. Listen i admin viser eldste først, for
å gi bedre oversikt.

### 🔗 Kilder

Registrer kildene dine én gang, så slipper du å taste tilgangstype for hver nyhet.

- **Navn** — f.eks. «Laksefiskere i Mandalselva»
- **Type** — Side / Åpen Facebook-gruppe / Lukket Facebook-gruppe
- **Elv**
- **URL** — grunnlenken til kilden

**Slik finner du ut om en Facebook-gruppe er åpen:** gå inn på gruppen og se rett under
navnet. Står det «Offentlig gruppe» med globe-ikon, er den åpen. Står det «Privat gruppe»,
er den lukket — da vil lesere uten medlemskap møte en vegg.

**Slik kopierer du gruppelenken på mobil:** trykk de tre prikkene (⋯) → **Share** →
**Copy link**. Enkelte menyer mangler «Kopier lenke» direkte; da er Share riktig vei.

Sletter du en kilde, beholder eksisterende nyheter sin elv og tilgangstype uendret.

---

## 🎬 Media

To faner: **Video** og **Bilde**.

**Video:** lim inn YouTube-lenke, velg elv og sone, legg til beskrivelse. Sletting fjerner
kun oppføringen — videoen på YouTube må fjernes separat.

**Bilde:** for bilder uten GPS, eller når automatisk sonetilordning bommer. Bildet
komprimeres til maks 1600 px og EXIF fjernes automatisk. Sletting fjerner både oppføringen
**og** selve bildefilen fra repoet.

**Koordinater fra Google Maps:** høyreklikk i kartet (langt trykk på mobil) og trykk på
tallene for å kopiere.

**📋 Registrert innhold** nederst viser alt registrert per elv og sone, med filter på
video/bilde.

---

## 📅 Sesong

Skriver `data/sesong.json`, som styrer sesongmarkørene på oversiktskartet og Sesong-raden i
dashbordene.

- Velg elv, og sett **sesongstart** og **sesongslutt**. Datoene styrer markørfasen på kartet.
- **Tillegg** er fritekst som vises etter datointervallet i dashbordet, f.eks. «(2026)».
  Påvirker ikke kartet.
- **Soneavvik**: legg inn kun soner som skiller seg fra elva. Alt styres herfra, for alle seks
  elver:
  - **Stengt hele sesongen** — sonen vises som stengt i elvekartet. Skriv gjerne en begrunnelse.
  - **Bruk elvas datoer** — fjern haken for å gi sonen egne datoer.
  - **Tillegg** — fritekst etter datoene. Nye avvik starter med elvas tillegg.
  - **Faste stengte ukedager** — f.eks. grunneierdager. Velg dager, «Stengt» eller «Delvis
    stengt», og en forklaring. Gjelder bare i sesong. Flere sett kan legges til per sone.
- «Lagre sone» oppdaterer bare skjemaet. Endringen tas i bruk når du trykker **Lagre til GitHub**.
- **Fjern** tar bort alle avvik for sonen, også stengt og ukedager, etter bekreftelse.
- Forhåndsvisningen viser dagsstatusen for valgt sone på den simulerte datoen.
- ⚠️ Lagring slår inn på oversiktskartet umiddelbart — en feil dato kan sette en elv til
  «stengt» midt i sesongen.
- Kartelver uten dashboard (Storelva, Nidelva, Kvina m.fl.) har bare start og slutt —
  tillegg og soneavvik er deaktivert for dem.

---

## 📏 Kvoter

Skriver `data/kvoter.json`, som er kvotene i banneret i de seks elvekartene.

- Velg elv og rediger **linjene** (etikett og tekst). Kolon settes automatisk. Linjer kan legges
  til, flyttes opp og fjernes.
- **Gjelder sesongen** vises i banneret. Endre årstallet først når kvotene er kontrollert mot årets
  regler. Elver med gammelt årstall er markert i oversikten til høyre.
- **Sist bekreftet** og **Kilde** er til deg selv og vises ikke på nettsiden.
- **Lagre til GitHub** lagrer alle elvene du har endret. Endringen vises etter inntil ~10 minutter.

---

## 💬 Tilbakemeldinger

Viser innsendinger fra `elvesona.no/tilbakemelding/`. De lagres i det **private** repoet
`elvesona-tilbakemeldinger` (fila `tilbakemeldinger.json`), så tokenet må ha tilgang dit.

- **↻ Hent** laster lista, nyeste først. Nye er markert gult, og antallet vises i overskriften.
- Filtrer på type, elv og status.
- **Merk lest** / **Ferdig** / **Merk som ny** lagrer statusen tilbake til repoet.
- **🗑 Slett** fjerner posten fra `tilbakemeldinger.json` etter bekreftelse. Den ligger fortsatt
  i git-historikken til det private repoet.
- Har innsenderen oppgitt e-post, er den en `mailto:`-lenke — svar fra din egen e-post.

| Melding | Årsak |
|---|---|
| «Fant ikke tilbakemeldinger.json … (GitHub svarer 404 i begge tilfeller)» | Nesten alltid at tokenet mangler tilgang til `elvesona-tilbakemeldinger` — se token-oppsettet øverst |
| «Lagre GitHub-token først.» | Ingen token i denne nettleseren |

---

## 📍 Feltpunkter

Punkter du markerer ute ved elva: grenseskilt, parkering, desinfeksjonsstasjoner, kortsalg
og annet. De lagres i det **private** repoet `elvesona-tilbakemeldinger` (fila `punkter.json`)
og publiseres ikke.

**Markere et punkt (i elvekartet, f.eks. elvesona.no/otra/):**
- Knappen **➕ Marker punkt** vises oppe til høyre i kartet bare i nettlesere der GitHub-tokenet
  er lagret. Legg inn tokenet i adminpanelet på telefonen én gang, så får du knappen der.
- **📍 GPS** bruker posisjonen din. Den følger GPS-en i opptil 20 sekunder og bruker den beste
  målingen. Nøyaktigheten (±m) lagres med punktet.
- **✓ Marker her** bruker krysset midt i kartet. Flytt kartet til skiltet, gjerne i flyfoto.
- **Langt trykk** (mobil) eller **høyreklikk** (PC) i kartet markerer der du trykker.
- Velg type, kontroller sonen (foreslås ut fra polygonet) og skriv en kommentar.
- Uten dekning legges punktet i kø på telefonen og sendes når nettet er tilbake (grå prikk).
  Lagrede punkter vises som oransje prikker, behandlede som grønne.

**I adminpanelet:**
- **↻ Hent** laster lista, nyeste først. Filtrer på type, elv og status.
- **🗺 Vis i kartet** åpner elvekartet zoomet inn på punktet.
- **📋 Kopier koordinater** kopierer «lat, lon».
- Når punktet er lagt inn som ekte data (sonegrense, `steder_<elv>.json` eller
  `desinfisering.json`), trykk **Behandlet**.

---

## ⚖️ Scoringsparametre

Sjelden brukt. Justerer `rateWeight`, `volWeight`, `shrinkC`, `shrinkCElv` og `knee` per elv,
og skriver til `data/config.json`.

> ⚠️ **Endringene slår ikke gjennom på oversiktskartet.** Score-tabellene der er
> forhåndsberegnede. Endrer du parametre, vil elve-dashbordene og oversiktskartet vise
> ulike tall inntil oversiktskartet bygges på nytt.

Se [scoring.md](scoring.md) for hva parametrene faktisk gjør før du endrer dem.

---

## Nye dashboard-versjoner

Dashbordene publiseres ikke via admin. Siden 2026-09-20 redigeres `{elv}/index.html` direkte
i repoet med Claude Code, valideres med `scripts/valider.py` og committes per runde — se
[utviklerkonvensjoner.md](utviklerkonvensjoner.md). Den gamle flyten med nedlasting fra chat
og manuell opplasting via github.com brukes ikke lenger.

---

## Sikkerhet

Admin-siden ligger åpent på GitHub Pages og har `noindex`. Andre som finner URL-en kan se
skjemaene og lese data — men ikke endre noe, siden skriving krever ditt personlige token.

**Det som faktisk må beskyttes er tokenet, ikke lenken:**

- Lim aldri inn tokenet på en delt eller fremmed enhet
- Del aldri skjermbilde der token-feltet er utfylt
- Bruk alltid fine-grained token begrenset til `elvedata` og `elvesona-tilbakemeldinger`,
  med kun `Contents: read/write`
