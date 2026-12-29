# Kucuk yaratik: govde + kol. Formunu kendi kurar; yeni ise bu dosyanin yapisini kopyalayarak basla.
# blender -b -t 8 --factory-startup -P ornek_basit.py -- <cikti klasoru>
import bpy, sys, os, math, time, numpy as np; from mathutils import Matrix
sys.dont_write_bytecode = True; sys.path.insert(0, (__import__('os').environ.get('KODLA_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/kodla-retopoloji/scripts'); C = os.path.abspath(sys.argv[sys.argv.index('--') + 1]); os.makedirs(C, exist_ok=True)
from retopo import *; from uv import *; from pisir import *; from goruntu import Goruntu
bpy.ops.wm.read_factory_settings(use_empty=True)
# ---- yogun form
bm = bmesh.new()
# gercek form icin 6-18. satirlar yerine: form = yukle(r'...\sculpt.blend', 'NesneAdi')
def top(x, y, z, r): bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=r, matrix=Matrix.Translation((x, y, z)))
T0 = time.time(); OMUZ, UC = V3(.15, 0, .64), V3(.58, -.06, .42)
top(0, 0, .30, .30); top(0, .01, .55, .26); top(0, 0, .76, .19)
for s in (1, -1):
    a, b = Vector(OMUZ * (s, 1, 1)), Vector(UC * (s, 1, 1)); top(*a, .092); top(*b, .07)
    bmesh.ops.create_cone(bm, segments=32, radius1=.092, radius2=.07, depth=(b - a).length, cap_ends=True, matrix=Matrix.Translation((a + b) / 2) @ (b - a).to_track_quat('Z', 'Y').to_matrix().to_4x4())
me = bpy.data.meshes.new('Form'); bm.to_mesh(me); bm.free(); form = bpy.data.objects.new('Form', me); bpy.context.scene.collection.objects.link(form)
r = form.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = .01; s = form.modifiers.new('s', 'SMOOTH'); s.iterations = 40; s.factor = .5
bpy.context.view_layer.update(); form.data = bpy.data.meshes.new_from_object(form.evaluated_get(bpy.context.evaluated_depsgraph_get())); form.modifiers.clear(); print('form', len(form.data.polygons), 'yuz, %.1f sn' % (time.time() - T0), flush=True)
n = len(form.data.vertices); P, N = np.empty(n * 3), np.empty(n * 3); form.data.vertices.foreach_get('co', P); form.data.vertices.foreach_get('normal', N); P, N = P.reshape(-1, 3), N.reshape(-1, 3)      # normali once topluca oku: tek tek v.co yazmak her adimda butun normalleri yeniden hesaplatir
P += N * (.006 * np.maximum(0, np.sin(abs(P[:, 0]) * 60) * np.sin(P[:, 1] * 60) * np.sin(P[:, 2] * 60)) ** .5)[:, None]; form.data.vertices.foreach_set('co', P.ravel()); form.data.update()      # yalniz dokuya gidecek ince ayrinti
# ---- kafes
F = Form(form); K = Kafes(); zt, zd = F.isin((0, 0, 2), (0, 0, -1))[0][2], F.isin((0, 0, -2), (0, 0, 1))[0][2]; Z = V3(0, 0, 1)
kol = bir(UC - OMUZ); zk = .58                                                           # kol koku: 3..5 sutun, 3 sira -> 8 kenarli delik
KA = 0                                                                                   # koltuk alti: kol ile govde arasindaki boslugun EN YUKSEK noktasi
for x in np.arange(.22, .40, .005):
    h = F.isin((x, 0, .9), -Z); h = h and F.isin((x, 0, h[0][2] - .005), -Z); g = h and F.isin((x, 0, h[0][2] - .002), -Z)
    if h and (g is None or h[0][2] - g[0][2] > .015): KA = max(KA, h[0][2])
print('koltuk alti z', round(KA, 3))                                                    # deligin alt kenari bunun biraz ALTINDA, govde ustunde durur: tam ustunde nokta kola yapisip kopru kurar, yukarida kirisik cikar
ZL = [zd + .05, zd + .13, .25, .35, KA - .06, zk, .72, zt - .12, zt - .04]; R = [[K.n('g%d_%d' % (j, i), p) for i, p in enumerate(yarim_halka(F, z))] for j, z in enumerate(ZL)]; k = ZL.index(zk)
for j in range(len(R) - 1):
    for i in range(8):
        if not (k - 1 <= j < k + 1 and i in (3, 4)): K.yuz(R[j][i], R[j][i + 1], R[j + 1][i + 1], R[j + 1][i])
kok = [R[k - 1][3], R[k - 1][4], R[k - 1][5], R[k][5], R[k + 1][5], R[k + 1][4], R[k + 1][3], R[k][3]]
kol_h = K.boru(kok, [halka(F, OMUZ + t * (UC - OMUZ), kol, Z, 8) for t in (.42, .58, .74, .90, 1.05)], 'kol', hizala=True)
K.kapak(kol_h[-1], F, 'kol_uc', kol); ust = K.yarim_kapak(R[-1], F, 'tepe', Z); alt = K.yarim_kapak(R[0], F, 'dip', -Z)
# ---- dikis: govde yandan on/arka ikiye; kol kokten ve alt cizgiden
K.dik(*[a[2] for a in alt], *[r[4] for r in R[1:k]]); K.dik(*[r[4] for r in R[k + 1:]], *[a[2] for a in ust[-2::-1]]); K.dik(*kok, kok[0]); K.dik(*[h[1] for h in kol_h])
# ---- surumler, UV, bake
lod1 = K.nesne('Yaratik_LOD1'); lod0 = bol(lod1, 'Yaratik_LOD0'); surumler(lod0, lod1, F, kirisik=lambda p: .2 < p[0] < .36 and p[2] < .56); S = denetle(lod0, F, sinir=12) + denetle(lod1, F, sinir=.03 * F.boy * 1000)      # 480 ucgenlik uzak surum: %3 sapma normal
ac(lod0, cozunurluk=1024); S += uv_denetle(lod0, 1024, resim=os.path.join(C, 'uv.png')); uv_tasi(lod0, lod1); S += uv_denetle(lod1, 1024)
tel0 = lod0.copy(); tel0.data = lod0.data.copy()                                          # ucgenlenmeden once tel goruntusu icin kopya
tel1 = lod1.copy(); tel1.data = lod1.data.copy(); S += hepsi(lod0, form, C, 'Yaratik', 1024, uzak=lod1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(C, 'yaratik.blend'), copy=True)
G = Goruntu(C, form); G.kadraj['koltuk'] = ((.6, -1, -.5), OMUZ - V3(0, 0, .08), .45); G.tel(tel0, 'tel_lod0'); G.tel(tel1, 'tel_lod1', 'on', 'arka', 'koltuk'); G.kiyas(form, lod0, 'Yaratik', 'kiyas', 'on', 'koltuk')
print('TOPLAM', 'SORUN YOK' if not S else '%d sorun, yukarida' % len(S))
