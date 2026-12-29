# -*- coding: utf-8 -*-
"""Kucuk dis mekan (kulube, agac, kaya, yol, uzak dag) kodla kurulur; ayni kadraj farkli saatlerde cekilir.
    python blender_sira.py -- --factory-startup --python-exit-code 1 -P ornek_cevre.py -- <klasor> [gunduz gunbatimi gece puslu] [--son]

EN: a small outdoor scene (cabin, trees, rocks, path, far mountains) built by code; the same framing rendered at different times of day.
Arguments: <folder> [gunduz (day) gunbatimi (sunset) gece (night) puslu (hazy)] [--son (final quality)]. kur() builds the scene, cek_saat() renders one time of day,
dag() adds a mountain ridge (it can be imported into your own scene)."""
import sys, os; sys.dont_write_bytecode = True; sys.path.insert(0, os.environ['BLENDWRIGHT_SKILLS'] + '/lighting/scripts' if os.environ.get('BLENDWRIGHT_SKILLS') else os.path.dirname(os.path.abspath(__file__)))
from isikrender import *; from cevre import *; from sunum import *
from mathutils import noise
def ag(ad, V, F, m, puruzsuz=False):
    me = bpy.data.meshes.new(ad); me.from_pydata(V, [], F); me.materials.append(m); o = bpy.data.objects.new(ad, me); sc().collection.objects.link(o)
    if puruzsuz: me.shade_smooth()
    return o
def kutu(ad, x0, x1, y0, y1, z0, z1, m): return ag(ad, [(x, y, z) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)], [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], m)
yol_x = lambda y: 3.2 * math.sin(y * .16 + .5) - .9 - y * .06
def yer(x, y):
    d = abs(x - yol_x(y)); z = .55 * noise.noise((x * .11, y * .11, 0)) + .12 * noise.noise((x * .5, y * .5, 3)); g = max(0, min(1, (d - .8) / 2.5)); z = z * g - .1 * (1 - g); r = math.hypot(x, y)
    k = math.hypot(x + 3.6, y - 6.5); q = max(0, min(1, (k - 3.2) / 3)); z *= q                                             # kulube duzlugu
    return z + max(0, r - 34) ** 1.3 * .05 * (.6 + .8 * noise.noise((x * .03, y * .03, 7)))
def boyali_yer():
    n = 150; b = 170; V = []; W = lambda i: (abs(i / n * 2 - 1) ** 1.9) * (1 if i * 2 > n else -1) * b
    for j in range(n + 1): V += [(W(i), W(j), yer(W(i), W(j))) for i in range(n + 1)]
    m = malzeme('ot', (.10, .17, .045), .9); nt = m.node_tree; p = next(x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED'); a = nt.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'renk'; nt.links.new(a.outputs['Color'], p.inputs['Base Color'])
    o = ag('Yer', V, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], m, True); c = o.data.color_attributes.new('renk', 'FLOAT_COLOR', 'POINT')
    for i, (x, y, z) in enumerate(V):
        d = abs(x - yol_x(y)); t = max(0, min(1, (d - .7 - .35 * noise.noise((x, y, 1))) / .5)); q = .5 + .5 * noise.noise((x * .3, y * .3, 5)); ot = Vector((.085 + .07 * q, .15 + .05 * q, .04)); top = Vector((.23, .165, .10)) * (.8 + .4 * q); r = ot * t + top * (1 - t); c.data[i].color = (*r, 1)
def kaya(x, y, s, m, t):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1); o = bpy.context.object; o.name = 'Kaya'
    for v in o.data.vertices: p = v.co.copy(); v.co = p * (1 + .38 * noise.noise(p * 1.1 + Vector((t, 0, 0))) + .10 * noise.noise(p * 3 + Vector((0, t, 0)))); v.co.z *= .68
    o.scale = (s, s * .85, s); o.rotation_euler[2] = t; o.location = (x, y, yer(x, y) + .15 * s); o.data.materials.append(m)
def cam(x, y, h, mg, mt, t):
    n = 9; V, F = [], []
    for k in range(5):
        z0 = h * (.16 + .165 * k); z1 = z0 + h * .30; r = h * (.23 - .042 * k); b = len(V); V.append((0, 0, z1))
        for i in range(n * 2): a = math.pi * i / n + t + k; q = r * (1. if i % 2 else .74) * (1 + .15 * noise.noise((i * .7, k, t))); V.append((q * math.cos(a), q * math.sin(a), z0 - (.05 * h if i % 2 else 0)))
        F += [(b, b + 1 + i, b + 1 + (i + 1) % (n * 2)) for i in range(n * 2)] + [tuple(b + 1 + i for i in range(n * 2))[::-1]]
    z = yer(x, y); o = ag('Cam', V, F, mg); o.location = (x, y, z); g = ag('Govde_c', [(h * .028 * f * math.cos(a), h * .028 * f * math.sin(a), q) for q, f in ((-.2, 1.2), (h * .35, .8)) for a in (math.tau * i / 7 for i in range(7))], [(i, (i + 1) % 7, 7 + (i + 1) % 7, 7 + i) for i in range(7)], mt); g.location = o.location
