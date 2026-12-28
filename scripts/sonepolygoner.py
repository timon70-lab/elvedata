#!/usr/bin/env python3
"""
sonepolygoner.py — lager sonepolygoner langs elveflaten.

Leser vannflaten og midtlinja fra OpenStreetMap (data/raw/osm_<elv>.json),
start/slutt-punktene fra ZONE_COORDS i <elv>/index.html og oppsettet i
scripts/sonepolygoner_oppsett.json, og skriver data/soner_<elv>.geojson.
Dashbordet henter fila i runtime, så HTML-en blir ikke større.

Slik regnes sonene ut:
  * Korridoren = vannflaten + bredde_land meter inn på land.
  * Hver sonegrense er et kutt vinkelrett på midtlinja der sonepunktet
    treffer, ikke en rett strek mellom to punkter. Sonene følger svingene.
  * En hovedsone går fra sin start til neste hovedsones start; den øverste
    går til sin egen slutt. Ingen hull eller overlapp mellom hovedsoner.
  * egne_grenser = true i oppsettet (Mandalselva): hver sone går fra sin egen
    start til sin egen slutt. Strekninger uten sone blir stående som hull.
  * kutt_i_vann = true: kuttene måles fra bredd til bredd i vannflaten og
    forlenges inn på land, så de ikke krysser et nes og treffer elva igjen.
  * flate = {vann, linjer, kutt} for en sone: sonen lages fra egne OSM-objekter
    i stedet for midtlinja (Mandalselva Sone 4 over demningen, der midtlinja
    mangler gjennom magasinet). vann = relasjoner, linjer = elveveier som fyller
    hull mellom vannflatene, kutt = [{vei, punkt}] der punkt er [lat, lon],
    "start" eller "slutt", eller [{linje}] med to punkter fra bredd til bredd for en
    oppmålt grense. Sonen er biten som henger sammen med startpunktet.
  * En delsone (forelder satt) går fra sin egen start til sin egen slutt, og
    klippes ut av hovedsonen: den er en egen sone med eget kort.
    behold_hel = true på hovedsonen lar den beholde hele strekningen, med
    delsonene tegnet oppå (Audna: gamle Sone5 = dagens 5A + 5B).
  * side = vest/øst deler strekningen langs midtlinja.
  * punkt_grenser = true i oppsettet (Lygna): soner der start = slutt (bare ett
    punkt) får omtrentlige grenser midt mellom nabopunktene langs midtlinja. Grenser
    mot en ekte strekning følger strekningens ende. Den nederste går til munningen.
    Sonene får egenskapen omtrentlig = true. gruppe = navn på soner som deler
    strekning (Lygna Sone 2 og 3 på hver sin bredd); punktet er snittet av dem.
  * kun_side = liste av {side, fra, til}: på delstrekningen fra–til hører bare
    den ene bredden til sonen (fiske fra én side). fra/til er [lat, lon] eller
    "start"/"slutt" for sonens egne grenser.
  * osm.midtlinje = "senterlinje": bruk data/senterlinje_<elv>.geojson som midtlinje
    (Tovdalselva, der OSM-elvelinja har hull gjennom Flakksvannet og Senumstadfjorden).
  * osm.sjø = [sør, vest, nord, øst]: munningen ligger i sjøen, der OSM ikke har
    noen vannflate. Boksen deles med kystlinja (natural=coastline), og biten der
    midtlinja starter legges til vannflaten (Lygna ved Kvavik). Bare sjøen innenfor
    sjø_bredde meter (standard 200) fra midtlinja tas med, så sonen ikke blir en
    firkant ute i fjorden.
  * osm.midtlinje_ut = liste av [lat, lon], ytterst først: forlenger midtlinja fra
    munningen og ut i sjøen, når sonen går lenger ut enn OSM-elvelinja (Mandalselva
    Sone 1, der grensen går fra Sjøsanden til Østerland). Brukes sammen med osm.sjø.
    Den nederste sonen går ellers helt til munningen, men stopper ved en grenselinje
    hvis startpunktet ligger på den (Otra Sone 1, fra Tangen til Galgebergtangen).
  * osm.midtlinje_opp = liste av [lat, lon], nederst først: forlenger midtlinja oppover fra
    enden av OSM-elvelinja (Mandalselva Laksehylen, som går forbi demningen til brua).
  * korridor_maks = meter: korridoren klippes til denne avstanden fra midtlinja, så
    sideelver som henger med i OSM-flaten ikke blir med i sonene (Lygna).
  * utelat_øy_med_kanal = OSM-id til en vei i øyas ring. Øya, sidekanalen
    bak den (sett fra midtlinja) og landstripa langs kanalen tas ut av sonene.
    Kanalåpningene lukkes med korteste linje fra øyspissene til bredden.
  * øyer_øst = liste av OSM-id (en vei i øyas ring) for en sone med side: forbi
    øyene går skillet mellom vest og øst midt i kanalen mellom vestbredden og øyene,
    i stedet for langs midtlinja. Øyene og vannet øst for dem hører til østsiden
    (Mandalselva Holmegård og Nedre Nøding). Skillet glir over i midtlinja over
    OVERGANG_M meter forbi øyspissene, så det henger sammen.
  * kutt_grein = liste av [[lat, lon], [lat, lon], ...] for en sone: en linje over
    munningen til en sidegrein (sideelv, sidearm) som henger med i OSM-flaten, men
    ikke hører til sonen. Linja må gå fra land til land, tvers over greina. Bitene
    som ikke berører midtlinja tas bort (Mandalselva Sone 3: greina østover ved
    Øyslebø og armen Skoptet ved Skaue).
  * skille = liste av linjer [[lat, lon], ...], tegnet oppover elva: skillet mellom vest-
    og østsiden på en strekning der OSM-midtlinja ikke ligger midt i elva, f.eks. fordi
    en sandbank er tegnet som land (Mandalselva ved Fuskeland C og Bringsdal C). Første
    og siste punkt skal ligge på midtlinja. Kuttene på tvers bruker fortsatt midtlinja.
  * grenselinjer = liste av [[lat, lon], ...] i oppsettet: en sonegrense tegnet gjennom
    oppmålte punkter fra bredd til bredd, i stedet for et rett kutt vinkelrett på
    midtlinja. Den kan ha knekk. Sonepunkter i ZONE_COORDS som ligger på linja (innenfor
    3 m) bruker den som grense (Audna Sone 4 ved Melhusfossen).

Bruk:
    python scripts/sonepolygoner.py otra           # lag polygonene
    python scripts/sonepolygoner.py otra --hent    # hent OSM på nytt først
    python scripts/sonepolygoner.py otra --ut soner_otra2.geojson   # annet filnavn i data/

Data fra OpenStreetMap er under ODbL (© OpenStreetMap contributors).
"""

