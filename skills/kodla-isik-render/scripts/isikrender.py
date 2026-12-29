# -*- coding: utf-8 -*-
"""Kodla isik + kamera + renk + render (Blender 5.3, arka plan). Modeli degistirmez; kurdugu her sey '_ISIK' koleksiyonundadir.

    from isikrender import *
    nes = [bpy.data.objects['Govde']]
    st  = studyo(nes, 'klasik', az=25, el=5, mm=85, boyut=(960, 1200))   # isik + fon + kamera + renk, olcu modelden
    eevee('deneme'); cek('C:/.../a.png')                                 # sn dondurur
    cycles('sunum'); cek('C:/.../b.png')

Yon dili: az 0 = modelin onu (-Y), + = kameranin sagi, 180 = arkasi. Isik acilari KAMERAYA gore: kamera donunce isik da doner.
Boy dili: S = modelin en uzun kenari (m). Uzaklik ve isik boyu S ile carpilir; watt uzakliktan hesaplanir (gri kart 0,18 cikar).

EN: light + camera + colour + render by code (Blender 5.3, background). It does not change the model; everything it builds is in the '_ISIK' collection.
Full list: references/api.md. Directions: az 0 = front of the model (-Y), + = camera right, 180 = back; light angles are relative to the CAMERA.
Size: S = longest side of the model (m); distances and light sizes are multiplied by S and watts are computed from the distance (a grey card comes out 0.18)."""
import bpy, os, math, time, random, tempfile, numpy as np
from mathutils import Vector, Matrix
KOL = '_ISIK'
sc = lambda: bpy.context.scene

# ================================================================ olcu ve yardimci
def yon(az, el):
    a, e = math.radians(az), math.radians(el)
    return Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
def bak(o, hedef): o.rotation_euler = (Vector(hedef) - o.location).to_track_quat('-Z', 'Y').to_euler()
def kol():
    k = bpy.data.collections.get(KOL)
    if not k: k = bpy.data.collections.new(KOL); sc().collection.children.link(k)
    return k
def ekle(ad, veri): o = bpy.data.objects.new(ad, veri); kol().objects.link(o); return o
def temizle():
    """Onceki kurulumu siler; model ve oteki nesneler kalir.
    EN: removes the previous setup; the model and other objects stay."""
    k = bpy.data.collections.get(KOL)
    if k: [bpy.data.objects.remove(o, do_unlink=True) for o in list(k.all_objects)]; bpy.data.collections.remove(k)
    s = sc(); s.world = None; s.render.film_transparent = False; [s.compositor_effects.remove(e) for e in list(s.compositor_effects)]
def noktalar(nesneler):
    """Degistiriciler islenmis gercek kose noktalari (kutu degil: kadraj siki oturur).
    EN: real vertex points after modifiers (not the bounding box, so framing is tight)."""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); P = []
    for o in nesneler:
        if o.type not in {'MESH', 'CURVE', 'FONT', 'SURFACE', 'META'}: continue
        e = o.evaluated_get(dg); me = e.to_mesh(); a = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', a); e.to_mesh_clear()
        M = np.array(o.matrix_world); P.append(a.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3])
    return np.vstack(P)
def silindir_P(P):
    """Z ekseninde donunce kaplanan hacim.
    EN: volume covered when turned around Z."""
    c = (P.min(0) + P.max(0)) / 2; r = np.hypot(P[:, 0] - c[0], P[:, 1] - c[1]).max(); t = np.linspace(0, 2 * np.pi, 48); return np.array([(c[0] + r * np.cos(a), c[1] + r * np.sin(a), z) for a in t for z in (P[:, 2].min(), P[:, 2].max())])
def yalniz_goster(nesneler):
    """Render'da yalniz bu modeller (ve kurulum) gorunsun; dosyadaki eski isiklar da kapanir.
    EN: render shows only these models and the setup; old lights in the file are hidden too."""
    N = set(nesneler)
    for o in sc().objects:
        if o.name not in (kol().all_objects) and o.type in {'MESH', 'LIGHT', 'CURVE'}: o.hide_render = o not in N
