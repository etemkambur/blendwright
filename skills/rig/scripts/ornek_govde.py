# Insan govdesi (kafasiz): iskelet, agirlik, ara kemik, IK, poz sinamasi, deneme animasyonu, FBX.
# blender -b -t 8 --factory-startup --python-exit-code 1 -P ornek_govde.py -- "examples/govde.blend" <cikti klasoru>
# Girdi: blendwright:retopology ciktisi ('Govde_LOD0', 'Govde_LOD1'; 1,7 m, -Y'ye bakar). Baska karakterde: yol, eklem noktalari, asagidaki metre degerleri ve kadrajlar degisir.
import bpy, sys, os, json, numpy as np; sys.dont_write_bytecode = True
RT = (__import__('os').environ.get('BLENDWRIGHT_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/retopology/scripts'; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), RT]; a_ = sys.argv[sys.argv.index('--') + 1:]; C = os.path.abspath(a_[1]); os.makedirs(C, exist_ok=True)
from rig import *; from goruntu import Goruntu
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(a_[0]), load_ui=False); o, o1 = bpy.data.objects['Govde_LOD0'], bpy.data.objects['Govde_LOD1']
X, Y, Z = V3(1, 0, 0), V3(0, 1, 0), V3(0, 0, 1); ON, ARKA = -Y, Y
# ---- kasik: bu govdede uyluklar yapisikti. Yeni iste bunu bake'ten ONCE yap; bacaklari ayri modelde sil
P0 = nokta(o); m = (abs(P0[:, 0]) < 1e-5) & (P0[:, 2] > .7) & (P0[:, 2] < .85); KAS = P0[m][P0[m][:, 2].argmin()]
for q in (o, o1): tasi_nokta(q, kasik_ac(nokta(q), KAS, .045))
# ---- eklemler: retopolojideki isaretler. Kendi modelinde olc, iskelet_denetle etin icinde mi diye bakar
J = {k: np.array(v) for k, v in json.load(open(os.path.join(RT, 'ornek_govde_isaret.json'))).items()}; SH, DIR, BIL, HIP, DIZ, AYB = (J[k] for k in ('SH', 'E', 'W', 'HIP', 'KNE', 'ANK'))
def govde_y(z, g=.02): m = (abs(P0[:, 2] - z) < g) & (abs(P0[:, 0]) < .15); return (P0[m, 1].min() + P0[m, 1].max()) / 2
ay = P0[(P0[:, 2] < .05) & (P0[:, 0] > .05)]; y0, y1 = ay[:, 1].max(), ay[:, 1].min(); TOP = V3(AYB[0] + .02, y0 + .7 * (y1 - y0), .025); PAR = V3(TOP[0] + .01, y1 + .01, .018)
om = [V3(0, govde_y(z) + .012, z) for z in (.955, 1.085, 1.20, 1.345)] + [V3(0, .03, 1.50), V3(0, .012, 1.60), V3(0, 0, 1.80)]
# (kemik, ebeveyn, bas, uc, bukulme yonu): +X donusu ucu bukulme yonune goturur
K = [(k, e, om[i], om[i + 1], ON) for i, (k, e) in enumerate((('Hips', None), ('Spine', 'Hips'), ('Chest', 'Spine'), ('UpperChest', 'Chest'), ('Neck', 'UpperChest'), ('Head', 'Neck')))]
kapan = lambda a, b, c: bir((a + c) / 2 - b)                                             # eklem cizginin disinda durur, kemik cizgiye dogru kapanir
K += [('Shoulder.L', 'UpperChest', V3(.03, -.01, 1.475), SH, ON), ('UpperArm.L', 'Shoulder.L', SH, DIR, kapan(SH, DIR, BIL)), ('LowerArm.L', 'UpperArm.L', DIR, BIL, kapan(SH, DIR, BIL)),
      ('UpperLeg.L', 'Hips', HIP, DIZ, ARKA), ('LowerLeg.L', 'UpperLeg.L', DIZ, AYB, ARKA), ('Foot.L', 'LowerLeg.L', AYB, TOP, Z), ('Toes.L', 'Foot.L', TOP, PAR, Z)]
avuc = np.cross(bir(J['middle'][2] - J['middle'][0]), J['el_yan']); avuc = bir(avuc if avuc[0] < 0 else -avuc); K.append(('Hand.L', 'LowerArm.L', BIL, J['middle'][1], avuc))
for a, ad in (('thumb', 'Thumb'), ('index', 'Index'), ('middle', 'Middle'), ('ring', 'Ring'), ('pinky', 'Little')):
    N = J[a] if a == 'thumb' else J[a][1:]
    for i in range(3): K.append(('%s%d.L' % (ad, i + 1), '%s%d.L' % (ad, i) if i else 'Hand.L', N[i], N[i + 1], avuc if a != 'thumb' else bir(bir(J['middle'][1] - J['thumb'][1]) + .5 * avuc)))