import json, math, os, sys, time, urllib.parse, urllib.request

from shapely.geometry import LineString, MultiLineString, MultiPolygon, Point, Polygon, mapping
from shapely.ops import linemerge, polygonize, split, substring, unary_union

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from beregn_km import ROOT, les_zone_coords, projeksjon

OPPSETT = os.path.join(ROOT, 'scripts', 'sonepolygoner_oppsett.json')
OVERPASS = 'https://overpass-api.de/api/interpreter'
BRUKERAGENT = 'elvesona.no sonekart (ikke-kommersiell, kontakt via elvesona.no)'

TANGENT_M = 60        # tangenten ved et kutt glattes over ± denne lengden
FORENKLE_M = 3        # Douglas-Peucker-toleranse før lagring
DESIMALER = 5         # ~1 m

# Settes av behandle() når oppsettet har kutt_i_vann = true: (vannflate med øyene
# fylt inn, forlengelse inn på land i meter). Se kutt().
KUTT_I_VANN = None

# Settes av behandle() fra oppsettets grenselinjer: liste av (mål langs midtlinja, linje).
GRENSELINJER = []


# ---------------------------------------------------------------- OSM

def hent_osm(elv, oppsett):
    o = oppsett['osm']
    veier = [] if o['midtlinje'] == 'senterlinje' else list(o['midtlinje'])
    rel = list(o['vann'])
    for s in oppsett.get('soner', {}).values():
        fl = s.get('flate')
        if fl:
            veier += fl.get('linjer', []) + [k['vei'] for k in fl.get('kutt', [])]
            rel += fl.get('vann', [])
    deler = ''
    if veier:
        deler += 'way(id:%s);' % ','.join(map(str, sorted(set(veier))))
    deler += 'relation(id:%s);' % ','.join(map(str, sorted(set(rel))))
    if o.get('sjø'):
        deler += 'way["natural"="coastline"](%s);' % ','.join(map(str, o['sjø']))
    q = '[out:json][timeout:120];(%s);out geom;' % deler
    data = urllib.parse.urlencode({'data': q}).encode()
    for forsok in range(5):
        try:
            req = urllib.request.Request(OVERPASS, data=data, headers={'User-Agent': BRUKERAGENT})
            with urllib.request.urlopen(req, timeout=180) as r:
                svar = json.loads(r.read().decode('utf-8'))
            break
        except Exception as e:
            print('Overpass feilet (%s), prøver igjen ...' % e)
            time.sleep(20 * (forsok + 1))
    else:
        sys.exit('Overpass svarte ikke. Prøv igjen senere.')
    sti = os.path.join(ROOT, 'data', 'raw', 'osm_%s.json' % elv)
    with open(sti, 'w', encoding='utf-8') as fh:
        json.dump(svar, fh, ensure_ascii=False, separators=(',', ':'))
    print('Lagret', os.path.relpath(sti, ROOT))


