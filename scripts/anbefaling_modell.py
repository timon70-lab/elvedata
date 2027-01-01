#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bygger modellen bak «Beste plass i morgen» (anbefaling/index.html).

Bruk:  python scripts/anbefaling_modell.py

Skriver:
  data/anbefaling_modell.json   koeffisienter og fangstrater siden regner med
  data/anbefaling_historikk.json  avspilling av 2021-2025: hva modellen ville sagt,
                                  og hva som faktisk ble tatt. Kun til testing.

Metode
  1. Vannforing neste dogn (uregulerte elver). Som fiskemeldingen: regn ganger
     respons, der responsen avhenger av hvor mye vann som alt staar i elva.
     I tillegg kommer uttrekket naar det er tort, utviklingen siste dogn og
     regnet som alt har falt. Kalibrert paa observert dognnedbor (Frost) og
     dognvannforing (NVE) 2016-2025.
     Regulerte elver (Mandalselva, Otra): uendret vannforing. Regn brukes ikke.
  2. Elveindeks: forventet fangst ved den vannforingen delt paa normal fangst i
     elva samme maaned. 1,0 er en normal dag.
  3. Sonerate: laks per dogn i sonen ved den vannforingen i samme maaned.
  Steg 2 og 3 bruker samme glatting (1-2-1) og krymping som sonescoren.
  4. Nivaa: formen (hva vannforingen gjor) kommer fra alle aar, men nivaaet fra
     de to siste sesongene, fordi fangsten har falt. Prove paa 2019-2026: to aar
     ga minst feil av 1, 2, 3, 5 og alle aar.