arm = iskelet('Iskelet', K); S = iskelet_denetle(arm, o, insan=True)
# ---- agirlik
KOL = {'UpperArm', 'LowerArm', 'Hand', 'Thumb', 'Index', 'Middle', 'Ring', 'Little'}; BACAK = {'UpperLeg', 'LowerLeg', 'Foot', 'Toes'}
UST = {'UpperArm': ['Shoulder', 'UpperChest', 'Chest', 'Neck'], 'LowerArm': ['UpperArm'], 'UpperLeg': ['Hips', 'Spine'], 'LowerLeg': ['UpperLeg']}
def guc(P, E):                                                                           # ara kemik koltuk altinda ve kasikta kisilir; tam gucte orasi sivrilir
    p = P.copy(); p[:, 0] = abs(p[:, 0]); u = p - SH; u /= np.linalg.norm(u, axis=1, keepdims=True).clip(1e-9); return {'UpperArm': .1 + .9 * sm((u[:, 2] + .55) / .8), 'UpperLeg': .15 + .85 * sm(yuzeyden(P, E, np.flatnonzero(abs(P[:, 0]) < 1e-5), .3) / .12)}
kalca = lambda P: 1 - sm((np.linalg.norm((P - V3(0, .04, .88)) * V3(.8, 1, 1), axis=1) - .10) / .08)
ad, W = agirla(o, arm, [KOL, BACAK], orta=[('UpperLeg', 'Hips', .13, .2)], yarim=dict(ust=UST, guc=guc, ek=[(kalca, 10)]), tam=[('LowerLeg', 'Foot', lambda P: sm((P[:, 2] - .045) / .05))], burma=dict(kemik={'LowerArm': 'Hand'}, n=2)); giydir(o1, arm, ad, W, o)
# ---- pozlar
d = lambda *a: don(arm, *a)
d('Hand.L', 30, 'Y'); ICE = 1 if arm.pose.bones['Thumb2.L'].head.x < arm.data.bones['Thumb2.L'].head_local.x else -1; sifirla(arm)      # basparmak govdeye donuyorsa ice
def yumruk(y='.L'):
    for a in ('Index', 'Middle', 'Ring', 'Little'): d(a + '1' + y, 75); d(a + '2' + y, 90); d(a + '3' + y, 55)
    d('Thumb1' + y, 20); d('Thumb2' + y, 35); d('Thumb3' + y, 45)
POZ = {'durus': lambda: 0, 'kol_yana90': lambda: (d('Shoulder.L', -10, Y), d('UpperArm.L', -44, Y)), 'kol_yukari': lambda: (d('Shoulder.L', -32, Y), d('UpperArm.L', -92, Y)), 'kol_one90': lambda: (d('Shoulder.L', -12, Z), d('UpperArm.L', -80, X), d('UpperArm.L', -25, Z)),
       'dirsek90': lambda: d('LowerArm.L', 75), 'dirsek135': lambda: d('LowerArm.L', 120), 'bilek_bukme': lambda: d('Hand.L', 65), 'el_ice150': lambda: d('Hand.L', 150 * ICE, 'Y'), 'el_disa90': lambda: d('Hand.L', -90 * ICE, 'Y'), 'yumruk': yumruk, 'uyluk_one90': lambda: d('UpperLeg.L', -90, X), 'uyluk_geri': lambda: d('UpperLeg.L', 25, X), 'uyluk_yana45': lambda: d('UpperLeg.L', -45, Y), 'diz90': lambda: d('LowerLeg.L', 90), 'diz135': lambda: d('LowerLeg.L', 135),
       'comelme': lambda: [(d('UpperLeg' + t, -105, X), d('LowerLeg' + t, 125), d('Foot' + t, 25)) for t in ('.L', '.R')], 'one_egil': lambda: [d(b, 20) for b in ('Spine', 'Chest', 'UpperChest', 'Neck')]}