def les_osm(elv, oppsett, xy):
    sti = os.path.join(ROOT, 'data', 'raw', 'osm_%s.json' % elv)
    if not os.path.exists(sti):
        sys.exit('Mangler %s - kjør med --hent først.' % os.path.relpath(sti, ROOT))
    with open(sti, encoding='utf-8') as fh:
        elementer = json.load(fh)['elements']

    def linje(geom):
        return LineString([xy(p['lon'], p['lat']) for p in geom])

    # Midtlinja: veiene i oppsettet, satt sammen. OSM tegner waterway=river
    # i strømretningen; vi snur den så målet går fra munningen og oppover.
    if oppsett['osm']['midtlinje'] == 'senterlinje':
        # Den manuelle senterlinja (data/senterlinje_<elv>.geojson) går allerede fra
        # munningen og oppover. Brukes der OSM-elvelinja har hull gjennom innsjøer.
        with open(os.path.join(ROOT, 'data', 'senterlinje_%s.geojson' % elv), encoding='utf-8') as fh:
            g = json.load(fh)
        f = g['features'][0] if 'features' in g else g
        midt = LineString([xy(lon, lat) for lon, lat in f['geometry']['coordinates']])
    else:
        veier = [linje(e['geometry']) for e in elementer
                 if e['type'] == 'way' and e['id'] in oppsett['osm']['midtlinje']]
        midt = linemerge(veier)
        if midt.geom_type != 'LineString':
            sys.exit('Midtlinja henger ikke sammen (%d deler).' % len(midt.geoms))
        midt = LineString(list(midt.coords)[::-1])
    ut = oppsett['osm'].get('midtlinje_ut')
    if ut:
        midt = LineString([xy(lon, lat) for lat, lon in ut] + list(midt.coords))
    opp = oppsett['osm'].get('midtlinje_opp')
    if opp:
        midt = LineString(list(midt.coords) + [xy(lon, lat) for lat, lon in opp])

    # Vannflaten: ytre ringer minus indre (øyer).
    ytre, indre, indre_id = [], [], []
    for e in elementer:
        if e['type'] != 'relation' or e['id'] not in oppsett['osm']['vann']:
            continue
        for m in e['members']:
            if m['type'] == 'way' and 'geometry' in m:
                if m['role'] == 'inner':
                    indre.append(linje(m['geometry']))
                    indre_id.append(m['ref'])
                else:
                    ytre.append(linje(m['geometry']))
    vann = unary_union(list(polygonize(ytre)))
    øyer = list(polygonize(indre))
    if øyer:
        vann = vann.difference(unary_union(øyer))
    sjø = oppsett['osm'].get('sjø')
    if sjø:
        s_, w_, n_, e_ = sjø
        boks = Polygon([xy(w_, s_), xy(e_, s_), xy(e_, n_), xy(w_, n_)])
        kyst = [linje(e['geometry']) for e in elementer
                if e['type'] == 'way' and e.get('tags', {}).get('natural') == 'coastline']
        biter = list(split(boks, unary_union(kyst)).geoms) if kyst else [boks]
        start = midt.interpolate(0)
        hav = min(biter, key=lambda b: b.distance(start))
        hav = hav.intersection(midt.buffer(oppsett.get('sjø_bredde', 200)))
        hav = min(getattr(hav, 'geoms', [hav]), key=lambda b: b.distance(start))
        print('Sjø ved munningen: %.0f m² (%d kystlinjer)' % (hav.area, len(kyst)))
        vann = unary_union([vann, hav])
    # Øy per OSM-vei, så oppsettet kan peke på en øy med id-en til en av veiene i ringen.
    øy_for_vei = {}
    for vid, v in zip(indre_id, indre):
        for ø in øyer:
            if v.distance(ø.exterior) < 0.5 and v.within(ø.exterior.buffer(0.5)):
                øy_for_vei[vid] = ø
    return midt, vann, øy_for_vei


# ---------------------------------------------------------------- geometri

def tangent(midt, m):
    a = midt.interpolate(max(0.0, m - TANGENT_M))
    b = midt.interpolate(min(midt.length, m + TANGENT_M))
    dx, dy = b.x - a.x, b.y - a.y
    n = math.hypot(dx, dy) or 1.0
    return dx / n, dy / n


OVERGANG_M = 40.0


def skillelinje_vest_for_øyer(midt, vann, øyer):
    """Midtlinja, men forbi øyene flyttet til midten av kanalen mellom vestbredden
    og den vestligste øya. Brukes av side() i stedet for midtlinja."""
    fylt = unary_union([Polygon(p.exterior) for p in getattr(vann, 'geoms', [vann])])
    bredd = fylt.boundary
    øy = unary_union(øyer)
    mm = [midt.project(Point(c)) for ø in øyer for c in ø.exterior.coords]
    lo = max(0.0, min(mm) - OVERGANG_M)
    hi = min(midt.length, max(mm) + OVERGANG_M)
    steg = 5.0
    ms = [lo + i * steg for i in range(int((hi - lo) / steg) + 1)] + [hi]
    rader = []
    for m in ms:
        p = midt.interpolate(m)
        tx, ty = tangent(midt, m)
        nx, ny = -ty, tx                                  # mot vest
        seg = LineString([(p.x - nx * 400, p.y - ny * 400), (p.x + nx * 400, p.y + ny * 400)])

        def t_er(geom):
            ut = []
            for g in getattr(geom, 'geoms', [geom]):
                if g.is_empty:
                    continue
                for c in getattr(g, 'coords', []):
                    ut.append((c[0] - p.x) * nx + (c[1] - p.y) * ny)
            return ut
        ti = t_er(seg.intersection(øy))
        if not ti:
            rader.append((m, p, nx, ny, None))
            continue
        iw = max(ti)
        tb = [v for v in t_er(seg.intersection(bredd)) if v > iw + 0.5]
        rader.append((m, p, nx, ny, (iw + min(tb)) / 2 if tb else None))
    treff = [(m, v) for m, _, _, _, v in rader if v is not None]
    if not treff:
        return midt
    punkter = []
    for m, p, nx, ny, v in rader:
        if v is None:
            # Glid over i midtlinja fra nærmeste treff.
            mt, vt = min(treff, key=lambda e: abs(e[0] - m))
            d = abs(mt - m)
            v = vt * max(0.0, 1 - d / OVERGANG_M)
        punkter.append((p.x + nx * v, p.y + ny * v))
    før = list(substring(midt, 0, lo).coords) if lo > 0 else []
    etter = list(substring(midt, hi, midt.length).coords) if hi < midt.length else []
    return LineString(før[:-1] + punkter + etter[1:])