def malzeme(ad, renk, puruz=.6, metal=0., isik=0.):
    """isik > 0: kendi isiyan duz renk.
    EN: simple Principled material; isik > 0 makes it a flat emitter."""
    m = bpy.data.materials.new(ad); nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); g = b.inputs
    g['Base Color'].default_value = (*renk, 1); g['Roughness'].default_value = puruz; g['Metallic'].default_value = metal; m.diffuse_color = (*renk, 1)
    if isik: g['Emission Color'].default_value = (*renk, 1); g['Emission Strength'].default_value = isik; g['Base Color'].default_value = (0, 0, 0, 1)
    return m
def cam(ad, renk=(.96, .99, .98), ior=1.5, puruz=0., golge=None):
    """Cam ya da sivi (sivi: ior=1.33, renk koyu). YALNIZ Cycles: EEVEE'de camin icindeki sivi kaybolur. Golge isini saydam gecer; gecmezse kostik kapaliyken cam simsiyah golge atar, icindekini karartir.
    Ag kapali ve kalinlikli olsun; sivi cama 0,2 mm GIRSIN (arada bosluk kalmasin). cycles()'tan sonra: cam_sekme().
    EN: glass or liquid (liquid: ior=1.33, darker colour). Cycles only. Meshes closed and thick; after cycles() call cam_sekme()."""
    m = malzeme(ad, renk, puruz); nt = m.node_tree; N, B = nt.nodes.new, nt.links.new; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); o = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'); b.inputs['Transmission Weight'].default_value = 1; b.inputs['IOR'].default_value = ior
    lp, tr, mx = N('ShaderNodeLightPath'), N('ShaderNodeBsdfTransparent'), N('ShaderNodeMixShader'); tr.inputs[0].default_value = (*(golge or renk), 1); B(lp.outputs['Is Shadow Ray'], mx.inputs[0]); B(b.outputs[0], mx.inputs[1]); B(tr.outputs[0], mx.inputs[2]); B(mx.outputs[0], o.inputs['Surface']); m.use_raytrace_refraction = True; return m
def cam_sekme(n=16): c = sc().cycles; c.max_bounces = c.transmission_bounces = c.transparent_max_bounces = n

# ================================================================ kamera
def kadraj(P, mm, rx, ry, az=0, el=0, sol=.08, sag=.08, ust=.07, alt=.07):
    """Butun noktalari payli alana sigdiran EN YAKIN kamera: (konum, en yakin, en uzak derinlik).
    EN: the CLOSEST camera that fits all points inside the margins: (position, nearest depth, farthest depth)."""
    d = np.array(yon(az, el)); il = -d; sg = np.cross(il, (0, 0, 1)); sg /= np.linalg.norm(sg); us = np.cross(sg, il); m = max(rx, ry); tx, ty = 18 * rx / m / mm, 18 * ry / m / mm
    L, R, A, U = (-1 + 2 * sol) * tx, (1 - 2 * sag) * tx, (-1 + 2 * alt) * ty, (1 - 2 * ust) * ty; x, y, z = P @ sg, P @ us, P @ il
    a, b, c, e = (x - R * z).max(), (x - L * z).min(), (y - U * z).max(), (y - A * z).min(); cz = min((b - a) / (R - L), (e - c) / (U - A))
    cx, cy = ((a + R * cz) + (b + L * cz)) / 2, ((c + U * cz) + (e + A * cz)) / 2
    return Vector(sg * cx + us * cy + il * cz), float(z.min() - cz), float(z.max() - cz)
