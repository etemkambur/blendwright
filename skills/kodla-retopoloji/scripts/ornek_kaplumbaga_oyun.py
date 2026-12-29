"""Deniz kaplumbagasinin oyun agi: yassi yuzgec + kabuk kenari halkasi + taban rengi bake'i + ayri goz + FBX.
Girdi: kodla-sculpt/scripts/ornek_kaplumbaga.py'nin yazdigi kaplumbaga.blend.
blender -b -t 8 --factory-startup --python-exit-code 1 -P ornek_kaplumbaga_oyun.py -- <kaplumbaga.blend> <cikti klasoru> [--yalniz-ag]
EN: game mesh of the sea turtle: flat flippers, a shell rim loop, base-colour bake, separate eyes, FBX. Input: kaplumbaga.blend written by
kodla-sculpt/scripts/ornek_kaplumbaga.py. --yalniz-ag: cage, checks and wire images only.
Cikti / output: kaplumbaga_oyun.blend + .fbx, Kaplumbaga_normal / _ao / _basecolor / _goz .png, tel_lod0, tel_lod1, kiyas, renk .png
Sinir / limits: onaylanmadi, Unity'de denenmedi, iskeletle bukulmedi. TOPLAM 5 sorun yazar: yakin surumde 1 katlanmis dortgen ve formdan 22 mm sapma, uzak surumde on yuzgec kokunde 2 kirisik kenar + 2 ters yuz ve UV olcek farki 2.4.
EN: not approved by a user, not tried in Unity, not bent with a skeleton. It reports 5 problems: near version 1 folded quad and 22 mm deviation; far version 2 creased edges + 2 turned faces at the front flipper root and a UV scale ratio of 2.4.
Halka yerleri ve yuzgec egrileri bu kaplumbagaya ozgu / ring positions and flipper curves belong to this turtle."""
import bpy, bmesh, sys, os, numpy as np
from mathutils import Vector
sys.dont_write_bytecode = True; KOK = os.environ.get('KODLA_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2])
sys.path.insert(0, KOK + '/kodla-sculpt/scripts'); sys.path.insert(0, KOK + '/kodla-retopoloji/scripts')
from heykel import egri                    # egri kodla-sculpt'ta / the curve helper lives in kodla-sculpt
import sahne                               # sahne.Goruntu != goruntu.Goruntu
from retopo import *; from uv import *; from pisir import *; from goruntu import Goruntu
arg = sys.argv[sys.argv.index('--') + 1:]; C = os.path.abspath(arg[1]); os.makedirs(C, exist_ok=True); OY, OZ = V3(0, 1, 0), V3(0, 0, 1)
form = yukle(os.path.abspath(arg[0]), 'kaplumbaga')
GOZ = [float(x) for x in bpy.data.objects['kaplumbaga']['goz']]
F = Form(form); FB = Form(bpy.data.objects['govde_yalin']); K = Kafes()      # FB: yuzgecsiz; halka isinlari yuzgece kacmaz / no flippers, rays stay on the body
# ---- govde: burundan kuyruga yarim halkalar, 0 sirt, 4 en genis nokta (kabuk kenari), 8 karin / torso: 0 back, 4 widest point (shell rim), 8 belly
HAT = [(-.832, .028), (-.80, .035), (-.755, .045), (-.695, .055), (-.625, .052), (-.565, .03), (-.525, .01), (-.485, .012), (-.43, .015), (-.36, .015), (-.29, .015),
       (-.20, .015), (-.08, .015), (.06, .015), (.18, .015), (.27, .012), (.335, .01), (.40, .008), (.455, .0), (.505, -.012), (.56, -.035), (.61, -.042)]   # (y, z merkez / centre)
KF, KR = 9, 16                              # on ve arka yuzgec deliginin halkasi / ring of the front and rear flipper holes
def yarim(y, z):
    D = np.array(orta_halka(FB, (0, y, z), OY, OZ, 64, tavan=9, esit=0))      # tavan=9: yassi kesit kesilmesin / do not clip the wide section
    r = min(max(int(np.argmax(D[:, 0])), 16), 50); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(D, axis=0), axis=1))]
    T = [L[r] * i / 4 if i <= 4 else L[r] + (L[-1] - L[r]) * (i - 4) / 4 for i in range(9)]
    out = [np.array([np.interp(t, L, D[:, c]) for c in range(3)]) for t in T]; out[0][0] = out[8][0] = 0; return out