def flytt_skille(midt, linjer):
    """Midtlinja med strekningene i linjer byttet ut (se «skille» i docstringen øverst)."""
    for l in linjer:
        a, b = midt.project(Point(l.coords[0])), midt.project(Point(l.coords[-1]))
        if a >= b or max(midt.distance(Point(l.coords[0])), midt.distance(Point(l.coords[-1]))) > 3:
            sys.exit('skille må starte og slutte på midtlinja og gå oppover elva.')
        midt = LineString(list(substring(midt, 0, a).coords)[:-1] + list(l.coords) +
                          list(substring(midt, b, midt.length).coords)[1:])
    if not midt.is_simple:
        sys.exit('skille krysser midtlinja.')
    return midt


def forleng_linje(linje, meter):
    """Linja med første og siste stykke forlenget rett fram, knekkene beholdt."""
    c = list(linje.coords)

    def ut(a, b):
        d = math.hypot(a[0] - b[0], a[1] - b[1]) or 1.0
        return (a[0] + (a[0] - b[0]) / d * meter, a[1] + (a[1] - b[1]) / d * meter)
    return LineString([ut(c[0], c[1])] + c + [ut(c[-1], c[-2])])


def kutt(midt, korridor, m, forleng=None):
    """Linjestykket på tvers av korridoren gjennom midtlinja ved mål m.
    Bare delen som henger sammen med midtlinja tas med, så kuttet ikke
    treffer elva igjen i neste sving."""
    p = midt.interpolate(m)
    tx, ty = tangent(midt, m)
    nx, ny = -ty, tx
    L = 2000.0
    lang = LineString([(p.x - nx * L, p.y - ny * L), (p.x + nx * L, p.y + ny * L)])
    egen = next((g for gm, g in GRENSELINJER if abs(gm - m) < 0.5), None)
    if egen is not None:
        # Oppmålt grense: følg punktene, og forleng endestykkene rett innover land.
        biter = forleng_linje(egen, L).intersection(korridor)
        biter = [b for b in getattr(biter, 'geoms', [biter]) if b.length > 0]
        return forleng_linje(min(biter, key=lambda g: g.distance(p)), 5)
    if KUTT_I_VANN:
        # Mål kuttet fra bredd til bredd i vannflaten (øyene fylt inn) og forleng det
        # inn på land. I trange svinger smelter landstripene sammen, og da ville et
        # kutt i korridoren fortsette over neset og treffe elva en gang til.
        flate, ekstra = KUTT_I_VANN
        if forleng is not None:
            ekstra = forleng
        biter = lang.intersection(flate)
        biter = list(getattr(biter, 'geoms', [biter]))
        bit = min((b for b in biter if b.length > 0), key=lambda g: g.distance(p))
        (x0, y0), (x1, y1) = bit.coords[0], bit.coords[-1]
        d = math.hypot(x1 - x0, y1 - y0) or 1.0
        ux, uy = (x1 - x0) / d, (y1 - y0) / d
        return LineString([(x0 - ux * ekstra, y0 - uy * ekstra), (x1 + ux * ekstra, y1 + uy * ekstra)])
    biter = lang.intersection(korridor)
    biter = list(getattr(biter, 'geoms', [biter]))
    bit = min(biter, key=lambda g: g.distance(p))
    # Strekk litt utover kanten så split() får et rent snitt.
    (x0, y0), (x1, y1) = bit.coords[0], bit.coords[-1]
    d = math.hypot(x1 - x0, y1 - y0) or 1.0
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    return LineString([(x0 - ux * 5, y0 - uy * 5), (x1 + ux * 5, y1 + uy * 5)])


def kanal_bak_øy(midt, vann, øy):
    """Vannet på baksiden av en øy sett fra midtlinja, dvs. sidekanalen rundt
    øya. Hver kanalåpning lukkes med den korteste linja fra øyas øvre og nedre
    spiss over til bredden på baksiden (bort fra midtlinja)."""
    spisser = sorted(øy.exterior.coords, key=lambda c: midt.project(Point(c)))
    c = øy.centroid
    munninger = []
    for t in (Point(spisser[0]), Point(spisser[-1])):
        q = midt.interpolate(midt.project(t))
        vx, vy = t.x - q.x, t.y - q.y
        bak = [Point(p) for p in vann.exterior.coords
               if (p[0] - q.x) * vx + (p[1] - q.y) * vy > 0]
        b = min(bak, key=lambda p: p.distance(t))
        # Linja må starte inne på øya og slutte inne på land (begge utenfor
        # vannflaten) for at split() skal dele.
        d = t.distance(c) or 1.0
        inne = (t.x + (c.x - t.x) / d * 3, t.y + (c.y - t.y) / d * 3)
        L = b.distance(t) or 1.0
        land = (b.x + (b.x - t.x) / L * 3, b.y + (b.y - t.y) / L * 3)
        munninger.append(LineString([inne, (t.x, t.y), (b.x, b.y), land]))
        print('    kanalåpning lukket med %.0f m linje' % L)
    # Begge linjene på én gang: én linje alene fra øya til land deler ikke flata.
    biter = list(split(vann, MultiLineString(munninger)).geoms)
    hoved = max(biter, key=lambda b: b.area)
    return unary_union([b for b in biter if b is not hoved and b.distance(øy) < 1])


