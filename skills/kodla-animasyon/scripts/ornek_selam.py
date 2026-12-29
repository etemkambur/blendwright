"""El sallama (sag el, gevsek, dongu): 72 kare, 24 karelik 3 salinim, klipler.bekleme ustunde. Serit, FBX (butun LOD'lar), .blend, geri okuma.
Mekanik gorunur: salinimlar birbirinin aynidir, giris hareketi yoktur. Unity'de denenmedi.
Hello wave (right hand, relaxed, loop): 72 frames, 3 swings of 24, on top of klipler.bekleme (idle). Strip, FBX (every LOD), .blend, read-back.
It looks mechanical: the swings are identical and there is no lead-in. Not tried in Unity.

blender -b --factory-startup --python-exit-code 1 -P ornek_selam.py -- <govde_rig.blend> <cikti klasoru / output folder>
Sayilarin anlami / what the numbers mean: references/kanallar.md (TR: references/tr/kanallar.md)."""
import bpy, sys, os; sys.dont_write_bytecode = True
SKILL = (os.environ.get('KODLA_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2])); sys.path[:0] = [SKILL + '/kodla-rig/scripts', SKILL + '/kodla-animasyon/scripts']
from anim import *; import klipler as KL
a_ = sys.argv[sys.argv.index('--') + 1:]; C = os.path.abspath(a_[1]); os.makedirs(C, exist_ok=True); bpy.ops.wm.open_mainfile(filepath=os.path.abspath(a_[0]), load_ui=False)
[bpy.data.actions.remove(a) for a in list(bpy.data.actions)]; bpy.context.view_layer.update(); R = Karakter(bpy.data.objects['Iskelet'], bpy.data.objects['Govde_LOD0'])
LOD = sorted((x for x in bpy.data.objects if x.type == 'MESH' and any(m.type == 'ARMATURE' and m.object == R.arm for m in x.modifiers)), key=lambda x: (x != R.o, x.name))      # LOD0 basta / first

AD, N, P, KARELER = 'Wave_Hello_Loop', 72, 24, (0, 4, 8, 12, 16, 20, 24, 48)          # P: bir salinim / one swing
def klip():
    T = KL.bekleme(N)                                                          # gevsek bekleme / relaxed idle
    T.koy('gyat', {14: 1.0, 50: 2.0}).koy('byaw', {25: -5, 60: -7}).koy('byat', {10: -3, 46: -4})
    # dirsek sabit, yalniz on kol sallanir / the elbow stays put, only the forearm swings
    p = T.kare(0); R.uzanma, R.eluzan = {}, {}; _, Y, _, _ = R.kur(p); o = Y['UpperArm.R'] / R.s; omuz = Vector((-o.x, -o.y, o.z))      # (disa, ileri, yukari) / (out, forward, up)
    ust, on = (b / R.s for b in R.boy['.R']); d = Vector((.80, .22, -.52)).normalized(); E = omuz + d * ust; K = {}
    for t in range(0, N, 2):
        a = math.radians(14 + 22 * math.cos(2 * math.pi * t / P))                # + = bastan uzaga / away from the head
        K[t] = gogse(R, p, 'R', tuple(E + Vector((math.sin(a), .30, math.cos(a))).normalized() * on))
    el(T, 'R', K)
    T.koy('el', 1, yan='R').koy('dunya', 0, yan='R').koy('dyon', math.degrees(math.atan2(d.x, -d.z)), yan='R').koy('dile', d.y / math.hypot(d.x, d.z), yan='R')
    # avuc karsiya: parmak kemiginin durustaki +Z'si avuc normalidir / the rest +Z of a finger bone is the palm normal
    n = R.R0['Hand.R'].transposed() @ R.R0['Index1.R'].col[2]; A = []
    for bur in range(-180, 181, 5):
        T.koy('bur', bur, yan='R'); R.uzanma, R.eluzan = {}, {}; A.append((-(R.kur(T.kare(P // 4))[0]['Hand.R'] @ n).y, -abs(bur), bur))
    ileri, _, bur = max(A); T.koy('bur', bur, yan='R'); print('avuc: bur %d, ileri bakma %.2f' % (bur, ileri))
    T.koy('bilek', {t: 6 if t % P == 0 else -6 for t in range(0, N, P // 2)}, yan='R', gec=3).koy('yumruk', {t: .06 if t % P == 0 else .14 for t in range(0, N, P // 2)}, yan='R', gec=4)
    T.koy('omuz_z', {0: 8, 36: 10}, yan='R').koy('omuz', 2, yan='R'); return T

T = klip(); act = R.pisir(AD, T); S = denetle(R, act, T)[1]
serit(R, act, KARELER, os.path.join(C, AD + '.png'), yonler=('on', 'capraz', 'yan_sag'), px=360, gen=2.15, z=.95, yol=['Hand.R'])
fbx_klipler(os.path.join(C, AD + '.fbx'), R.arm, LOD, [act], {AD: T})
# .blend: serit yardimcilari silinir, klip iskelete bagli kalir / strip helpers removed, the clip stays linked
[bpy.data.objects.remove(bpy.data.objects[n]) for n in ('Zemin', 'AnimKam') if n in bpy.data.objects]
for x in bpy.data.objects: x.hide_render = False
[setattr(t, 'mute', True) for t in R.arm.animation_data.nla_tracks]; ata(R.arm, act); bpy.context.scene.frame_set(0)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(C, AD + '.blend'), copy=True)
S += fbx_denetle(os.path.join(C, AD + '.fbx'), R.arm, R.o, [act], ek=tuple(LOD[1:]))[1]; print('TOPLAM', S or 'SORUN YOK')