def kamera(P, az=0, el=5, mm=85, boyut=(960, 1200), f=None, odak=None, kaydir=0., **pay):
    """f: diyafram (None = her yer net). odak: netlenecek nokta. pay: sol/sag/ust/alt bos oran; sol=.42 yaziya yer birakir.
    EN: fits a camera to the points P. f: aperture (None = all sharp), odak: focus point, sol/sag/ust/alt: empty margin fractions."""
    r = sc().render; r.resolution_x, r.resolution_y = boyut; r.resolution_percentage = 100
    d = bpy.data.cameras.new('_kam'); o = ekle('_kam', d); sc().camera = o; d.lens = mm; d.sensor_fit = 'AUTO'; d.sensor_width = 36
    k, y, u = kadraj(P, mm, *boyut, az, el, **pay); o.location = k; o.rotation_euler = (-yon(az, el)).to_track_quat('-Z', 'Y').to_euler(); d.shift_y = kaydir
    d.clip_start, d.clip_end = max(1e-4, y * .1), max(u * 3, 50 * np.ptp(P, axis=0).max())
    if f: e = ekle('_odak', None); e.location = odak if odak is not None else P.mean(0); d.dof.use_dof = True; d.dof.focus_object = e; d.dof.aperture_fstop = f
    m = max(boyut); print('KAMERA %d mm, uzaklik %.2f m, Unity dikey FOV %.1f' % (mm, y, 2 * math.degrees(math.atan(18 * boyut[1] / m / mm)))); return o
def kamera_elle(konum, hedef, mm=35, boyut=(1280, 720), f=None, odak=None, uzak=5000):
    """Cevre sahnesi icin: kamerayi konuma koy, hedefe baktir.
    EN: for environments: put the camera at konum and aim it at hedef."""
    r = sc().render; r.resolution_x, r.resolution_y = boyut; r.resolution_percentage = 100; d = bpy.data.cameras.new('_kam'); o = ekle('_kam', d); sc().camera = o
    d.lens = mm; o.location = konum; bak(o, hedef); d.clip_start, d.clip_end = .05, uzak
    if f: e = ekle('_odak', None); e.location = odak or hedef; d.dof.use_dof = True; d.dof.focus_object = e; d.dof.aperture_fstop = f
    return o

# ================================================================ isik
W_ALAN = lambda d, oran=1.: math.pi ** 2 * d * d * oran            # Area: d metreden gri karta 0,18
W_NOKTA = lambda d, oran=1.: 4 * math.pi ** 2 * d * d * oran       # Point / Spot
GUNES_1 = math.pi                                                  # Sun: oran 1
def alan(ad, yer, hedef, en, boy, watt, K=6500, acilim=180, S=1.):
    L = bpy.data.lights.new(ad, 'AREA'); L.shape = 'RECTANGLE'; L.size, L.size_y = en, boy; L.energy = watt; L.use_temperature = True; L.temperature = K; L.spread = math.radians(acilim)
    L.shadow_maximum_resolution = min(.001, S * .0005); L.use_shadow_jitter = True; L.shadow_jitter_overblur = 0; o = ekle(ad, L); o.location = yer; bak(o, hedef); o.visible_camera = False; return o
def dunya(guc=.05, renk=(1, 1, 1)):
    w = bpy.data.worlds.new('_dunya'); sc().world = w; b = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); b.inputs['Color'].default_value = (*renk, 1); b.inputs['Strength'].default_value = guc; return w
def fon_kur(c, z0, S, az, renk, puruz=.85, arka=2.5):
    """Kavisli fon: zemin + ceyrek daire + duvar, kamerayla doner.
    EN: curved backdrop (floor, quarter circle, wall) that turns with the camera."""
    p = [(-9 * S, 0.), (0, 0.), ((arka - 1) * S, 0.)] + [((arka - 1) * S + S * math.sin(t), S - S * math.cos(t)) for t in (math.pi / 2 * i / 20 for i in range(1, 21))] + [(arka * S, 9 * S)]
    R = Matrix.Rotation(math.radians(az), 3, 'Z'); V = [tuple(R @ Vector((x, y, 0)) + Vector((c[0], c[1], z0 + z))) for y, z in p for x in (-12 * S, 12 * S)]
    me = bpy.data.meshes.new('_fon'); me.from_pydata(V, [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(p) - 1)]); me.shade_smooth(); me.materials.append(malzeme('_fon', renk, puruz)); return ekle('_fon', me)