def lag_korridor(midt, vann, bredde, unntak):
    """Vannflaten + bredde meter land. unntak = flater (øy med kanal) som
    verken skal være vann eller land i sonen."""
    if not unntak:
        return vann.buffer(bredde, join_style='round')
    ut = unary_union(unntak)
    hovedvann = vann.difference(ut)
    land = hovedvann.buffer(bredde, join_style='round').difference(ut.buffer(bredde))
    return unary_union([hovedvann, land])


def strekning(midt, korridor, m0, m1):
    """Den delen av korridoren som ligger mellom kuttene ved m0 og m1."""
    if KUTT_I_VANN:
        return strekning_i_vann(midt, korridor, m0, m1)
    biter = [korridor]
    for m in (m0, m1):
        if 0 < m < midt.length:
            k = kutt(midt, korridor, m)
            nye = []
            for b in biter:
                nye.extend(split(b, k).geoms if b.intersects(k) else [b])
            biter = nye
    lo, hi = min(m0, m1), max(m0, m1)
    # En bit hører til strekningen hvis et punkt i den ligger mellom kuttene langs
    # midtlinja, eller hvis mesteparten av midtlinja gjennom biten ligger mellom
    # kuttene. Det siste trengs for uregelmessige biter (øyer, lange kutt), der
    # punktet havner utenfor.
    midtbit = substring(midt, lo, hi)
    grense = min(20.0, (hi - lo) / 4)

    def med(b):
        if lo <= midt.project(b.representative_point()) <= hi:
            return True
        inne = b.intersection(midtbit).length
        return inne > grense and inne > 0.5 * b.intersection(midt).length
    valgt = [b for b in biter if med(b)]
    return unary_union(valgt)


def _mellom_kutt(midt, flate, m0, m1):
    """Bitene av flata mellom kuttene ved m0 og m1 (samme utvalg som strekning())."""
    biter = [flate]
    for m in (m0, m1):
        if 0 < m < midt.length:
            k = kutt(midt, flate, m)
            nye = []
            for b in biter:
                nye.extend(split(b, k).geoms if b.intersects(k) else [b])
            biter = nye
    lo, hi = min(m0, m1), max(m0, m1)
    midtbit = substring(midt, lo, hi)
    grense = min(20.0, (hi - lo) / 4)

    def med(b):
        if lo <= midt.project(b.representative_point()) <= hi:
            return True
        inne = b.intersection(midtbit).length
        return inne > grense and inne > 0.5 * b.intersection(midt).length
    return [b for b in biter if med(b)]


def strekning_i_vann(midt, korridor, m0, m1):
    """Som strekning(), men vannflaten deles først og landstripa legges rundt
    vannbiten etterpå. Da kan ikke landstripa fra en nabostrekning i en trang sving
    henge sammen med sonen."""
    fylt, ekstra = KUTT_I_VANN
    bredde = (ekstra - 5) / 2
    vannbit = unary_union(_mellom_kutt(midt, fylt, m0, m1))
    if vannbit.is_empty:
        return vannbit
    lokal = vannbit.buffer(bredde, join_style='round').intersection(korridor)
    # Klipp bort landstripa som stikker forbi kuttene. Kuttet forlenges godt forbi
    # landstripa: lokal er bare denne vannbiten med strimmel, så det treffer ikke naboer.
    biter = [lokal]
    for m in (m0, m1):
        if 0 < m < midt.length:
            k = kutt(midt, korridor, m, forleng=3 * bredde + 50)
            nye = []
            for b in biter:
                nye.extend(split(b, k).geoms if b.intersects(k) else [b])
            biter = nye
    return unary_union([b for b in biter if b.intersection(vannbit).area > 1.0])