R = [[K.n('g%d_%d' % (j, i), p) for i, p in enumerate(yarim(y, z))] for j, (y, z) in enumerate(HAT)]
d_on, d_ar = K.govde(R, [(KF, 4), (KR, 4)])
burun = K.yarim_kapak(R[0], F, 'burun', -OY); kuyruk = K.yarim_kapak(R[-1], F, 'kuyruk', OY)
# ---- yuzgecler: sculpt'taki orta cizgi / flippers: the centre lines used in the sculpt
EGRI = dict(on=[(.20, -.355, -.055), (.40, -.385, -.060), (.56, -.345, -.070), (.70, -.235, -.082), (.81, -.075, -.092)],
            arka=[(.17, .335, -.055), (.32, .405, -.066), (.43, .505, -.078), (.50, .615, -.088)])
def yuzgec(kok, ad, oranlar):                # oranlar: halkalarin egri boyundaki yeri / where the rings sit along the curve
    E = egri(EGRI[ad], 400); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(E, axis=0), axis=1))]; H = []
    for f in oranlar:
        i = min(max(int(np.searchsorted(L, f * L[-1])), 3), len(E) - 4); teget = bir(E[i + 3] - E[i - 3])
        H.append(halka(F, E[i], teget, OZ, 8, tavan=3.0, esit=.6))
    B = K.boru(kok, H, ad, hizala=True); G = K.kapak(B[-1], F, ad + '_uc', teget)
    # dikis: kok halkasi + on ve arka kenar (ust / alt ada) / seams: root ring + leading and trailing edge
    K.dik(*kok, kok[0]); c = np.mean([K.p(i) for i in B[1]], 0); i = int(np.argmin(np.linalg.norm(E - c, axis=1)))
    yan = bir(np.cross(E[min(i + 3, 399)] - E[max(i - 3, 0)], OZ)); a = int(np.argmax([(K.p(j) - c) @ yan for j in B[1]])); b = (a + 4) % 8
    for k in (a, b): K.dik(*[h[k] for h in B])
    ring = [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (1, 2), (0, 2), (0, 1)]; A, Z = ring[a], ring[b]      # uc kapaginda iki kenari bagla / join the edges across the cap
    yol = [A, (1, 1), Z] if a % 2 else [A, (1, A[1]), (1, 1), (1, Z[1]), Z]
    K.dik(*[G[p][q] for p, q in yol])
yuzgec(d_on, 'on', [.37, .48, .60, .72, .83, .92])          # .37: kabuk kenarinin hemen disi / just outside the shell rim
yuzgec(d_ar, 'arka', [.46, .62, .78, .90])
# ---- kabuk kenari boyunca dikis: ust tek ada / seam along the shell rim: the top is one island
K.dik(*[r[4] for r in R])
for G in (burun, kuyruk): K.dik(G[2][2], G[1][2], G[0][2])
# ---- surumler / versions
lod1 = K.nesne('Kaplumbaga_LOD1'); lod0 = bol(lod1, 'Kaplumbaga_LOD0')
surumler(lod0, lod1, F, kirisik=lambda p: (p[2] < .03 and p[0] > .12) or p[1] < -.48)
S = denetle(lod0, F, sinir=14) + denetle(lod1, F, sinir=.03 * F.boy * 1000)
tel0 = lod0.copy(); tel0.data = lod0.data.copy(); tel1 = lod1.copy(); tel1.data = lod1.data.copy()
def tel_al():
    G = Goruntu(C, form); G.kadraj.update(kok=((.7, -.4, -.7), V3(.27, -.36, -.05), .45), kafa=((.7, -1, .4), V3(0, -.67, .05), .45))
    G.tel(tel0, 'tel_lod0', 'on', 'yan', 'ust', 'alt', 'kok', 'kafa'); G.tel(tel1, 'tel_lod1', 'ust', 'yan', 'kafa'); return G
