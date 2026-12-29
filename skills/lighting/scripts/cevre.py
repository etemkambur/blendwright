# -*- coding: utf-8 -*-
"""Cevre isigi: gokyuzu, gunes, sis, huzme (HDRI indirmeden). isikrender ile birlikte kullanilir.

    from isikrender import *; from cevre import *
    temizle(); kamera_elle((8,-14,1.7), (0,0,2), mm=30, boyut=(960,540)); saat('gunbatimi', gunes_yon=-40); eevee(); cek(...)

gunes_yon: gunesin DURDUGU yon, dunyaya gore derece; 0 = +Y (kameranin karsisi, kamera -Y'den bakiyorsa), + = saga (+X), 180 = kameranin arkasi.

EN: outdoor light without downloading an HDRI: sky, sun, fog, light shaft. Used together with isikrender. Full list: references/api.md.
gunes_yon (sun direction): where the sun STANDS, in world degrees; 0 = +Y (opposite the camera if it looks from -Y), + = to the right (+X), 180 = behind the camera."""
from isikrender import *

def _dunya():
    w = bpy.data.worlds.new('_dunya'); sc().world = w; nt = w.node_tree; nt.nodes.clear(); return w, nt, nt.nodes.new('ShaderNodeOutputWorld')
def gokyuzu(yuk=35, yonu=0, guc=.12, hava=1., aerosol=1., ozon=1., rakim=10, disk=False):
    """Fiziksel gokyuzu. disk=True ise ayrica gunes() koyma (iki gunes olur).
    EN: physical sky. With disk=True do not add gunes() as well."""
    w, nt, o = _dunya(); k = nt.nodes.new('ShaderNodeTexSky'); b = nt.nodes.new('ShaderNodeBackground'); k.sky_type = 'MULTIPLE_SCATTERING'; k.sun_disc = disk; k.sun_elevation = math.radians(yuk); k.sun_rotation = math.radians(yonu); k.altitude = rakim
    k.air_density, k.aerosol_density, k.ozone_density = hava, aerosol, ozon; b.inputs['Strength'].default_value = guc; nt.links.new(k.outputs[0], b.inputs[0]); nt.links.new(b.outputs[0], o.inputs[0]); w.sun_threshold = 0; return k
def gecis(duraklar, guc=1., yildiz=0.):
    """Renk gecisli gok: [(0 asagi .. .5 ufuk .. 1 tepe, (r,g,b)), ...]. yildiz: parlaklik, 0 = yok.
    EN: gradient sky from stops [(0 down .. 0.5 horizon .. 1 top, (r,g,b)), ...]; yildiz: star brightness."""
    w, nt, o = _dunya(); N, B = nt.nodes.new, nt.links.new; tc, sp, mr, cr, b = (N(t) for t in ('ShaderNodeTexCoord', 'ShaderNodeSeparateXYZ', 'ShaderNodeMapRange', 'ShaderNodeValToRGB', 'ShaderNodeBackground')); mr.inputs['From Min'].default_value = -1; e = cr.color_ramp.elements; e.remove(e[1])
    for i, (p, c) in enumerate(sorted(duraklar)): q = e[0] if i == 0 else e.new(p); q.position = p; q.color = (*c, 1)
    b.inputs['Strength'].default_value = guc; B(tc.outputs['Generated'], sp.inputs[0]); B(sp.outputs['Z'], mr.inputs['Value']); B(mr.outputs[0], cr.inputs[0]); renk_ = cr.outputs[0]
    if yildiz:                                                                  # yalniz kamera gorsun: isigi benek yapmasin
        v = N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 130; m = N('ShaderNodeMapRange'); m.inputs['From Min'].default_value = .045; m.inputs['From Max'].default_value = .015; m.inputs['To Max'].default_value = yildiz; lp = N('ShaderNodeLightPath'); x = N('ShaderNodeMath'); x.operation = 'MULTIPLY'; y = N('ShaderNodeMath'); y.operation = 'MULTIPLY'; u = N('ShaderNodeMapRange'); u.inputs['From Min'].default_value = .02; u.inputs['From Max'].default_value = .3
        a = N('ShaderNodeVectorMath'); a.operation = 'ADD'; B(tc.outputs['Generated'], v.inputs['Vector']); B(v.outputs['Distance'], m.inputs['Value']); B(sp.outputs['Z'], u.inputs['Value']); B(m.outputs[0], x.inputs[0]); B(lp.outputs['Is Camera Ray'], x.inputs[1]); B(x.outputs[0], y.inputs[0]); B(u.outputs[0], y.inputs[1]); B(renk_, a.inputs[0]); B(y.outputs[0], a.inputs[1]); renk_ = a.outputs[0]
    B(renk_, b.inputs[0]); B(b.outputs[0], o.inputs[0]); w.sun_threshold = 0; return w
