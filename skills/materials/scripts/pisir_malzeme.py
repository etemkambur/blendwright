# -*- coding: utf-8 -*-
"""Yordamsal malzemeyi tek dokuya pisir: Base (sRGB), Normal (OpenGL +Y), Maske (R metal, G AO, B bos, A 1-puruz), AO. blendwright:retopology'nin pisir.py ve uv.py'sini kullanir.

    uv_sert(o, 2048); h = ag_haritasi(o, 1024)                 # UV + kenar / oyuk / AO maskesi
    ... malzemeleri harita=h ile kur ...
    D = pisir_hepsi(o, h, klasor, 'Ad', 2048); o2_malzeme = pismis('Ad', klasor)"""
import bpy, os, sys, math, time, numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, (__import__('os').environ.get('BLENDWRIGHT_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/retopology/scripts')
from pisir import yaz, uv_maske, ucgenle
import uv as _uv
from sahne import gpu
from malzeme import Mal, hx, kenar_boy, oyuk_boy, denetle
pay_px = lambda px: max(4, px // 256)
def sec(o):
    [x.select_set(False) for x in bpy.context.view_layer.objects]; o.hide_set(False); o.select_set(True); bpy.context.view_layer.objects.active = o
def gizli(o, isin=40):
    """Disaridan hic gorunmeyen yuzler (baska parcanin icine gomulu). Her yuzden yarim kureye isin atilir; hicbiri kacamiyorsa gizli."""
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    me = o.data; b = BVHTree.FromPolygons([v.co for v in me.vertices], [p.vertices[:] for p in me.polygons]); r = np.random.default_rng(1).normal(size=(isin, 3)); r /= np.linalg.norm(r, axis=1)[:, None]; r = [Vector(x) for x in r]; e = max(o.dimensions) * 2e-4; G = []
    for p in me.polygons:
        n = p.normal; c = p.center + n * e; nk = [p.center] + [p.center.lerp(me.vertices[i].co, .8) for i in p.vertices]                # yuzun kosesi disarida olabilir
        if not any(b.ray_cast(k + n * e, d if d.dot(n) > 0 else -d)[0] is None for k in nk for d in r): G.append(p.index)
    print('gizli yuz %d / %d' % (len(G), len(me.polygons))); return G
def ufak_parca(o, G, sinir):
    """Boyu sinirdan kucuk, tabani gomulu (gizli) ayri parcalar: yuz listeleri. Bunlar tek ada olarak acilir (kutu -> 5 ada yerine 1)."""
    me = o.data; k = list(range(len(me.vertices)))
    def bul(i):
        while k[i] != i: k[i] = k[k[i]]; i = k[i]
        return i
    for e in me.edges: a, b = bul(e.vertices[0]), bul(e.vertices[1]); k[a] = b
    P = {}; G = set(G); [P.setdefault(bul(p.vertices[0]), []).append(p.index) for p in me.polygons]; A = []
    for F in P.values():
        V = np.array([me.vertices[i].co[:] for f in F for i in me.polygons[f].vertices]); g = [f for f in F if f not in G]
        if np.ptp(V, axis=0).max() < sinir and 0 < len(g) < len(F) and len(F) < 40: A.append(g)
    return A
def uv_sert(o, px=2048, aci=66, az=None, ufak=.03):
    """Sert yuzey ve esya icin UV. az: gizli(o) listesi; o yuzler tek noktaya ust uste konur (gorunmezler), yer gorunen yuze kalir. ufak: boyun bu oranindan kucuk gomulu parcalar tek ada olur."""
    sec(o); me = o.data
    if not me.uv_layers: me.uv_layers.new(name='UVMap')
    p = pay_px(px); N = len(me.polygons); g = np.zeros(N, bool); t = np.zeros(N, bool)
    if az:
        g[az] = True
        for F in ufak_parca(o, az, ufak * max(o.dimensions)): t[F] = True
    def mod(m, sec_=None): 
        bpy.ops.object.mode_set(mode='OBJECT')
        if sec_ is not None: me.vertices.foreach_set('select', np.zeros(len(me.vertices), bool)); me.edges.foreach_set('select', np.zeros(len(me.edges), bool)); me.polygons.foreach_set('select', sec_)
        bpy.ops.object.mode_set(mode=m)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_mode(type='FACE'); mod('EDIT', ~g & ~t); bpy.ops.uv.smart_project(angle_limit=math.radians(aci), island_margin=0., area_weight=0., correct_aspect=True)
    if t.any(): mod('EDIT', t); bpy.ops.mesh.mark_seam(clear=True); bpy.ops.uv.unwrap(method='ANGLE_BASED', margin=.001)
    mod('EDIT', ~g); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(rotate=True, margin_method='FRACTION', margin=(p + 1) / px, shape_method='CONCAVE'); bpy.ops.object.mode_set(mode='OBJECT')
    H = np.zeros(N, np.int32)                                    # gizliler: en yakin gorunen yuzun ortasina coker, dogru renge denk gelir
    if az:
        gor = np.flatnonzero(~g); C = np.array([me.polygons[i].center[:] for i in gor]); M_ = np.array([me.polygons[i].material_index for i in gor])
        for i in az: f = me.polygons[i]; H[i] = gor[(((C - np.array(f.center[:])) ** 2).sum(1) + (M_ != f.material_index) * 1e3).argmin()] + 1
    a = me.attributes.get('gizli') or me.attributes.new('gizli', 'INT', 'FACE'); a.data.foreach_set('value', H); cokert(o)
def gizliler(o):
    """yuz basina: 0 gorunur, n > 0 gizli ve n-1 numarali yuzun UV'sine cokmus (uv_sert yazar)"""
    H = np.zeros(len(o.data.polygons), np.int32); a = o.data.attributes.get('gizli')
    if a: a.data.foreach_get('value', H)
    return H
def cokert(o):
    """UV her yeniden paketlendiginde gizli yuzleri hedefine geri coker"""
    me = o.data; U = me.uv_layers.active.data
    for i in np.flatnonzero(H := gizliler(o)):
        u = np.mean([U[l].uv[:] for l in me.polygons[H[i] - 1].loop_indices], 0)
        for l in me.polygons[i].loop_indices: U[l].uv = u
def uv_denetle(o, px=2048, pay=8, resim=None):
    """blendwright:retopology'nin denetimi, cokmus gizli yuzler cikarilmis kopyada: onlar sifir alanli, olcek ve yogunlugu bozar"""
    import bmesh
    H = np.flatnonzero(gizliler(o))
    if not len(H): return _uv.uv_denetle(o, px, pay, resim)
    k = o.copy(); k.data = o.data.copy(); b = bmesh.new(); b.from_mesh(k.data); b.faces.ensure_lookup_table(); bmesh.ops.delete(b, geom=[b.faces[i] for i in H], context='FACES'); b.to_mesh(k.data); b.free()
    try: return _uv.uv_denetle(k, px, pay, resim)
    finally: m = k.data; bpy.data.objects.remove(k); bpy.data.meshes.remove(m)
def fark(a, b, esik=6):
    """Iki PNG arasi ortalama mutlak fark (0-255): (kare, nesne). Olcut nesne pikselidir; bos zemin kare ortalamasini dusurur. Zemin rengi sol alt koseden okunur."""
    def o(y): i = bpy.data.images.load(y, check_existing=False); i.colorspace_settings.name = 'Non-Color'; x = oku(i)[..., :3] * 255; bpy.data.images.remove(i); return x
    A, B = o(a), o(b); d = np.abs(A - B); m = np.abs(A - A[2, 2]).max(-1) > esik; r = (float(d.mean()), float(d[m].mean()) if m.any() else 0.); print('FARK %s: kare %.2f | nesne %.2f / 255' % (os.path.basename(b), *r)); return r
def goruntu(ad, px, renk=False, kayan=False, alfa=False):
    if ad in bpy.data.images: bpy.data.images.remove(bpy.data.images[ad])
    im = bpy.data.images.new(ad, px, px, alpha=alfa, float_buffer=kayan); im.colorspace_settings.name = 'sRGB' if renk else 'Non-Color'; return im
def pisir_tek(o, tip, im, ornek=8, temizle=True, pay=None):
    """Nesneyi kendi UV'sine pisirir. Hedef dugum her malzemede secili ve etkin olmali; is bitince silinir."""
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; eski = (sc.cycles.samples, sc.cycles.use_denoising); sc.cycles.samples = ornek; sc.cycles.use_denoising = False; g = {x: x.hide_render for x in sc.objects}; H = []
    for x in sc.objects: x.hide_render = x is not o                          # gorunmeyen komsu AO'ya leke dusurur
    for m in {s.material for s in o.material_slots}:
        t = m.node_tree; n = t.nodes.new('ShaderNodeTexImage'); n.image = im; [setattr(x, 'select', False) for x in t.nodes]; n.select = True; t.nodes.active = n; H.append((t, n))
    sec(o); bpy.ops.object.bake(type=tip, use_selected_to_active=False, use_clear=temizle, margin=pay or pay_px(im.size[0]), margin_type='EXTEND', target='IMAGE_TEXTURES', **(dict(normal_space='TANGENT', normal_r='POS_X', normal_g='POS_Y', normal_b='POS_Z') if tip == 'NORMAL' else {}))
    [t.nodes.remove(n) for t, n in H]; sc.cycles.samples, sc.cycles.use_denoising = eski          # onizleme ayari geri gelsin, yoksa sonraki goruntu kumlu cikar
    for x, v in g.items(): x.hide_render = v
def yayim(o, al):
    """Her malzemenin cikisini gecici Emission'a cevirir. al(nt, bsdf) -> soket ya da renk. Donen: geri alma islevi. Metal renginin siyah cikmasini onler."""
    G = []
    for m in {s.material for s in o.material_slots}:
        t = m.node_tree; c = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL' and n.is_active_output); b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); eski = c.inputs[0].links[0].from_socket; once = set(t.nodes); e = t.nodes.new('ShaderNodeEmission'); v = al(t, b)
        if isinstance(v, bpy.types.NodeSocket): t.links.new(v, e.inputs[0])
        else: e.inputs[0].default_value = v
        t.links.new(e.outputs[0], c.inputs[0]); G.append((t, c, eski, once))
    def geri():
        for t, c, eski, once in G: t.links.new(eski, c.inputs[0]); [t.nodes.remove(n) for n in list(t.nodes) if n not in once]
    return geri
def _birles(t, *v):
    n = t.nodes.new('ShaderNodeCombineColor')
    for i, s in enumerate(v):
        k = s.links[0].from_socket if s.is_linked else None
        if k: t.links.new(k, n.inputs[i])
        else: n.inputs[i].default_value = s.default_value
    return n.outputs[0]
def oku(im): a = np.empty(im.size[0] * im.size[1] * im.channels, np.float32); im.pixels.foreach_get(a); return a.reshape(im.size[1], im.size[0], im.channels)
def bas(im, a): im.pixels.foreach_set(np.ascontiguousarray(a, np.float32).ravel()); im.update()
def doldur(a, m):
    """Ada disini en yakin renkle kademeli doldurur: Unity'nin kucuk mip'lerinde kenara siyah sizmaz. m: gecerli piksel."""
    n = a.shape[0]
    if m.all() or not m.any(): return a
    w = m.astype(np.float32)[..., None]
    if n > 1:
        s4 = lambda x: x.reshape(n // 2, 2, n // 2, 2, -1).sum((1, 3)); k = s4(w); c = s4(a * w) / np.maximum(k, 1e-6); alt = doldur(c, k[..., 0] > 0); a = np.where(m[..., None], a, np.repeat(np.repeat(alt, 2, 0), 2, 1))
    return a
def genislet(m, k):
    for _ in range(k): x = m.copy(); x[1:] |= m[:-1]; x[:-1] |= m[1:]; x[:, 1:] |= m[:, :-1]; x[:, :-1] |= m[:, 1:]; m = x
    return m
def ag_haritasi(o, px=1024, ornek=48, boy=None, ad=None, temizle=True, im=None):
    """R kenar, G oyuk, B AO. Once bu pisirilir; katmanlar bundan okur: hizli, gurultusuz, pismis hal ile ayni."""
    boy = boy or max(o.dimensions); im = im or goruntu(ad or 'AG_' + o.name, px); t0 = time.time(); K = Mal('_ag', boy); n = K.n('ShaderNodeCombineColor', {0: K.kenar(), 1: K.oyuk(), 2: K._ao(boy * .2)}); e = K.n('ShaderNodeEmission', {'Color': n.outputs[0]}); K.nt.links.new(e.outputs[0], next(x for x in K.nt.nodes if x.type == 'OUTPUT_MATERIAL').inputs[0])
    eski = [s.material for s in o.material_slots]
    if not eski: o.data.materials.append(K.m)
    for s in o.material_slots: s.material = K.m
    gpu(); pisir_tek(o, 'EMIT', im, ornek, temizle)
    for s, m in zip(o.material_slots, eski): s.material = m
    print('ag haritasi %d px, %.1f sn' % (px, time.time() - t0)); return im
def pisir_hepsi(o, harita, klasor, ad, px=1024, ornek=8, normal=True, hedefler=None, temizle=True, kaydet=True, saydam=None):
    """Dort dosya yazar: <ad>_Base, _Normal (16 bit), _Maske, _AO; malzemede isik() varsa _Isik. saydam: cam icin temiz camin alfasi (tek yuzey; kalin duvarli fanusta .04-.07), Base RGBA yazilir, kirli yer opaklasir.
     Atlas icin ayni hedefler sozlugunu temizle=False ile yeniden ver."""
    os.makedirs(klasor, exist_ok=True); gpu(); t0 = time.time(); H = hedefler or dict(B=goruntu(ad + '_Base', px, True), M=goruntu('_mr_' + ad, px), N=goruntu(ad + '_Normal', px, kayan=True) if normal else None, D=np.zeros((px, px), bool)); H['D'] |= uv_maske(o, px)
    g = yayim(o, lambda t, b: b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].is_linked else tuple(b.inputs['Base Color'].default_value)); pisir_tek(o, 'EMIT', H['B'], ornek, temizle); g()
    g = yayim(o, lambda t, b: _birles(t, b.inputs['Metallic'], b.inputs['Roughness'])); pisir_tek(o, 'EMIT', H['M'], ornek, temizle); g()
    if normal: pisir_tek(o, 'NORMAL', H['N'], max(ornek, 16), temizle)
    def deger(t, x): return x.links[0].from_socket if x.is_linked else (x.default_value,) * 3 + (1.,) if isinstance(x.default_value, float) else tuple(x.default_value)
    pr = lambda m: next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); isikli = [s.material for s in o.material_slots if pr(s.material).inputs['Emission Strength'].default_value > 0]
    if isikli or H.get('E'):
        H['E'] = H.get('E') or goruntu(ad + '_Isik', px, True); g = yayim(o, lambda t, b: deger(t, b.inputs['Emission Color']) if b.inputs['Emission Strength'].default_value > 0 else (0, 0, 0, 1)); pisir_tek(o, 'EMIT', H['E'], ornek, temizle); g()
    if saydam is not None: H['G'] = goruntu('_g_' + ad, px); H['saydam'] = saydam; g = yayim(o, lambda t, b: deger(t, b.inputs['Transmission Weight'])); pisir_tek(o, 'EMIT', H['G'], ornek, temizle); g()
    if kaydet: paketle(H, harita, klasor, ad, px)
    print('pisti %s %d px, %.1f sn' % (ad, px, time.time() - t0)); return H
def saydam_renk(B, g, temiz, dogrusal=False):
    """Pisen renk cam ile kirin duz karisimidir; camin alfasi .05, kirinki .92 oldugu icin renk alfayla tartilir. Tartilmazsa is ve kir Unity'de beyaz cikar. g: kalan gecirgenlik (1 temiz cam)."""
    if not dogrusal: B = np.where(B <= .04045, B / 12.92, ((B + .055) / 1.055) ** 2.4)
    g = np.clip(g, 0, 1); q = g > .98; C = np.median(B[q], 0) if q.any() else np.ones(3); c = g[..., None] * C; a = temiz * g + .92 * (1 - g); R = np.clip((temiz * c + .92 * np.clip(B - c, 0, None)) / a[..., None], 0, 1)
    return (R if dogrusal else np.where(R <= .0031308, R * 12.92, 1.055 * R ** (1 / 2.4) - .055)), a
def paketle(H, harita, klasor, ad, px):
    y = lambda e: os.path.join(klasor, '%s_%s.png' % (ad, e)); mr = oku(H['M']); h = oku(harita)
    if h.shape[0] != px: k = np.linspace(0, h.shape[0] - 1, px); i = k.astype(int); j = np.minimum(i + 1, h.shape[0] - 1); w = (k - i)[:, None, None]; h = h[i] * (1 - w) + h[j] * w; w = (k - i)[None, :, None]; h = h[:, i] * (1 - w) + h[:, j] * w
    m = genislet(H['D'], pay_px(px) - 1); h, mr = doldur(h, m), doldur(mr, m); bas(H['B'], doldur(oku(H['B']), m)); P = np.zeros((px, px, 4), np.float32); P[..., 0] = mr[..., 0]; P[..., 1] = h[..., 2]; P[..., 3] = 1 - mr[..., 1]; im = goruntu(ad + '_Maske', px, alfa=True); im.alpha_mode = 'CHANNEL_PACKED'; bas(im, P); yaz(im, y('Maske'))
    a = goruntu(ad + '_AO', px); A = np.ones((px, px, a.channels), np.float32); A[..., :3] = h[..., 2:3]; bas(a, A); yaz(a, y('AO'))
    if H.get('G'): X = np.ones((px, px, 4), np.float32); b = oku(H['B']); X[..., :3], X[..., 3] = saydam_renk(b[..., :3], doldur(oku(H['G']), m)[..., 0], H['saydam'], H['B'].is_float); c = goruntu(ad + '_BaseA', px, True, alfa=True); c.alpha_mode = 'CHANNEL_PACKED'; bas(c, X); yaz(c, y('Base'))
    else: yaz(H['B'], y('Base'))
    if H.get('E'): bas(H['E'], doldur(oku(H['E']), m)); yaz(H['E'], y('Isik'))
    if H['N']: yaz(H['N'], y('Normal'), '16')
def pismis(ad, klasor, ao=False, saydam=False, isik=3.):
    """PNG'lerden URP Lit'in goreceği malzeme (karsilastirma icin). saydam: Base alfasini kullan (kirilma yok). isik: _Isik varsa gucu."""
    m = bpy.data.materials.new('P_' + ad); t = m.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); L = t.links.new
    def d(e, u):
        n = t.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(os.path.join(klasor, '%s_%s.png' % (ad, e)), check_existing=False); n.image.colorspace_settings.name = u; n.image.alpha_mode = 'CHANNEL_PACKED'; return n
    B, K = d('Base', 'sRGB'), d('Maske', 'Non-Color'); L(B.outputs[0], b.inputs['Base Color']); s = t.nodes.new('ShaderNodeSeparateColor'); L(K.outputs[0], s.inputs[0]); L(s.outputs[0], b.inputs['Metallic']); i = t.nodes.new('ShaderNodeMath'); i.operation = 'SUBTRACT'; i.inputs[0].default_value = 1; L(K.outputs[1], i.inputs[1]); L(i.outputs[0], b.inputs['Roughness'])
    if saydam: L(B.outputs['Alpha'], b.inputs['Alpha'])
    if os.path.exists(os.path.join(klasor, ad + '_Isik.png')): L(d('Isik', 'sRGB').outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = isik
    if os.path.exists(os.path.join(klasor, ad + '_Normal.png')): n = t.nodes.new('ShaderNodeNormalMap'); L(d('Normal', 'Non-Color').outputs[0], n.inputs['Color']); L(n.outputs[0], b.inputs['Normal'])
    return m
def model_pisir(r, malzemeler, klasor, ad, px=2048, uzak_px=None, ornek=64):
    """blendwright:hard-surface Model'ini (kur_lod sonucu r) iskeleti ve LOD'lari bozmadan dokular: LOD0 ve LOD1 ayri UV ve doku seti alir, yuvalar tek M_<ad> / M_<ad>_LOD1 malzemesine iner.
    malzemeler: {palet adi: f(malzeme_adi, K) -> Mal}; K = boy, yog, harita (hazir(..., **K)). uzak_px: LOD1 doku boyu (varsayilan px // 4, en az 512).
    Once denetle(), sonra bu, sonra disa_aktar(). Iskeletsiz parcalar (r['statik']) pisirilmez."""
    def kisa(m):
        k = [a for a in malzemeler if m.name == a or m.name.endswith('_' + a)]
        assert k, 'malzemeler sozlugunde yok: ' + m.name
        return max(k, key=len)
    for o, a, p, on in ((r['lod0'], ad, px, 'B_'), (r['lod1'], ad + '_LOD1', uzak_px or max(512, px // 4), 'B1_')):
        sec(o); uv_sert(o, p, az=gizli(o)); uv_denetle(o, p, pay_px(p)); yog = p / doku_boyu(o, 1.)[0]; print('yogunluk %s %.0f piksel/m' % (o.name, yog))
        h = ag_haritasi(o, p, ornek); K = dict(boy=max(o.dimensions), yog=yog, harita=h)
        for s in o.material_slots:
            k = kisa(s.material); m = malzemeler[k](on + k, K)
            if m.tur: print(m.m.name, denetle(m) or 'tamam')
            s.material = m.bitir()
        pisir_hepsi(o, h, klasor, a, p); son = pismis(a, klasor); son.name = 'M_' + a
        o.data.materials.clear(); o.data.materials.append(son); [setattr(f, 'material_index', 0) for f in o.data.polygons]

def doku_boyu(o, yog):
    """Istenen piksel/m icin gereken doku boyu (2'nin kati). UV acik olmali."""
    U = np.array([d.uv[:] for d in o.data.uv_layers.active.data]); H = gizliler(o); u = y = 0.
    for f in o.data.polygons:
        if H[f.index]: continue
        q = U[list(f.loop_indices)]; x = np.roll(q, -1, 0); u += abs((q[:, 0] * x[:, 1] - x[:, 0] * q[:, 1]).sum()) / 2; y += f.area
    k = yog / math.sqrt(u / y); return k, int(2 ** max(5, min(12, round(math.log2(k)))))