# ad: (az, yukseklik, uzaklik/S, en/S, boy/S, oran, Kelvin) ; oran = yuzeye dusen isik, ana = 1
DUZEN = {
 'klasik':   dict(isik={'ana': (45, 40, 1.6, .6, .6, 1., 5500), 'dolgu': (-50, 10, 2., 1.2, 1.2, .2, 7500), 'kenar_L': (-140, 30, 1.6, .3, 1.1, 1.5, 7500), 'kenar_R': (150, 35, 1.6, .3, 1.1, 1.5, 7500)}, dunya=.04, fon=(.10, .10, .105), fonisik=.5, hedef=.6),
 'dramatik': dict(isik={'ana': (55, 45, 1.6, .3, .3, 1.3, 5000), 'dolgu': (-60, 5, 2., 1.2, 1.2, .06, 7500), 'kenar_L': (-142, 25, 1.6, .3, 1.1, 2., 7500)}, dunya=.015, fon=(.04, .04, .044), fonisik=.35, hedef=.75),
 'ters':     dict(isik={'ana': (122, 35, 1.7, 1., 1., 2.6, 6000), 'dolgu': (-40, 10, 2., 1.4, 1.4, .16, 7500)}, dunya=.08, fon=(.06, .06, .065), fonisik=.6, hedef=.6),
 'urun':     dict(isik={'tavan': (0, 78, 1.5, 1.6, 1.6, .7, 6000), 'sol': (-75, 20, 1.6, .9, 1.4, .8, 6500), 'sag': (75, 20, 1.6, .9, 1.4, .3, 6500), 'kenar': (180, 40, 1.8, 1.4, .5, 1., 6500)}, dunya=.12, fon=(.42, .42, .42), fonisik=.5, hedef=.5),
 'kelebek':  dict(isik={'ana': (0, 50, 1.5, .5, .5, 1., 5500), 'alttan': (0, -20, 1.2, .8, .5, .2, 5500), 'kenar': (180, 45, 1.6, .8, .3, 1.5, 6500)}, dunya=.05, fon=(.10, .10, .105), fonisik=.6, hedef=.6),
}
def bagla(isik, nesneler):
    """Isik yalniz bu nesneleri aydinlatir (iki motorda da calisir). Kenar isigi fona vurmasin diye.
    EN: light linking: the light affects only these objects (keeps the rim light off the backdrop)."""
    k = bpy.data.collections.new('_bag_' + isik.name); [k.objects.link(o) for o in nesneler]; isik.light_linking.receiver_collection = k
