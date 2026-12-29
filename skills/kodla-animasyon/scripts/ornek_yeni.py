"""Yeni klip sablonu: tek klip, denetim, serit, FBX (butun LOD'lar), .blend, geri okuma (~20 sn). BU DOSYAYI kopyala; klip() ve KARELER'i degistir.
New clip template: one clip, check, strip, FBX (every LOD), .blend, read-back (~20 s). COPY THIS FILE and change klip() and KARELER (frames in the strip).

blender -b --factory-startup --python-exit-code 1 -P ornek_yeni.py -- <govde_rig.blend> <cikti klasoru / output folder>
Girdideki hareketler silinir; kaynak dosyaya yazilmaz. / Actions in the input are dropped; the source file is not written."""
import bpy, sys, os; sys.dont_write_bytecode = True
SKILL = (os.environ.get('KODLA_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2])); sys.path[:0] = [SKILL + '/kodla-rig/scripts', SKILL + '/kodla-animasyon/scripts']
from anim import *; import klipler as KL
a_ = sys.argv[sys.argv.index('--') + 1:]; C = os.path.abspath(a_[1]); os.makedirs(C, exist_ok=True); bpy.ops.wm.open_mainfile(filepath=os.path.abspath(a_[0]), load_ui=False)
[bpy.data.actions.remove(a) for a in list(bpy.data.actions)]; bpy.context.view_layer.update(); R = Karakter(bpy.data.objects['Iskelet'], bpy.data.objects['Govde_LOD0'])
LOD = sorted((x for x in bpy.data.objects if x.type == 'MESH' and any(m.type == 'ARMATURE' and m.object == R.arm for m in x.modifiers)), key=lambda x: (x != R.o, x.name))      # LOD0 basta / first

AD, KARELER = 'Guard_Loop', (0, 15, 30, 45)
def klip():
    """Ornek: dovus durusunda nefes. En yakin klibi klipler.py'den al, tabloyu degistir.
    Example: breathing in the fight stance. Take the closest clip from klipler.py and change the table."""
    _, p, _ = KL.guard(R, 60); T = Tablo(60, True); T.basan = {'L': [(0, 60)], 'R': [(0, 60)]}
    for a, v in p.items():
        if not a.startswith('kok'): T.koy(a.split('.')[0], v, yan=a[-1] if '.' in a else None)
    T.koy('kz', {0: p['kz'], 30: p['kz'] - .012}).koy('gegim', {4: p['gegim'], 34: p['gegim'] + 1.5}); return T

T = klip(); act = R.pisir(AD, T); S = denetle(R, act, T)[1]; serit(R, act, KARELER, os.path.join(C, AD + '.png'), yonler=('yan_sag', 'on'), px=300)
fbx_klipler(os.path.join(C, AD + '.fbx'), R.arm, LOD, [act], {AD: T})
# .blend: serit yardimcilari silinir, klip iskelete bagli kalir / strip helpers removed, the clip stays linked
[bpy.data.objects.remove(bpy.data.objects[n]) for n in ('Zemin', 'AnimKam') if n in bpy.data.objects]
for x in bpy.data.objects: x.hide_render = False
[setattr(t, 'mute', True) for t in R.arm.animation_data.nla_tracks]; ata(R.arm, act); bpy.context.scene.frame_set(0)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(C, AD + '.blend'), copy=True)
S += fbx_denetle(os.path.join(C, AD + '.fbx'), R.arm, R.o, [act], ek=tuple(LOD[1:]))[1]; print('TOPLAM', S or 'SORUN YOK')
