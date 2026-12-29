# Dort ayakli (stilize kopek): yatay omurga, uc parcali arka bacak, kulak, kuyruk.
# blender -b -t 8 --factory-startup --python-exit-code 1 -P ornek_dortayak.py -- "examples/kopek.blend" <cikti klasoru>
# Girdi: kodla-retopoloji/scripts/ornek_dortayak.py ciktisi ('Kopek_LOD0', 'Kopek_LOD1'; burun -Y'de, sirt .62 m).
import bpy, sys, os, numpy as np; sys.dont_write_bytecode = True
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), (__import__('os').environ.get('KODLA_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/kodla-retopoloji/scripts']; a_ = sys.argv[sys.argv.index('--') + 1:]; C = os.path.abspath(a_[1]); os.makedirs(C, exist_ok=True)
from rig import *; from goruntu import Goruntu
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(a_[0]), load_ui=False); o, o1 = bpy.data.objects['Kopek_LOD0'], bpy.data.objects['Kopek_LOD1']
X, Y, Z = V3(1, 0, 0), V3(0, 1, 0), V3(0, 0, 1); ON, ARKA = -Y, Y
def zincir(adlar, ebeveyn, N, z): return [(a, adlar[i - 1] if i else ebeveyn, N[i], N[i + 1], z) for i, a in enumerate(adlar)]
# ---- omurga kalcadan basa gider; +X bukulmesi asagi (sirti kamburlastirir, basi egr). Kuyruk kalcadan geriye, +X yukari
K = zincir(['Hips', 'Spine', 'Chest', 'Neck', 'Head'], None, [(0, .27, .50), (0, .11, .51), (0, -.05, .51), (0, -.21, .51), (0, -.42, .72), (0, -.66, .73)], -Z)
K += zincir(['Tail1', 'Tail2', 'Tail3'], 'Hips', [(0, .345, .53), (0, .46, .57), (0, .55, .65), (0, .61, .755)], Z)
K += [('Shoulder.L', 'Chest', (.06, -.13, .55), (.10, -.19, .45), ARKA)] + zincir(['UpperArm.L', 'LowerArm.L', 'Hand.L'], 'Shoulder.L', [(.10, -.19, .45), (.105, -.15, .33), (.105, -.19, .14), (.105, -.22, .02)], ON)
K += zincir(['UpperLeg.L', 'LowerLeg.L', 'Foot.L'], 'Hips', [(.10, .24, .45), (.12, .17, .30), (.11, .28, .17), (.11, .25, .02)], ARKA) + zincir(['Ear1.L', 'Ear2.L'], 'Head', [(.065, -.45, .83), (.085, -.445, .90), (.102, -.44, .965)], ON)
arm = iskelet('Iskelet', K); S = iskelet_denetle(arm, o)
# ---- agirlik: on ve arka bacak birbirine karismaz; iki bacak cifti de karin ortasindan ayrilir
ONB = {'UpperArm', 'LowerArm', 'Hand'}; ARB = {'UpperLeg', 'LowerLeg', 'Foot'}; UST = {'LowerArm': ['UpperArm'], 'Hand': ['LowerArm'], 'LowerLeg': ['UpperLeg'], 'Foot': ['LowerLeg']}
ad, W = agirla(o, arm, [ONB, ARB, {'Tail'}, {'Ear'}], orta=[('UpperLeg', 'Hips', .09, .1), ('UpperArm', 'Chest', .09, .1)], yarim=dict(ust=UST, son=2)); giydir(o1, arm, ad, W, o)
d = lambda *a: don(arm, *a)
POZ = {'durus': lambda: 0, 'on_ileri': lambda: d('UpperArm.L', -45, X), 'on_geri': lambda: d('UpperArm.L', 40, X), 'dirsek90': lambda: d('LowerArm.L', 80), 'bilek60': lambda: d('Hand.L', -60), 'arka_ileri': lambda: d('UpperLeg.L', -45, X), 'arka_geri': lambda: d('UpperLeg.L', 40, X), 'diz60': lambda: d('LowerLeg.L', 50), 'topuk50': lambda: d('Foot.L', -50),
       'bas_egik': lambda: (d('Neck', 45), d('Head', 10)), 'bas_yana': lambda: (d('Neck', 25, Z), d('Head', 30, Z)), 'kambur': lambda: [d(b, 18) for b in ('Spine', 'Chest')], 'kuyruk': lambda: [d('Tail%d' % i, 25) for i in (1, 2, 3)], 'kulak': lambda: (d('Ear1.L', 35), d('Ear2.L', 35)),
       'otur': lambda: (d('Hips', -35, X), [(d('UpperLeg' + y, -15, X), d('LowerLeg' + y, 35), d('Foot' + y, -30)) for y in ('.L', '.R')], [d('UpperArm' + y, 35, X) for y in ('.L', '.R')])}