def studyo(nesneler, duzen='klasik', az=0, el=5, mm=85, boyut=(960, 1200), hedef=None, fon=None, fonisik=None, dunya_guc=None, saydam=False, serit=0., f=None, odak=None, degis=None, olcek=None, silindir=False, **pay):
    """Tek cagriyla isik + fon + kamera + renk. hedef: isigin baktigi yukseklik (0 taban, 1 tepe). fon: (r,g,b) dogrusal.
    degis: {'ana': dict(oran=1.5, az=60)} gibi duzeltme. serit: metal/cam icin yalniz yansimada gorunen iki dikey panel (koyu metalde 8-20, basla 12). olcek: S'yi elle ver. silindir: donen model icin genis kadraj.
    kadraj paylari: sol, sag, ust, alt. Doner: sozluk (S, isik, fon, kam, P).
    EN: lights + backdrop + camera + colour in one call. degis overrides a light, serit adds reflection strips for metal, saydam gives transparency. Returns a dict (S, isik, fon, kam, P, hedef)."""
    temizle(); D = DUZEN[duzen]; P = noktalar(nesneler); lo, hi = P.min(0), P.max(0); c = (lo + hi) / 2; S = olcek or float((hi - lo).max()); q = D['hedef'] if hedef is None else hedef; h = Vector((c[0], c[1], lo[2] + (hi[2] - lo[2]) * q)); I = {}
    for ad, t in D['isik'].items():
        t = dict(zip(('az', 'el', 'uzak', 'en', 'boy', 'oran', 'K'), t)); t.update((degis or {}).get(ad, {}))
        y = h + yon(az + t['az'], t['el']) * t['uzak'] * S; y.z = max(y.z, lo[2] + .05 * S); I[ad] = alan(ad, y, h, t['en'] * S, t['boy'] * S, W_ALAN((y - h).length, t['oran']), t['K'], S=S)
    if serit:
        for ad, a in (('serit_L', -62), ('serit_R', 62)):
            o = alan(ad, h + yon(az + a, 12) * 1.4 * S, h, .3 * S, 1.6 * S, math.pi * .3 * 1.6 * S * S * serit, S=S); o.data.diffuse_factor = 0; o.visible_diffuse = False; I[ad] = o
    for ad, o in I.items():
        if ad.startswith('kenar') or ad.startswith('serit'): bagla(o, nesneler)
    dunya(D['dunya'] if dunya_guc is None else dunya_guc); sc().render.film_transparent = saydam; F = None if saydam else fon_kur(c, lo[2], S, az, fon or D['fon'])
    g = D['fonisik'] if fonisik is None else fonisik
    if F and g:                                                    # fonda, modelin arkasinda yumusak aydinlik: siluet ayrilir
        a = h + yon(az + 180, 0) * 2.5 * S; y = h + yon(az + 180, 0) * .9 * S + Vector((0, 0, 1.6 * S)); I['fon'] = alan('fon', y, a, .8 * S, .8 * S, W_ALAN((y - a).length, g), 6500, S=S); bagla(I['fon'], [F])
    K = kamera(silindir_P(P) if silindir else P, az, el, mm, boyut, f, odak, **pay); yalniz_goster(nesneler); renk()
    print('STUDYO %s, S = %.3f m, ' % (duzen, S) + ', '.join('%s %.3g W' % (a, o.data.energy) for a, o in I.items())); return dict(S=S, isik=I, fon=F, kam=K, P=P, hedef=h)

# ================================================================ renk ve motor
def renk(gorunum='AgX', bakis='AgX - Medium High Contrast', ev=0.):
    """AgX: genel. 'Khronos PBR Neutral','None': doku rengi sadik. 'Standard','None': toon / duz renk.
    EN: view transform, look and exposure (AgX general; 'Khronos PBR Neutral' keeps texture colours; 'Standard' for toon)."""
    v = sc().view_settings; v.view_transform = gorunum; v.look = bakis; v.exposure = ev; v.gamma = 1
def eevee(kalite='deneme'):
    s = sc(); s.render.engine = 'BLENDER_EEVEE'; e = s.eevee; t = e.ray_tracing_options; son = kalite == 'son'
    e.taa_render_samples = 64 if son else 24; e.use_raytracing = True; e.ray_tracing_method = 'SCREEN'; t.resolution_scale = '1' if son else '2'; t.trace_max_roughness = .5; t.screen_trace_quality = .8 if son else .25; t.use_denoise = True; t.denoise_temporal = not son
    e.use_fast_gi = True; e.fast_gi_method = 'GLOBAL_ILLUMINATION'; e.fast_gi_resolution = '1' if son else '2'; e.fast_gi_step_count = 16 if son else 8; e.use_shadows = True; e.shadow_ray_count = 2 if son else 1; e.shadow_step_count = 12 if son else 6
    s.render.use_high_quality_normals = True
    if s.world: s.world.sun_threshold = 0
def gpu_ac():
    s = sc(); s.render.engine = 'CYCLES'; p = bpy.context.preferences.addons['cycles'].preferences
    for t in ('OPTIX', 'CUDA', 'HIP', 'ONEAPI'):
        try: p.compute_device_type = t
        except TypeError: continue
        p.refresh_devices()
        if any(d.type == t for d in p.devices):
            for d in p.devices: d.use = d.type == t
            s.cycles.device = 'GPU'; return t
    s.cycles.device = 'CPU'; return 'CPU'