def egen_flate(elv, spek, zc_sone, bredde, xy):
    """Sone laget fra egne OSM-objekter (se «flate» i docstringen øverst)."""
    sti = os.path.join(ROOT, 'data', 'raw', 'osm_%s.json' % elv)
    with open(sti, encoding='utf-8') as fh:
        el = json.load(fh)['elements']
    linje = lambda geom: LineString([xy(p['lon'], p['lat']) for p in geom])
    veier = {e['id']: linje(e['geometry']) for e in el if e['type'] == 'way'}
    flater = []
    for e in el:
        if e['type'] != 'relation' or e['id'] not in spek.get('vann', []):
            continue
        ytre = [linje(m['geometry']) for m in e['members']
                if m['type'] == 'way' and 'geometry' in m and m['role'] != 'inner']
        indre = [linje(m['geometry']) for m in e['members']
                 if m['type'] == 'way' and 'geometry' in m and m['role'] == 'inner']
        f = unary_union(list(polygonize(ytre)))
        if indre:
            f = f.difference(unary_union(list(polygonize(indre))))
        flater.append(f)
    mangler = set(spek.get('vann', [])) - {e['id'] for e in el if e['type'] == 'relation'}
    mangler |= set(spek.get('linjer', [])) - set(veier)
    if mangler:
        sys.exit('Mangler OSM-objekter %s - kjør med --hent.' % sorted(mangler))
    linjer = unary_union([veier[v] for v in spek.get('linjer', [])])
    grunn = unary_union(flater + [linjer.buffer(spek.get('linjebredde', 8) / 2)])
    # Vannet deles først, så landstripa ikke kan henge sammen over et nes eller et
    # samløp. Deretter legges landstripa rundt vannet som ble igjen, og det som
    # stikker forbi kuttene klippes bort med lange kutt.
    snitt_kort, snitt_lang = [], []
    for k in spek.get('kutt', []):
        if 'linje' in k:
            l = LineString([xy(lon, lat) for lat, lon in k['linje']])
            snitt_kort.append(forleng_linje(l, 3))
            snitt_lang.append(forleng_linje(l, 3 * bredde + 50))
            continue
        pk = k['punkt']
        pk = zc_sone['s'] if pk == 'start' else zc_sone['e'] if pk == 'slutt' else pk
        vei = veier[k['vei']]
        m = vei.project(Point(xy(pk[1], pk[0])))
        p = vei.interpolate(m)
        tx, ty = tangent(vei, m)
        nx, ny = -ty, tx
        lang = LineString([(p.x - nx * 2000, p.y - ny * 2000), (p.x + nx * 2000, p.y + ny * 2000)])
        biter = list(getattr(lang.intersection(grunn), 'geoms', [lang.intersection(grunn)]))
        bit = min((b for b in biter if b.length > 0), key=lambda g: g.distance(p))
        (x0, y0), (x1, y1) = bit.coords[0], bit.coords[-1]
        d = math.hypot(x1 - x0, y1 - y0) or 1.0
        ux, uy = (x1 - x0) / d, (y1 - y0) / d
        lag = lambda e: LineString([(x0 - ux * e, y0 - uy * e), (x1 + ux * e, y1 + uy * e)])
        snitt_kort.append(lag(3))
        snitt_lang.append(lag(3 * bredde + 50))
        print('    kutt ved vei %s: %.0f m over vannet' % (k['vei'], bit.length))
    start = Point(xy(zc_sone['s'][1], zc_sone['s'][0]))
    deler = [grunn]
    for s in snitt_kort:
        deler = [d for b in deler for d in (split(b, s).geoms if b.intersects(s) else [b])]
    vann = min(deler, key=lambda g: g.distance(start))
    deler = [vann.buffer(bredde, join_style='round')]
    for s in snitt_lang:
        deler = [d for b in deler for d in (split(b, s).geoms if b.intersects(s) else [b])]
    return unary_union([d for d in deler if d.intersection(vann).area > 1.0])


def side(midt, flate, hvilken):
    """vest/øst-halvdelen av flata, delt langs midtlinja (forlenget i endene)."""
    c = list(midt.coords)
    (ax, ay), (bx, by) = c[0], c[1]
    (yx, yy), (zx, zy) = c[-2], c[-1]
    fram = LineString([(ax - (bx - ax) * 50, ay - (by - ay) * 50)] + c +
                      [(zx + (zx - yx) * 50, zy + (zy - yy) * 50)])
    biter = list(split(flate, fram).geoms)

    # Hver bit sammenlignes med nærmeste punkt på midtlinja: vest = venstre side
    # sett oppover elva (midtlinja går fra munningen og oppover). Det virker også
    # der elva renner mot øst eller vest.
    def er_vest(b):
        p = b.representative_point()
        m = midt.project(p)
        q = midt.interpolate(m)
        tx, ty = tangent(midt, m)
        return tx * (p.y - q.y) - ty * (p.x - q.x) > 0
    valgt = [b for b in biter if er_vest(b) == (hvilken == 'vest')]
    return unary_union(valgt)


def som_lonlat(geom, inv):
    geom = geom.simplify(FORENKLE_M, preserve_topology=True)
    polys = list(geom.geoms) if isinstance(geom, MultiPolygon) else [geom]
    polys = [p for p in polys if p.area > 50]          # dropp smuler < 50 m²

    def ring(r):
        return [[round(v, DESIMALER) for v in inv(x, y)] for x, y in r.coords]

    koord = [[ring(p.exterior)] + [ring(i) for i in p.interiors] for p in polys]
    if len(koord) == 1:
        return {'type': 'Polygon', 'coordinates': koord[0]}
    return {'type': 'MultiPolygon', 'coordinates': koord}


# ---------------------------------------------------------------- kjøring

