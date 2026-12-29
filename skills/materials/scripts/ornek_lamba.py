# -*- coding: utf-8 -*-
"""Ornek: gaz lambasi. Cam (ayri nesne, isli), isik veren alev, duz yuzeyde soyulmus boya, paslanmis celik. Sise, fener, gosterge, vitrin icin bunu kopyala.
    python blender_sira.py --agir --bekle 3000 --sure 500 -- --factory-startup --python-exit-code 1 -P ornek_lamba.py -- <cikti> [doku_px 1024] [render_px 560]"""
import bpy, sys, os, math; sys.dont_write_bytecode = True; sys.path.insert(0, os.environ['BLENDWRIGHT_SKILLS'] + '/materials/scripts' if os.environ.get('BLENDWRIGHT_SKILLS') else os.path.dirname(os.path.abspath(__file__)))
from malzeme import *; from sahne import *; from pisir_malzeme import *; from atlas import fbx; import esya; from esya import sy; from mathutils import Matrix
# m0 boya, m1 celik, m2 pirinc, m3 fitil, m4 delik, m5 alev
def lamba():
    p = sy.Part('lamba', sharp=35); T = Matrix.Translation; R = Matrix.Rotation; kt, kw, kb = .0075, .0013, .0019; sg = 40
    p.lathe([(0, 0), (.066, 0), (.070, .002), (.072, .006), (.075, .0085), (.075, .0115), (.072, .014), (.072, .034), (.0705, .038), (.064, .0425), (.048, .0475), (.036, .051), (0, .051)], 'm0', seg=sg)
    p.lathe([(0, .050), (.034, .050), (.0355, .052), (.0345, .055), (.028, .057), (.027, .063), (0, .063)], 'm2', seg=sg)
    p.lathe([(0, .061), (.043, .061), (.046, .063), (.046, .070), (.0445, .070), (.044, .0665), (0, .0665)], 'm1', seg=sg)
    p.lathe([(0, .066), (.022, .066), (.0215, .071), (.015, .079), (.009, .082), (0, .082)], 'm2', seg=24)
    p.lathe([(0, .0885), (.004, .090), (.0072, .096), (.0068, .104), (.0040, .114), (.0014, .123), (0, .127)], 'm5', seg=16); p.box(-.006, .006, -.0012, .0012, .079, .0885, 'm3', bevel=.0004)
    p.lathe([(0, .163), (.038, .163), (.0425, .165), (.043, .171), (.036, .182), (.031, .188), (.030, .194), (.030, .228), (0, .228)], 'm0', seg=sg)
    p.lathe([(0, .225), (.040, .225), (.0435, .227), (.0435, .231), (.036, .238), (.022, .244), (.006, .2475), (0, .2475)], 'm0', seg=sg)
    for i in range(9):
        a = 2 * math.pi * (i + .5) / 9; c, s = math.cos(a), math.sin(a); p.cyl((.027 * c, .027 * s, .2185), (.0303 * c, .0303 * s, .2185), .0036, 'm4', seg=10)
    for s in (1, -1):
        p.sweep(sy.bez((s * .054, 0, .038), (s * .072, 0, .064), (s * .090, 0, .056), (s * .090, 0, .086), 6) + sy.bez((s * .090, 0, .160), (s * .090, 0, .200), (s * .068, 0, .209), (s * .027, 0, .209), 8), kt, 'm0', seg=12)
        p.cyl((s * .088, 0, .150), (s * (.0995 + kb), 0, .150), .0052, 'm1', seg=12)
    x = .0985; p.sweep([(x, 0, .149), (x, 0, .19)] + [(x * math.cos(t), 0, .20 + .10 * math.sin(t)) for t in (math.pi * i / 18 for i in range(19))] + [(-x, 0, .19), (-x, 0, .149)], kb, 'm1', seg=8)
    p.sweep([(x * math.cos(t), 0, .20 + .10 * math.sin(t)) for t in (math.radians(66 + 6 * i) for i in range(9))], kb * 2.1, 'm1', seg=10)
    for z, r in ((.094, .0487), (.137, .0475)): p.torus((0, 0, z), r + kw * .6, kw, 'm1', seg=36, tube=6)
    n = 6
    for i in range(n):
        a = 2 * math.pi * (i + .5) / n; c, s = math.cos(a), math.sin(a); q = sy.bez((.0452, 0, .0685), (.0485, 0, .085), (.053, 0, .100), (.051, 0, .115), 4) + sy.bez((.051, 0, .115), (.050, 0, .135), (.041, 0, .150), (.039, 0, .167), 4)[1:]
        p.sweep([(v.x * c, v.x * s, v.z) for v in q], kw, 'm1', seg=6)
    p.push(R(math.radians(-38), 4, 'Z') @ T((.054, 0, .045)) @ R(math.radians(18), 4, 'Y')); p.lathe([(0, -.005), (.0105, -.005), (.0105, .002), (.0130, .0025), (.0130, .009), (.0112, .0108), (0, .0108)], 'm2', seg=20); p.pop()
    p.cyl((0, -.026, .0575), (0, -.062, .0575), .0016, 'm2', seg=8); p.push(T((0, -.060, .0575)) @ R(math.pi / 2, 4, 'X')); p.lathe([(0, 0), (.0085, 0), (.0095, .001), (.0095, .003), (.0085, .004), (0, .004)], 'm2', seg=18); p.pop()
    return esya.tek_ag(p, 'SM_Lamba')
