# -*- coding: utf-8 -*-
"""Deneme esyalari (metre): top, cekic, bidon, sandik. Malzeme yuvalari sirayla; donen nesne tek parca, olcegi 1."""
import bpy, sys, math, random
sys.dont_write_bytecode = True; sys.path.insert(0, (__import__('os').environ.get('BLENDWRIGHT_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/hard-surface/scripts')
import sertyuzey as sy
from mathutils import Vector, Matrix
YUVA = ['m%d' % i for i in range(10)]
sy.PALET.update({k: ((.5, .5, .5), .5, 0.) for k in YUVA})
def tek_ag(p, ad):
    """sertyuzey Part -> tek nesne: degistiriciler uygulanmis, yuvalar m0, m1... sirasinda. Kendi modelini blendwright:hard-surface ile kurduysan finish() yerine bunu cagir."""
    ek = [k for k in YUVA if k in p.mats]; yer = {i: ek.index(k) for i, k in enumerate(p.mats)}                 # yuva sirasi = m numarasi
    for f in p.bm.faces: f.material_index = yer[f.material_index]
    p.mats = ek
    o = p.finish(bpy.context.scene.collection); o.name = ad; dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me; return o
def top(ad='top', r=.05):
    """malzeme topu: kure, halka oluk, ayak"""
    p = sy.Part(ad, sharp=50); n = 48; a = [(0, -r * 1.12), (r * .62, -r * 1.12), (r * .68, -r * 1.07), (r * .66, -r * .98), (r * .40, -r * .93)] + [(r * math.cos(t), r * math.sin(t)) for t in (math.radians(-64 + 154 * i / n) for i in range(n))] + [(0, r)]; p.lathe(a, 'm0', seg=96); return tek_ag(p, ad)
def cekic(ad='cekic'):
    """0 celik bas, 1 ahsap sap, 2 deri sargi. Sap z ekseninde, 32 cm."""
    p = sy.Part(ad, sharp=35)
    p.loft([sy.rrect(w, d, min(w, d) * .45, z, 5) for w, d, z in ((.022, .030, .10), (.021, .029, .16), (.019, .026, .22), (.018, .024, .27), (.018, .024, .325))], 'm1')
    p.loft([sy.rrect(w, d, min(w, d) * .45, z, 5) for w, d, z in ((.020, .028, -.002), (.029, .038, .0), (.031, .040, .006), (.028, .036, .018), (.026, .034, .05), (.027, .035, .08), (.025, .033, .104), (.021, .029, .106))], 'm2')
    p.push(Matrix.Translation((0, -.062, .300)) @ Matrix.Rotation(-math.pi / 2, 4, 'X')); p.lathe([(0, 0), (.0135, 0), (.0155, .002), (.0155, .012), (.0115, .017), (.0115, .032), (.0135, .036), (.0135, .040), (0, .040)], 'm0', seg=32); p.pop()
    t = sy.bmesh.new(); H = [[Vector((x, y, z)) for x, z in ((-w, .3 - h), (w, .3 - h), (w, .3 + h), (-w, .3 + h))] for y, w, h in ((-.026, .0135, .0145), (.020, .0135, .0145), (.050, .012, .008), (.076, .011, .0022))]; V = [[t.verts.new(q) for q in h] for h in H]
    for i in range(3): [t.faces.new((V[i][j], V[i][(j + 1) % 4], V[i + 1][(j + 1) % 4], V[i + 1][j])) for j in range(4)]
    t.faces.new(V[0][::-1]); t.faces.new(V[-1]); sy.bmesh.ops.bevel(t, geom=t.edges[:], offset=.0016, segments=2, affect='EDGES', profile=.5); p.merge(t, 'm0'); return tek_ag(p, ad)
def bidon(ad='bidon'):
    """0 boyali sac, 1 celik kapak. 32 x 16 x 45 cm."""
    p = sy.Part(ad, sharp=35); R = lambda w, d, z, r=.04: sy.rrect(w, d, r, z, 6)
    p.loft([R(.30, .14, 0., .035), R(.312, .152, .004), R(.32, .16, .014), R(.32, .16, .20), R(.32, .16, .36), R(.312, .152, .374), R(.29, .13, .384, .035)], 'm0')
    for s in (1, -1):
        for a in (1, -1):
            c = [Vector((a * -.105, s * .080, .055)), Vector((a * .105, s * .080, .325))]; d = (c[1] - c[0]).normalized(); n = Vector((d.z, 0, -d.x)) * .011; q = [c[0] - n, c[1] - n, c[1] + n, c[0] + n]; t = sy.bmesh.new(); A = [t.verts.new(k + Vector((0, -s * .003, 0))) for k in q]; B = [t.verts.new(k + Vector((0, s * .0055, 0))) for k in q]; t.faces.new(A); t.faces.new(B[::-1]); [t.faces.new((A[i], B[i], B[(i + 1) % 4], A[(i + 1) % 4])) for i in range(4)]; sy.bmesh.ops.recalc_face_normals(t, faces=t.faces[:]); sy.bmesh.ops.bevel(t, geom=t.edges[:], offset=.003, segments=2, affect='EDGES', profile=.5); p.merge(t, 'm0')
    p.box(-.158, .158, -.0835, .0835, .194, .204, 'm0', bevel=.003, seg=2)
    for y in (-.045, 0, .045): p.sweep([(-.075, y, .375), (-.075, y, .415), (-.062, y, .428), (.045, y, .428), (.058, y, .415), (.058, y, .375)], .0085, 'm0', seg=10)
    p.cyl((.112, 0, .37), (.112, 0, .405), .026, 'm0', seg=24); p.cyl((.112, 0, .402), (.112, 0, .412), .031, 'm1', seg=24); p.cyl((.112, 0, .412), (.112, 0, .424), .027, 'm1', r1=.024, seg=12); p.box(.085, .139, -.006, .006, .418, .430, 'm1', bevel=.002, seg=2); return tek_ag(p, ad)
def sandik(ad='sandik', tohum=3):
    """0 tahta (damar x), 1 demir, 2 pirinc kilit, 3 anahtar deligi, 4 yan tahta (damar y). Stilize oran: kalin tahta, iri demir. 60 x 40 x 45 cm."""
    p = sy.Part(ad, sharp=35); r = random.Random(tohum); j = lambda k=.003: r.uniform(-k, k)
    for s in (1, -1):
        for i in range(3): z = .035 + i * .083; p.box(-.285, .285, s * .185 - .016 + j(), s * .185 + .016 + j(), z + .002, z + .081, 'm0', bevel=.006, seg=2)
        for i in range(3): z = .035 + i * .083; p.box(s * .275 - .014, s * .275 + .014, -.172, .172, z + .002 + j(.001), z + .081, 'm4', bevel=.006, seg=2)
    p.box(-.27, .27, -.17, .17, .03, .05, 'm0'); n = 7
    for i in range(n):                                                                # kemerli kapak: tahtalar yay uzerinde
        a = math.pi * (i + .5) / n; w = .205 * math.pi / n
        p.push(Matrix.Translation((0, math.cos(a) * .180, .290 + math.sin(a) * .135)) @ Matrix.Rotation(math.atan2(math.sin(a) * .180, math.cos(a) * .135) - math.pi / 2, 4, 'X')); p.box(-.285, .285, -w * .47, w * .47, -.016, .014 + j(.002), 'm0', bevel=.006, seg=2); p.pop()
    for s in (1, -1):
        t = sy.bmesh.new(); P = [(math.cos(math.pi * i / 14) * .180, .292 + math.sin(math.pi * i / 14) * .132) for i in range(15)]; A = [t.verts.new((s * .262, y, z)) for y, z in P]; B = [t.verts.new((s * .278, y, z)) for y, z in P]; t.faces.new(A); t.faces.new(B[::-1]); [t.faces.new((A[i], B[i], B[(i + 1) % 15], A[(i + 1) % 15])) for i in range(15)]; sy.bmesh.ops.recalc_face_normals(t, faces=t.faces[:]); p.merge(t, 'm4')
    for x in (-.215, .215):                                                           # demir kusaklar
        for s in (1, -1): p.box(x - .030, x + .030, s * .201 - .007, s * .201 + .008, .020, .286, 'm1', bevel=.004, seg=2)
        for i in range(n):
            a = math.pi * (i + .5) / n; w = .222 * math.pi / n; p.push(Matrix.Translation((x, math.cos(a) * .196, .290 + math.sin(a) * .151)) @ Matrix.Rotation(math.atan2(math.sin(a) * .180, math.cos(a) * .135) - math.pi / 2, 4, 'X')); p.box(-.030, .030, -w * .52, w * .52, -.008, .007, 'm1', bevel=.004, seg=2); p.pop()
        for s in (1, -1):
            for z in (.055, .15, .25): p.sphere((x, s * .209, z), .011, 'm1', seg=12, rings=8, scale=(1, .7, 1))
    for z0, z1 in ((.012, .040), (.268, .292)): p.box(-.297, .297, -.207, .207, z0, z1, 'm1', bevel=.004, seg=2)
    p.box(-.045, .045, -.226, -.200, .205, .305, 'm2', bevel=.007, seg=2); p.cyl((0, -.224, .262), (0, -.2285, .262), .012, 'm3', seg=16); p.box(-.005, .005, -.2285, -.224, .228, .262, 'm3'); return tek_ag(p, ad)