def cycles(kalite='deneme', gpu=True):
    """Blender'i blender_sira.py --agir ile baslat. Isiklari kurduktan SONRA cagir (isik agacina ona gore karar verir).
    EN: set up Cycles; start Blender with blender_sira.py --agir and call this AFTER the lights. Returns the device."""
    t = gpu_ac() if gpu else 'CPU'; s = sc(); s.render.engine = 'CYCLES'; c = s.cycles
    if not gpu: c.device = 'CPU'
    c.samples, c.adaptive_threshold, c.max_bounces, c.sample_clamp_indirect = dict(deneme=(32, .1, 6, 3), sunum=(128, .03, 8, 5), son=(256, .01, 12, 10))[kalite]
    c.use_adaptive_sampling = True; c.diffuse_bounces = 3; c.glossy_bounces = 4; c.transmission_bounces = 8; c.transparent_max_bounces = 10; c.caustics_reflective = c.caustics_refractive = False
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_use_gpu = t != 'CPU'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; s.render.use_persistent_data = False
    c.use_light_tree = not any(o.type == 'LIGHT' and o.light_linking.receiver_collection for o in s.objects); return t   # 5.3.1: bagli isik + isik agaci sahneyi %77 fazla parlatti

# ================================================================ cekim ve olcum
def cek(yol, ham=False):
    """PNG yazar, suresini dondurur. ham=True: (sure, dogrusal piksel dizisi HxWx4) ; alttan yukari.
    EN: writes a PNG and returns the seconds; ham=True also returns the linear pixel array, bottom to top."""
    s = sc(); r = s.render; i = r.image_settings; i.media_type = 'IMAGE'; i.file_format = 'PNG'; i.color_mode = 'RGBA' if r.film_transparent else 'RGB'; i.color_depth = '8'; r.filepath = yol; os.makedirs(os.path.dirname(yol), exist_ok=True)
    t = time.time(); bpy.ops.render.render(write_still=True); t = time.time() - t; print('CEKTI %s  %.1f sn' % (os.path.basename(yol), t), flush=True)
    if not ham: return t
    y = os.path.join(tempfile.gettempdir(), '_ham_%d.exr' % os.getpid()); i.file_format = 'OPEN_EXR'; i.color_depth = '32'; i.color_mode = 'RGBA'; bpy.data.images['Render Result'].save_render(y, scene=s); i.file_format = 'PNG'; i.color_depth = '8'
    im = bpy.data.images.load(y); im.colorspace_settings.name = 'Non-Color'; w, h = im.size; a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); os.remove(y); return t, a.reshape(h, w, 4)

def tek_tek(st, klasor):
    """Her isigi yalniz basina ceker (dunya kapali), sonra hepsini: hangi isik ne yapiyor, gor.
    EN: renders each light alone, then all of them."""
    L = list(st['isik'].values()); g = next(n for n in sc().world.node_tree.nodes if n.type == 'BACKGROUND').inputs['Strength']; eski = g.default_value; Y = []
    for ad, o in st['isik'].items():
        g.default_value = 0
        for q in L: q.hide_render = q is not o
        Y.append(os.path.join(klasor, 'tek_%s.png' % ad)); cek(Y[-1])
    for q in L: q.hide_render = False
    g.default_value = eski; Y.append(os.path.join(klasor, 'tek_hepsi.png')); cek(Y[-1]); return Y

