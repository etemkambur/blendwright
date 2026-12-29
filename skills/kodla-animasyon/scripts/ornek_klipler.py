# Butun denenmis klipler: bekleme, yuruyus, kosu (yerinde + kok hareketli), ziplama (tek parca + oyun icin 3 klip), sag yumruk, comelme, darbe, uc yana kacinma, sirtustu ve yuzustu olum. Denetim, serit, tek FBX, geri okuma.
# blender -b --factory-startup --python-exit-code 1 -P ornek_klipler.py -- <govde_rig.blend> <cikti klasoru> [--seritsiz]
# Girdi: kodla-rig/ornek_govde.py ciktisi ('Iskelet', 'Govde_LOD0', 'Govde_LOD1', AyakTut/ElTut IK). Kaynak dosyaya yazmaz.
import bpy, sys, os, json; sys.dont_write_bytecode = True; sys.path[:0] = [(__import__('os').environ.get('KODLA_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/kodla-rig/scripts', os.path.dirname(os.path.abspath(__file__))]
from anim import *; import klipler as KL
a_ = sys.argv[sys.argv.index('--') + 1:]; C = os.path.abspath(a_[1]); os.makedirs(C, exist_ok=True); bpy.ops.wm.open_mainfile(filepath=os.path.abspath(a_[0]), load_ui=False)
[bpy.data.actions.remove(a) for a in list(bpy.data.actions)]; [bpy.data.objects.remove(bpy.data.objects[n]) for n in ('Form', 'k') if n in bpy.data.objects]; bpy.context.view_layer.update()      # silinen nesne view_layer'da None kalir
arm, o, o1 = (bpy.data.objects[n] for n in ('Iskelet', 'Govde_LOD0', 'Govde_LOD1')); R = Karakter(arm, o); S = []; E = {}
def klip(ad, T, kok=False, denge=()): act = R.pisir(ad, T, kok=kok); S.extend('%s: %s' % (ad, x) for x in denetle(R, act, T, kok=kok, denge=denge)[1]); E[ad] = (act, T); return act
klip('Idle_Loop', KL.bekleme(), denge=(0, 60)); W, K = KL.yuruyus(), KL.kosu(); klip('Walk_Loop', W); klip('Run_Loop', K); klip('Walk_RM_Loop', W, True); klip('Run_RM_Loop', K, True)          # RM: Root kemigi ilerler
Z = KL.ziplama(); klip('Jump', Z, True, denge=(0, Z.N)); klip('Punch_R', KL.yumruk(R), denge=(0, 40)); klip('CrouchWalk_Loop', KL.comel(R)); klip('HitReact', KL.darbe(R), denge=(0, 14, 38)); [klip(n, f(R), True, denge=(0, 36)) for n, f in (('Dodge_L', KL.kacin), ('Dodge_R', KL.kacin_sag), ('Dodge_B', KL.kacin_geri))]; klip('Death_Back', KL.olum_geri(R)); klip('Death_Front', KL.olum_one(R)); O = KL.ziplama_oyun(R)
for ad, (act, T) in O.items():
    E[ad] = (act, T)
    if T.dongu: S.extend('%s: %s' % (ad, x) for x in denetle(R, act, T)[1])
def poz(act, t): ata(arm, act); bpy.context.scene.frame_set(t); return np.array([b.matrix.translation[:] for b in arm.pose.bones])
ek = max(np.linalg.norm(poz(O['Jump_Start'][0], int(O['Jump_Start'][0].frame_end)) - poz(O['Jump_Air_Loop'][0], 0), axis=1).max(), np.linalg.norm(poz(O['Jump_Air_Loop'][0], 0) - poz(O['Jump_Land'][0], 0), axis=1).max()); print('ziplama ek yerleri en cok %.3f mm' % (1000 * ek)); S += ['ziplama klipleri ek yerinde tutmuyor'] if ek > .001 else []
gd = lambda n, t: (lambda p: p - p[[b.name for b in arm.pose.bones].index('Root')])(poz(E[n][0], t)); gk = max(np.linalg.norm(gd(n, t) - gd('Punch_R', 0), axis=1).max() for n in ('HitReact', 'Dodge_L', 'Dodge_R', 'Dodge_B', 'Death_Back', 'Death_Front') for t in ((0,) if 'Death' in n else (0, E[n][1].N))); print('guard ek yeri en cok %.2f mm' % (1000 * gk)); S += ['dovus klipleri ortak guardda bulusmuyor %.1f mm' % (1000 * gk)] if gk > .001 else []
SE = {'Idle_Loop': (range(0, 120, 15), {}), 'Walk_Loop': (range(0, 30, 4), {}), 'Run_Loop': ([0, 2, 5, 7, 10, 12, 15, 17], {}), 'Jump': ([0, 5, 9, 12, 14, 18, 23, 28, 31, 34, 37, 46], dict(gen=2.7, z=1.12, izle=False)), 'Punch_R': ([0, 5, 10, 12, 13, 14, 16, 20, 26, 34], dict(yonler=('yan_sag', 'on'), yol=['Hand.R'], gen=2.3)),
      'CrouchWalk_Loop': (range(0, 32, 4), dict(yonler=('yan', 'on', 'capraz'), gen=1.9, z=.75)), 'HitReact': ([0, 1, 2, 3, 5, 7, 10, 13, 17, 22, 27, 32], dict(yonler=('yan_sag', 'on', 'ust'))), **{n: ([0, 4, 8, 10, 12, 16, 20, 36], dict(yonler=(y,), px=300, gen=3.4, z=.9, izle=False)) for n, y in (('Dodge_L', 'on'), ('Dodge_R', 'on'), ('Dodge_B', 'yan'))},
      'Death_Back': ([0, 3, 6, 10, 14, 18, 21, 24, 27, 30, 34, 60], dict(yonler=('yan', 'ust'), gen=2.5, z=.7, izle='Hips')), 'Death_Front': ([0, 4, 8, 12, 16, 22, 27, 31, 35, 38, 42, 70], dict(yonler=('yan', 'ust'), gen=2.5, z=.7, izle='Hips'))}
if '--seritsiz' not in a_: [serit(R, E[n][0], k, os.path.join(C, 'serit_%s.png' % n), **{'px': 240, **kw}) for n, (k, kw) in SE.items()]
G = [x[0] for x in E.values()]; bilgi = {n: x[1] for n, x in E.items()}; fbx_klipler(os.path.join(C, 'Govde_Klipler.fbx'), arm, [o, o1], G, bilgi)
bpy.context.scene.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(C, 'klipler.blend'), copy=True)
sc = bpy.context.scene; [setattr(t, 'mute', True) for t in arm.animation_data.nla_tracks]; J = []                                       # Unity karsilastirmasi: klip basina birkac karede her noktanin yeri (rig.py unity_kontrol ile ayni duzen)
for a in G: ata(arm, a); n = int(a.frame_end); k = sorted({0, n // 3, 2 * n // 3, n}); J.append(dict(ad=a.name, kare=k, kok=[round(float(c), 5) for t in k for c in (sc.frame_set(t), arm.pose.bones['Root'].matrix.translation)[1]], P=[(sc.frame_set(t), [round(float(x), 4) for x in K1.al(o).ravel()])[1] for t in k]))
json.dump(dict(fbx='Govde_Klipler.fbx', ag=o.name, fps=30, klipler=J), open(os.path.join(C, 'klip_kontrol.json'), 'w'))
S += fbx_denetle(os.path.join(C, 'Govde_Klipler.fbx'), arm, o, G)[1]; print('TOPLAM', 'SORUN YOK' if not S else '%d sorun:\n  %s' % (len(S), '\n  '.join(S)))
