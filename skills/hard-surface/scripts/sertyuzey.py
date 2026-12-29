# -*- coding: utf-8 -*-
"""Kodla sert yuzey modelleme kutuphanesi (Blender arka plan). Bir oyun projesinin 40 silahinda kullanilan kutuphaneden turetildi.

Yazim uzayi mm: X = modelin SOLU (+), Y = on uctan GERIYE mesafe (on uc Y = 0), Z = yukari.
Blender'da on uc -Y'ye, Unity'de +Z'ye bakar; Blender +X = Unity -X.
    import sys; sys.dont_write_bytecode = True
    sys.path.insert(0, (__import__('os').environ.get('BLENDWRIGHT_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/hard-surface/scripts')
    from sertyuzey import *
    temiz(); palet({'Govde': ((.2,.21,.23), .38, .55)})      # (sRGB, puruz, metal); hazir adlar PALET'te
    def kur(col, lod):
        m = Model(col, 'Ad', pivot=(y, z), lod=lod)            # pivot = tutan elin avuc merkezi ya da oturma noktasi
        m.bone('Tetik', (0, y, z))                             # oynayan her parca bir kemik
        p = m.part('Root'); p.ylathe(...); m.done(p)
        return m.finalize()
    r = kur_lod(kur, 'Ad')                                     # {'rig','lod0','lod1'}
    denetle(r, butce=(10000, 15000), boy=200)
"""
import bpy, bmesh, math, os, json
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

PI = math.pi
MAT_ON = 'MAT_'                     # malzeme adi on eki


def temiz():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)


def lin(c): return ((c / 12.92) if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)


def _rgba(srgb, a=1.0): return tuple(lin(v) for v in srgb) + (a,)


# ad: (sRGB, puruz, metal).  Metal parlak, polimer mat, ahsap cilali: doku yokken malzemeyi parlaklik ayirir.
PALET = {
    'Black': ((0.09, 0.09, 0.10), 0.8, 0.0), 'Rubber': ((0.14, 0.15, 0.16), 0.95, 0.0),
    'Steel': ((0.49, 0.54, 0.57), 0.5, 0.6), 'SteelDark': ((0.24, 0.27, 0.29), 0.6, 0.5),
    'Red': ((0.82, 0.25, 0.18), 0.6, 0.0), 'White': ((0.95, 0.94, 0.90), 0.7, 0.0),
    'Mustard': ((0.88, 0.65, 0.18), 0.7, 0.0), 'Copper': ((0.79, 0.47, 0.23), 0.4, 0.8),
    'GunMetal': ((0.20, 0.21, 0.23), 0.38, 0.55), 'GunSteel': ((0.42, 0.44, 0.46), 0.30, 0.80),
    'GunPolymer': ((0.10, 0.105, 0.11), 0.72, 0.0), 'GunWood': ((0.46, 0.26, 0.13), 0.42, 0.0),
    'GunOlive': ((0.314, 0.325, 0.235), 0.42, 0.0), 'Brass': ((0.80, 0.60, 0.22), 0.35, 0.85),
}


def palet(ek=None, on=None):
    """Kendi renklerini ekler; on = malzeme adi on eki (Unity paletiyle ayni ad olsun)."""
    global MAT_ON
    if on is not None: MAT_ON = on
    PALET.update(ek or {})


def M(kisa):
    """Malzemeyi gerekince kurar. Tanimsiz ad hata verir (sessizce gri kalmasin)."""
    ad = MAT_ON + kisa
    m = bpy.data.materials.get(ad)
    if m: return m
    srgb, puruz, metal = PALET[kisa]
    m = bpy.data.materials.new(ad); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); b = nt.nodes.new('ShaderNodeBsdfPrincipled')
    nt.links.new(b.outputs[0], out.inputs['Surface'])
    b.inputs['Base Color'].default_value = _rgba(srgb); b.inputs['Roughness'].default_value = puruz
    b.inputs['Metallic'].default_value = metal
    m.diffuse_color = _rgba(srgb); m.roughness = puruz; m.metallic = metal; m.use_backface_culling = True
    return m


# ------------------------------------------------------------------ geometri yardimcilari
def rrect(w, d, rad, z, n=3, cx=0.0, cy=0.0):
    """Yuvarlak koseli dikdortgen halkasi (ustten bakista saat yonunun tersi), 4*(n+1) nokta."""
    hw, hd = w / 2, d / 2; rad = min(rad, hw - 1e-4, hd - 1e-4)
    pts = []
    for (sx, sy, a0) in ((1, -1, -90), (1, 1, 0), (-1, 1, 90), (-1, -1, 180)):
        ox, oy = cx + sx * (hw - rad), cy + sy * (hd - rad)
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            pts.append(Vector((ox + rad * math.cos(a), oy + rad * math.sin(a), z)))
    return pts


def bez(p0, p1, p2, p3, n=8):
    p0, p1, p2, p3 = Vector(p0), Vector(p1), Vector(p2), Vector(p3)
    out = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        out.append(p0 * u ** 3 + p1 * 3 * u * u * t + p2 * 3 * u * t * t + p3 * t ** 3)
    return out