def cam():
    p = sy.Part('cam', sharp=50); D = sy.bez((.030, 0, .0672), (.036, 0, .082), (.046, 0, .092), (.046, 0, .114), 6) + sy.bez((.046, 0, .114), (.046, 0, .138), (.031, 0, .146), (.030, 0, .1625), 7)[1:]
    A = [(v.x, v.z) for v in D]; p.lathe(A + [(r - .0018, z) for r, z in A[::-1]], 'm0', seg=40, closed=True); return esya.tek_ag(p, 'SM_Lamba_Cam')

if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]; C = os.path.abspath(a[0]); px = int(a[1]) if len(a) > 1 else 1024; rp = int(a[2]) if len(a) > 2 else 560; [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]; S = Sahne(C, rp, 64); L = lamba(); G = cam()
    KADRAJ = {'on': dict(yon=(1, -1.6, .5)), 'yakin': dict(yon=(.5, -1.6, .7), hedef=(.01, -.05, .035), en=.13), 'fanus': dict(yon=(.6, -1.6, .25), hedef=(0, 0, .125), en=.15)}
    def cek(ek): return {n: (S.bak([L, G], **k), S.cek('lamba_%s_%s' % (n, ek)))[1] for n, k in KADRAJ.items()}
    uv_sert(L, px, az=gizli(L)); uv_denetle(L, px, pay_px(px)); yog = px / doku_boyu(L, 1.)[0]; h = ag_haritasi(L, px, 64); K = dict(boy=max(L.dimensions), yog=yog, harita=h); gp = px // 2; uv_sert(G, gp); gh = ag_haritasi(G, gp, 64); gy = gp / doku_boyu(G, 1.)[0]; print('yogunluk govde %.0f cam %.0f piksel/m' % (yog, gy))
    SURTEN = [((.05, -.05, .005), .05), ((-.07, 0, .01), .05), ((.02, -.07, .025), .035), ((.09, 0, .13), .05), ((-.09, 0, .18), .04), ((0, -.02, .24), .05), ((0, .07, .02), .04)]
    DARBE = [((.045, -.058, .024), .034), ((-.03, -.068, .03), .016), ((.097, 0, .125), .03), ((-.095, -.004, .185), .022), ((.018, -.03, .243), .026), ((.02, -.034, .176), .014), ((-.02, .07, .025), .035)]      # yaricaplar farkli: lekeler ayni boyda olmasin
    def boya(): m = hazir('boyali', 'L_boya', renk='#2F5F5C', **K); m.asinma(.52, renk='#B9B8B6', astar='#7A3E2A', bolge=SURTEN, derin=.00025); m.soyul(DARBE); m.cizik(.30, '#6E8F88', 0., .6, bolge=[((0, -.07, .02), .06)]); m.kir(.42, bolge=[((0, 0, 0), .05)]); m.toz(.6); return m
    def celik(): m = hazir('celik', 'L_celik', renk='#BDBEC0', ruf=.34, **K); m.pas(.45, bolge=[((0, 0, .075), .07), ((.1, 0, .16), .05), ((-.1, 0, .16), .05), ((0, 0, .30), .04)]); return m
    def pirinc(): m = hazir('pirinc', 'L_pirinc', **K); m.kir(.35, '#2E2418'); return m
    def fitil(): return hazir('kumas', 'L_fitil', renk='#2A2622', **K)
    def delik(): return hazir('polimer', 'L_delik', renk='#222120', ruf=.75, **K)
    def alev(): m = Mal('L_alev', renk='#201008', ruf=.9, **K); z = m.n('ShaderNodeSeparateXYZ', {0: m.obj}).outputs[2]; m.isik(m.rampa(m.ara(z, .089, .127, yum=False), [(0, '#3A6AD8'), (.16, '#FF9A2E'), (.45, '#FFE08A'), (1, '#FF7A1E')]), guc=3.); return m
    for s, f in zip(L.material_slots, (boya, celik, pirinc, fitil, delik, alev)): m = f(); print(m.m.name, (denetle(m) if m.tur else '') or 'tamam'); s.material = m.bitir()
    # cam: kir() ve toz() gecirgenligi kendisi kapatir. Is ustte ve dipte
    m = hazir('cam', 'L_cam', boy=.1, yog=gy, harita=gh); z = m.n('ShaderNodeSeparateXYZ', {0: m.obj}).outputs[2]; m.ustune(m.f('MAXIMUM', m.carp(m.ara(z, .128, .163), m.ara(m.gur(.022, 4.), .30, .66), .75), m.carp(m.ara(z, .082, .068), m.ara(m.gur(.012, 4.), .35, .7), .5)), '#2A211A', 0., .8); G.material_slots[0].material = m.bitir()
    Y = cek('yordamsal'); pisir_hepsi(L, h, C, 'Lamba', px); L.data.materials.clear(); L.data.materials.append(pismis('Lamba', C)); [setattr(f, 'material_index', 0) for f in L.data.polygons]; P = cek('pismis'); [fark(Y[n], P[n]) for n in Y]      # cam ikisinde de yordamsal: olculen govde
    pisir_hepsi(G, gh, C, 'LambaCam', gp, normal=False, saydam=.04); G.material_slots[0].material = pismis('LambaCam', C, saydam=True); U = cek('saydam'); [fark(Y[n], U[n]) for n in U]                     # Unity'ye benzer: kirilma yok, fark buyuk cikar
    fbx([L, G], os.path.join(C, 'SM_Lamba.fbx'))
