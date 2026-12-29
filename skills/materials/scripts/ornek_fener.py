# -*- coding: utf-8 -*-
"""Ornek: eski metal el feneri, modelden FBX'e butun zincir: blendwright:hard-surface Model (iskelet, dugme kemigi, iki LOD, denetle) + ayri cam + model_pisir + disa_aktar.
Example: old metal hand flashlight, whole chain from model to FBX: blendwright:hard-surface Model (rig, button bone, two LODs, checks) + separate glass + model_pisir + disa_aktar.

    python blender_sira.py --agir --bekle 1500 --sure 900 -- --factory-startup --python-exit-code 1 -P ornek_fener.py -- <cikti/out> [doku_px 1024] [render_px 640]

Cikti / output: Fener.blend, SK_Fener.fbx, doku/*.png, bak/*.png (tarafsiz onizleme / neutral preview).
Sinirlar: Unity'de denenmedi; boya duz, ezik yok; referanssiz yapildi, olculer varsayimdir.
Limits: not tried in Unity; flat paint, no dents; made without a reference, the dimensions are assumed."""
import bpy, sys, os
sys.dont_write_bytecode = True
S = os.environ.get('BLENDWRIGHT_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2])
sys.path[:0] = [S + '/materials/scripts', S + '/hard-surface/scripts']
from sertyuzey import *
from malzeme import hazir
from sahne import Sahne
from pisir_malzeme import uv_sert, ag_haritasi, pisir_hepsi, pismis, doku_boyu, model_pisir

a = sys.argv[sys.argv.index('--') + 1:]; C = os.path.abspath(a[0]); px = int(a[1]) if len(a) > 1 else 1024; rp = int(a[2]) if len(a) > 2 else 640
PIVOT = (145.0, 0.0)                                    # tutan elin avuc merkezi (y, z) mm; on uc y = 0

temiz()
# gecici duz renkler (denetim icin); dokulu malzemeler asagida
palet({'Boya': ((.25, .34, .24), .45, 0.), 'Celik': ((.66, .67, .68), .32, .9), 'Ayna': ((.85, .86, .88), .12, 1.0), 'Dugme': ((.55, .10, .07), .5, 0.),
       'Pirinc': ((.78, .66, .40), .36, .85), 'Ic': ((.10, .10, .10), .8, 0.), 'Ampul': ((.90, .84, .64), .36, 0.)})


def halka(p, prof, mat):
    """(y, r) kapali profil -> Y ekseni etrafinda ici bos halka"""
    p.ylathe(prof, mat, z=0, seg=48, closed=True, cap=False, fix=True)


def kur(col, lod):
    m = Model(col, 'Fener', pivot=PIVOT, lod=lod)
    m.bone('Dugme', (0, 90, 24.0))
    p = m.part('Root', sharp=35)                        # govde borusu, tutus yivleri profilde
    prof = [(57, 0), (57, 19.0), (68, 19.0)]
    if hi():
        for i in range(9):
            y = 118.0 + 7.6 * i; prof += [(y, 19.0), (y + 1.2, 17.6), (y + 3.4, 17.6), (y + 4.6, 19.0)]
    else:
        for y in (118.0, 141.0, 164.0): prof += [(y, 19.0), (y + 1.4, 17.6), (y + 12.6, 17.6), (y + 14, 19.0)]
    p.ylathe(prof + [(198, 19.0), (198, 0)], 'Boya', z=0, seg=48); m.done(p)
    p = m.part('Root', sharp=35)                        # bas: ici bos, onden reflektor gorunur
    halka(p, [(5, 25.6), (5, 28.6), (8, 29.6), (30, 29.6), (33, 29.0), (50, 21.6), (53, 21.0), (60, 21.0), (60, 17.5), (42, 17.5), (37, 25.6)], 'Boya'); m.done(p)
    p = m.part('Root', sharp=35)                        # on cember ve iki bilezik
    halka(p, [(0.0, 26.2), (0.0, 29.6), (1.6, 31.2), (8.5, 31.2), (10.0, 29.9), (10.0, 29.2), (7.6, 29.2), (7.6, 25.4), (2.6, 25.4), (2.6, 26.2)], 'Celik')
    for y in (61.0, 190.0): halka(p, [(y, 18.4), (y, 20.4), (y + 1.0, 21.2), (y + 5.0, 21.2), (y + 6.0, 20.4), (y + 6.0, 18.4)], 'Celik')
    m.done(p)
    p = m.part('Root', sharp=35)                        # kuyruk kapagi
    prof = [(197, 0), (197, 20.6), (199, 21.6), (203, 21.6)]
    if hi():
        for i in range(4):
            y = 203.0 + 4.0 * i; prof += [(y, 21.6), (y + .8, 20.6), (y + 2.2, 20.6), (y + 3.0, 21.6)]
    p.ylathe(prof + [(220, 21.6), (224, 20.0), (226, 16.0), (226, 12.0), (224.5, 11.0), (224.5, 0)], 'Boya', z=0, seg=48); m.done(p)
    p = m.part('Root', sharp=45)                        # aski halkasi
    p.ylathe([(224, 0), (224, 7.0), (227, 6.4), (228, 4.0), (228, 0)], 'Celik', z=0, seg=24)
    p.torus((0, 232.5, 0), 6.6, 1.5, 'Celik', axis='x', seg=sg(24), tube=sg(8)); m.done(p)
    p = m.part('Root', sharp=50)                        # reflektor, soket, ampul
    ic = [(7.4, 25.5), (11, 22.2), (16, 18.3), (22, 14.4), (28, 10.9), (34, 8.0), (38, 6.4)]
    halka(p, ic + [(38, 8.6), (34, 10.2), (22, 16.2), (11, 24.2), (7.4, 26.0)], 'Ayna')
    p.ylathe([(36.5, 0), (36.5, 7.4), (41, 7.4), (43, 0)], 'Ic', z=0, seg=24)
    p.ylathe([(29.0, 0), (29.0, 3.6), (38, 3.6), (38, 0)], 'Pirinc', z=0, seg=16)
    p.ylathe([(18.0, 0), (18.8, 2.6), (21.6, 4.8), (25, 4.8), (28, 2.8), (29.6, 2.6), (29.6, 0)], 'Ampul', z=0, seg=16); m.done(p)
    p = m.part('Root', sharp=40)                        # anahtar tablasi (govdeye gomulu), iki vida
    R = [[(x, y, z) for x, y, _ in rrect(w, l, k, 0, 4, 0, 90)] for w, l, k, z in ((17, 40, 7, 15.0), (17, 40, 7, 20.6), (15.4, 38.4, 6.4, 21.6))]
    p.loft(R, 'Celik')
    for y in (74.5, 105.5):
        p.zcyl(20.8, 22.4, 2.2, 'Celik', 0, y, seg=12)
        if hi(): p.box(-1.6, 1.6, y - .3, y + .3, 22.3, 22.6, 'Ic')
    p.zcyl(21.0, 23.6, 8.0, 'Celik', 0, 90, seg=32, r1=7.4); m.done(p)
    p = m.part('Dugme', sharp=40)                       # basma dugmesi (oynar)
    p.push(Matrix.Translation((0, 90, 0))); p.lathe([(0, 22.8), (5.6, 22.8), (5.6, 26.4), (4.9, 27.6), (3.0, 28.3), (0, 28.5)], 'Dugme', seg=sg(28)); p.pop(); m.done(p)
    return m.finalize()


r = kur_lod(kur, 'Fener')
# cam: ayri nesne, ayri doku (govdeyle tek agda olmaz)
col = bpy.data.collections['COL_Model']
g = Model(col, 'Fener', pivot=PIVOT).sub(sharp=50)
g.ylathe([(3.2, 0), (3.5, 9), (4.2, 17), (5.4, 25.9), (6.8, 25.9), (5.6, 17), (4.9, 9), (4.6, 0)], 'Ic', z=0, seg=48)
g.name = 'SK_Fener_Cam'; cam = g.finish_w(col); cam.parent = r['rig']
denetle(r, butce=(8000, 16000), boy=240.6, hareket={'Dugme': ((0, -2.0, 0), (0, 0, 0))}, izin=('Dugme',))

# ---------------- dokular. Nesne koordinati (m): y = (y_mm - 145) / 1000, on uc -0.145
SURTEN = [((0, -.135, -.02), .04), ((0, -.135, .03), .022), ((0, -.02, -.02), .04), ((0, .02, .018), .035), ((0, .075, 0), .03), ((.022, -.112, .01), .03)]
DARBE = [((.027, -.130, .012), .020), ((-.012, -.125, -.027), .014), ((.020, -.045, .002), .012), ((-.019, -.070, .006), .009),
         ((.006, -.010, .019), .015), ((.021, .058, -.004), .011), ((-.015, .072, .014), .016)]


def boya(ad, K):
    m = hazir('boyali', ad, renk='#43593C', ruf=.44, **K)
    m.asinma(.80, renk='#A3A29C', ruf=.40, astar='#6E3A28', bolge=SURTEN, derin=.0003)
    m.soyul(DARBE, g=.38, renk='#8E8D88', astar='#6E3A28', boy=.006, ruf=.45)
    m.cizik(.35, '#8A9A78', 0., .6, bolge=[((0, -.12, 0), .05), ((0, .02, 0), .06)]); m.kir(.42); m.toz(.25); return m


def celik(ad, K):
    m = hazir('celik', ad, renk='#BDBEC0', ruf=.34, **K); m.kir(.40)
    m.pas(.26, bolge=[((0, -.140, -.03), .022), ((0, -.083, -.02), .018), ((0, .048, -.02), .02), ((0, .085, -.008), .012)]); return m


def pirinc(ad, K): m = hazir('pirinc', ad, **K); m.kir(.3); return m
def dugme(ad, K): m = hazir('polimer', ad, renk='#8C241A', ruf=.42, **K); m.kir(.30); return m


MALZEME = dict(Boya=boya, Celik=celik, Pirinc=pirinc, Dugme=dugme,
               Ayna=lambda ad, K: hazir('celik', ad, renk='#D4D6D8', ruf=.13, **K),
               Ic=lambda ad, K: hazir('polimer', ad, renk='#252423', ruf=.7, **K),
               Ampul=lambda ad, K: hazir('polimer', ad, renk='#E8D9A8', ruf=.36, **K))
T = C + '/doku'
model_pisir(r, MALZEME, T, 'Fener', px)
gp = 512; uv_sert(cam, gp); gh = ag_haritasi(cam, gp, 64)
m = hazir('cam', 'C_cam', boy=.052, yog=gp / doku_boyu(cam, 1.)[0], harita=gh); m.kir(.20, '#6A5D48')
cam.data.materials.clear(); cam.data.materials.append(m.bitir()); [setattr(f, 'material_index', 0) for f in cam.data.polygons]
pisir_hepsi(cam, gh, T, 'FenerCam', gp, normal=False, saydam=.045)          # mercek: .10 sut gibi durdu
son = pismis('FenerCam', T, saydam=True); son.name = 'M_FenerCam'; cam.data.materials.clear(); cam.data.materials.append(son)

disa_aktar(r, C, ek=[cam])
Sh = Sahne(C + '/bak', rp, 48)
for ad, k in (('on', dict(yon=(1, -1.2, .7))), ('arka', dict(yon=(-1, 1.1, .5))), ('yakin', dict(yon=(1, -.8, .7), hedef=(0, -.105, .008), en=.11))):
    Sh.bak([r['lod0'], cam], **k); Sh.cek(ad)
Sh.bak([r['lod1'], cam], yon=(1, -1.2, .7)); Sh.cek('lod1')
bpy.data.objects.remove(Sh.kam)
r['lod0'].hide_render = cam.hide_render = False; r['lod1'].hide_render = True
blend_kaydet(C + '/Fener.blend'); bpy.ops.file.make_paths_relative(); blend_kaydet(C + '/Fener.blend')