def gunes(yuk, yonu, oran=1., K=5800, aci=.53):
    """oran 1 = gri kart 0,18. Gunes ve gokyuzu olcekten bagimsizdir.
    EN: sun light; oran 1 = grey card 0.18."""
    l = bpy.data.lights.new('gunes', 'SUN'); l.energy, l.angle = GUNES_1 * oran, math.radians(aci); l.use_temperature, l.temperature = True, K; l.use_shadow_jitter = True; o = ekle('gunes', l); e, a = math.radians(yuk), math.radians(yonu)
    o.rotation_euler = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))).to_track_quat('Z', 'Y').to_euler(); return o
def nokta(ad, yer, d, oran=1., K=2700, r=.05):
    """Lamba. d: aydinlatmasi istenen yuzeye uzaklik (m); orada gri kart 0,18 x oran.
    EN: point lamp; d is the distance to the surface it should light."""
    l = bpy.data.lights.new(ad, 'POINT'); l.energy = W_NOKTA(d, oran); l.use_temperature, l.temperature = True, K; l.shadow_soft_size = r; o = ekle(ad, l); o.location = yer; return o
def sis_kutusu(boyut=(120, 120, 20), merkez=(0, 0), taban=-1., yogunluk=.01, H=None, gurultu=None, renk=(1, 1, 1), aniso=.3):
    """Gercek hacim. yogunluk 1/m: gorus mesafesi = 3,9 / yogunluk. H: yukseklik olcegi (m), alcakta yogun. gurultu: obek boyu (m). Kamera kutunun icinde kalsin.
    EN: real volume fog; visibility = 3.9 / density. H: height scale, gurultu: clump size. Keep the camera inside the box."""
    x, y, z = (v / 2 for v in boyut); V = [(i, j, k) for k in (-z, z) for j in (-y, y) for i in (-x, x)]; me = bpy.data.meshes.new('_sis'); me.from_pydata(V, [], [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]); o = ekle('_sis', me); o.location = (*merkez, taban + z); o.visible_shadow = False
    m = bpy.data.materials.new('_sis'); me.materials.append(m); nt = m.node_tree; nt.nodes.clear(); N, B = nt.nodes.new, nt.links.new; c, p, g = N('ShaderNodeOutputMaterial'), N('ShaderNodeVolumePrincipled'), N('ShaderNodeNewGeometry'); p.inputs['Color'].default_value = (*renk, 1); p.inputs['Anisotropy'].default_value = aniso; p.inputs['Density'].default_value = yogunluk; B(p.outputs[0], c.inputs['Volume']); son = None
    def mat(op, a, b=None):
        n = N('ShaderNodeMath'); n.operation = op
        for i, q in enumerate((a, b)):
            if q is None: continue
            if isinstance(q, (int, float)): n.inputs[i].default_value = q
            else: B(q, n.inputs[i])
        return n.outputs[0]
    if H: s = N('ShaderNodeSeparateXYZ'); B(g.outputs['Position'], s.inputs[0]); son = mat('MULTIPLY', mat('EXPONENT', mat('MINIMUM', mat('DIVIDE', mat('SUBTRACT', taban, s.outputs['Z']), H), 0.)), yogunluk)
    if gurultu: n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1 / gurultu; n.inputs['Detail'].default_value = 3; B(g.outputs['Position'], n.inputs['Vector']); r = N('ShaderNodeMapRange'); r.inputs['From Min'].default_value, r.inputs['From Max'].default_value, r.inputs['To Min'].default_value, r.inputs['To Max'].default_value = .35, .7, .2, 1.8; B(n.outputs[0], r.inputs['Value']); son = mat('MULTIPLY', son if son is not None else yogunluk, r.outputs[0])
    if son is not None: B(son, p.inputs['Density'])
    e = sc().eevee; e.volumetric_tile_size = '4'; e.volumetric_samples = 96; e.use_volume_custom_range = True; e.volumetric_start = .3; e.volumetric_end = max(boyut); e.use_volumetric_shadows = False; sc().cycles.volume_bounces = 0; return o

def ufuk_rengi(az=None, yuk=1.5, en=40, tavan=.5):
    """Kameranin baktigi yonde ufkun dogrusal rengi (kucuk bir kareyle olculur). Pus rengi bununla ayni olmali; degilse ufukta cizgi kalir. tavan: gunese bakarken pus beyaza patlamasin.
    EN: linear colour of the horizon where the camera looks; the haze colour must match it."""
    s = sc(); k = s.camera; r = s.render; G = [(o, o.hide_render) for o in s.objects]; e = (r.resolution_x, r.resolution_y, r.film_transparent, r.engine, r.use_compositing, s.eevee.taa_render_samples)
    if az is None: v = k.matrix_world.to_3x3() @ Vector((0, 0, -1)); az = math.degrees(math.atan2(v.x, v.y))
    for o, _ in G: o.hide_render = o.type in {'MESH', 'CURVE', 'LIGHT'}
    d = bpy.data.cameras.new('_u'); q = ekle('_u', d); s.camera = q; d.lens_unit = 'FOV'; d.angle = math.radians(en); q.rotation_euler = (math.radians(90 + yuk), 0, -math.radians(az)); r.resolution_x, r.resolution_y, r.film_transparent, r.engine, r.use_compositing = 48, 4, False, 'BLENDER_EEVEE', False; s.eevee.taa_render_samples = 4; bpy.context.view_layer.update()
    y = os.path.join(tempfile.gettempdir(), '_ufuk_%d.png' % os.getpid()); a = cek(y, ham=True)[1]; os.remove(y); bpy.data.objects.remove(q); s.camera = k; r.resolution_x, r.resolution_y, r.film_transparent, r.engine, r.use_compositing, s.eevee.taa_render_samples = e
    for o, h in G: o.hide_render = h
    c = a[..., :3].mean((0, 1)); k = min(1, tavan / max(c.max(), 1e-6)); g = .55 * (1 - k); return tuple(float(v) for v in (c * (1 - g) + c.mean() * g) * k)   # kisilan renk soldurulur; yoksa gun batiminda dag turuncuya boyanir
