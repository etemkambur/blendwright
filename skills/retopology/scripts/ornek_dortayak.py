# Dort ayakli (stilize kopek): yatay govde, dort bacak, kulak, orta duzlemde kuyruk. Formunu kendi kurar.
# blender -b -t 8 --factory-startup --python-exit-code 1 -P ornek_dortayak.py -- <cikti klasoru> [--yalniz-ag]
import bpy, sys, os, math, numpy as np; from mathutils import Matrix
sys.dont_write_bytecode = True; sys.path.insert(0, (__import__('os').environ.get('BLENDWRIGHT_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/retopology/scripts'); arg = sys.argv[sys.argv.index('--') + 1:]; C = os.path.abspath(arg[0]); os.makedirs(C, exist_ok=True)
from retopo import *; from uv import *; from pisir import *; from goruntu import Goruntu
bpy.ops.wm.read_factory_settings(use_empty=True); OX, OY, OZ = V3(1, 0, 0), V3(0, 1, 0), V3(0, 0, 1)
# ---- eklemler (kendi formunda olc). Burun -Y'de, m
J = dict(on=[(.10, -.19, .45), (.105, -.15, .33), (.105, -.19, .14), (.105, -.215, .045)],      # omuz, dirsek, bilek, pati
         ar=[(.10, .24, .45), (.12, .17, .30), (.11, .28, .17), (.11, .255, .045)],             # kalca, diz, topuk, pati
         kulak=[(.065, -.45, .84), (.085, -.445, .90), (.10, -.44, .96)], kuyruk=[(0, .355, .54), (0, .46, .57), (0, .55, .65), (0, .60, .74)]); J = {k: [V3(p) for p in v] for k, v in J.items()}
# ---- yogun form
bm = bmesh.new()
def zincir(N, r):                                                                        # eklemlerde kure, arada kesik koni
    for s in ((1, -1) if N[-1][0] else (1,)):
        P = [Vector((p[0] * s, p[1], p[2])) for p in N]
        for p, q in zip(P, r): bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=q, matrix=Matrix.Translation(p))
        for a, b, ra, rb in zip(P, P[1:], r, r[1:]): bmesh.ops.create_cone(bm, segments=32, radius1=ra, radius2=rb, depth=(b - a).length, cap_ends=True, matrix=Matrix.Translation((a + b) / 2) @ (b - a).to_track_quat('Z', 'Y').to_matrix().to_4x4())
ara_ = lambda a, b, t: np.asarray(a, float) + t * (np.asarray(b, float) - np.asarray(a, float))
zincir([(0, -.18, .47), (0, .05, .49), (0, .25, .49)], (.15, .12, .13)); zincir([(0, -.27, .54), (0, -.41, .71)], (.11, .088)); zincir([(0, -.46, .77), (0, -.475, .765)], (.108, .10)); zincir([(0, -.54, .745), (0, -.63, .73)], (.065, .048))
zincir(J['on'], (.078, .052, .037, .046)); zincir(J['ar'], (.092, .058, .035, .046)); zincir(J['kulak'], (.036, .034, .016)); zincir(J['kuyruk'], (.042, .036, .028, .018))
me = bpy.data.meshes.new('Kopek'); bm.to_mesh(me); bm.free(); form = bpy.data.objects.new('Kopek', me); bpy.context.scene.collection.objects.link(form)
r = form.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = .006; s = form.modifiers.new('s', 'SMOOTH'); s.iterations = 25; s.factor = .5
bpy.context.view_layer.update(); form.data = bpy.data.meshes.new_from_object(form.evaluated_get(bpy.context.evaluated_depsgraph_get())); form.modifiers.clear(); print('form', len(form.data.polygons), 'yuz', flush=True)
n = len(form.data.vertices); P, N = np.empty(n * 3), np.empty(n * 3); form.data.vertices.foreach_get('co', P); form.data.vertices.foreach_get('normal', N); P, N = P.reshape(-1, 3), N.reshape(-1, 3)      # normali once topluca oku: tek tek v.co yazmak her adimda butun normalleri yeniden hesaplatir
P += N * (.004 * np.maximum(0, np.sin(abs(P[:, 0]) * 90) * np.sin(P[:, 1] * 90) * np.sin(P[:, 2] * 90)) ** .5)[:, None]; form.data.vertices.foreach_set('co', P.ravel()); form.data.update()      # yalniz dokuya gidecek ince ayrinti
# ---- govde: burundan kuyruga dik kesitler (y, z, egim); nokta 0 sirt .. 8 karin. Boyunda kesit boyna dik yatar
F = Form(form); K = Kafes()
HAT = [(-.645, .73, 0), (-.595, .737, 0), (-.54, .75, 0), (-.495, .77, -.1), (-.46, .77, -.3), (-.43, .755, -.6), (-.395, .70, -1.1), (-.345, .63, -1.), (-.30, .56, -.6),
       (-.265, .50, -.15), (-.185, .48, 0), (-.09, .48, 0), (-.035, .485, 0), (.035, .49, 0), (.095, .49, 0), (.155, .49, 0), (.24, .49, 0), (.315, .49, 0), (.345, .50, 0)]
KU, BO, ON, AR = 4, 6, 10, 16                                                            # kulak, boyun dikisi, on bacak, arka bacak halkasi
R = [[K.n('g%d_%d' % (j, i), p) for i, p in enumerate(orta_halka(F, (0, y, z), (0, 1, e), OZ))] for j, (y, z, e) in enumerate(HAT)]
d_ku, d_on, d_ar = K.govde(R, [(KU, 1), (ON, 5), (AR, 5)]); K.yarim_kapak(R[0], F, 'burun', -OY)
# ---- uzuvlar
def eklem(N, e=.028):                                                                    # her eklemde 3 halka, arada 1
    M = []
    for a, b, c in zip(N, N[1:], N[2:]): M += [ara_(a, b, .5), b + e * bir(a - b), b, b + e * bir(c - b)]
    return M + [ara_(N[-2], N[-1], .5), N[-1]]
def uzuv(kok, kokH, M, bas, on, uc):
    K.otur_halka(kok, kokH); T = [bir(M[min(i + 1, len(M) - 1)] - M[max(i - 1, 0)]) for i in range(len(M))]
    B = K.boru(kok, [halka(F, m, t, bas, 8, tavan=1.6) for m, t in zip(M, T)], on, hizala=True); K.kapak(B[-1], F, on + '_uc', uc); K.dik(*kok, kok[0]); return B
def bacak_kok(y, zs):                                                                    # egik kesit: karinla bacagin ic kivrimindan disaridaki omuz/kalcaya
    son = [F.isin((0, y, -.1), OZ)[0]]
    for x in np.arange(.002, .2, .003):                                                  # karnin altinda disa yuru; bacaga carpinca yukseklik duser, dur
        q = F.isin((x, y, -.1), OZ)
        if q is None or q[0][2] < son[-1][2] - .04: break
        son.append(q[0])
    ic = son[-12]                                                                        # kivrimdan ~3 cm iceride, karnin ustunde dur (tam kivrimda kirisik cikti)
    dis = F.isin((.6, y, zs), -OX)[0]; c = (ic + dis) / 2; print('bacak koku: ic', np.round(ic, 3), 'dis', np.round(dis, 3)); return halka(F, c, np.cross(OY, dis - ic), ic - c, 8, tavan=1.35)
for k, d, ad, zs in ((ON, d_on, 'on', .47), (AR, d_ar, 'ar', .48)):
    B = uzuv(d, bacak_kok(HAT[k][0], zs), eklem(J[ad]) + [J[ad][-1] - .03 * OZ], -OY, ad, -OZ); ic = min(range(8), key=lambda i: K.p(B[4][i])[0]); K.dik(*[h[ic] for h in B]); K.dik(R[k][7], R[k][8])      # ic yuz cizgisi; delikten karin dikisine
q = J['kulak']; B = uzuv(d_ku, halka(F, q[0], q[1] - q[0], -OY, 8, tavan=1.35), [ara_(q[0], q[1], .6), q[1], ara_(q[1], q[2], .7), q[2] + .005 * bir(q[2] - q[1])], -OY, 'kulak', q[2] - q[1]); K.dik(*[h[4] for h in B]); K.dik(d_ku[5], R[BO][2])
G = K.yarim_kapak(R[-1], F, 'kic', OY); q = J['kuyruk']; q = [q[0], ara_(q[0], q[1], .5), q[1], ara_(q[1], q[2], .5), q[2], ara_(q[2], q[3], .5), q[3], q[3] + .01 * bir(q[3] - q[2])]       # uca yakin kucuk halka: olmazsa uzak surumde uc sivri kalir
KY = K.orta_uzuv(G, [orta_halka(F, m, q[min(i + 1, 7)] - q[max(i - 1, 0)], OZ, 4) for i, m in enumerate(q)], 'kuyruk', F, q[-1] - q[-2])
# ---- dikis: cene ve karin orta cizgisi, boyun halkasi, uzuv kokleri, kuyruk alti
K.dik(*[r[8] for r in R], G[0][3]); K.dik(*[h[4] for h in KY]); K.dik(*KY[0]); K.dik(*R[BO])
# ---- surumler, UV, bake
lod1 = K.nesne('Kopek_LOD1'); lod0 = bol(lod1, 'Kopek_LOD0'); surumler(lod0, lod1, F, kirisik=lambda p: p[0] < .14 and .28 < p[2] < .46); S = denetle(lod0, F, sinir=12) + denetle(lod1, F, sinir=.03 * F.boy * 1000)
G_ = Goruntu(C, form); G_.kadraj.update(kasik=((.5, -.7, -.6), V3(.06, .2, .40), .4), kafa=((1, -.8, .5), V3(0, -.48, .78), .45), kuyruk=((.8, 1, .4), V3(0, .40, .56), .4))
tel0 = lod0.copy(); tel0.data = lod0.data.copy(); tel1 = lod1.copy(); tel1.data = lod1.data.copy()
if '--yalniz-ag' in arg: G_.tel(tel0, 'tel0', 'yan', 'on', 'arka', 'kasik', 'kafa', 'kuyruk'); G_.tel(tel1, 'tel1', 'yan', 'on', 'kasik'); sys.stdout.flush(); os._exit(0)
ac(lod0); S += uv_denetle(lod0, resim=os.path.join(C, 'uv.png')); uv_tasi(lod0, lod1); S += uv_denetle(lod1); S += hepsi(lod0, form, C, 'Kopek', 2048, uzak=lod1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(C, 'kopek.blend'), copy=True)
G_.tel(tel0, 'tel0', 'yan', 'on', 'arka', 'kasik', 'kafa', 'kuyruk'); G_.tel(tel1, 'tel1', 'yan', 'on', 'kasik'); G_.kiyas(form, lod0, 'Kopek', 'kiyas', 'yan', 'kasik', 'kafa'); print('TOPLAM', 'SORUN YOK' if not S else '%d sorun, yukarida' % len(S))