def arc_prof(R, zc, a0, a1, n):
    """(r, z) profilinde daire yayi; acilar derece (0 = +r yonu, 90 = yukari)."""
    return [(R * math.cos(math.radians(a0 + (a1 - a0) * i / n)), zc + R * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


class Part:
    """Tek mesh nesnesi. Koordinatlar esya yerel (Blender) uzayinda."""

    def __init__(self, name, sharp=38.0, flat=False):
        self.name = name; self.bm = bmesh.new(); self.mats = []
        self.uvl = self.bm.loops.layers.uv.new('UVMap')
        self.sharp = sharp; self.flat = flat; self.stack = [Matrix.Identity(4)]

    def mi(self, s):
        if s not in self.mats: self.mats.append(s)
        return self.mats.index(s)

    def push(self, m): self.stack.append(self.stack[-1] @ m)

    def pop(self): self.stack.pop()

    def merge(self, t, mat, fix=True, two_sided=False):
        t.verts.index_update(); t.faces.index_update(); t.normal_update()
        if fix:
            bmesh.ops.recalc_face_normals(t, faces=t.faces[:]); t.normal_update()
            if all(len(e.link_faces) == 2 for e in t.edges):
                vol = 0.0
                for f in t.faces:
                    vs = [v.co for v in f.verts]
                    for i in range(1, len(vs) - 1): vol += vs[0].dot(vs[i].cross(vs[i + 1])) / 6.0
                if vol < 0: bmesh.ops.reverse_faces(t, faces=t.faces[:])
        Mx = self.stack[-1]; flip = Mx.determinant() < 0
        for rev in ((False, True) if two_sided else (False,)):
            vmap = {v: self.bm.verts.new(Mx @ v.co) for v in t.verts}
            for f in t.faces:
                vs = [vmap[v] for v in f.verts]
                if flip != rev: vs.reverse()
                try: nf = self.bm.faces.new(vs)
                except ValueError: continue
                nf.material_index = self.mi(mat(f) if callable(mat) else mat)
        t.free()

    # ---- donel yuzey. prof: (r, z) listesi; r = 0 uc = kutup. Yon kurali: profil yukari giderken normal disari.
    def lathe(self, prof, mat, seg=16, closed=False, cap=True, fix=None, deform=None, two_sided=False):
        t = bmesh.new(); rings = []
        for (r, z) in prof:
            if r < 1e-6: rings.append([t.verts.new((0, 0, z))])
            else: rings.append([t.verts.new((r * math.cos(2 * PI * j / seg), r * math.sin(2 * PI * j / seg), z)) for j in range(seg)])
        n = len(prof); fseg = {}
        for i in (range(n) if closed else range(n - 1)):
            A = rings[i]; B = rings[(i + 1) % n]
            if len(A) == 1 and len(B) == 1: continue
            for j in range(seg):
                k = (j + 1) % seg
                if len(A) == 1: f = t.faces.new([A[0], B[k], B[j]])
                elif len(B) == 1: f = t.faces.new([A[j], A[k], B[0]])
                else: f = t.faces.new([A[j], A[k], B[k], B[j]])
                fseg[f] = i
        is_closed = closed or ((len(rings[0]) == 1 or cap) and (len(rings[-1]) == 1 or cap))
        if not closed and cap:
            if len(rings[0]) > 1: fseg[t.faces.new(list(reversed(rings[0])))] = 0
            if len(rings[-1]) > 1: fseg[t.faces.new(rings[-1])] = n - 2
        if deform:
            for v in t.verts: v.co = deform(v.co)
        if fix is None: fix = is_closed
        mfn = (lambda f: mat(fseg[f])) if callable(mat) else mat
        self.merge(t, mfn, fix=fix, two_sided=two_sided)

    # ---- cam ustu olcu cizgisi: disa bakan acik serit. j0..j1: lathe aci adimlari (ayni seg), on = 3/4 tur.
    def band(self, r0, z0, r1, z1, mat, seg=24, j0=0, j1=None, off=0.0009):
        full = j1 is None
        if full: j1 = seg
        t = bmesh.new(); lo = []; hi = []
        cnt = (j1 - j0) + (0 if full else 1)
        for q in range(cnt):
            a = 2 * PI * (j0 + q) / seg
            lo.append(t.verts.new(((r0 + off) * math.cos(a), (r0 + off) * math.sin(a), z0)))
            hi.append(t.verts.new(((r1 + off) * math.cos(a), (r1 + off) * math.sin(a), z1)))
        for q in range(cnt if full else cnt - 1):
            k = (q + 1) % cnt
            t.faces.new([lo[q], lo[k], hi[k], hi[q]])
        self.merge(t, mat, fix=False)

    def box(self, x0, x1, y0, y1, z0, z1, mat, bevel=0.0, seg=1):
        t = bmesh.new()
        vs = [t.verts.new((x, y, z)) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
        for q in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)):
            t.faces.new([vs[i] for i in q])
        if bevel > 0:
            lim = min(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0)) * 0.45
            bmesh.ops.bevel(t, geom=list(t.edges), offset=min(bevel, lim), segments=seg, affect='EDGES', profile=0.5)
        self.merge(t, mat)

    def cyl(self, p0, p1, r0, mat, r1=None, seg=12, cap=True):
        if r1 is None: r1 = r0
        a = Vector(p0); b = Vector(p1); ax = b - a
        if ax.length < 1e-7: return
        axn = ax.normalized()
        ref = Vector((0, 0, 1)) if abs(axn.z) < 0.9 else Vector((1, 0, 0))
        u = axn.cross(ref).normalized(); v = axn.cross(u)
        t = bmesh.new(); ra = []; rb = []
        for i in range(seg):
            ang = 2 * PI * i / seg; d = u * math.cos(ang) + v * math.sin(ang)
            ra.append(t.verts.new(a + d * r0)); rb.append(t.verts.new(b + d * r1))
        for i in range(seg):
            j = (i + 1) % seg
            t.faces.new([ra[i], ra[j], rb[j], rb[i]])
        if cap:
            t.faces.new(list(reversed(ra))); t.faces.new(rb)
        self.merge(t, mat, fix=cap)

    def sphere(self, c, r, mat, seg=12, rings=8, scale=(1, 1, 1)):
        t = bmesh.new()
        bmesh.ops.create_uvsphere(t, u_segments=seg, v_segments=rings, radius=r)
        for v in t.verts: v.co = Vector((c[0] + v.co.x * scale[0], c[1] + v.co.y * scale[1], c[2] + v.co.z * scale[2]))
        self.merge(t, mat)

    def torus(self, c, R, r, mat, axis='z', seg=16, tube=6):
        t = bmesh.new(); rings = []
        for i in range(seg):
            a = 2 * PI * i / seg; ring = []
            for j in range(tube):
                b = 2 * PI * j / tube; rr = R + r * math.cos(b); h = r * math.sin(b)
                if axis == 'z': co = (c[0] + rr * math.cos(a), c[1] + rr * math.sin(a), c[2] + h)
                elif axis == 'y': co = (c[0] + rr * math.cos(a), c[1] + h, c[2] + rr * math.sin(a))
                else: co = (c[0] + h, c[1] + rr * math.cos(a), c[2] + rr * math.sin(a))
                ring.append(t.verts.new(co))
            rings.append(ring)
        for i in range(seg):
            ni = (i + 1) % seg
            for j in range(tube):
                nj = (j + 1) % tube
                t.faces.new([rings[i][j], rings[ni][j], rings[ni][nj], rings[i][nj]])
        self.merge(t, mat)

    # ---- yol boyunca boru (hortum, sap, kulp)
    def sweep(self, pts, r, mat, seg=8, cap=True):
        pts = [Vector(p) for p in pts]; n = len(pts)
        tans = []
        for i in range(n):
            if i == 0: tv = pts[1] - pts[0]
            elif i == n - 1: tv = pts[-1] - pts[-2]
            else: tv = (pts[i + 1] - pts[i]).normalized() + (pts[i] - pts[i - 1]).normalized()
            tans.append(tv.normalized())
        t0 = tans[0]; ref = Vector((0, 0, 1)) if abs(t0.z) < 0.9 else Vector((1, 0, 0))
        u = t0.cross(ref).normalized()
        t = bmesh.new(); rings = []
        for i in range(n):
            if i > 0:
                u = tans[i - 1].rotation_difference(tans[i]) @ u
                u = (u - tans[i] * u.dot(tans[i])).normalized()
            v = tans[i].cross(u)
            rr = r[i] if isinstance(r, (list, tuple)) else r
            rings.append([t.verts.new(pts[i] + (u * math.cos(2 * PI * j / seg) + v * math.sin(2 * PI * j / seg)) * rr) for j in range(seg)])
        for i in range(n - 1):
            for j in range(seg):
                k = (j + 1) % seg
                t.faces.new([rings[i][j], rings[i][k], rings[i + 1][k], rings[i + 1][j]])
        if cap:
            t.faces.new(list(reversed(rings[0]))); t.faces.new(rings[-1])
        self.merge(t, mat, fix=cap)

    # ---- halkalar arasi kabuk. Halkalar ustten bakista saat yonunun tersi ve yukari siraliysa normal disari.
    def loft(self, rings, mat, cap0=True, cap1=True, fix=None, two_sided=False):
        t = bmesh.new(); vr = [[t.verts.new(Vector(p)) for p in ring] for ring in rings]
        cnt = len(vr[0]); fseg = {}
        for i in range(len(vr) - 1):
            for j in range(cnt):
                k = (j + 1) % cnt
                fseg[t.faces.new([vr[i][j], vr[i][k], vr[i + 1][k], vr[i + 1][j]])] = i
        if cap0: fseg[t.faces.new(list(reversed(vr[0])))] = -1
        if cap1: fseg[t.faces.new(vr[-1])] = -2
        if fix is None: fix = cap0 and cap1
        mfn = (lambda f: mat(fseg[f])) if callable(mat) else mat
        self.merge(t, mfn, fix=fix, two_sided=two_sided)

    # ---- (x, z) cokgeninden y0..y1 prizma
    def prism(self, pts, y0, y1, mat, bevel=0.0):
        t = bmesh.new()
        a = [t.verts.new((x, y0, z)) for x, z in pts]; b = [t.verts.new((x, y1, z)) for x, z in pts]
        n = len(pts)
        t.faces.new(a); t.faces.new(list(reversed(b)))
        for i in range(n):
            j = (i + 1) % n
            t.faces.new([a[i], a[j], b[j], b[i]])
        if bevel > 0:
            bmesh.ops.bevel(t, geom=list(t.edges), offset=bevel, segments=1, affect='EDGES', profile=0.5)
        self.merge(t, mat)

    # ---- UV'li dortgen: pts = sol alt, sag alt, sag ust, sol ust (normal tarafindan bakinca)
    def finish(self, col, parent=None, origin=(0, 0, 0)):
        bm = self.bm; origin = Vector(origin)
        loose = [v for v in bm.verts if not v.link_faces]
        if loose: bmesh.ops.delete(bm, geom=loose, context='VERTS')
        if origin.length > 0:
            for v in bm.verts: v.co -= origin
        bm.normal_update()
        lim = math.radians(self.sharp)
        for f in bm.faces: f.smooth = not self.flat
        for e in bm.edges:
            e.smooth = (len(e.link_faces) == 2 and e.calc_face_angle(0.0) < lim) and not self.flat
        me = bpy.data.meshes.new(self.name)
        bm.to_mesh(me); bm.free()
        for s in self.mats: me.materials.append(M(s))
        ob = bpy.data.objects.new(self.name, me)
        col.objects.link(ob)
        if parent: ob.parent = parent
        ob.location = origin
        tm = ob.modifiers.new('Tri', 'TRIANGULATE'); tm.quad_method = 'BEAUTY'; tm.ngon_method = 'BEAUTY'; tm.min_vertices = 4
        if not self.flat:
            md = ob.modifiers.new('WN', 'WEIGHTED_NORMAL'); md.keep_sharp = True; md.weight = 50
        return ob


Q = {'lod': 0}


def sg(n):
    """Dilim sayisi: LOD0'da n, LOD1'de ~%40 (cift, en az 6)."""
    if Q['lod'] == 0: return n
    m = max(6, int(round(n * 0.6)))
    return m + (m % 2)


def hi(): return Q['lod'] == 0