EK = {'kol_yana90': ('UpperArm.L', .11), 'kol_yukari': ('UpperArm.L', .11), 'kol_one90': ('UpperArm.L', .11), 'dirsek90': ('LowerArm.L', .07), 'dirsek135': ('LowerArm.L', .07), 'bilek_bukme': ('Hand.L', .05), 'uyluk_one90': ('UpperLeg.L', .15), 'uyluk_yana45': ('UpperLeg.L', .15), 'diz90': ('LowerLeg.L', .09), 'diz135': ('LowerLeg.L', .09), 'comelme': ('LowerLeg.L', .09)}
YON = {'kol_yana90': ('UpperArm.L', X), 'kol_yukari': ('UpperArm.L', Z), 'kol_one90': ('UpperArm.L', ON), 'dirsek90': ('LowerArm.L', ON), 'dirsek135': ('LowerArm.L', Z), 'bilek_bukme': ('Hand.L', avuc), 'yumruk': ('Index2.L', avuc), 'uyluk_one90': ('UpperLeg.L', ON), 'uyluk_geri': ('UpperLeg.L', ARKA), 'uyluk_yana45': ('UpperLeg.L', X), 'diz90': ('LowerLeg.L', ARKA), 'diz135': ('LowerLeg.L', ARKA), 'comelme': ('UpperLeg.L', ON), 'one_egil': ('Neck', ON)}
S += sina(o, arm, POZ, EK, YON)
# ---- tutup cekme kemikleri: bacak IK acik, kol kapali baslar
L = kontrol(arm, [('UpperLeg', 'LowerLeg', 'Foot', 'AyakTut', 1), ('UpperArm', 'LowerArm', 'Hand', 'ElTut', 0)]); S += ik_denetle(o, arm, L)
# ---- deneme animasyonu ve cikis
def comel(): it(arm, 'Hips', (0, .16, -.42)); d('Hips', 18, X); [d(b, 8) for b in ('Spine', 'Chest', 'UpperChest')]; [d('UpperArm' + y, -70, X) for y in ('.L', '.R')]
def kaldir(): [(d('Shoulder' + y, 30 * s, Y), d('UpperArm' + y, 88 * s, Y)) for y, s in (('.L', -1), ('.R', 1))]
def vur(): d('Hips', -25, Z); it(arm, 'Hips', (0, -.06, -.06)); d('Chest', -10, 'Y'); yumruk('.L'); yumruk('.R'); d('UpperArm.L', -80, X); d('UpperArm.R', -25, X); d('LowerArm.R', 115); d('Hand.L', 90 * ICE, 'Y'); d('Hand.R', 60 * ICE, 'Y')
def kac(x, z, eg): it(arm, 'Root', (x, 0, 0)); it(arm, 'Hips', (0, 0, z)); d('Hips', eg, Y)      # yolu yalniz Root tasir; ayak hedefleri de cocugu oldugu icin birlikte gider
animasyon(arm, 'Kacin_L', {0: lambda: 0, 6: lambda: kac(.15, -.16, 10), 14: lambda: kac(1.0, -.12, -6), 24: lambda: kac(1.2, 0, 0)})
KARE = {1: lambda: 0, 31: comel, 61: lambda: 0, 81: kaldir, 101: vur, 121: lambda: 0}; animasyon(arm, 'Deneme', KARE); sc = bpy.context.scene; sc.frame_set(1); D0 = al(o); tb = np.flatnonzero(D0[:, 2] < .04); kay = 0
for k in range(1, 122, 5): sc.frame_set(k); kay = max(kay, 1000 * np.linalg.norm(al(o)[tb] - D0[tb], axis=1).max())
print('ayak tabani en cok kayma %.2f mm' % kay); S += ['ayak kayiyor'] if kay > 2 else []
sc.frame_set(1); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(C, 'govde_rig.blend'), copy=True); fbx(os.path.join(C, 'Govde.fbx'), arm, [o, o1], klipler=['Deneme', 'Kacin_L']); unity_kontrol(os.path.join(C, 'unity_kontrol.json'), o, 'Govde.fbx', {'Deneme': list(KARE), 'Kacin_L': [0, 6, 14, 24]}, insan=True)
# ---- gorsel: animasyon ayrilir, IK'yi poz_sayfasi kapatir
arm.animation_data.action = None; G = Goruntu(C, o, px=480)
B = ((.55, -1, .1), V3(.1, 0, .92), 1.95); A = ((-.5, 1, .1), V3(.1, 0, .92), 1.95); U = ((.55, -1, .1), V3(.1, 0, 1.08), 2.3)
poz_sayfasi(G, o, arm, POZ, [[('kol_yana90', B), ('kol_yukari', U), ('kol_one90', B), ('dirsek90', B)], [('uyluk_one90', B), ('uyluk_yana45', B), ('diz90', A), ('comelme', B)]], 'ozet')
poz_sayfasi(G, o, arm, POZ, [[('kol_yukari', ((.3, -1, .15), V3(.2, 0, 1.5), .6)), ('kol_yukari', ((.4, 1, .3), V3(.2, 0, 1.5), .6)), ('dirsek135', ((1, .5, .1), DIR, .4)), ('yumruk', ((-1, -.6, .1), J['middle'][1], .3))], [('comelme', ((.5, 1, .15), V3(0, 0, .92), .6)), ('comelme', ((.5, .3, -1), V3(0, 0, .8), .5)), ('uyluk_yana45', ((.15, -1, -.1), V3(0, 0, .84), .5)), ('diz135', ((1, .2, .1), DIZ, .5))]], 'yakin')
print('TOPLAM', 'SORUN YOK' if not S else '%d sorun: %s' % (len(S), ' | '.join(S)))
