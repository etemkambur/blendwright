# Iki elle tufek: nisan dongusu, tek atis, sarjor, nisanli yuruyus. Denetim, serit, tek FBX (Silah ve Sarjor kemikleriyle), geri okuma.
# blender -b --factory-startup --python-exit-code 1 -P ornek_silah.py -- <govde_rig.blend> <cikti klasoru> [--seritsiz]
# Kendi silahin icin: agi Silah uzayina getir (kabza ortasi 0, namlu -y, yukari +z, metre), sarjoru ayri ag yap, Silah(...) sayilarini modelden olc.
import bpy, sys, os; sys.dont_write_bytecode = True; sys.path[:0] = [(__import__('os').environ.get('BLENDWRIGHT_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/rig/scripts', os.path.dirname(os.path.abspath(__file__))]
from anim import *; import silah as SL
a_ = sys.argv[sys.argv.index('--') + 1:]; C = os.path.abspath(a_[1]); os.makedirs(C, exist_ok=True); bpy.ops.wm.open_mainfile(filepath=os.path.abspath(a_[0]), load_ui=False)
[bpy.data.actions.remove(a) for a in list(bpy.data.actions)]; [bpy.data.objects.remove(bpy.data.objects[n]) for n in ('Form', 'k') if n in bpy.data.objects]; bpy.context.view_layer.update()
arm, o = bpy.data.objects['Iskelet'], bpy.data.objects['Govde_LOD0']; R = Karakter(arm, o); S_ = SL.Silah(); ag = S_.ekle(R, S_.kukla()); R = Karakter(arm, o); R.silah = S_      # kemik eklenince Karakter yeniden kurulur
S, E = [], {}
for ad, f in (('Rifle_Aim_Loop', SL.nisan), ('Rifle_Fire', SL.ates), ('Rifle_Reload', SL.sarjor), ('Rifle_Walk_Loop', SL.nisanli_yuru)):
    T = f(R); act = R.pisir(ad, T); S += ['%s: %s' % (ad, x) for x in denetle(R, act, T)[1] + SL.silah_denetle(R, act, T, ag)[1]]; E[ad] = (act, T)
def poz(ad, t): ata(arm, E[ad][0]); bpy.context.scene.frame_set(t); return np.array([b.matrix.translation[:] for b in arm.pose.bones])
ek = max(np.linalg.norm(poz(n, t) - poz('Rifle_Aim_Loop', 0), axis=1).max() for n in ('Rifle_Fire', 'Rifle_Reload') for t in (0, E[n][1].N)); print('nisan ek yeri en cok %.2f mm' % (1000 * ek)); S += ['silah klipleri nisanda bulusmuyor %.1f mm' % (1000 * ek)] if ek > .001 else []
Y = dict(yonler=((-.9, -.75, .15), (.9, -.8, .15), 'ust'), gen=1.45, z=1.12, px=240, ek=ag); SE = {'Rifle_Aim_Loop': ([0, 22, 45, 67], Y), 'Rifle_Fire': ([0, 1, 2, 3, 6, 10, 14], Y), 'Rifle_Reload': ([0, 6, 13, 17, 21, 28, 35, 41, 44, 45, 52, 58, 66], Y), 'Rifle_Walk_Loop': (range(0, 30, 4), {**Y, 'yonler': ('yan_sag', (.8, -.9, .15)), 'gen': 2.05, 'z': .9})}
if '--seritsiz' not in a_: [serit(R, E[n][0], k, os.path.join(C, 'serit_%s.png' % n), **kw) for n, (k, kw) in SE.items()]
G = [x[0] for x in E.values()]; fbx_klipler(os.path.join(C, 'Silahli_Klipler.fbx'), arm, [o, *ag], G, {n: x[1] for n, x in E.items()}); bpy.context.scene.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(C, 'silahli_klipler.blend'), copy=True)
S += fbx_denetle(os.path.join(C, 'Silahli_Klipler.fbx'), arm, o, G, ek=ag)[1]; print('TOPLAM', 'SORUN YOK' if not S else '%d sorun:\n  %s' % (len(S), '\n  '.join(S)))