# saat: gok (fiziksel ya da gecis), gunes (yukseklik, oran, K, aci), mist (baslangic m, derinlik m, azami), ev
SAAT = {
 'gunduz':    dict(gok=dict(yuk=42, guc=.12, aerosol=1.), gunes=(42, 1.5, 5400, .53), mist=(20, 450, .72), ev=0.),
 'gunbatimi': dict(gok=dict(yuk=2.5, guc=.45, hava=1.3, aerosol=2.), gunes=(8, 1.7, 2700, .8), mist=(16, 300, .75), ev=.15),
 'gece':      dict(gecis=[(0, (.004, .006, .014)), (.5, (.030, .048, .100)), (.6, (.013, .023, .060)), (1, (.004, .008, .028))], yildiz=.8, gunes=(35, .10, 9000, .53), mist=(12, 200, .75), ev=.4),
 'puslu':     dict(gecis=[(0, (.25, .27, .29)), (.5, (.52, .56, .60)), (.7, (.42, .47, .53)), (1, (.32, .37, .44))], gunes=(40, .3, 6500, 25), mist=(3, 95, .95), ev=0.),
}
def saat(ad, gunes_yon=-45, **degis):
    """Gok + gunes + pus ayari + renk. Kameradan SONRA cagir (ufuk rengini kameranin baktigi yonden olcer). Pus icin sunum.kompozit(sis=donen['mist']). degis: SAAT anahtarlarini ezer.
    EN: sky + sun + haze settings + colour for a time of day (a SAAT key). Call AFTER the camera; then sunum.kompozit(sis=result['mist']). degis overrides SAAT keys."""
    D = {**SAAT[ad], **degis}
    if 'gok' in D: gokyuzu(yonu=gunes_yon, **D['gok'])
    else: gecis(D['gecis'], yildiz=D.get('yildiz', 0))
    y, o, K, a = D['gunes']; g = gunes(y, gunes_yon, o, K, a); sc().render.film_transparent = False; renk(ev=D['ev']); D['mist'] = (*D['mist'][:3], D['mist'][3] if len(D['mist']) > 3 else ufuk_rengi()); print('SAAT %s, ufuk rengi %s' % (ad, [round(v, 3) for v in D['mist'][3]])); return dict(D, isik=g)
def huzme(yer, hedef, oran=4., K=5200, boy=1., acilim=2.5, cubuk=3, dolu=.4, spot=False):
    """Pencereden giren isik + onunde cubukluk. Sis de gerekir (sis_kutusu, yogunluk .03-.1). boy: pencere (m).
    Cycles: dar acilimli Area, isinlar paralel. EEVEE bunu tasiyamaz (huzme hedefe varmaz): spot=True ver, huzme koni gibi acilir.
    EN: window light + bars; needs fog too. In EEVEE pass spot=True."""
    yer, hedef = Vector(yer), Vector(hedef); d = (hedef - yer).length; n = (hedef - yer) / d
    if spot:
        l = bpy.data.lights.new('huzme', 'SPOT'); l.energy = W_NOKTA(d, oran); l.use_temperature, l.temperature = True, K; l.spot_size = 2 * math.atan(boy * .75 / d); l.spot_blend = .15; l.shadow_soft_size = .02 * boy; o = ekle('huzme', l); o.location = yer; bak(o, hedef); u, g = .3 * d, 2 * .3 * d * boy * .75 / d
    else: o = alan('huzme', yer, hedef, boy, boy, W_ALAN(d, oran) * .1, K, acilim); u, g = .15 * boy, boy * 1.3
    a = g / cubuk; V, F = [], []
    for i in range(cubuk + 1): x = -g / 2 + i * a - a * dolu / 2; q = len(V); V += [(x, -g, 0), (x + a * dolu, -g, 0), (x + a * dolu, g, 0), (x, g, 0)]; F.append((q, q + 1, q + 2, q + 3))
    me = bpy.data.meshes.new('_cubuk'); me.from_pydata(V, [], F); k = ekle('_cubuk', me); k.location = yer + n * u; k.rotation_euler = o.rotation_euler; k.visible_camera = False; return o, k
