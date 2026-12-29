# -*- coding: utf-8 -*-
"""Sarkan tac: salkim sogut / weeping willow crown with hanging strands. Notes: references/yaprak.md (TR: references/tr/yaprak.md).

    yol = atlas(klasor)                        # bitki_atlas.png with willow leaves and the two strand cards
    A = salkim_kur(boy=7, tohum=3)             # [LOD0, LOD1, LOD2], each an Ag, same as agac_kur
    golge_kopya(o, yol)                        # Blender preview only: alpha shadow copy of the cards
EN: the atlas uses slot 'cam1' for the near strand and 'cam0' for the far one, so a pine (cam_kur) cannot share this atlas.
TR: atlas yakin tel icin 'cam1', uzak tel icin 'cam0' yuvasini kullanir; cam (cam_kur) bu atlasi paylasamaz.
Faults / kusurlar: strands too regular (teller fazla duzenli), LOD0 over the tree budget (butceyi asar), not tried in Unity (Unity'de denenmedi)."""
import bpy, bmesh, math, os, numpy as np
import doku, iskelet, bitki
from bitki import Ag, Govde, birim, kartlar, kart_ekle, ic_hacim, fibonacci, LOD_KART
from doku import S, yuva, c

YAKIN, UZAK = 'cam1', 'cam0'                                            # atlas slots of the strand cards
YAPRAK = ((104, 136, 46), (192, 208, 96))                               # crown leaf (base, tip), sRGB
TEL = ((110, 140, 50), (188, 204, 100))                                 # strand leaf (base, tip), sRGB
UZUN = 4.6                                                              # strand length (m, at boy=7) that maps to the whole card height

def tel_ciz(T, x, y1, tohum, oran, n=58, boy=.066, renk=TEL):
    """One strand on a card: thin stem with narrow leaves. y=0 is the top (attached end) in the mesh.
    oran: world width per slot width / world length per slot height; wrong value turns leaves into lines."""
    rng = np.random.default_rng(tohum); r0, r1 = c(*renk[0]), c(*renk[1])
    doku.cizgi(T, (x, 0), (x, y1 - .02), .0028, c(122, 118, 58), oran)
    for i in range(n):
        y = .01 + (y1 - .05) * i / (n - 1); s = (-1) ** i; k = rng.uniform(.74, 1.16)
        doku.yaprak_ciz(T, (x, y), s * rng.uniform(146, 166), boy * rng.uniform(.8, 1.2), boy * .21, (r0 * k, r1 * k), oran, egri=s * .10, a=.5, b=.8, sade=True, golge=.2)

def tel_karti(tohum=5, renk=TEL):
    """Near card (LOD0): one strand."""
    T = doku.tuval(); tel_ciz(T, .5, .95, tohum, .25, renk=renk); return doku.kucult(T)

def uclu_karti(tohum=3, renk=TEL):
    """Far card (LOD1/2): three strands side by side, so the card widens without the leaves growing."""
    T = doku.tuval()
    for k, (x, y) in enumerate(((.20, .86), (.50, .95), (.80, .80))): tel_ciz(T, x, y, tohum + k, .19, n=46, boy=.080, renk=renk)
    return doku.kucult(T)

def atlas(klasor, ad='bitki_atlas', yaprak=YAPRAK, tel=TEL, renk=None):
    """doku.atlas with narrow willow leaves and the two strand cards. renk: PALET changes (grass etc.)."""
    r = (c(*yaprak[0]), c(*yaprak[1]))
    ozel = {'yaprak%d' % i: doku.yaprak_karti(11 + i, 34, renk=r, boy=(.19, .27), en=.24) for i in range(4)}
    ozel[YAKIN] = tel_karti(renk=tel); ozel[UZAK] = uclu_karti(renk=tel)
    return doku.atlas(klasor, ad, yaprak=yaprak, ic=((64, 90, 36), (112, 140, 56)), renk=renk, ozel=ozel)

def tel_yolu(p0, d, disa, zson, m, salin):
    """Path of one strand: arcs outward from p0 along d, then falls to height zson. m points."""
    L = max(.3, p0[2] - zson); t = np.linspace(0, 1, m); y = np.array([-d[1], d[0], 0])
    out = disa * (1 - (1 - np.minimum(t * 2.2, 1)) ** 2) + disa * .15 * t
    z = p0[2] + .22 * disa * np.sin(np.minimum(t * 3, 1) * np.pi) - L * t ** 1.35
    return np.array([p0[0], p0[1], 0]) + d * out[:, None] + y * (salin * np.sin(t * 3.0))[:, None] + np.array([0, 0, 1.]) * z[:, None]