def kulube(mw, mr, md, mc):
    X0, X1, Y0, Y1, H = -5.4, -1.8, 5., 8.4, 2.3; kutu('Duvar', X0, X1, Y0, Y1, -.2, H, mw); xm = (X0 + X1) / 2; T = 1.75
    ag('Alin', [(X0, Y0, H), (X1, Y0, H), (xm, Y0, H + T), (X0, Y1, H), (X1, Y1, H), (xm, Y1, H + T)], [(0, 1, 2), (3, 5, 4)], mw)
    for s in (-1, 1):
        x = X0 if s < 0 else X1; ux = x + s * .5; uz = H - .5 * T / ((X1 - X0) / 2); k = .14; ag('Cati', [(ux, Y0 - .5, uz), (xm, Y0 - .5, H + T), (xm, Y1 + .4, H + T), (ux, Y1 + .4, uz), (ux, Y0 - .5, uz + k), (xm, Y0 - .5, H + T + k), (xm, Y1 + .4, H + T + k), (ux, Y1 + .4, uz + k)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], mr)
    kutu('Baca', xm + .7, xm + 1.25, 6.8, 7.4, H, H + T + .7, malzeme('tas_b', (.22, .2, .19), .9)); kutu('Kapi', X0 + .45, X0 + 1.4, Y0 - .06, Y0 + .1, 0, 1.95, md); kutu('Esik', X0 + .3, X0 + 1.55, Y0 - .6, Y0, -.2, .1, malzeme('tas_e', (.3, .29, .27), .9))
    for (a, b, c, d) in ((-3.2, -2.25, 1., 1.85),):
        kutu('Cam_on', a, b, Y0 - .03, Y0 + .05, c, d, mc)
        for q in ((a - .08, a, c - .08, d + .08), (b, b + .08, c - .08, d + .08), (a - .08, b + .08, d, d + .08), (a - .12, b + .12, c - .1, c), ((a + b) / 2 - .025, (a + b) / 2 + .025, c, d), (a, b, (c + d) / 2 - .025, (c + d) / 2 + .025)): kutu('Cerceve', q[0], q[1], Y0 - .1, Y0 + .02, q[2], q[3], md)
    kutu('Cam_yan', X1 - .05, X1 + .03, 6.3, 7.2, 1., 1.85, mc)
    for q in ((6.22, 6.3, .92, 1.93), (7.2, 7.28, .92, 1.93), (6.22, 7.28, 1.85, 1.93), (6.2, 7.3, .9, 1.), (6.73, 6.77, 1., 1.85)): kutu('Cerceve', X1 - .02, X1 + .1, q[0], q[1], q[2], q[3], md)
def dag(m, r0, h, t, ad, yon=0., tam=False):
    """Uzak dag sirti: r0 uzaklik, h yukseklik, t gurultu tohumu. yon: yayin ortasi, derece (0 = +Y, + = +X'e, gunes_yon ile ayni); tam=True: tam cember (kamera her yone bakabilir).
    EN: far mountain ridge: r0 distance, h height, t noise seed. yon: direction of the arc centre in degrees (0 = +Y, + = towards +X, as gunes_yon);
    tam=True: a full circle, for cameras that look any way. By default only the half towards +Y is built."""
    V, n, q = [], 273 if tam else 150, 6
    def g(a, k, ek):                                          # tam cemberde dikissiz gurultu
        return noise.noise((math.cos(a) * k, math.sin(a) * k + ek, t)) if tam else noise.noise((a * k, ek, t))
    f = lambda a: h * max(.12, .55 + 1.0 * (g(a, 2.6, 0) if tam else noise.noise((a * 2.6, t, 0))) + .45 * (g(a, 7, 11) if tam else noise.noise((a * 7, t, 1))) + .22 * (g(a, 19, 23) if tam else noise.noise((a * 19, t, 2))))
    for j in range(q + 1):
        for i in range(n + 1):
            a = math.tau * (i % n) / n if tam else math.pi * (-.05 + 1.1 * i / n); b = a - math.radians(yon); r = r0 * (1 + .09 * j) + h * .22 * g(a, 14, j * .8)
            V.append((r * math.cos(b), r * math.sin(b), -5 + (f(a) + 5) * (j / q) ** .85 + (h * .07 * g(a, 22, j * 1.3) if 0 < j < q else 0)))
    ag(ad, V, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(q) for i in range(n)], m)
def lamba(x, y, md):
    z = yer(x, y); kutu('Direk', x - .05, x + .05, y - .05, y + .05, z - .2, z + 2.3, md); kutu('Kol', x - .5, x + .05, y - .04, y + .04, z + 2.2, z + 2.28, md); m = bpy.data.materials.get('fener') or malzeme('fener', (1., .62, .25), isik=1.); kutu('Fener', x - .53, x - .37, y - .08, y + .08, z + 1.9, z + 2.14, m); kutu('Sapka', x - .57, x - .33, y - .12, y + .12, z + 2.14, z + 2.2, md); return (x - .45, y, z + 1.84), m