# ================================================================ EEVEE: oyun onizlemesi ve toon
def oyun(gorunum='Khronos PBR Neutral', ao=.3):
    """URP'ye yakin: ekran yansimasi ve seken isik yok, sert golge, arka yuz gizli. URP tonemapping None -> gorunum='Standard'. ao: temas karartmasi uzakligi (m), 0 = kapali.
    EN: rough URP look: hides back faces in materials; call it last."""
    s = sc(); s.render.engine = 'BLENDER_EEVEE'; e = s.eevee; e.taa_render_samples = 32; e.use_raytracing = ao > 0; e.ray_tracing_method = 'PROBE'; e.use_fast_gi = ao > 0; e.fast_gi_method = 'AMBIENT_OCCLUSION_ONLY'; e.fast_gi_distance = ao
    e.shadow_ray_count = 1; e.shadow_step_count = 6; renk(gorunum, 'None')
    for m in bpy.data.materials: m.use_backface_culling = True
def oyun_isik(nesneler, az=25, el=8, mm=50, boyut=(960, 1200), gunes=(40, 45, 1.), ortam=.45, zemin=(.12, .125, .13), **pay):
    """Tek gunes + duz ortam: Unity'de Directional (siddet = oran) + Environment. gunes: (kameraya gore az, yukseklik, oran).
    EN: one sun + flat ambient, like a Directional light + Environment in Unity."""
    temizle(); P = noktalar(nesneler); lo, hi = P.min(0), P.max(0); S = float((hi - lo).max()); L = bpy.data.lights.new('gunes', 'SUN'); L.energy = GUNES_1 * gunes[2]; L.angle = math.radians(.5); o = ekle('gunes', L); o.rotation_euler = (-yon(az + gunes[0], gunes[1])).to_track_quat('-Z', 'Y').to_euler()
    dunya(ortam, (.85, .92, 1.)); sc().render.film_transparent = False; F = fon_kur((lo + hi) / 2, lo[2], S, az, zemin); K = kamera(P, az, el, mm, boyut, **pay); yalniz_goster(nesneler); return dict(S=S, isik={'gunes': o}, fon=F, kam=K, P=P)