def ruzgar_rengi(z0, H, t, ao):
    """Vertex color of a strand. R: the attached end gets the same weight a branch has at that height (z0/H)^2,
    then grows toward the tip. G: 0 (no card phase, or the strand leaves the crown). B: flutter."""
    zk = np.clip(z0 / H, 0, 1) ** 2
    return np.c_[np.clip(zk + .35 * t ** 1.5, 0, 1), t * 0, t * .8, ao]

def iskelet_kur(tohum):
    """Short thick trunk with steep limbs. Ends of the limbs are bent outward and down. H = 1."""
    T, kok, p = iskelet.agac('kahraman', tohum, b=.36, d=.135, egim=7, s=.3, burul=130, dal=6, y=(.24, .34), aci=(52, 20), boy=(.36, .46), oran=.58, kad=2, lider=.7, kalk=.15, kirik=.12, kokR=3.0, taban=.8)
    olc = .84 / max(K[:, 2].max() for K, r, k in T)
    T = [(K * olc, r * olc, k) for K, r, k in T]; kok = [(K * olc, r * olc, k) for K, r, k in kok]; p = dict(p, d=p['d'] * olc); ek = []
    for K, r, k in T[1:]:
        u = K[-1]; d = np.array([u[0], u[1], 0])
        if k != 1 or np.linalg.norm(d) < .04: continue
        d = birim(d); P = np.array([u, u + d * .07 + [0, 0, .035], u + d * .13 + [0, 0, .015], u + d * .17 - [0, 0, .05]]); ek.append((P, np.array([r[-1], r[-1] * .8, r[-1] * .6, .0028]), 2))
    return T + ek, kok, p