def kur():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    random.seed(4); boyali_yer(); mk = malzeme('kaya', (.20, .19, .18), .85); mg = [malzeme('cam%d' % i, c, .85) for i, c in enumerate(((.035, .085, .035), (.045, .10, .03), (.03, .07, .045)))]; mt = malzeme('odun', (.10, .06, .035), .9); md = malzeme('koyu_odun', (.085, .05, .03), .75); mc = malzeme('cam_isik', (1., .58, .22), isik=1.)
    kulube(malzeme('duvar', (.42, .33, .23), .85), malzeme('cati', (.17, .065, .045), .8), md, mc); dag(malzeme('dag1', (.10, .13, .10), 1.), 190, 42, 2.3, 'Dag1'); dag(malzeme('dag2', (.16, .17, .19), 1.), 340, 110, 8.1, 'Dag2')
    for x, y, s in ((4.6, -4.2, .75), (5.6, -3.4, .4), (-7.6, 2.4, .8), (2.8, 9.5, .9), (8.5, 6, 1.3), (-1.0, 3.6, .22), (1.9, 1.0, .25), (.9, 5.6, .3), (-5.8, -1.5, .35)): kaya(x, y, s, mk, x * 7 + y)
    for x, y, h in ((-9.5, 9, 7.5), (-7.4, 12.5, 9), (-3, 14, 8), (1.6, 15, 9.5), (6.5, 12.5, 7), (10.5, 9.5, 8.5), (-13, 5, 8), (12.8, 3.5, 7.2), (5., 21, 10), (-11, 19, 10), (13.5, 17, 10), (-8.2, -2.2, 6.2)): cam(x, y, h, random.choice(mg), mt, x + y)
    for i in range(110):
        a = random.uniform(-.35, math.pi + .35); r = random.uniform(27, 75); x, y = r * math.cos(a), r * math.sin(a)
        if abs(x - yol_x(y)) > 3: cam(x, y, random.uniform(6, 12), random.choice(mg), mt, i)
    for i in range(6):                                                                                                      # cit
        y = -5.5 + i * 1.5; x = yol_x(y) - 1.6; z = yer(x, y); kutu('Cit', x - .06, x + .06, y - .06, y + .06, z - .3, z + .85, md)
        if i: q = yol_x(y - 1.5) - 1.6; w = yer(q, y - 1.5); [ag('Tahta', [(q, y - 1.5, w + h), (x, y, z + h), (x, y, z + h + .1), (q, y - 1.5, w + h + .1), (q + .04, y - 1.5, w + h), (x + .04, y, z + h), (x + .04, y, z + h + .1), (q + .04, y - 1.5, w + h + .1)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (3, 2, 6, 7)], md) for h in (.3, .62)]
    return lamba(1.55, 3.2, md), mc
def cek_saat(ad, L, mc, klasor, boyut=(640, 360), son=False, motor=eevee):
    """Kamera, saat, pencere/fener isigi kurar ve bir PNG ceker.
    EN: sets camera, time of day, window/lantern light and renders one PNG."""
    (yer_, mf), koyu = L, ad == 'gece'; temizle(); kamera_elle((3.4, -9.6, 1.75), (-.5, 6., 2.35), mm=28, boyut=boyut); D = saat(ad, gunes_yon={'gunduz': -140, 'gunbatimi': 14, 'gece': 75, 'puslu': 20}[ad]); isik = {'gunduz': 0, 'gunbatimi': 1.6, 'gece': 1.3, 'puslu': .8}[ad]
    for m, k in ((mc, 1.), (mf, 3.)): b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs; b['Emission Strength'].default_value = isik * k; b['Base Color'].default_value = (.02, .025, .03, 1) if not isik else (0, 0, 0, 1); b['Roughness'].default_value = .15
    if isik: nokta('fener', yer_, 2.2, .9 * min(isik, 1.3) * (1 if koyu else .6), 2700); a = alan('pencere', (-2.72, 4.85, 1.45), (-2.5, 1.5, 0), .9, .8, W_ALAN(3, .5 * isik), 2500); alan('pencere2', (-1.7, 6.75, 1.45), (2, 6, 0), .9, .8, W_ALAN(3, .5 * isik), 2500)
    motor('son' if son else 'deneme'); kompozit(sis=D['mist'], parlama=.25 if isik else .08, vinyet=.25); return cek(os.path.join(klasor, 'cevre_%s.png' % ad))
if __name__ == '__main__':
    arg = sys.argv[sys.argv.index('--') + 1:]; K = os.path.abspath(arg[0]); son = '--son' in arg; L, mc = kur()
    for ad in [a for a in arg[1:] if not a.startswith('--')] or SAAT: cek_saat(ad, L, mc, K, (1280, 720) if son else (640, 360), son)