EK = {'dirsek90': ('LowerArm.L', .055), 'diz60': ('LowerLeg.L', .06), 'on_ileri': ('UpperArm.L', .08), 'arka_ileri': ('UpperLeg.L', .10)}
YON = {'on_ileri': ('UpperArm.L', ON), 'on_geri': ('UpperArm.L', ARKA), 'dirsek90': ('LowerArm.L', ON), 'bilek60': ('Hand.L', ARKA), 'arka_ileri': ('UpperLeg.L', ON), 'arka_geri': ('UpperLeg.L', ARKA), 'diz60': ('LowerLeg.L', ARKA), 'topuk50': ('Foot.L', ON), 'bas_egik': ('Head', -Z), 'bas_yana': ('Head', X), 'kambur': ('Neck', -Z), 'kuyruk': ('Tail3', Z), 'kulak': ('Ear2.L', ON), 'otur': ('Chest', Z)}
S += sina(o, arm, POZ, EK, YON); L = kontrol(arm, [('UpperLeg', 'LowerLeg', 'Foot', 'ArkaTut', 1), ('UpperArm', 'LowerArm', 'Hand', 'OnTut', 1)]); S += ik_denetle(o, arm, L)
# ---- deneme animasyonu: patiler yerde (IK), govde alcalir, bas ve kuyruk oynar
KARE = {1: lambda: 0, 21: lambda: (it(arm, 'Hips', (0, .03, -.10)), d('Neck', 25), POZ['kuyruk']()), 41: lambda: (it(arm, 'Hips', (0, -.05, .02)), d('Neck', 30, Z), d('Hips', 8, X)), 61: lambda: 0}; animasyon(arm, 'Deneme', KARE); sc = bpy.context.scene; sc.frame_set(1); D0 = al(o); tb = np.flatnonzero(D0[:, 2] < .03); kay = 0
for k in range(1, 62, 4): sc.frame_set(k); kay = max(kay, 1000 * np.linalg.norm(al(o)[tb] - D0[tb], axis=1).max())
print('pati en cok kayma %.2f mm' % kay); S += ['pati kayiyor'] if kay > 2 else []
sc.frame_set(1); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(C, 'kopek_rig.blend'), copy=True); fbx(os.path.join(C, 'Kopek.fbx'), arm, [o, o1]); unity_kontrol(os.path.join(C, 'unity_kontrol.json'), o, 'Kopek.fbx', list(KARE)); arm.animation_data.action = None
G = Goruntu(C, o, px=480); B = ((1, -.35, .15), V3(0, 0, .48), 1.5); KR = ((.7, -.9, -.35), V3(.03, -.16, .40), .5); KA = ((.8, .8, -.3), V3(.03, .22, .42), .55)
poz_sayfasi(G, o, arm, POZ, [[(p, B) for p in ('on_ileri', 'on_geri', 'dirsek90', 'arka_ileri', 'arka_geri')], [(p, B) for p in ('diz60', 'bas_egik', 'kambur', 'kuyruk', 'otur')], [('on_ileri', KR), ('on_geri', KR), ('arka_ileri', KA), ('arka_geri', KA), ('bas_yana', ((.2, -1, .4), V3(0, -.4, .7), .7))]], 'ozet')
print('TOPLAM', 'SORUN YOK' if not S else '%d sorun: %s' % (len(S), ' | '.join(S)))