def salkim_kur(boy=7., tohum=3, ucgen=1600, lob=(.7, 1.9, 1.1, 2.4, .8, 1.5, 2.1, .9, 1.7), kubbe=470):
    """Returns [LOD0, LOD1, LOD2] Ag. boy: tree height in meters (tested at 7 only). lob: bottom height (m at boy=7)
    of each strand lobe around the crown; unequal values scallop the hem. kubbe: candidate strand roots on the dome."""
    H = boy; s = H / 7.; rng = np.random.default_rng(tohum + 100); T, kok, p = iskelet_kur(tohum)
    G = Govde(T, kok, p, H, vox=.024 * s); G.H = H
    tm = np.array([0, 0, H * .66]); tr = np.array([H * .46, H * .46, H * .34])
    kokler = []                                                          # strand roots: along the limbs ...
    for K, r, k in T[1:]:
        K = K * H
        for i in range(len(K) - 1):
            a, b = K[i], K[i + 1]
            for j in range(int(np.linalg.norm(b - a) / (.16 * s))):
                q = a + (b - a) * rng.random()
                if q[2] > H * .50 and np.hypot(q[0], q[1]) > H * .08: kokler.append(q)
    kokler = [kokler[i] for i in rng.permutation(len(kokler))][:90]
    for v in fibonacci(kubbe) + rng.normal(0, .05, (kubbe, 3)):          # ... and on the crown dome
        v = birim(v)
        if v[2] > -.05: kokler.append(tm + v * tr * rng.uniform(.72, 1.0))
    teller = []
    a0 = rng.uniform(0, 6.28); LOB = [(a0 + i * 2 * np.pi / len(lob) + rng.uniform(-.2, .2), z) for i, z in enumerate(lob)]
    for q in kokler:
        rad = np.array([q[0], q[1], 0]); a = math.atan2(rad[1], rad[0]) + rng.uniform(-.1, .1)
        la, lz = min(LOB, key=lambda l: abs((a - l[0] + math.pi) % (2 * math.pi) - math.pi)); fark = (la - a + math.pi) % (2 * math.pi) - math.pi; a += .45 * fark
        d = np.array([math.cos(a), math.sin(a), 0]); rr = np.linalg.norm(rad) / tr[0]
        disa = rng.uniform(.25, .65) * (1 - .4 * min(rr, 1)) * s
        zson = (lz + rng.uniform(-.3, .5) + 1.1 * abs(fark)) * s if rr > .55 else rng.uniform(2.4, 3.8) * s
        if q[2] - zson < .9 * s: zson = q[2] - .9 * s
        teller.append((q, d, disa, zson, rng.uniform(.30, .40) * s, rng.uniform(-.09, .09) * s, rng.random(), rng.uniform(-.7, .7), rng.random() < .5))
    teller = [teller[i] for i in rng.permutation(len(teller))]
    ku = [(np.array([0, 0, H * .84]), np.array([1.25, 1.25, .85]) * s)]  # leaf clusters that close the top
    a0 = rng.uniform(0, 6.28)
    for i in range(5):
        a = a0 + i * 2 * np.pi / 5 + rng.uniform(-.25, .25); R = rng.uniform(1.4, 1.8) * s; q = rng.uniform(.75, 1.0) * s
        ku.append((np.array([math.cos(a) * R, math.sin(a) * R, H * rng.uniform(.68, .76)]), np.array([q, q, q * .72])))
    KT = kartlar(ku, .95 * s, rng, 2.6, kalkik=(8, 36), H=H, alt=-.55, ort=.5)
    O = []
    # per LOD: card (share, scale, single quad) | trunk (tri share, branch level, inner detail) | strands (share, width x, points)
    for q_, (co, bu, sa), (go, kad, det), (to, tw, m) in zip(range(3), LOD_KART, ((1., 9, 2), (.45, 1, 1), (.16, 1, 1)), ((1., 1., 6), (.36, 2.3, 4), (.17, 3.4, 3))):
        A = Ag(); A.ekle(**G.dusuk(int(ucgen * go), kad, ku))
        ic_hacim(A, ku, H, oran=.55, det=1); kart_ekle(A, KT, co, bu, sa)
        u0, v0, u1, v1 = yuva(YAKIN if q_ == 0 else UZAK); um = (u0 + u1) / 2; ug = (u1 - u0) * (.16 if q_ == 0 else .48)
        for q, d, disa, zson, en, salin, faz, dn, ay in teller[:int(len(teller) * to)]:
            P = tel_yolu(q, d, disa, zson, m, salin); t = np.linspace(0, 1, m); yan = np.array([-d[1], d[0], 0]); yan = yan * math.cos(dn) + d * math.sin(dn)
            w = en / 2 * tw * np.interp(t, [0, .15, .8, 1], [.7, 1, 1, .8])
            V = np.vstack([P - yan * w[:, None], P + yan * w[:, None]]); V[:, 2] = np.maximum(V[:, 2], .25 * s)
            F = [(i, m + i, m + i + 1, i + 1) for i in range(m - 1)]
            N = birim(.7 * birim((V - tm) / tr ** 2) + .3 * birim(d + [0, 0, .25]) + [0, 0, .28])
            uL, uR = (um + ug, um - ug) if ay else (um - ug, um + ug)
            boyu = np.linalg.norm(np.diff(P, axis=0), axis=1).sum(); tv = v0 + (v1 - v0) * (.96 - min(.95, boyu / (UZUN * s)) * (1 - t))   # tip at the card tip: same leaf size on short and long strands
            U = np.c_[np.r_[np.full(m, uL), np.full(m, uR)], np.tile(tv, 2)]
            AO = (.55 + .45 * S(np.linalg.norm((V - tm) / tr, axis=1), .45, 1.0)) * (.82 + .18 * faz)
            A.ekle(V, F, N, U, ruzgar_rengi(q[2], H, np.tile(t, 2), AO), np.c_[np.full(2 * m, faz), S(V[:, 2], s, H)])
        O.append(A)
    print('  salkim: %d tel, boy %.2f m, ucgen %s' % (len(teller), max(v[:, 2].max() for v in O[0].V), [a.ucgen() for a in O]))
    return O

def golge_kopya(o, atlas_yolu):
    """Blender preview only. bitki.malzeme lets no card cast a shadow (only the inner volume does), so a hanging
    crown leaves a few small blobs on the ground. This adds a camera-invisible copy of the atlas faces whose
    alpha casts the shadow. In Unity do not use it: set _KartGolge 1 on that atlas material (not tried)."""
    m = bpy.data.materials.get('golge')
    if not m:
        m = bpy.data.materials.new('golge'); m.use_nodes = True; t = m.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); x = t.nodes.new('ShaderNodeTexImage'); x.image = bpy.data.images.load(atlas_yolu, check_existing=True); t.links.new(x.outputs[1], b.inputs['Alpha']); m.surface_render_method = 'DITHERED'
    k = o.copy(); k.data = o.data.copy(); k.name = o.name + '_golge'; bm = bmesh.new(); bm.from_mesh(k.data); i = [j for j, mm in enumerate(k.data.materials) if mm.name.startswith('Bitki')][0]; bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index != i], context='FACES'); bm.to_mesh(k.data); bm.free()
    k.data.materials[i] = m; k.visible_camera = False; bpy.context.scene.collection.objects.link(k); return k