def rnd(pts, n=5):
    """Kapali (y, z) cokgeninde kose yuvarlama. Nokta (y, z) ya da (y, z, r); r = yaricap (mm)."""
    if not hi(): n = max(1, n // 2)
    out = []; cnt = len(pts)
    for i, p in enumerate(pts):
        if len(p) < 3 or p[2] <= 0: out.append((p[0], p[1])); continue
        a = Vector(pts[i - 1][:2]); c = Vector(p[:2]); b = Vector(pts[(i + 1) % cnt][:2])
        da = a - c; db = b - c
        la, lb = da.length, db.length
        if la < 1e-6 or lb < 1e-6: out.append((c.x, c.y)); continue
        ang = da.angle(db)
        d = min(p[2] / max(math.tan(ang / 2), 1e-4), la * 0.48, lb * 0.48)
        t1 = c + da.normalized() * d; t2 = c + db.normalized() * d
        for k in range(n + 1):
            t = k / n; u = 1 - t
            q = t1 * u * u + c * 2 * u * t + t2 * t * t
            out.append((q.x, q.y))
    return out


def spline(pts, n=6, closed=False):
    """Noktalardan gecen yumusak egri (Catmull-Rom). 2B ya da 3B demet listesi."""
    if not hi(): n = max(2, n // 2)
    P = [Vector(p) for p in pts]; m = len(P); out = []
    rng = range(m) if closed else range(m - 1)
    for i in rng:
        p0 = P[(i - 1) % m] if closed else P[max(i - 1, 0)]
        p1 = P[i]; p2 = P[(i + 1) % m]
        p3 = P[(i + 2) % m] if closed else P[min(i + 2, m - 1)]
        for k in range(n):
            t = k / n
            q = 0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3)
            out.append(tuple(q))
    if not closed: out.append(tuple(P[-1]))
    return out


def stroke(path, t, closed=False):
    """(y, z) cizgisinden kalinligi t olan serit cokgeni. t sayi ya da nokta basina liste."""
    pts = [Vector(p[:2]) for p in path]; n = len(pts); L = []; R = []
    for i in range(n):
        if closed: a = pts[i - 1]; b = pts[(i + 1) % n]
        else: a = pts[max(i - 1, 0)]; b = pts[min(i + 1, n - 1)]
        d = (b - a).normalized(); nrm = Vector((-d.y, d.x))
        tt = t[i] if isinstance(t, (list, tuple)) else t
        L.append(pts[i] + nrm * tt / 2); R.append(pts[i] - nrm * tt / 2)
    if closed: return [(v.x, v.y) for v in L], [(v.x, v.y) for v in R]
    return [(v.x, v.y) for v in L] + [(v.x, v.y) for v in reversed(R)]


def arc(cy, cz, r, a0, a1, n=8):
    """(y, z) duzleminde yay; aci derece, 0 = +Y (geri), 90 = yukari."""
    return [(cy + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def pill(w, z0, z1, rtop, rbot, n=4, x=0.0):
    """(x, z) kesiti: ust koseleri rtop, alt koseleri rbot yaricapli kutu."""
    if not hi(): n = max(1, n // 2)
    hw = w / 2; rtop = min(rtop, hw); rbot = min(rbot, hw); pts = []
    for (sx, cz, r, a0) in ((1, z0 + rbot, rbot, -90), (1, z1 - rtop, rtop, 0), (-1, z1 - rtop, rtop, 90), (-1, z0 + rbot, rbot, 180)):
        cx = x + sx * (hw - r)
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            pts.append((cx + r * math.cos(a), cz + r * math.sin(a)))
    return pts


def sup(w, h, cz, p=2.6, n=24, x=0.0, ptop=None):
    """(x, z) ust-elips kesiti (dipcik, kundak, kabza): p = 2 elips, buyudukce kutulasir. ptop: ust yari icin ayri us."""
    n = sg(n); pts = []
    for i in range(n):
        a = 2 * PI * i / n; c, s_ = math.cos(a), math.sin(a)
        e = 2.0 / ((ptop if (ptop and s_ > 0) else p))
        pts.append((x + (w / 2) * math.copysign(abs(c) ** e, c), cz + (h / 2) * math.copysign(abs(s_) ** e, s_)))
    return pts


def sec(y, xz):
    """(x, z) kesitini y istasyonuna koyar. y sayi ya da z'nin fonksiyonu (egik uc yuzleri icin)."""
    return [Vector((x, y(z) if callable(y) else y, z)) for x, z in xz]


def frame2(o, ex, ey, pts):
    """2B noktalari (a, b) -> o + ex*a + ey*b (egik eksenli kesitler: kabza, sarjor)."""
    o = Vector(o); ex = Vector(ex); ey = Vector(ey)
    return [o + ex * a + ey * b for a, b in pts]


def span_at(poly, z):
    """(y, z) cokgeninin z yuksekligindeki y araligi (min, max) ya da None."""
    ys = []; n = len(poly)
    for i in range(n):
        (y0, z0), (y1, z1) = poly[i], poly[(i + 1) % n]
        if (z0 - z) * (z1 - z) < 0: ys.append(y0 + (y1 - y0) * (z - z0) / (z1 - z0))
    return (min(ys), max(ys)) if len(ys) >= 2 else None


def _tmp_obj(bm, name, mats):
    """Boolean icin gecici nesne. Yuvalara GERCEK malzeme konur: bos yuvada Blender 5.3 kesimden sonra butun yuzleri 0. yuvaya indirir."""
    me = bpy.data.meshes.new(name); bm.to_mesh(me)
    for s in mats: me.materials.append(M(s))
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    return ob


class WPart(Part):
    """Parca kurucusu. Yazim uzayi mm: X sol, Y on uctan geriye, Z yukari."""
    bone = 'Root'; bevel = None

    def add(self, other):
        """Baska bir parcayi (kesilmis alt parca) bu parcaya katar."""
        vmap = {v: self.bm.verts.new(v.co) for v in other.bm.verts}
        for f in other.bm.faces:
            try: nf = self.bm.faces.new([vmap[v] for v in f.verts])
            except ValueError: continue
            nf.material_index = self.mi(other.mats[f.material_index]); nf.smooth = f.smooth
        other.bm.free()

    def cut(self, cutter, op='DIFFERENCE', inner=None, self_union=False):
        """Gercek kesim (boolean). cutter: WPart; kesik yuzleri cutter'in malzemesini alir (inner verilirse onu)."""
        if inner is not None:
            cutter.mats = [inner]
            for f in cutter.bm.faces: f.material_index = 0
        remap = [self.mi(s) for s in cutter.mats]
        for f in cutter.bm.faces: f.material_index = remap[f.material_index]
        for bm in (self.bm, cutter.bm):
            bm.normal_update()
        a = _tmp_obj(self.bm, '_bool_a', self.mats); b = _tmp_obj(cutter.bm, '_bool_b', self.mats)
        md = a.modifiers.new('B', 'BOOLEAN'); md.operation = op; md.object = b; md.solver = 'EXACT'
        md.use_self = bool(self_union)
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        me = bpy.data.meshes.new_from_object(a.evaluated_get(dg)); once = (len(self.bm.verts), len(self.bm.faces))
        if not me.polygons: print('UYARI kesim', self.name, 'parcayi tamamen yok etti')
        elif once == (len(me.vertices), len(me.polygons)): print('UYARI kesim', self.name, 'hicbir sey degistirmedi: kesici yuzeye degmiyor ya da kapali degil')
        self.bm.free(); self.bm = bmesh.new(); self.bm.from_mesh(me)
        self.uvl = self.bm.loops.layers.uv.verify()
        bmesh.ops.remove_doubles(self.bm, verts=self.bm.verts[:], dist=1e-6)
        for ob in (a, b):
            m_ = ob.data; bpy.data.objects.remove(ob, do_unlink=True); bpy.data.meshes.remove(m_)
        bpy.data.meshes.remove(me); cutter.bm.free()
        return self

    def bevel_sharp(self, width, segs=2, angle=40.0):
        """Sert kenarlara (yuz acisi > angle) kademeli pah. width mm. Buyuk kesimlerden sonra, ince yivlerden once cagir."""
        if not hi(): return self
        bm = self.bm; bm.normal_update(); lim = math.radians(angle)
        es = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0.0) > lim]
        if es: bmesh.ops.bevel(bm, geom=es, offset=width * 0.001, segments=segs, affect='EDGES', profile=0.6, clamp_overlap=True)
        return self

    # ---- yan profil (y, z) cokgeninden X boyunca levha. bevel: iki yuzun cevre kenarlari yuvarlanir.
    def plate(self, pts, w, mat, bevel=0.0, seg=1, x=0.0):
        t = bmesh.new()
        xa, xb = x - w / 2, x + w / 2
        a = [t.verts.new((xa, y, z)) for y, z in pts]; b = [t.verts.new((xb, y, z)) for y, z in pts]
        n = len(pts)
        fa = t.faces.new(a); fb = t.faces.new(list(reversed(b)))
        for i in range(n):
            j = (i + 1) % n
            t.faces.new([a[i], b[i], b[j], a[j]])
        if bevel > 0:
            geom = list(set(list(fa.edges) + list(fb.edges)))
            bmesh.ops.bevel(t, geom=geom, offset=min(bevel, w * 0.48), segments=seg if hi() else 1, affect='EDGES', profile=0.5, clamp_overlap=True)
        self.merge(t, mat)

    # ---- (x, z) kesitini Y boyunca uzatir.
    def xsec(self, pts, y0, y1, mat, bevel=0.0):
        t = bmesh.new()
        a = [t.verts.new((x, y0, z)) for x, z in pts]; b = [t.verts.new((x, y1, z)) for x, z in pts]
        n = len(pts)
        fa = t.faces.new(a); fb = t.faces.new(list(reversed(b)))
        for i in range(n):
            j = (i + 1) % n
            t.faces.new([a[i], a[j], b[j], b[i]])
        if bevel > 0:
            geom = list(set(list(fa.edges) + list(fb.edges)))
            bmesh.ops.bevel(t, geom=geom, offset=bevel, segments=1, affect='EDGES', profile=0.5, clamp_overlap=True)
        self.merge(t, mat)

    def ycyl(self, y0, y1, r, mat, z, x=0.0, seg=16, r1=None, cap=True):
        self.cyl((x, y0, z), (x, y1, z), r, mat, r1=r1, seg=sg(seg), cap=cap)

    def xcyl(self, x0, x1, r, mat, y, z, seg=12, r1=None, cap=True):
        self.cyl((x0, y, z), (x1, y, z), r, mat, r1=r1, seg=sg(seg), cap=cap)

    def zcyl(self, z0, z1, r, mat, x, y, seg=12, r1=None, cap=True):
        self.cyl((x, y, z0), (x, y, z1), r, mat, r1=r1, seg=sg(seg), cap=cap)

    def ylathe(self, prof, mat, z, x=0.0, seg=32, **kw):
        """Y ekseni etrafinda donel yuzey. prof: (y, r) listesi (namlu, alev gizleyen, tup)."""
        self.push(Matrix.Translation((x, 0, z)) @ Matrix.Rotation(-PI / 2, 4, 'X'))
        self.lathe([(r, y) for (y, r) in prof], mat, seg=sg(seg), **kw)
        self.pop()

    def screw(self, x, y, z, r, mat='GunSteel', proud=0.5, slot=True, ang=30.0):
        """Yan yuzde vida / pim basi (x isareti yuzu belirler). slot: tornavida yarigi."""
        sx = 1.0 if x >= 0 else -1.0
        self.cyl((x - sx * 1.0, y, z), (x + sx * proud, y, z), r, mat, seg=sg(14))
        if slot and hi():
            a = math.radians(ang); dy, dz = math.cos(a) * r * 0.82, math.sin(a) * r * 0.82
            w = r * 0.16; ny, nz = -math.sin(a) * w, math.cos(a) * w
            pts = [(y - dy - ny, z - dz - nz), (y + dy - ny, z + dz - nz), (y + dy + ny, z + dz + nz), (y - dy + ny, z - dz + nz)]
            self.plate(pts, 0.25, 'Black', x=x + sx * (proud + 0.02))

    def rail(self, y0, y1, z, mat='GunMetal', x=0.0, down=False, pitch=10.0, height=7.4):
        """Picatinny benzeri ray. z = oturdugu yuzey; ray yukari (ya da down=True ise asagi) height mm cikar (varsayilan 7.4).
        Alcak ray (height ~3): tabanca surgusunde gez-arpacik rayin ustunden gorunsun diye ."""
        s = -1.0 if down else 1.0; k = height / 7.4
        zs = sorted((z, z + s * 4.4 * k))
        self.box(x - 7.8, x + 7.8, y0, y1, zs[0], zs[1], mat)
        prof = [(-7.8, 2.2), (-10.6, 5.0), (-10.6, 5.8), (-9.0, 7.4), (9.0, 7.4), (10.6, 5.8), (10.6, 5.0), (7.8, 2.2)]
        prof = [(x + px, z + s * pz * k) for px, pz in prof]
        n = max(1, int(round((y1 - y0) / pitch)))
        step = (y1 - y0) / n
        for i in range(n):
            ya = y0 + i * step + step * 0.24
            self.prism(prof, ya, ya + step * 0.52, mat)

    # ---- ray tabanlari: ray silahin parcasi gibi otursun; havada kalmasin, kutu gibi durmasin.
    def rail_base(self, ys, z, zb, mat='GunMetal', x=0.0, wt=8.6, wb=11.0):
        """Duz / egimli yuzeye oturan yamuk kesitli ray tabani. ys: y duraklari; z: rayin oturdugu duzlem (rail(z=...) ile ayni);
        zb: tabanin indigi (down rayda ciktigi) seviye, sabit ya da y'nin fonksiyonu: govde yuzeyinin 0,5-1 mm ICINDE verilir."""
        f = zb if callable(zb) else (lambda y: zb)
        rings = [[Vector((x - wt, y, z)), Vector((x + wt, y, z)), Vector((x + wb, y, f(y))), Vector((x - wb, y, f(y)))] for y in ys]
        self.loft(rings, mat)

    def rail_saddle(self, ys, z, R, zc, mat='GunMetal', x=0.0, wt=8.6, half=12.0, inset=1.0, n=6):
        """Yuvarlak yuzeye (ekseni Y boyunca; merkez (x, zc), yaricap R; ikisi de sabit ya da y'nin fonksiyonu) oturan eyer taban.
        z: rayin oturdugu duzlem. Ustte 2*wt genis; yanlar silindire `half` yari genislikte iner, alt yuz silindirin `inset` mm icinde."""
        fR = R if callable(R) else (lambda y: R); fz = zc if callable(zc) else (lambda y: zc)
        rings = []
        for y in ys:
            r = fR(y); c = fz(y); s = 1.0 if z >= c else -1.0
            ri = max(r - inset, 1.0); hw = min(half, ri * 0.96); a = math.asin(hw / ri)
            ring = [Vector((x - wt, y, z)), Vector((x + wt, y, z))]
            for i in range(sg(n) + 1):
                t = a - 2.0 * a * i / sg(n)
                ring.append(Vector((x + ri * math.sin(t), y, c + s * ri * math.cos(t))))
            rings.append(ring)
        self.loft(rings, mat)

    def rail_clamp(self, y0, y1, R, zc, mat='GunSteel', x=0.0, t=2.6, seg=24, screw=None):
        """Namlu / tup cevresinde kelepce bilezigi (ekseni Y; ic yaricap R, et kalinligi t). screw: 'L' | 'R' yanda sikma vidasi kulagi."""
        c = min(0.7, t * 0.3)
        prof = [(y0, R - 0.4), (y0, R + t - c), (y0 + c, R + t), (y1 - c, R + t), (y1, R + t - c), (y1, R - 0.4)]
        self.push(Matrix.Translation((x, 0, zc)) @ Matrix.Rotation(-PI / 2, 4, 'X'))
        self.lathe([(r, y) for (y, r) in prof], mat, seg=sg(seg), closed=True, cap=False, fix=True)
        self.pop()
        if screw:
            sx = 1.0 if screw == 'L' else -1.0; ym = (y0 + y1) / 2.0
            self.box(x + sx * (R + t - 0.6) - 1.6, x + sx * (R + t - 0.6) + 1.6, ym - 2.6, ym + 2.6, zc - 2.6, zc + 2.6, mat, bevel=0.5 if hi() else 0.0)
            self.screw(x + sx * (R + t + 1.0), ym, zc, 1.7, mat='GunMetal', proud=0.5)

    def secs(self, rings, mat, cap0=True, cap1=True):
        """Kesit halkalarindan (ayni sayida nokta) hacim."""
        self.loft(rings, mat, cap0=cap0, cap1=cap1)

    def finish_w(self, col):
        """Nesneyi kurar: [pah] -> ucgenle -> agirlikli normal."""
        ob = self.finish(col)
        if self.bevel and hi():
            w, segs = self.bevel[0], self.bevel[1]
            md = ob.modifiers.new('Bevel', 'BEVEL')
            md.width = w * 0.001; md.segments = segs; md.limit_method = 'ANGLE'
            md.angle_limit = math.radians(self.bevel[2] if len(self.bevel) > 2 else 40.0)
            md.use_clamp_overlap = True; md.harden_normals = False; md.profile = 0.6
            md.miter_outer = 'MITER_ARC'
            while ob.modifiers.find('Bevel') > 0: ob.modifiers.move(ob.modifiers.find('Bevel'), ob.modifiers.find('Bevel') - 1)
        return ob


def lerp_tab(tab, z):
    """(z, deger) tablosunda dogrusal ara deger."""
    if z <= tab[0][0]: return tab[0][1]
    for (z0, v0), (z1, v1) in zip(tab, tab[1:]):
        if z <= z1: return v0 + (v1 - v0) * (z - z0) / (z1 - z0)
    return tab[-1][1]


def rrect2(w, yf, yb, rf, rb, z, n=4):
    """Kabza kesiti: on koseler rf, arka koseler rb yaricapli (ustten bakista saat yonunun tersi)."""
    hw = w / 2; pts = []
    for (sx, sy, a0) in ((1, -1, -90), (1, 1, 0), (-1, 1, 90), (-1, -1, 180)):
        r = min(rf if sy < 0 else rb, hw - 1e-3)
        ox = sx * (hw - r); oy = (yf + r) if sy < 0 else (yb - r)
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            pts.append(Vector((ox + r * math.cos(a), oy + r * math.sin(a), z)))
    return pts


def taper(path, t0, t1):
    """Yol boyunca kalinligi t0'dan t1'e inen serit (tetik)."""
    n = len(path)
    return stroke(path, [t0 + (t1 - t0) * i / (n - 1) for i in range(n)])


def mirror_x(half):
    """Sag yari (x > 0, alttan uste) kesitinden tam (x, z) halkasi."""
    return list(half) + [(-x, z) for x, z in reversed(half)]


def ctab(pts):
    """(y, v) noktalarindan yumusak (kubik Hermite) ara deger fonksiyonu."""
    ys = [q[0] for q in pts]; vs = [q[1] for q in pts]; n = len(ys)

    def m(k):
        if k == 0: return (vs[1] - vs[0]) / (ys[1] - ys[0])
        if k == n - 1: return (vs[-1] - vs[-2]) / (ys[-1] - ys[-2])
        return (vs[k + 1] - vs[k - 1]) / (ys[k + 1] - ys[k - 1])

    def f(y):
        if y <= ys[0]: return vs[0]
        if y >= ys[-1]: return vs[-1]
        i = max(k for k in range(n - 1) if ys[k] <= y)
        h = ys[i + 1] - ys[i]; t = (y - ys[i]) / h; t2 = t * t; t3 = t2 * t
        return (2 * t3 - 3 * t2 + 1) * vs[i] + (t3 - 2 * t2 + t) * h * m(i) + (-2 * t3 + 3 * t2) * vs[i + 1] + (t3 - t2) * h * m(i + 1)
    return f


def loft_y(p, ys, top, bot, wid, pe, mat, n=40, ptop=None, step=None):
    """Y boyunca ust-elips kesitlerden hacim (dipcik, kundak, govde). top/bot/wid/pe: y'nin fonksiyonlari. LOD1'de istasyon seyrelir."""
    if not hi(): ys = [y for i, y in enumerate(ys) if i % 2 == 0 or i == len(ys) - 1]
    elif step:
        yy = [ys[0]]
        for a_, b_ in zip(ys, ys[1:]):
            k = max(1, int(math.ceil((b_ - a_) / step)))
            yy += [a_ + (b_ - a_) * i / k for i in range(1, k + 1)]
        ys = yy
    rings = []
    for y in ys:
        t, b = top(y), bot(y)
        rings.append(sec(y, sup(wid(y), t - b, (t + b) / 2, p=pe(y) if callable(pe) else pe, n=n,
                                ptop=(ptop(y) if callable(ptop) else ptop))))
    p.secs(rings, mat)


def groove(c, y0, z0, y1, z1, wd, x0, x1, mat):
    """Kesici: (y0,z0)-(y1,z1) cizgisi boyunca wd genisliginde ince yiv, x0..x1 arasi."""
    d = Vector((y1 - y0, z1 - z0)).normalized(); nrm = Vector((-d.y, d.x)) * (wd / 2)
    pts = [(y0 - nrm.x, z0 - nrm.y), (y1 - nrm.x, z1 - nrm.y), (y1 + nrm.x, z1 + nrm.y), (y0 + nrm.x, z0 + nrm.y)]
    c.plate(pts, abs(x1 - x0), mat, x=(x0 + x1) / 2)


def gsec(w, yf, yb, z, p=3.0, n=28, pf=None):
    """Kabza kesiti (ustten bakista ust-elips: yanlar hafif bombeli, koseler yuvarlak). yf / yb: on / arka kenar; pf: on yari icin ayri us."""
    n = sg(n); cy = (yf + yb) / 2.0; hd = (yb - yf) / 2.0; pts = []
    for i in range(n):
        a = 2 * PI * i / n; c, s_ = math.cos(a), math.sin(a)
        e = 2.0 / (pf if (pf and s_ < 0) else p)
        pts.append(Vector(((w / 2.0) * math.copysign(abs(c) ** e, c), cy + hd * math.copysign(abs(s_) ** e, s_), z)))
    return pts


def gx(w, yf, yb, y, p=3.0, pf=None):
    """gsec kesitinde y konumundaki yari genislik (yan yuzun x'i): kabartmalari bombeli yuze oturtmak icin."""
    cy = (yf + yb) / 2.0; hd = (yb - yf) / 2.0; t = min(abs(y - cy) / hd, 0.999)
    q = pf if (pf and y < cy) else p
    return (w / 2.0) * (1.0 - t ** q) ** (1.0 / q)


def _pdist(poly, y, z):
    """(y, z) noktasinin cokgen kenarlarina en kisa uzakligi."""
    best = 1e9; n = len(poly)
    for i in range(n):
        (y0, z0), (y1, z1) = poly[i][:2], poly[(i + 1) % n][:2]
        dy, dz = y1 - y0, z1 - z0; L = dy * dy + dz * dz
        t = 0.0 if L < 1e-12 else max(0.0, min(1.0, ((y - y0) * dy + (z - z0) * dz) / L))
        best = min(best, math.hypot(y - (y0 + dy * t), z - (z0 + dz * t)))
    return best


def dome_x(poly, y, z, x0, h, D=14.0, p=2.0):
    """Bombeli yanak yuzeyinin (y, z) noktasindaki x'i: kenarda x0, kenardan D mm iceride x0 + h (yuvarlak gecis)."""
    t = 1.0 - min(_pdist(poly, y, z), D) / D
    if callable(x0): x0 = x0(y, z)
    return x0 + h * (1.0 - t ** p) ** (1.0 / p)


def _edge_samples(a, b, edge):
    """[a, b] araliginda kenarlardan edge uzakliklarindaki ornekler (dar aralikta oranla sikisir; nokta sayisi sabit)."""
    f = min(1.0, (b - a) / (2.0 * edge[-1] + 1.0))
    return [a + d * f for d in edge] + [b - d * f for d in reversed(edge)]


def dome_panel(part, poly, x0, h, mat, sx=1, D=14.0, p=2.0, n=13, nz=22, back=1.0, edge=None):
    """Kabza yanagi: (y, z) cokgeninin ustune bombe (kenarlar govdeyle ayni hizada, orta disari tasar). Duz kalas + pah yerine.
    x0: sayi ya da x0(y, z): bombeli kabzada lambda y, z: gx(...) - 0.2 ver, yoksa yanagin kenari yuzeye batip cikar.
    edge: kenardan uzakliklar listesi (0 ile baslar, son deger >= D): ornekler yalniz kenar kusaginda sik, orta duz kalir (az ucgen)."""
    n = max(5, sg(n)); nz = max(6, sg(nz))
    zs = [q[1] for q in poly]; z0, z1 = min(zs), max(zs); e = 0.06; rings = []
    zl = _edge_samples(z0 + e, z1 - e, edge) if edge else [z0 + e + (z1 - z0 - 2 * e) * (1.0 - math.cos(PI * k / (nz - 1))) / 2.0 for k in range(nz)]
    for z in zl:
        sp = span_at(poly, z)
        if not sp: continue
        ya, yb = sp; ring = []
        yl = _edge_samples(ya, yb, edge) if edge else [ya + (yb - ya) * (1.0 - math.cos(PI * i / (n - 1))) / 2.0 for i in range(n)]
        for y in yl:
            ring.append(Vector((sx * dome_x(poly, y, z, x0, h, D, p), y, z)))
        ic = min(x0(ya, z), x0(yb, z)) if callable(x0) else x0
        ring.append(Vector((sx * (ic - back), yb, z))); ring.append(Vector((sx * (ic - back), ya, z)))
        rings.append(ring[::-1])                                         # iki yan birbirinin tam aynasi olsun (loft normalleri kendisi duzeltir)
    part.secs(rings, mat)


def crescent(top, tip, bulge, n=12):
    """Tetik gibi hilal yol: top -> tip (y, z); ortasi 'bulge' mm kadar geriye (+Y) kavisli.  taper(...) ile kalinlik verilir."""
    if not hi(): n = max(5, n // 2)
    a = Vector(top); b = Vector(tip); d = (b - a); nrm = Vector((-d.y, d.x)).normalized()
    if nrm.x < 0: nrm = -nrm
    c = (a + b) / 2 + nrm * (2.0 * bulge)
    return [tuple(a * (1 - t) ** 2 + c * 2 * (1 - t) * t + b * t * t) for t in [i / n for i in range(n + 1)]]


def flat_loop(p, c, rx, ry, r, mat='GunSteel', tilt=0.0, roll=0.0, seg=20, tube=8):
    """Yassi kayis halkasi: yerel XY duzleminde rx (en, X) x ry (boy, Y) yari eksenli elips, tel yaricapi r.
    tilt = X etrafinda, roll = Y etrafinda derece (yandan bakinca halkanin ici gorunsun diye)."""
    n = sg(seg)
    pts = [Vector((rx * math.cos(2 * PI * i / n), ry * math.sin(2 * PI * i / n), 0.0)) for i in range(n)]
    p.push(Matrix.Translation(Vector(c)) @ Matrix.Rotation(math.radians(tilt), 4, 'X') @ Matrix.Rotation(math.radians(roll), 4, 'Y'))
    k = sg(tube); t = bmesh.new(); H = []                       # uclari birlesik kapali halka
    for i in range(n):
        d = (pts[(i + 1) % n] - pts[i - 1]).normalized(); u = Vector((d.y, -d.x, 0.0))
        H.append([t.verts.new(pts[i] + (u * math.cos(2 * PI * j / k) + Vector((0, 0, 1)) * math.sin(2 * PI * j / k)) * r) for j in range(k)])
    for i in range(n):
        for j in range(k): t.faces.new([H[i][j], H[(i + 1) % n][j], H[(i + 1) % n][(j + 1) % k], H[i][(j + 1) % k]])
    p.merge(t, mat)
    p.pop()


def _medial(pts):
    """Kapali (y, z) cokgeninin her kosesi icin: ice bakan birim normal ve o noktaya icten teget en buyuk dairenin yaricapi."""
    n = len(pts); P = [Vector(p) for p in pts]
    area = sum(P[i].x * P[(i + 1) % n].y - P[(i + 1) % n].x * P[i].y for i in range(n))
    sgn = 1.0 if area > 0 else -1.0
    N = []
    for i in range(n):
        a = (P[i] - P[i - 1]); b = (P[(i + 1) % n] - P[i])
        t = (a.normalized() + b.normalized())
        if t.length < 1e-6: t = b
        t.normalize(); N.append(Vector((-t.y, t.x)) * sgn)
    Q = P + [(P[i] + P[(i + 1) % n]) / 2 for i in range(n)]
    R = []
    for i in range(n):
        r = 1e9
        for q in Q:
            d = q - P[i]; h = d.dot(N[i])
            if h > 1e-4: r = min(r, d.length_squared / (2 * h))
        R.append(r)
    return P, N, R


def oval_plate(part, pts, mat, prof, cap_inner=False, sides=(1, -1), fit=0.92):
    """Yan profili (pts: kapali (y, z) cokgeni) koruyup KALINLIK yonunde yuvarlanan levha (oval kesitli kabza).
    prof: disaridan ortaya [(kenardan uzaklik mm, x mm), ...]; son satir duz yan yuzun kenari.  Ilk satirda x = 0 ise iki yan ayni
    kenar halkasini paylasir (tek kapali govde); degilse her yan ayri kabuktur (cap_inner: ic agzi da kapat).
    Yuzey bir uzaklik alani gibi kurulur: kenardan d kadar iceride kalinlik prof(d).  Dar yerlerde ve koselerde (parmak sirti, kanca,
    kabza sonu) nokta en cok icten teget dairenin merkezine kadar kayar ve kalinlik orada kalir: kose de yuvarlanir, yuzeyler kesismez."""
    P, N, R = _medial(pts); n = len(P)
    d0 = prof[0][0]

    def X(d):
        if d <= prof[0][0]: return prof[0][1]
        for (da, xa), (db, xb) in zip(prof, prof[1:]):
            if d <= db: return xa + (xb - xa) * (d - da) / max(db - da, 1e-9)
        return prof[-1][1]
    t = bmesh.new(); pool = {}

    def V(co):
        k = (round(co[0], 4), round(co[1], 4), round(co[2], 4))
        if k not in pool: pool[k] = t.verts.new(co)
        return pool[k]

    def F(vs):
        out = []
        for v in vs:
            if not out or v is not out[-1]: out.append(v)
        if len(out) > 1 and out[0] is out[-1]: out.pop()
        if len(set(out)) < 3 or len(set(out)) != len(out): return
        try: t.faces.new(out)
        except ValueError: pass
    for sx in sides:
        rings = []
        for (d, _x) in prof:
            ring = []
            for i in range(n):
                dd = min(d, max(fit * R[i], 0.0)); q = P[i] + N[i] * dd
                ring.append(V((sx * X(max(dd, d0)) if d > d0 or dd >= d0 else sx * prof[0][1], q.x, q.y)))
            rings.append(ring)
        for a, b in zip(rings, rings[1:]):
            for i in range(n):
                j = (i + 1) % n
                F([a[i], a[j], b[j], b[i]])
        F(rings[-1])
        if cap_inner and abs(prof[0][1]) > 1e-9: F(list(reversed(rings[0])))
    part.merge(t, mat)


def oval_prof(hw, depth, n, x0=0.0, d0=0.0):
    """Ceyrek elips kesit: x0 (kenar) -> hw (yan yuz), ice kayma d0 -> d0 + depth."""
    return [(d0 + depth * (1 - math.cos(math.radians(90.0 * k / n))), x0 + (hw - x0) * math.sin(math.radians(90.0 * k / n))) for k in range(n + 1)]


# ================================================================== MODEL: tek iskelet + tek mesh, iki LOD
KEMIK_BOY = 0.035


class Model:
    """Tek iskeletli model. pivot: (y, z) ya da (x, y, z) mm = Root kemigi = dunya orijini. ek: ad on eki (silahta 'Wpn_').
    Adlar: RIG_<ek><ad>, SK_<ek><ad>_LOD0 / _LOD1, iskeletsiz ek model SM_<ek><ad>_<son>."""

    def __init__(self, col, ad, pivot, lod=0, ek=''):
        if len(pivot) == 2: pivot = (0.0,) + tuple(pivot)
        self.col = col; self.ad = ad; self.ek = ek; self.lod = lod; self.pivot = pivot
        self.rig_name = 'RIG_%s%s' % (ek, ad); self.mesh_name = 'SK_%s%s_LOD%d' % (ek, ad, lod)
        self.M = Matrix.Scale(0.001, 4) @ Matrix.Translation(-Vector(pivot))
        self.bones = [('Root', tuple(pivot), None, 0.0)]; self.objs = []; self.n = 0; self.statik = []

    def P(self, x, y, z): return self.M @ Vector((x, y, z))

    def bone(self, name, head, parent='Root', rot_x=0.0):
        """Oynayan parca, tutus (Grip_*) ya da takma yeri (Socket_*). Kemik +Z'si one, +Y'si yukari bakar; rot_x derece egim."""
        self.bones.append((name, head, parent, rot_x)); return name

    def part(self, bone='Root', sharp=38.0, bevel=None, flat=False):
        """bevel=(genislik_mm, kademe[, aci]): bitiste pah degistiricisi. Kesimli parcada onun yerine p.bevel_sharp kullan."""
        self.n += 1
        p = WPart('_p%02d_%s' % (self.n, bone), sharp=sharp, flat=flat)
        p.bone = bone; p.bevel = bevel; p.push(self.M); return p

    def sub(self, sharp=38.0):
        """Gecici alt parca: kesici (p.cut) ya da once kesilip sonra p.add ile katilan govde."""
        p = WPart('_sub', sharp=sharp); p.push(self.M); return p

    def done(self, p):
        ob = p.finish_w(self.col); ob['bone'] = p.bone; self.objs.append(ob); return ob

    def _rig(self):
        rig = bpy.data.objects.get(self.rig_name)
        if rig and self.lod > 0: return rig
        if rig:
            eski = rig.data; bpy.data.objects.remove(rig, do_unlink=True); bpy.data.armatures.remove(eski)
        arm = bpy.data.armatures.new(self.rig_name); rig = bpy.data.objects.new(self.rig_name, arm)
        self.col.objects.link(rig); bpy.context.view_layer.objects.active = rig
        with bpy.context.temp_override(active_object=rig, object=rig, selected_objects=[rig], selected_editable_objects=[rig]):
            bpy.ops.object.mode_set(mode='EDIT')
            for name, head, parent, rot in self.bones:
                eb = arm.edit_bones.new(name); R = Matrix.Rotation(math.radians(rot), 3, 'X'); h = self.P(*head)
                u = KEMIK_BOY * (1.6 if name == 'Root' else (0.6 if name.startswith(('Socket', 'Grip', 'Rail', 'Sight')) else 1.0))
                eb.head = h; eb.tail = h + R @ Vector((0, 0, u)); eb.align_roll(R @ Vector((0, -1, 0)))
                if parent: eb.parent = arm.edit_bones[parent]
                eb.use_deform = not name.startswith(('Socket', 'Grip'))
            bpy.ops.object.mode_set(mode='OBJECT')
        arm.display_type = 'STICK'; rig.show_in_front = True
        return rig

    def static(self, son, fn, origin, rot_x=0.0, bevel=None):
        """Iskeletsiz ayri model (yere dusen batarya, kaide). fn(parca) geometriyi kurar; pivot origin'de, eksen rot_x'te."""
        name = 'SM_%s%s_%s' % (self.ek, self.ad, son); eski = bpy.data.objects.get(name)
        if eski: bpy.data.objects.remove(eski, do_unlink=True)
        p = WPart(name); p.bevel = bevel; p.push(self.M); fn(p); ob = p.finish_w(self.col)
        o = self.P(*origin); a = math.radians(rot_x)
        ob.data.transform(Matrix.Rotation(-a, 4, 'X') @ Matrix.Translation(-o))
        ob.location = o; ob.rotation_euler = (a, 0, 0); ob.hide_render = True
        self.statik.append(ob); return ob

    def finalize(self):
        """Parcalari uygular, kemik gruplarini verir (her kose tek kemik, agirlik 1), tek meshte birlestirir, iskelete baglar."""
        rig = self._rig(); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
        ucgen = {}
        for ob in self.objs:
            me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
            eski = ob.data; ob.modifiers.clear(); ob.data = me; bpy.data.meshes.remove(eski)
            ucgen[ob.name] = tri_count(ob)
            vg = ob.vertex_groups.new(name=ob['bone']); vg.add(list(range(len(me.vertices))), 1.0, 'REPLACE')
        ilk = self.objs[0]
        if len(self.objs) > 1:
            for o in bpy.context.view_layer.objects: o.select_set(False)
            for o in self.objs: o.select_set(True)
            bpy.context.view_layer.objects.active = ilk
            with bpy.context.temp_override(active_object=ilk, object=ilk, selected_objects=self.objs, selected_editable_objects=self.objs):
                bpy.ops.object.join()
        ilk.name = self.mesh_name; ilk.data.name = self.mesh_name; ilk.parent = rig
        md = ilk.modifiers.new('Armature', 'ARMATURE'); md.object = rig; ilk.select_set(False)
        self.mesh = ilk; self.rig = rig; self.ucgen = ucgen
        return self


def tri_count(ob): return sum(len(pl.vertices) - 2 for pl in ob.data.polygons)


def kur_lod(kur, ad, koleksiyon='COL_Model'):
    """kur(col, lod) -> Model.finalize(). Ayni kurucuyu iki kez kosar (LOD0, LOD1). Doner: rig, lod0, lod1, statik, ucgen0/1 (parca basina)."""
    c = bpy.data.collections.get(koleksiyon)
    if c is None: c = bpy.data.collections.new(koleksiyon); bpy.context.scene.collection.children.link(c)
    Q['lod'] = 0; a = kur(c, 0)
    try: Q['lod'] = 1; b = kur(c, 1)
    finally: Q['lod'] = 0
    b.mesh.hide_render = True
    return {'ad': ad, 'rig': a.rig, 'lod0': a.mesh, 'lod1': b.mesh, 'statik': a.statik, 'ucgen0': a.ucgen, 'ucgen1': b.ucgen}


def poz(r, P=None, k=1.0):
    """P: {kemik: ((x, y, z) mm kemik yerel, (rx, ry, rz) derece)}; k = yolun orani. P verilmezse dinlenme pozu.
    Kemik yereli: X sol, Y yukari, Z one."""
    for pb in r['rig'].pose.bones:
        pb.rotation_mode = 'XYZ'; pb.location = (0, 0, 0); pb.rotation_euler = (0, 0, 0); pb.scale = (1, 1, 1)
    for ad, (t, d) in (P or {}).items():
        pb = r['rig'].pose.bones[ad]
        pb.location = Vector(t) * 0.001 * k; pb.rotation_euler = [math.radians(v) * k for v in d]
    bpy.context.view_layer.update()


# ------------------------------------------------------------------ denetim
def _degerli(ob):
    dg = bpy.context.evaluated_depsgraph_get(); e = ob.evaluated_get(dg); me = bpy.data.meshes.new_from_object(e, depsgraph=dg)
    return me


def _adalar(bm):
    kalan = set(bm.faces)
    while kalan:
        f = kalan.pop(); ada = [f]; yigin = [f]
        while yigin:
            for e in yigin.pop().edges:
                for g in e.link_faces:
                    if g in kalan: kalan.remove(g); ada.append(g); yigin.append(g)
        yield ada


def mesh_sorun(ob):
    """Degerlendirilmis meshte NaN, acik kenar, sifir alanli yuz, ici disina donuk kapali parca arar."""
    me = _degerli(ob); S = []
    nan = sum(1 for v in me.vertices if not all(math.isfinite(c) for c in v.co))
    if nan: S.append('%d kose NaN: FBX yazilamaz (dar acili levhada pah degistiricisi; pahi geometride ver)' % nan)
    bm = bmesh.new(); bm.from_mesh(me)
    A = [e for e in bm.edges if len(e.link_faces) == 1]; acik = len(A); boyu = sum(e.calc_length() for e in A) * 1000 if not nan else 0.0
    yer = tuple(round(c * 1000, 1) for c in A[0].verts[0].co) if A else None; cok = sum(1 for e in bm.edges if len(e.link_faces) > 2)
    sifir = sum(1 for f in bm.faces if f.calc_area() < 1e-13)
    ters = 0
    if not nan:
        for ada in _adalar(bm):
            if any(len(e.link_faces) != 2 for f in ada for e in f.edges): continue
            hac = 0.0; o = ada[0].verts[0].co.copy()
            for f in ada:
                vs = [v.co - o for v in f.verts]
                for i in range(1, len(vs) - 1): hac += vs[0].dot(vs[i].cross(vs[i + 1])) / 6.0
            if hac < -1e-13: ters += 1
    bm.free(); bpy.data.meshes.remove(me)
    if boyu > 10: S.append('%d acik kenar (toplam %.1f mm, ilki model uzayinda %s mm): yuzey kapali degil' % (acik, boyu, yer))
    if ters: S.append('%d kapali parca ici disina donuk: Unity yuzleri atar' % ters)
    bilgi = {'cok_yuzlu_kenar': cok, 'sifir_yuz': sifir, 'kilcal': (acik, round(boyu, 1), yer) if 0 < boyu <= 10 else None}
    return S, bilgi


def hareket_carpisma(r, P, adim=(0.5, 1.0), pay=0.3, izin=()):
    """Her oynayan kemigi tek basina yarim ve tam yola goturur; dinlenmede disarida olup harekette baska parcanin ICINE giren koseleri sayar.
    izin: yol boyunca ic ice gecmesi normal olan kemikler. Doner: [(kemik, oran, kose sayisi, en derin mm)]"""
    ob = r['lod0']; vg = {g.index: g.name for g in ob.vertex_groups}
    kok = {b.name: b for b in r['rig'].data.bones}
    alt = lambda ad: {ad} | {c.name for c in kok[ad].children_recursive}
    grup = [vg[v.groups[0].group] for v in ob.data.vertices]

    def konum():
        me = _degerli(ob); K = [v.co.copy() for v in me.vertices]; bpy.data.meshes.remove(me); return K

    def icinde(agac, p):
        q, n, i, d = agac.find_nearest(p)
        if q is None or (p - q).dot(n) >= 0: return 0.0
        for yon in (Vector((.31, .52, .79)), Vector((-.63, .22, -.74))):           # isin testi: tek sayida kesisim = icerde
            say = 0; o = p.copy()
            while say < 64:
                h = agac.ray_cast(o, yon)
                if h[0] is None: break
                say += 1; o = h[0] + yon * 1e-6
            if say % 2 == 0: return 0.0
        return d * 1000

    sonuc = []; poz(r); K0 = konum()
    for ad in P:
        if ad in izin: continue
        T = alt(ad); hv = [i for i, g in enumerate(grup) if g in T]; hs = set(hv)
        F = [tuple(p.vertices) for p in ob.data.polygons if p.vertices[0] not in hs]
        if not hv or not F: continue
        agac = BVHTree.FromPolygons(K0, F)
        ilk = {i for i in hv if icinde(agac, K0[i]) > 0}
        for k in adim:
            poz(r, {ad: P[ad]}, k); K = konum()
            d = [x for x in (icinde(agac, K[i]) for i in hv if i not in ilk) if x > pay]
            if d: sonuc.append((ad, k, len(d), round(max(d), 1)))
    poz(r); return sonuc


def denetle(r, butce, boy=None, eksen='y', oran=(0.28, 0.42), simetrik=True, hareket=None, izin=(), haric=()):
    """Teslimden once. butce: (en az, en cok) LOD0 ucgen; boy: gercek olcu mm (+-%2); hareket: poz() sozlugu; haric: simetri disi kemikler."""
    S = []; U = []; ob = r['lod0']; poz(r)
    t0, t1 = tri_count(ob), tri_count(r['lod1'])
    if not butce[0] <= t0 <= butce[1]: S.append('LOD0 %d ucgen, butce %d-%d' % (t0, butce[0], butce[1]))
    if not oran[0] <= t1 / max(t0, 1) <= oran[1]: S.append('LOD1 orani %%%d, hedef %%%d-%d' % (round(100 * t1 / max(t0, 1)), oran[0] * 100, oran[1] * 100))
    for o in [ob, r['lod1']] + list(r['statik']):
        s, b = mesh_sorun(o); S += [o.name + ': ' + x for x in s]
        if b['sifir_yuz']: U.append('%s: %d sifir alanli yuz (Unity atar, sayi biraz duser)' % (o.name, b['sifir_yuz']))
        if b['kilcal']: U.append('%s: %d acik kenar, toplam %s mm, yeri %s mm: kilcal yarik, yakindan bak' % ((o.name,) + b['kilcal']))
        if b['cok_yuzlu_kenar']: U.append('%s: %d kenarda ikiden cok yuz (golgede leke var mi bak)' % (o.name, b['cok_yuzlu_kenar']))
        for i, ms in enumerate(o.material_slots):
            if ms.material is None: S.append('%s: %d. malzeme yuvasi bos' % (o.name, i))
    K = [v.co for v in ob.data.vertices]; e = 'xyz'.index(eksen)
    olcu = [(max(k[i] for k in K) - min(k[i] for k in K)) * 1000 for i in range(3)]
    if boy and abs(olcu[e] - boy) > boy * 0.02: S.append('boy %.1f mm, gercek %.1f mm' % (olcu[e], boy))
    vg = {g.index: g.name for g in ob.vertex_groups}
    if simetrik:
        xs = [v.co.x * 1000 for v in ob.data.vertices if vg[v.groups[0].group] not in haric]
        if abs(max(xs) + min(xs)) > max(3.0, 0.1 * (max(xs) - min(xs))): U.append('eksenden kacik: x %.1f .. %.1f mm (bilerekse simetrik=False)' % (min(xs), max(xs)))
    dolu = {vg[v.groups[0].group] for v in ob.data.vertices}
    for b in r['rig'].data.bones:
        if b.name not in dolu and not b.name.startswith(('Root', 'Socket', 'Grip')): S.append('kemige bagli geometri yok: ' + b.name)
    if hareket:
        for ad in hareket:
            if ad not in r['rig'].data.bones: S.append('hareket: kemik yok: ' + ad)
        for ad, k, n, d in hareket_carpisma(r, {a: v for a, v in hareket.items() if a in r['rig'].data.bones}, izin=izin):
            S.append('%s yolun %%%d noktasinda baska parcaya giriyor: %d kose, en derin %.1f mm' % (ad, k * 100, n, d))
    say = {}
    for p in ob.data.polygons: say[p.material_index] = say.get(p.material_index, 0) + 1
    print('=' * 70); print('%s  LOD0 %d  LOD1 %d (%%%d)  en %.1f  boy %.1f  yukseklik %.1f mm' % (r['ad'], t0, t1, round(100 * t1 / max(t0, 1)), *olcu))
    print('MALZEME YUZLERI', {ob.material_slots[i].name: n for i, n in sorted(say.items())})
    print('KEMIKLER', ', '.join(b.name for b in r['rig'].data.bones))
    print('EN PAHALI PARCALAR', sorted(((n, a) for a, n in r['ucgen0'].items()), reverse=True)[:6])
    for u in U: print('UYARI', u)
    print('SORUN YOK' if not S else 'SORUNLAR:\n  - ' + '\n  - '.join(S), flush=True)
    return S


# ------------------------------------------------------------------ goruntu
YON = {'sag': (-1, 0, 0), 'sol': (1, 0, 0), 'on': (0, -1, 0), 'arka': (0, 1, 0), 'ust': (0, 0, 1), 'alt': (0, 0, -1),
       'on34': (0.72, -0.55, 0.36), 'arka34': (-0.60, 0.68, 0.40), 'oyuncu': (0.50, 0.78, 0.38), 'alt34': (0.6, -0.5, -0.5)}


class Studyo:
    """s = Studyo(r, klasor); s.cek('sag'); s.cek('on34', gri=True); s.hepsi(hareket). Kiyas icin: s.kiyas_icin() -> foto.py karsilastir."""

    def __init__(self, r, klasor, guc=1.0):
        """guc: isik carpani. Koyu metal / polimer modelde 1.9 ver (tirtik ve yivler okunsun), acik renkte 1.0 birak."""
        self.guc = guc; self.r = r; self.k = klasor; os.makedirs(klasor, exist_ok=True); sc = self.sc = bpy.context.scene
        for o in [o for o in bpy.data.objects if o.name.split('.')[0] in ('kam', 'isik')]: bpy.data.objects.remove(o, do_unlink=True)     # kayitli dosya yeniden acilinca isik ikiye katlanmasin
        self.cam = bpy.data.objects.new('kam', bpy.data.cameras.new('kam')); sc.collection.objects.link(self.cam); sc.camera = self.cam
        w = bpy.data.worlds.new('fon'); w.use_nodes = True; sc.world = w
        next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND').inputs[0].default_value = tuple(lin(v) for v in (.60, .64, .66)) + (1,)
        sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'
        self.isik = []
        for guc, boy, yer in ((150, 0.5, (-1.7, 2.0, 1.0)), (45, 2.4, (1.9, -0.5, 1.3)), (110, 0.9, (0.8, 1.2, -1.6))):
            l = bpy.data.lights.new('isik', 'AREA'); l.shape = 'DISK'; o = bpy.data.objects.new('isik', l); sc.collection.objects.link(o)
            self.isik.append((o, guc, boy, Vector(yer)))

    def _motor(self, gri):
        sc = self.sc
        if gri:
            sc.render.engine = 'BLENDER_WORKBENCH'; h = sc.display.shading; h.light = 'STUDIO'; h.color_type = 'SINGLE'
            h.single_color = (.62, .62, .62); h.show_cavity = True; h.cavity_type = 'BOTH'; return
        for e in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
            try: sc.render.engine = e; break
            except TypeError: pass
        for k, v in (('use_shadows', True), ('use_raytracing', True), ('fast_gi_method', 'AMBIENT_OCCLUSION_ONLY'), ('fast_gi_distance', 0.02), ('taa_render_samples', 32)):
            try: setattr(sc.eevee, k, v)
            except Exception: pass

    def cek(self, yon, ad=None, ob=None, gri=False, res=(1600, 1000), pay=1.1, bolge=None, saydam=False):
        """yon: YON anahtari ya da vektor. sag/sol/on/ust ortografik, digerleri perspektif. bolge: ((x,y,z),(x,y,z)) mm yazim uzayi DEGIL, model uzayi m."""
        sc = self.sc; ob = ob or self.r['lod0']; bpy.context.view_layer.update(); self._motor(gri)
        for o in sc.objects:
            if o.type == 'MESH': o.hide_render = o is not ob
        if bolge: lo, hi_ = Vector(bolge[0]), Vector(bolge[1])
        else:
            me = _degerli(ob); K = [ob.matrix_world @ v.co for v in me.vertices]; bpy.data.meshes.remove(me)
            lo = Vector([min(k[i] for k in K) for i in range(3)]); hi_ = Vector([max(k[i] for k in K) for i in range(3)])
        c = (lo + hi_) / 2; boy = hi_ - lo; d = Vector(YON[yon] if isinstance(yon, str) else yon).normalized()
        self.cam.rotation_euler = (0, 0, math.radians(-90)) if d.z > .999 else (-d).to_track_quat('-Z', 'Y').to_euler()
        mw = self.cam.rotation_euler.to_matrix(); rx, ry, rz = mw.col[0], mw.col[1], mw.col[2]
        ex = sum(abs(rx[i]) * boy[i] for i in range(3)); ey = sum(abs(ry[i]) * boy[i] for i in range(3))
        en = max(ex, ey * res[0] / res[1]) * pay; cd = self.cam.data
        cd.sensor_fit = 'HORIZONTAL'                          # yoksa dik goruntude ortho_scale yanlis kenara uygulanir, model buyuk cikar
        dik = isinstance(yon, str) and yon in ('sag', 'sol', 'on', 'arka', 'ust', 'alt')
        cd.type = 'ORTHO' if dik else 'PERSP'; cd.ortho_scale = en; cd.lens = 85; cd.sensor_width = 36
        self.cam.location = c + d * (3.0 if dik else en * 85 / 36.0); cd.clip_start = 0.005; cd.clip_end = 60
        f = max(boy.length, 0.05) / 0.35                     # isik modelin boyuyla olceklenir (0.35 m referans)
        for o, guc, b, yer in self.isik:
            t = (rx * yer.x + ry * yer.y + rz * yer.z) * f; o.location = c + t; o.rotation_euler = (-t).to_track_quat('-Z', 'Y').to_euler()
            o.data.energy = guc * self.guc * f * f; o.data.size = b * f
        sc.render.resolution_x, sc.render.resolution_y = res; sc.render.film_transparent = saydam
        sc.render.image_settings.color_mode = 'RGBA' if saydam else 'RGB'
        yol = os.path.join(self.k, '%s_%s.png' % (self.r['ad'], ad or yon)); sc.render.filepath = yol; bpy.ops.render.render(write_still=True)
        return {'c': tuple(c), 'right': tuple(rx), 'up': tuple(ry), 'scale': en, 'res': tuple(res), 'lo': tuple(lo), 'hi': tuple(hi_), 'yol': yol}

    def hepsi(self, hareket=None, res=(1400, 900)):
        """Onay takimi: iki yan, on ve arka ceyrek (gri ve renkli), oyuncu gozu, uzak surum, hareket pozu."""
        poz(self.r)
        for y in ('sag', 'sol'): self.cek(y, res=res)
        for y in ('on34', 'arka34'): self.cek(y, res=res); self.cek(y, y + '_gri', gri=True, res=res)
        self.cek('oyuncu', res=res); self.cek('on34', 'lod1', ob=self.r['lod1'], res=res)
        if hareket: poz(self.r, hareket); self.cek('on34', 'hareket', res=res); poz(self.r)

    def kiyas_icin(self, res=(2000, 1300)):
        """foto.py karsilastir'in okudugu goruntuler + meta.json (sag, sol; saydam kopyalariyla)."""
        poz(self.r); m = {}
        for y, k in (('sag', 'right'), ('sol', 'left')):
            m[k] = self.cek(y, res=res); self.cek(y, y + '_a', res=res, saydam=True)
        m['lo'], m['hi'] = m['right']['lo'], m['right']['hi']; m['len'] = m['hi'][1] - m['lo'][1]
        json.dump({self.r['ad']: m}, open(os.path.join(self.k, 'meta.json'), 'w', encoding='utf-8'), indent=1)


# ------------------------------------------------------------------ disa aktarma
def _export(objs, active, path, types, bake=False):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    for o in bpy.context.view_layer.objects: o.select_set(False)
    state = [(o, o.hide_viewport, o.hide_get()) for o in objs]
    for o in objs: o.hide_viewport = False; o.hide_set(False); o.select_set(True)
    bpy.context.view_layer.objects.active = active
    bpy.context.view_layer.update()
    with bpy.context.temp_override(selected_objects=objs, active_object=active, object=active):
        bpy.ops.export_scene.fbx(filepath=path, use_selection=True, object_types=types,
                                 apply_unit_scale=True, apply_scale_options='FBX_SCALE_UNITS', global_scale=1.0,
                                 axis_forward='-Z', axis_up='Y', bake_space_transform=bake, use_space_transform=True,
                                 use_mesh_modifiers=True, mesh_smooth_type='OFF', use_tspace=False, use_triangles=False,
                                 add_leaf_bones=False, primary_bone_axis='Y', secondary_bone_axis='X',
                                 use_armature_deform_only=False, armature_nodetype='NULL',
                                 bake_anim=False, use_custom_props=False, path_mode='AUTO')
    for o, hv, hg in state: o.hide_viewport = hv; o.hide_set(hg); o.select_set(False)
    return path


def export_rig(rig, meshes, path):
    """Iskelet + LOD meshleri tek FBX (dinlenme pozunda, orijinde). Kemik ekseni Y/X: Unity'de kemik yerel +Z = namlu, +Y = yukari.
    Unity iceri aktarma: Animation Type = Generic, Avatar = None, Bake Axis Conversion KAPALI (acilirsa model 180 derece doner)."""
    keep = rig.matrix_world.copy(); rig.matrix_world = Matrix.Identity(4)
    poses = [(pb, pb.location.copy(), pb.rotation_euler.copy(), pb.scale.copy()) for pb in rig.pose.bones]
    for pb in rig.pose.bones: pb.location = (0, 0, 0); pb.rotation_euler = (0, 0, 0); pb.rotation_quaternion = (1, 0, 0, 0); pb.scale = (1, 1, 1)
    _export([rig] + list(meshes), rig, path, {'ARMATURE', 'MESH'})
    for pb, l, r, s in poses: pb.location = l; pb.rotation_euler = r; pb.scale = s
    rig.matrix_world = keep
    return path


def export_static(ob, path):
    """Iskeletsiz kucuk model (yere dusen sarjor): pivotu orijinde, donussuz."""
    par = ob.parent; keep = ob.matrix_basis.copy(); inv = ob.matrix_parent_inverse.copy()
    ob.parent = None; ob.matrix_basis = Matrix.Identity(4)
    _export([ob], ob, path, {'MESH'}, bake=True)
    ob.parent = par; ob.matrix_parent_inverse = inv; ob.matrix_basis = keep
    return path


def disa_aktar(r, klasor, ek=()):
    """SK_<ad>.fbx (iskelet + iki LOD) ve her iskeletsiz model icin SM_*.fbx. Unity ayarlari: references/unity.md
    ek: SK dosyasina girecek ek meshler (ayri cam gibi); ebeveyni yoksa iskelete baglanir."""
    poz(r); r['lod1'].hide_render = False; ad = r['lod0'].name[:-5]
    for o in ek:
        if not o.parent: o.parent = r['rig']
    yol = [export_rig(r['rig'], [r['lod0'], r['lod1'], *ek], os.path.join(klasor, ad + '.fbx'))]
    yol += [export_static(o, os.path.join(klasor, o.name + '.fbx')) for o in r['statik']]
    r['lod1'].hide_render = True; print('FBX', yol, flush=True); return yol


def blend_kaydet(yol): bpy.ops.wm.save_as_mainfile(filepath=yol, compress=True)