Historikken regnes uten aaret som spilles av (ingen fasit i treningsdata).
Kun laks. Fiskernavn leses aldri ut av loggene.
"""
import csv
import json
import os
import re
from collections import Counter, defaultdict
from datetime import date, timedelta

import numpy as np

ROT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DAG = timedelta(days=1)
AAR = range(2016, 2027)
SPILL_AAR = range(2021, 2026)
C_SONE, C_ELV = 15, 8
NIVAA_AAR = 2
VAATT_MM = 3          # samme grense som fiskemeldingen bruker for «Tort»

ELVER = {
    'audna': ('Audna', 'AudnaFangstlogg20162026.csv', 'AudnaVannforing20162026.csv', 5, False),
    'lygna': ('Lygna', 'LygnaFangstlogg20162026.csv', 'LygnaVannforing20162026.csv', 5, False),
    'mandalselva': ('Mandalselva', 'mandalselva_siste_fangster_2016_2026.csv',
                    'MandalselvaVannforing20162026.csv', 5, True),
    'otra': ('Otra', 'OtraFangstlogg20162026.csv', 'OtraVannforing20162026.csv', 25, True),
    'sygna': ('Sygna', 'Sygna_fangstlogg_2016_2026.csv', 'Sygna_vannforing_2016_2026.csv', 2, False),
    'tovdalselva': ('Tovdalselva', 'TovdalselvaFangstlogg20162026.csv',
                    'TovdalselvaVannforing20162026.csv', 5, False),
}
HISTORISKE = {('audna', 'Sone5')}   # delt i 5A/5B fra 2022: teller i elva, anbefales ikke


def les(navn):
    with open(os.path.join(ROT, 'data', 'raw', navn), 'rb') as f:
        b = f.read()
    try:
        t = b.decode('utf-8-sig')
    except UnicodeDecodeError:
        t = b.decode('cp1252')
    linjer = t.splitlines()
    return list(csv.DictReader(linjer, delimiter=max(';,\t', key=linjer[0].count)))


def dato(s):
    s = s.strip()
    m = re.match(r'(\d{4})-(\d\d)-(\d\d)', s)
    if m:
        return date(*map(int, m.groups()))
    a, b, c = map(int, re.split(r'[./-]', s)[:3])
    return date(c + 2000 if c < 100 else c, b, a)


def json_fil(navn):
    with open(os.path.join(ROT, 'data', navn), encoding='utf-8') as f:
        return json.load(f)


SESONG = json_fil('sesong.json')['elver']
SONER = json_fil('soner.json')


def aapen(elv, sone, d):
    """Sesongdato for sonen. Dagens (2026) datoer brukes paa alle aar."""
    e = SESONG[elv]
    s = e['soner'].get(sone, {})
    if s.get('stengt'):
        return False
    return (s.get('start') or e['start']) <= d.strftime('%m-%d') <= (s.get('slutt') or e['slutt'])


class Elv:
    def __init__(self, key):
        self.key = key
        self.navn, ffil, vfil, self.steg, self.regulert = ELVER[key]
        self.soner = list(SONER[key])
        rader = les(ffil)
        art = next(k for k in rader[0] if k in ('Art', 'Fisk'))
        sk = None if key == 'sygna' else next(k for k in rader[0] if k in ('Sone', 'Vald_Sone'))
        self.F = defaultdict(Counter)
        for r in rader:
            if r[art] == 'Laks':
                s = r[sk].strip() if sk else self.soner[0]
                if s in self.soner:
                    self.F[dato(r['Dato'])][s] += 1
        self.Q = {}
        for r in les(vfil):
            k = next(c for c in r if c.startswith('Vann'))
            try:
                self.Q[dato(r['Dato'])] = float(r[k].replace(',', '.'))
            except ValueError:
                pass
        # Stengt elv: fire eller flere dogn paa rad uten en eneste laks i
        # Mandalselva/Otra (f.eks. fiskestoppen i 2024). Skal ikke telle som daarlige dager.
        self.hull = set()
        if self.regulert:
            for y in AAR:
                rekke = []
                for i in range(125):
                    d = date(y, 5, 31) + i * DAG
                    if any(aapen(key, z, d) for z in self.soner) and not self.F[d]:
                        rekke.append(d)
                    else:
                        if len(rekke) >= 4:
                            self.hull.update(rekke)
                        rekke = []
        self.aktiv = defaultdict(set)
        for d, c in self.F.items():
            for z in c:
                self.aktiv[z].add(d.year)

    def bin(self, q):
        return int(q // self.steg)

    def nivaa(self, soner, aar, mnd, normal):
        """Laks per dogn i sonene de siste sesongene, krympet mot normalen for alle aar."""
        n = s = 0
        for y in aar:
            for d in (date(y, mnd, 1) + i * DAG for i in range(31)):
                aapne = [z for z in soner if aapen(self.key, z, d)]
                if d.month == mnd and d not in self.hull and aapne:
                    n += 1
                    s += sum(self.F[d][z] for z in aapne)
        return (s + C_SONE * normal) / (n + C_SONE)

    def tren(self, aar, mnd, siste):
        """Rater per vannforingstrinn for en maaned. siste = siste sesong nivaaet hentes fra."""
        aar = sorted(aar)
        nye = range(siste - NIVAA_AAR + 1, siste + 1)
        dager = [d for y in aar for d in (date(y, mnd, 1) + i * DAG for i in range(31))
                 if d.month == mnd and d in self.Q and d not in self.hull]
        aapne = {d: [z for z in self.soner if aapen(self.key, z, d)] for d in dager}
        dager = [d for d in dager if aapne[d]]
        if len(dager) < 20:
            return None
        b = {d: self.bin(self.Q[d]) for d in dager}
        tot = {d: sum(self.F[d][z] for z in aapne[d]) for d in dager}
        trinn = range(0, max(b.values()) + 2)

        def rate(dd, f, c, t):
            v = [2 if b[d] == t else 1 if abs(b[d] - t) == 1 else 0 for d in dd]
            n = sum(v) / 2
            normal = sum(f(d) for d in dd) / len(dd)
            return (sum(w * f(d) for w, d in zip(v, dd)) / 2 + c * normal) / (n + c), normal, n

        elv = [rate(dager, tot.get, C_ELV, t) for t in trinn]
        normal = elv[0][1]
        ut = {'normal': round(self.nivaa(self.soner, nye, mnd, normal), 3),
              'indeks': [round(r / normal, 3) if normal else 1 for r, _, _ in elv],
              'dager': [round(n, 1) for _, _, n in elv], 'soner': {}}
        for z in self.soner:
            ay = [y for y in self.aktiv[z] if y in aar]
            if (self.key, z) in HISTORISKE or not ay or max(ay) < aar[-1] - 2:
                continue
            dd = [d for d in dager if d.year >= min(ay) and z in aapne[d]]
            if len(dd) < 20:
                continue
            r = [rate(dd, lambda d: self.F[d][z], C_SONE, t) for t in trinn]
            if r[0][1] > 0:
                f = self.nivaa([z], [y for y in nye if y >= min(ay)], mnd, r[0][1]) / r[0][1]
                ut['soner'][z] = {'rate': [round(x[0] * f, 3) for x in r]}
        return ut


# -- Vannforing neste dogn ---------------------------------------------------
def les_logg(navn):
    ut = {}
    with open(os.path.join(ROT, 'data', 'logg', navn), encoding='utf-8') as f:
        for l in f:
            a = l.strip().split(';')
            if a[0][:2] == '20' and a[1]:
                ut[date.fromisoformat(a[0])] = float(a[1])
    return ut


def nedbor_rader(key):
    """(rad-dato, q, dq, regn neste dogn, regn siste dogn, fasit). Dognet er 06-06 UTC."""
    P, Q = les_logg(f'nedbor_obs_{key}.csv'), les_logg(f'vannforing_dogn_{key}.csv')
    return [(d, Q[d], Q[d] - Q[d - DAG], P[d + DAG], P[d], Q[d + DAG]) for d in sorted(Q)
            if d - DAG in Q and d + DAG in Q and d + DAG in P and d in P]


def ledd(q, dq, p, pf, vaatt):
    w = q ** .5
    return [q, max(dq, 0), min(dq, 0), p * w, pf * w] + ([p, p * p * w / 10] if vaatt else [])


def tilpass(rader):
    ut = {}
    for navn, vaatt in (('tort', False), ('vaatt', True)):
        S = [r for r in rader if (r[3] >= VAATT_MM) == vaatt]
        X = np.array([ledd(*r[1:5], vaatt) for r in S])
        y = np.array([r[5] - r[1] for r in S])
        v = 1 / np.sqrt(np.array([r[1] for r in S]) + 1)
        ut[navn] = [round(float(k), 5) for k in np.linalg.lstsq(X * v[:, None], y * v, rcond=None)[0]]
    return ut


def neste(k, q, dq, p, pf):
    vaatt = p >= VAATT_MM
    return max(.05, q * .5, q + sum(a * b for a, b in zip(k['vaatt' if vaatt else 'tort'],
                                                         ledd(q, dq, p, pf, vaatt))))


def spenn(par):
    """10.- og 90.-persentil for fasit/anslag."""
    f = [b / a for a, b in par if a > 0]
    return [round(float(np.percentile(f, p)), 3) for p in (10, 90)]


def main():
    elver = {k: Elv(k) for k in ELVER}
    modell = {'aar': [AAR[0], AAR[-1]], 'vaattMm': VAATT_MM, 'elver': {}}
    anslag = {}
    for key, e in elver.items():
        m = {'navn': e.navn, 'steg': e.steg, 'regulert': e.regulert}
        if e.regulert:
            par = [(e.Q[d - DAG], q) for d, q in e.Q.items() if d.month in (6, 7, 8) and d - DAG in e.Q]
            m['spenn'] = {'alle': spenn(par)}
            feil = {'alle': par}
        else:
            R = nedbor_rader(key)
            m['vf'] = tilpass(R)
            feil = defaultdict(list)
            for y in sorted({r[0].year for r in R}):
                k = tilpass([r for r in R if r[0].year != y])
                for r in R:
                    if r[0].year == y:
                        a = neste(k, *r[1:5])
                        anslag[key, r[0]] = (r[1], a, r[3], r[4])
                        feil['vaatt' if r[3] >= VAATT_MM else 'tort'].append((a, r[5]))
            m['spenn'] = {s: spenn(v) for s, v in feil.items()}
        m['mnd'] = {str(x): t for x in (6, 7, 8, 9) if (t := e.tren(AAR, x, AAR[-1]))}
        modell['elver'][key] = m
        alle = [x for v in feil.values() for x in v]
        print(f"{key:12} vannforing: snittfeil {np.mean([abs(a - b) for a, b in alle]):.2f} m3/s, "
              f"spenn {m['spenn']}")

    # Maalt vannforing i alle elvene, ogsaa de som var stengt. Raadata forst, ellers
    # dognloggen (06-06 UTC, saa dagen ligger paa datoen etter).
    logg = {k: les_logg(f'vannforing_dogn_{k}.csv') for k, e in elver.items() if not e.regulert}

    def maalt(k, d):
        return elver[k].Q.get(d, logg.get(k, {}).get(d + DAG))

    # Avspilling: modellen for aar Y er bygd uten aar Y. Ratene er ved MAALT vannforing.
    # Anslaget fra dagen for er med til sammenligning, og brukes i treffsikkerheten under.
    hist, vf, proeve = {}, {}, []
    for y in SPILL_AAR:
        for x in (6, 7, 8, 9):
            T = {k: e.tren([a for a in AAR if a != y], x, y - 1) for k, e in elver.items()}
            for i in range(31):
                d = date(y, x, 1) + i * DAG
                if d.month != x:
                    break
                rad = {}
                for k, e in elver.items():
                    q = maalt(k, d)
                    if not T[k] or d in e.hull or q is None or not any(aapen(k, z, d) for z in e.soner):
                        continue
                    a = e.Q.get(d - DAG) if e.regulert else anslag.get((k, d), (0, None))[1]
                    siste = len(T[k]['indeks']) - 1
                    t, tatt = min(e.bin(q), siste), sum(e.F[d].values())
                    if a is not None:
                        proeve.append((k, d, T[k]['indeks'][min(e.bin(a), siste)], tatt))
                    S = sorted(((v['rate'][t], z) for z, v in T[k]['soner'].items() if aapen(k, z, d)),
                               reverse=True)[:10]
                    rad[k] = [round(q, 1), None if a is None else round(a, 1), T[k]['indeks'][t],
                              T[k]['dager'][t], tatt, T[k]['normal'],
                              [[z, round(r, 2), e.F[d][z]] for r, z in S]]
                if rad:
                    hist[d.isoformat()] = rad
                    vf[d.isoformat()] = {k: round(maalt(k, d), 1) for k in elver if maalt(k, d) is not None}

    # Treffsikkerhet med ANSLAATT vannforing, til visning paa siden. Hver elvedag teller
    # likt: faktisk fangst delt paa elvas eget snitt samme maaned og aar.
    snitt = defaultdict(list)
    for k, d, _, tatt in proeve:
        snitt[k, d.year, d.month].append(tatt)
    treff = {}
    for navn, reg in (('uregulert', False), ('regulert', True)):
        for lab, lo, hi in (('daarlig', 0, .8), ('normal', .8, 1.1), ('bra', 1.1, 99)):
            f = [tatt / np.mean(snitt[k, d.year, d.month]) for k, d, ix, tatt in proeve
                 if elver[k].regulert == reg and lo <= ix < hi and np.mean(snitt[k, d.year, d.month]) > .5]
            treff.setdefault(navn, {})[lab] = [round(float(np.mean(f)), 2) if f else None, len(f)]
    modell['treff'] = treff
    print(json.dumps(treff), len(hist), 'dager i historikken')

    for navn, data in (('anbefaling_modell.json', modell),
                       ('anbefaling_historikk.json', {'dager': hist, 'vf': vf})):
        sti = os.path.join(ROT, 'data', navn)
        with open(sti, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
        print(navn, os.path.getsize(sti) // 1024, 'KB')


if __name__ == '__main__':
    main()