def toon_malzeme(ad, kaynak=None, renk=(.6, .3, .2), golge=(.42, .36, .55), orta=(.78, .74, .82), esik=(.06, .42), kenar=.0):
    """Isigi uc duz basamaga boler. kaynak: rengi (duz renk, doku, kose rengi) alinacak eski malzeme. golge/orta: rengin carpani. kenar: 0-1 ince isikli kenar.
    EN: three flat light steps; golge/orta multiply the colour."""
    m = bpy.data.materials.new(ad); nt = m.node_tree; N, B = nt.nodes.new, nt.links.new; nt.nodes.clear(); taban = None
    if kaynak and kaynak.node_tree:
        p = next((n for n in kaynak.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if p:
            renk = tuple(p.inputs['Base Color'].default_value)[:3]
            if p.inputs['Base Color'].is_linked:                                # eski malzemeyi kopyala, ustune kur
                bpy.data.materials.remove(m); m = kaynak.copy(); m.name = ad; nt = m.node_tree; N, B = nt.nodes.new, nt.links.new; p = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); taban = p.inputs['Base Color'].links[0].from_socket
                [nt.nodes.remove(n) for n in list(nt.nodes) if n.type in {'OUTPUT_MATERIAL', 'BSDF_PRINCIPLED'}]
    d = N('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = (1, 1, 1, 1); s = N('ShaderNodeShaderToRGB'); bw = N('ShaderNodeRGBToBW'); r = N('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; e = r.color_ramp.elements
    e[0].position = 0; e[0].color = (*golge, 1); e[1].position = esik[0]; e[1].color = (*orta, 1); e.new(esik[1]).color = (1, 1, 1, 1)
    x = N('ShaderNodeVectorMath'); x.operation = 'MULTIPLY'; em = N('ShaderNodeEmission'); o = N('ShaderNodeOutputMaterial'); B(d.outputs[0], s.inputs[0]); B(s.outputs[0], bw.inputs[0]); B(bw.outputs[0], r.inputs[0]); B(r.outputs[0], x.inputs[0]); son = x.outputs[0]
    if taban: B(taban, x.inputs[1])
    else: x.inputs[1].default_value = renk
    if kenar:
        w = N('ShaderNodeLayerWeight'); w.inputs[0].default_value = .5; t = N('ShaderNodeMath'); t.operation = 'GREATER_THAN'; t.inputs[1].default_value = .78; k = N('ShaderNodeMath'); k.operation = 'GREATER_THAN'; k.inputs[1].default_value = esik[0]; c = N('ShaderNodeMath'); c.operation = 'MULTIPLY'; g = N('ShaderNodeMath'); g.operation = 'MULTIPLY'; g.inputs[1].default_value = kenar
        a = N('ShaderNodeVectorMath'); a.operation = 'ADD'; B(w.outputs['Facing'], t.inputs[0]); B(bw.outputs[0], k.inputs[0]); B(t.outputs[0], c.inputs[0]); B(k.outputs[0], c.inputs[1]); B(c.outputs[0], g.inputs[0]); B(son, a.inputs[0]); B(g.outputs[0], a.inputs[1]); son = a.outputs[0]
    B(son, em.inputs[0]); B(em.outputs[0], o.inputs['Surface']); return m
def cizgi(o, kalinlik, renk=(.012, .009, .016)):
    """Ters kabuk dis cizgi (Unity'de de kurulabilir). kalinlik metre.
    EN: inverted hull outline, thickness in metres."""
    m = bpy.data.materials.get('_cizgi') or malzeme('_cizgi', renk, isik=1.); m.use_backface_culling = True; m.use_backface_culling_shadow = True; o.data.materials.append(m); s = o.modifiers.new('_cizgi', 'SOLIDIFY')
    s.thickness = kalinlik; s.offset = 1; s.use_flip_normals = True; s.use_rim = False; s.use_quality_normals = True; s.material_offset = len(o.data.materials)
def toon(nesneler, az=25, el=5, mm=85, boyut=(960, 1200), isik=(40, 45), fon=(.55, .62, .68), kalin=.0035, kenar=.0, cizgisiz=(), aynen=(), **pay):
    """Modelin toon KOPYASINI kurar, aslini gizler. kalin: cizgi / S. cizgisiz, aynen: adinda bu parca gecen nesneye cizgi / toon malzeme verme (goz, cam).
    EN: builds a toon COPY of the model and hides the original."""
    temizle(); P = noktalar(nesneler); lo, hi = P.min(0), P.max(0); S = float((hi - lo).max()); K = []; M = {}
    for o in nesneler:
        k = o.copy(); k.data = o.data.copy(); k.name = 'toon_' + o.name; k.hide_render = False; kol().objects.link(k); K.append(k)   # degistiriciler (Subsurf, Bevel, Armature) kopyada kalir
        if not any(a in o.name for a in aynen):
            for y in k.material_slots:
                m = y.material
                if m: M.setdefault(m.name, None); M[m.name] = M[m.name] or toon_malzeme('_toon_' + m.name, m, kenar=kenar); y.material = M[m.name]
        if not any(a in o.name for a in cizgisiz): cizgi(k, kalin * S)
    L = bpy.data.lights.new('gunes', 'SUN'); L.energy = GUNES_1; L.angle = 0; o = ekle('gunes', L); o.rotation_euler = (-yon(az + isik[0], isik[1])).to_track_quat('-Z', 'Y').to_euler(); dunya(0)
    F = fon_kur((lo + hi) / 2, lo[2], S, az, fon); F.data.materials[0] = toon_malzeme('_fon', renk=fon, golge=(.72, .72, .8), orta=(1, 1, 1)); sc().render.film_transparent = False
    KM = kamera(P, az, el, mm, boyut, **pay); yalniz_goster(K); e = sc().eevee; sc().render.engine = 'BLENDER_EEVEE'; e.use_raytracing = False; e.taa_render_samples = 32; renk('Standard', 'None'); return dict(S=S, isik={'gunes': o}, fon=F, kam=KM, P=P, kopya=K)