def behandle(elv, hent=False, ut_fil=None):
    with open(OPPSETT, encoding='utf-8') as fh:
        oppsett = json.load(fh)[elv]
    if hent:
        hent_osm(elv, oppsett)

    zc = les_zone_coords(elv)
    if not zc:
        sys.exit('Fant ikke ZONE_COORDS i %s/index.html' % elv)
    alle = list(zc.values())
    lat0 = sum(z['s'][0] for z in alle) / len(alle)
    lon0 = sum(z['s'][1] for z in alle) / len(alle)
    xy = projeksjon(lat0, lon0)
    k = 111320.0 * math.cos(math.radians(lat0))
    inv = lambda x, y: (lon0 + x / k, lat0 + y / 110540.0)

    midt, vann, øy_for_vei = les_osm(elv, oppsett, xy)
    print('Midtlinje %.2f km, vannflate %.2f km²' % (midt.length / 1000, vann.area / 1e6))
    unntak = []
    for vid in oppsett.get('utelat_øy_med_kanal', []):
        øy = øy_for_vei.get(vid)
        if øy is None:
            sys.exit('Fant ingen øy med OSM-vei %s i vannflaten.' % vid)
        kanal = kanal_bak_øy(midt, vann, øy)
        print('  utelater øy (vei %s, %.0f m²) og kanal bak den (%.0f m²)' % (vid, øy.area, kanal.area))
        unntak += [øy, kanal]
    korridor = lag_korridor(midt, vann, oppsett.get('bredde_land', 40), unntak)
    if oppsett.get('korridor_maks'):
        korridor = korridor.intersection(midt.buffer(oppsett['korridor_maks']))
    global KUTT_I_VANN
    KUTT_I_VANN = None
    if oppsett.get('kutt_i_vann'):
        fylt = unary_union([Polygon(p.exterior) for p in getattr(vann, 'geoms', [vann])])
        KUTT_I_VANN = (fylt, 2 * oppsett.get('bredde_land', 40) + 5)

    spesial = oppsett.get('soner', {})

    skille_midt = flytt_skille(midt, [LineString([xy(lon, lat) for lat, lon in l])
                                      for l in oppsett.get('skille', [])])

    GRENSELINJER.clear()
    for pkter in oppsett.get('grenselinjer', []):
        g = LineString([xy(lon, lat) for lat, lon in pkter])
        kryss = g.intersection(midt)
        if kryss.geom_type != 'Point':
            sys.exit('Grenselinja %s må krysse midtlinja nøyaktig én gang.' % pkter)
        GRENSELINJER.append((midt.project(kryss), g))
        print('  grenselinje ved %.0f m (%.0f m lang)' % (midt.project(kryss), g.length))

    def mål(pkt):
        p = Point(xy(pkt[1], pkt[0]))
        for gm, g in GRENSELINJER:
            if g.distance(p) < 3:
                return gm, midt.distance(p)
        return midt.project(p), midt.distance(p)

    # Mål og avstand til midtlinja for hvert sonepunkt - til kontroll.
    soner = []
    for navn, z in zc.items():
        s = spesial.get(navn, {})
        ms, ds = mål(z['s'])
        me, de = mål(z['e'])
        soner.append(dict(navn=navn, ms=ms, me=me, forelder=s.get('forelder'), side=s.get('side'),
                          kun_side=s.get('kun_side', []), flate=s.get('flate'), zc=z,
                          øyer_øst=s.get('øyer_øst', []), kutt_grein=s.get('kutt_grein', [])))
        print('  %-20s %6.0f–%6.0f m  (punktene %3.0f / %3.0f m fra midtlinja)' % (navn, ms, me, ds, de))
    # Soner uten egne koordinater, som deler strekning med en annen.
    for navn, s in spesial.items():
        if 'som' in s and navn not in zc:
            mal = next(z for z in soner if z['navn'] == s['som'])
            soner.append(dict(mal, navn=navn, side=s.get('side'), kun_side=s.get('kun_side', [])))

    # Punktsoner (start = slutt): grenser midt mellom nabopunktene.
    punkt = {}
    if oppsett.get('punkt_grenser'):
        enheter = {}
        for z in soner:
            if not z['forelder'] and not z.get('flate'):
                enheter.setdefault(spesial.get(z['navn'], {}).get('gruppe', z['navn']), []).append(z)
        liste = []
        for zs in enheter.values():
            if all(abs(z['me'] - z['ms']) < 1 for z in zs):
                a = sum(z['ms'] for z in zs) / len(zs)
                liste.append((a, a, True, zs))
            else:
                liste.append((min(min(z['ms'], z['me']) for z in zs),
                              max(max(z['ms'], z['me']) for z in zs), False, zs))
        liste.sort(key=lambda e: e[0])
        for i, (lo, hi, er_punkt, zs) in enumerate(liste):
            if not er_punkt:
                continue
            if i == 0:
                m0 = 0.0
            else:
                f = liste[i - 1]
                m0 = (f[1] + lo) / 2 if f[2] else f[1]
            if i == len(liste) - 1:
                m1 = midt.length
            else:
                n = liste[i + 1]
                m1 = (hi + n[0]) / 2 if n[2] else n[0]
            for z in zs:
                punkt[z['navn']] = (m0, m1)
                print('  %-24s omtrentlig %6.0f–%6.0f m' % (z['navn'], m0, m1))

    hoved = sorted([z for z in soner if not z['forelder']], key=lambda z: z['ms'])
    starter = sorted({round(z['ms'], 1) for z in hoved})
    flater = []
    for z in soner:
        if z.get('flate'):
            flate = egen_flate(elv, z['flate'], z['zc'], oppsett.get('bredde_land', 40), xy)
            print('  %-20s egen flate: %.0f m²' % (z['navn'], flate.area))
            flater.append((z, flate))
            continue
        if z['navn'] in punkt:
            m0, m1 = punkt[z['navn']]
        elif z['forelder'] or oppsett.get('egne_grenser') or oppsett.get('punkt_grenser'):
            m0, m1 = sorted((z['ms'], z['me']))
        else:
            m0 = z['ms']
            høyere = [m for m in starter if m > round(m0, 1)]
            m1 = høyere[0] if høyere else z['me']
            if round(m0, 1) == min(starter) and not any(abs(gm - m0) < 0.5 for gm, _ in GRENSELINJER):
                m0 = min(m0, 0.0)                         # nederste sone til munningen
        flate = strekning(midt, korridor, m0, m1)
        if flate.is_empty:
            print('ADVARSEL: %s ble tom' % z['navn'])
            continue
        if z['side']:
            skille = skille_midt
            if z.get('øyer_øst'):
                øyer = []
                for vid in z['øyer_øst']:
                    if vid not in øy_for_vei:
                        sys.exit('Fant ingen øy med OSM-vei %s i vannflaten.' % vid)
                    øyer.append(øy_for_vei[vid])
                skille = skillelinje_vest_for_øyer(midt, vann, øyer)
                print('    %s: skillet går midt i kanalen vest for øyene' % z['navn'])
            flate = side(skille, flate, z['side'])
        # Hull er midten av øyer som landstripa ikke rakk inn til - øya hører til sonen.
        flate = unary_union([Polygon(p.exterior) for p in getattr(flate, 'geoms', [flate])])
        # Delstrekninger der det bare fiskes fra én side: ta bort den andre bredden.
        for regel in z.get('kun_side', []):
            def grense(v, standard):
                if v in (None, 'start', 'slutt'):
                    return standard
                m, d = mål(v)
                print('    %s: kun %s, grensepunkt %.0f m fra midtlinja' % (z['navn'], regel['side'], d))
                return m
            ma = grense(regel.get('fra', 'start'), m0)
            mb = grense(regel.get('til', 'slutt'), m1)
            # Klipp fra hele korridoren (et kutt akkurat i sonegrensa treffer ikke sonens egen flate).
            bit = strekning(midt, korridor, ma, mb).intersection(flate)
            feil_side = side(skille_midt, bit, 'vest' if regel['side'] == 'øst' else 'øst')
            før = flate.area
            flate = flate.difference(feil_side.buffer(0.5))
            print('    %s: kun %s-siden på %.0f–%.0f m (%.0f m lang), fjernet %.0f m²'
                  % (z['navn'], regel['side'], min(ma, mb), max(ma, mb), abs(mb - ma), før - flate.area))
        # Sidegreiner som ikke hører til sonen: del ved kuttlinja, behold det som berører midtlinja.
        for pkter in z.get('kutt_grein', []):
            a, b = pkter[0], pkter[-1]
            linje = LineString([xy(lon, lat) for lat, lon in pkter])
            biter = list(split(flate, linje).geoms)
            behold = [bit for bit in biter if bit.distance(midt) < 1]
            if len(biter) < 2 or not behold:
                sys.exit('%s: kutt_grein %s-%s deler ikke sonen i to.' % (z['navn'], a, b))
            før = flate.area
            flate = unary_union(behold)
            print('    %s: sidegrein kuttet ved %s, fjernet %.0f m²' % (z['navn'], a, før - flate.area))
        if flate.is_empty:
            print('ADVARSEL: %s ble tom' % z['navn'])
            continue
        flater.append((z, flate))

    # Egne grenser: naboer kan overlappe litt der kuttene ikke er helt parallelle.
    # Den minste sonen beholder overlappen; den trekkes fra de større.
    if oppsett.get('egne_grenser'):
        tatt, ryddet = None, {}
        for z, flate in sorted(flater, key=lambda zf: zf[1].area):
            if tatt is not None and flate.intersects(tatt):
                før = flate.area
                flate = flate.difference(tatt.buffer(0.01))
                if før - flate.area > 50:
                    print('  %-20s overlapp med nabo fjernet: %.0f m²' % (z['navn'], før - flate.area))
            ryddet[z['navn']] = flate
            tatt = flate if tatt is None else unary_union([tatt, flate])
        flater = [(z, ryddet[z['navn']]) for z, _ in flater]

    # Delsonene er egne soner med eget kort: klipp dem ut av hovedsonen (forelderen),
    # så hovedsonen bare dekker vann som faktisk hører til den.
    features = []
    for z, flate in flater:
        if not z['forelder'] and not spesial.get(z['navn'], {}).get('behold_hel'):
            barn = [f for b, f in flater if b['forelder'] == z['navn']]
            if barn:
                før = flate.area
                flate = flate.difference(unary_union(barn).buffer(0.01))
                print('  %-20s delsoner klippet ut: %.0f m² fjernet' % (z['navn'], før - flate.area))
        props = {'sone': z['navn'], 'slag': 'del' if z['forelder'] else 'hoved'}
        if z['forelder']:
            props['forelder'] = z['forelder']
        if z['navn'] in punkt:
            props['omtrentlig'] = True
        features.append({
            'type': 'Feature',
            'properties': props,
            'geometry': som_lonlat(flate, inv),
        })
    # Hovedsoner først, så delsonene tegnes oppå.
    features.sort(key=lambda f: f['properties']['slag'] != 'hoved')

    ut = {
        'type': 'FeatureCollection',
        'kilde': 'Vannflate og midtlinje: © OpenStreetMap contributors (ODbL). '
                 'Generert av scripts/sonepolygoner.py',
        'features': features,
    }
    sti = os.path.join(ROOT, 'data', ut_fil or 'soner_%s.geojson' % elv)
    with open(sti, 'w', encoding='utf-8') as fh:
        json.dump(ut, fh, ensure_ascii=False, separators=(',', ':'))
    print('Skrev %s (%d soner, %.1f kB)' % (os.path.relpath(sti, ROOT), len(features),
                                           os.path.getsize(sti) / 1024))


def main():
    argv = sys.argv[1:]
    ut_fil = None
    if '--ut' in argv:
        i = argv.index('--ut')
        ut_fil = argv[i + 1]
        del argv[i:i + 2]
    args = [a for a in argv if not a.startswith('--')]
    if not args:
        sys.exit(__doc__)
    for elv in args:
        behandle(elv, hent='--hent' in argv, ut_fil=ut_fil)


if __name__ == '__main__':
    main()