if '--yalniz-ag' in arg: tel_al(); print('TOPLAM', 'SORUN YOK' if not S else '%d sorun, yukarida' % len(S)); sys.stdout.flush(); os._exit(0)
# ---- UV + bake (normal, AO, taban rengi / base colour)
ac(lod0); S += uv_denetle(lod0, resim=os.path.join(C, 'uv.png')); uv_tasi(lod0, lod1); S += uv_denetle(lod1)
S += hepsi(lod0, form, C, 'Kaplumbaga', 2048, uzak=lod1, renk='Renk')
M = lod0.data.materials[0]; next(n for n in M.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Roughness'].default_value = .45
govde_kopya = lod0.copy(); govde_kopya.data = lod0.data.copy(); bpy.context.scene.collection.objects.link(govde_kopya)      # kiyas icin gozsuz kopya / copy without eyes for the comparison
# ---- ayri goz: seyrek kure + kendi kucuk dokusu / separate eyes: low sphere + own small texture
EC, BAK, ER = GOZ[:3], GOZ[3:6], GOZ[6]
N = 256; yy, xx = np.mgrid[0:N, 0:N]; u = (xx + .5) / N * 2 - 1; v = (yy + .5) / N * 2 - 1; q = np.arcsin(np.clip(np.hypot(u, v), 0, 1)) / .82
doku = np.tile((.93, .93, .91, 1.), (N, N, 1)); doku[q < 1.05] = (.12, .06, .02, 1); doku[q < .93] = (.50, .29, .07, 1); doku[q < .50] = (.03, .03, .03, 1); doku[np.hypot(u + .20, v - .30) < .13] = (1, 1, 1, 1)
resim = bpy.data.images.new('Kaplumbaga_goz', N, N); resim.pixels.foreach_set(doku.astype(np.float32).ravel()); resim.filepath_raw = os.path.join(C, 'Kaplumbaga_goz.png'); resim.file_format = 'PNG'; resim.save()
gm = bpy.data.materials.new('KaplumbagaGoz')
if not gm.node_tree: gm.use_nodes = True
t = gm.node_tree.nodes.new('ShaderNodeTexImage'); t.image = resim; b = next(n for n in gm.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
gm.node_tree.links.new(t.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .12
def gozler(ad, seg, halka_say):
    L = []
    for s in (1, -1):
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=halka_say, radius=ER * 1.01); uvl = bm.loops.layers.uv.new('UVMap')
        for f in bm.faces:
            f.smooth = True; arkada = f.calc_center_median().z < 0
            for l in f.loops: l[uvl].uv = (.02, .02) if arkada else (.5 + l.vert.co.x / ER / 2.02, .5 + l.vert.co.y / ER / 2.02)      # bakis yonunde duz izdusum / flat projection along the gaze
        m = Vector((BAK[0] * s, BAK[1], BAK[2])).normalized().to_track_quat('Z', 'Y').to_matrix().to_4x4(); m.translation = Vector((EC[0] * s, EC[1], EC[2])); bm.transform(m)
        me = bpy.data.meshes.new(ad); bm.to_mesh(me); bm.free(); me.materials.append(gm); o = bpy.data.objects.new(ad + ('_L' if s > 0 else '_R'), me); bpy.context.scene.collection.objects.link(o); L.append(o)
    return L
def birlestir(ana, ek):                      # bake'ten SONRA: iki malzeme yuvasi / AFTER the bake: two material slots
    for o in bpy.context.view_layer.objects: o.select_set(False)
    for o in ek + [ana]: o.hide_set(False); o.select_set(True)
    bpy.context.view_layer.objects.active = ana; bpy.ops.object.join()
birlestir(lod0, gozler('Goz_LOD0', 16, 10)); birlestir(lod1, gozler('Goz_LOD1', 10, 6))
ucgen = lambda o: sum(len(p.vertices) - 2 for p in o.data.polygons)
print('UCGEN LOD0', ucgen(lod0), 'LOD1', ucgen(lod1), '(gozler dahil / eyes included)')
for im in bpy.data.images:
    if im.name in ('N_Kaplumbaga', 'A_Kaplumbaga', 'C_Kaplumbaga', 'Kaplumbaga_goz'): im.pack()
fbx_yaz(os.path.join(C, 'kaplumbaga_oyun.fbx'), [lod0, lod1])
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(C, 'kaplumbaga_oyun.blend'), copy=True)
# ---- goruntuler / images
G = tel_al(); G.kiyas(form, govde_kopya, 'Kaplumbaga', 'kiyas', 'on', 'yan', 'ust')      # kiyas tek renk gosterir / shows one flat colour
for o, _ in G.isik: bpy.data.objects.remove(o)      # yoksa gunes isiklari renk gorselini yakar / else its suns wash out the colour sheet
g = sahne.Goruntu(C, 720, 520); Tm = (0, 0, .02)
g.cek('renk', [lod0], [('ucceyrek', sahne.UCCEYREK, Tm, .68), ('on', sahne.ON, Tm, .68), ('yan', sahne.YAN, Tm, .68), ('ust', (0, -.001, 1), (0, -.02, 0), .92)], renkli=True)
print('TOPLAM', 'SORUN YOK' if not S else '%d sorun, yukarida' % len(S))
