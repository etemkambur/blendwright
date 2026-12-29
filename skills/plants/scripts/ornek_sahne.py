# -*- coding: utf-8 -*-
"""Kucuk sahne: iki agac, obekli cicek, cali, cimen, bos patika; yerler CSV olarak Unity'ye. Kopyala, turleri ve maskeleri degistir.
    python blender_sira.py --sure 240 --bekle 1500 -- --factory-startup --python-exit-code 1 -P ornek_sahne.py -- <cikti klasoru> [sonbahar]"""
import sys, os, math; sys.dont_write_bytecode = True; sys.path.insert(0, os.environ['BLENDWRIGHT_SKILLS'] + '/plants/scripts' if os.environ.get('BLENDWRIGHT_SKILLS') else os.path.dirname(os.path.abspath(__file__)))
from sahne import *; from bitki import *; import bitki, dagit
A = sys.argv[sys.argv.index('--') + 1:]; K = os.path.abspath(A[0]); guz = 'sonbahar' in A; D = os.path.join(K, 'doku')
if guz: bitki.GOLGE = (.54, .50, .60)                                     # sari ve turuncu, mavi golgede zeytine doner; Unity malzemesinde de ayni rengi ver
doku.atlas(D, **(doku.SONBAHAR if guz else {})); doku.kabuk(D, 'mese'); kur(1600, 1000, 48); M = malzemeler(D, 'mese'); R = (.155, .145, .042) if guz else (.150, .285, .052)      # zemin = cimen dibi
zemin(120, R).location.z = -.004; z = zemin(12, R, bolum=72)
AG = [(-1.2, 1.6, 5.0, 20, 2), (3.6, 3.9, 4.2, 140, 5)]                    # x, y, boy, donus, tohum
for i, (x, y, b, d, t) in enumerate(AG): o = agac_kur('kahraman', b, t)[0].nesne('Agac_%d' % i, M); o.location = (x, y, 0); o.rotation_euler.z = math.radians(d)
uz = lambda x, y: min(math.hypot(x - a[0], y - a[1]) for a in AG); yol = lambda x, y: float(S(abs(y + 1.6 - .9 * math.sin(x * .55)), .55, 1.0))      # patikada 0
def leke(tohum, n, ic=.5, dis=1.15):
    """n yuvarlak obek: 1 ici, 0 disi."""
    P = np.random.default_rng(tohum).uniform(-5.4, 5.4, (n, 2)); return lambda x, y: max(float(S(math.hypot(x - p[0], y - p[1]), dis, ic)) for p in P)
kenar = lambda x, y: float(S(max(abs(x), abs(y)) + .5 * math.sin(x * 2.1 + y * 1.3), 6.2, 5.0)); cic, cal = leke(4, 9), leke(8, 9)                  # yamanin siniri duz cizgi olmasin
dagit.maske_yaz(z, lambda x, y, h, e: kenar(x, y) * yol(x, y) * (.35 + .65 * float(S(uz(x, y), .3, 1.2))), 'm_cim'); dagit.maske_yaz(z, lambda x, y, h, e: yol(x, y) * cic(x, y) * (uz(x, y) > .6), 'm_cicek'); dagit.maske_yaz(z, lambda x, y, h, e: (yol(x, y) > .98 and uz(x, y) > 1.1) * cal(x, y), 'm_cali')
F = 'sari' if guz else 'papatya'; Y = dict(yuvalar=('yaprak3', 'yaprak3', 'yaprak0')) if guz else {}
s = [dagit.sac(z, dagit.koleksiyon('Cim', [cimen(.30, tohum=1)[0], cimen(.34, tohum=2)[0]], M, ince=True), 'sac_cim', .27, 'm_cim', tohum=1),
     dagit.sac(z, dagit.koleksiyon('Cicek', [cicek(F, .40, 5, 1)[0], cicek(F, .34, 4, 2)[0]], M, ince=True), 'sac_cicek', .34, 'm_cicek', tohum=2),
     dagit.sac(z, dagit.koleksiyon('Cali', [cali(.6, 5, 3, meyve=12, **Y)[0], cali(.5, 6, 3, **Y)[0]], M), 'sac_cali', 1.05, 'm_cali', olcek=(.85, 1.15), tohum=3)]
P = dagit.noktalari_yaz(s, os.path.join(K, 'noktalar.csv')); from collections import Counter; print('SAHNE', dict(Counter(p[0] for p in P)))
bak((5.5, -12.5, 4.6), (0, .4, 1.6), 38); cek(os.path.join(K, 'sahne.png')); bak((1.8, -6.6, 1.5), (1.2, -2.2, .3), 40); cek(os.path.join(K, 'sahne_yakin.png')); print('BITTI')
