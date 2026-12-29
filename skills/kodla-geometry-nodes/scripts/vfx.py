# -*- coding: utf-8 -*-
"""G9 VFX aglari: slash_agaci, halka_agaci, kalkan_agaci, girdap_agaci. Hepsi ayni fikir: 0-1 UV'li izgara once UV'sini yazar, sonra bukulur; acma gerekmez.
Anlasma: U = akis yonu, V = enine. Col = beyaz, alfa = uclarda sonum (sabit maske). Doku akar, maske akmaz. Capraz kapali agda V dosemesi TAM SAYI olsun.
Pivot: slash savuranin ekseni, halka yerdeki merkez, girdap taban, kalkan merkez. Ileri yon -Y."""
from gn import *
def izgara(a, nu, nv):
    g = a.n('MeshGrid', {'Size X': 1., 'Size Y': 1., 'Vertices X': nu + 1, 'Vertices Y': nv + 1}); s = a.n('SeparateXYZ', {0: g['UV Map']}); return g['Mesh'], s['X'], s['Y']
def yum(a, x, b, c): return a.aralik(x, b, c, tip='SMOOTHSTEP')
def bukulu(a, g, uv, yer, alfa, ters=False, dik=True):
    g, c = a.yakala(g, 'CORNER', UV=('VECTOR', uv), A=('FLOAT', alfa)); g = a.n('SetPosition', {'Geometry': g, 'Position': yer}); g = a.renk(a.uv(g, c.UV), 1., 1., 1., c.A)
    if ters: g = a.n('FlipFaces', {'Mesh': g})
    if dik: g = a.n('MergeByDistance', {'Geometry': g, 'Distance': 1e-4})
    return a.malzeme(a.yumusak(g), a['Malzeme'])
def slash_agaci():
    a = Agac('GN_VFX_Slash', ['Biçim', ('Yarıçap', 'FLOAT', 1.5, .05, 50, 'DISTANCE'), ('Genişlik', 'FLOAT', .6, .01, 20, 'DISTANCE', 'en geniş yeri'), ('Yay', 'FLOAT', math.radians(200), .1, math.tau, 'ANGLE'), ('Tepe yeri', 'FLOAT', 1.6, .2, 6, None, 'büyük: en geniş yer uca kayar'), ('Kalkış', 'FLOAT', .15, -2, 2, 'DISTANCE', 'dümdüz olmasın diye iç kenar kalkar'), 'Ağ', ('Boy dilim', 'INT', 24, 3, 128), ('En dilim', 'INT', 3, 1, 16), ('Malzeme', 'MATERIAL')])
    with a.bolum('Izgara'): g, u, v = izgara(a, a['Boy dilim'], a['En dilim'])
    with a.bolum('Hilal'):
        p = a.en_cok(a.m('SINE', u ** a['Tepe yeri'] * math.pi), .03); ic = 1. - v; r = a['Yarıçap'] - a.en_az(a['Genişlik'], a['Yarıçap'] * .95) * p * ic; t = a['Yay'] * (.5 - u); yer = a.xyz(a.m('SINE', t) * r, a.m('COSINE', t) * r * -1., a['Kalkış'] * p * ic)
    with a.bolum('UV, alfa, çıkış'): g = bukulu(a, g, a.xyz(u, v), yer, yum(a, u, 0., .45) * yum(a, u, 1., .94) * yum(a, v, 0., .5), dik=False)
    return a.bitir(g)
def halka_agaci():
    a = Agac('GN_VFX_Halka', ['Biçim', ('İç yarıçap', 'FLOAT', .6, 0, 100, 'DISTANCE'), ('Dış yarıçap', 'FLOAT', 1., .01, 100, 'DISTANCE'), ('Kabarma', 'FLOAT', .18, -5, 5, 'DISTANCE'), 'Ağ', ('Çevre', 'INT', 32, 3, 256), ('En dilim', 'INT', 3, 1, 32), ('Malzeme', 'MATERIAL')])
    with a.bolum('Izgara'): g, v, u = izgara(a, a['Çevre'], a['En dilim'])
    with a.bolum('Halka'): ic = a.en_az(a['İç yarıçap'], a['Dış yarıçap'] * .98); r = a.kar(u, ic, a['Dış yarıçap']); t = v * math.tau; yer = a.xyz(a.m('COSINE', t) * r, a.m('SINE', t) * r, a.m('SINE', u * math.pi) * a['Kabarma'])
    with a.bolum('UV, alfa, çıkış'): g = bukulu(a, g, a.xyz(u, v), yer, yum(a, u, 0., .6) * yum(a, u, 1., .85), True)
    return a.bitir(g)
def kalkan_agaci():
    a = Agac('GN_VFX_Kalkan', ['Biçim', ('Yarıçap', 'FLOAT', 1., .01, 100, 'DISTANCE'), ('Kapsam', 'FLOAT', math.radians(100), .1, math.pi * .98, 'ANGLE', 'tepeden eteğe'), 'Ağ', ('Çevre', 'INT', 28, 3, 128), ('Kat', 'INT', 9, 2, 64), ('Malzeme', 'MATERIAL')])
    with a.bolum('Izgara'): g, v, u = izgara(a, a['Çevre'], a['Kat'])
    with a.bolum('Küre dilimi'): f = u * a['Kapsam']; t = v * math.tau; s = a.m('SINE', f) * a['Yarıçap']; yer = a.xyz(s * a.m('COSINE', t), s * a.m('SINE', t), a.m('COSINE', f) * a['Yarıçap'])
    with a.bolum('UV, alfa, çıkış'): g = bukulu(a, g, a.xyz(u, v), yer, yum(a, u, 1., .85), True)
    return a.bitir(g)
def girdap_agaci():
    a = Agac('GN_VFX_Girdap', ['Biçim', ('Boy', 'FLOAT', 3., .01, 100, 'DISTANCE'), ('Alt yarıçap', 'FLOAT', .25, 0, 50, 'DISTANCE'), ('Üst yarıçap', 'FLOAT', 1.2, .01, 50, 'DISTANCE'), ('Açılma', 'FLOAT', 1.8, .1, 8), ('Salınım', 'FLOAT', .12, 0, 5, 'DISTANCE'), ('Eğim', 'INT', 1, -8, 8, None, 'UV kayması; tam sayı kalsın'), 'Ağ', ('Çevre', 'INT', 20, 3, 128), ('Kat', 'INT', 10, 1, 64), ('Malzeme', 'MATERIAL')])
    with a.bolum('Izgara'): g, u, v = izgara(a, a['Çevre'], a['Kat'])
    with a.bolum('Huni'): r = a.kar(v ** a['Açılma'], a['Alt yarıçap'], a['Üst yarıçap']); t = u * math.tau; k = v * a['Salınım']; yer = a.xyz(a.m('COSINE', t) * r + k * a.m('SINE', v * 7.), a.m('SINE', t) * r + k * a.m('COSINE', v * 7.), v * a['Boy'])
    with a.bolum('UV, alfa, çıkış'): g = bukulu(a, g, a.xyz(u + v * a['Eğim'], v), yer, yum(a, v, 0., .15) * yum(a, v, 1., .6))
    return a.bitir(g)
def mat_vfx(ad, renk, cekirdek=(1, 1, 1), doseme=(1., 2.), hiz=1., guc=1.3, esik=.25, periyot=48, dolu=.15, kenar=0.):
    """Akan enerji malzemesi: iki gurultu (dosenir, U'da akar) x sabit kose alfasi -> esik. Unity Shader Graph karsiligi references/g9-vfx.md. Kare dongusu: hiz*periyot tam tur."""
    import bpy; m = bpy.data.materials.new(ad)
    if not m.node_tree: m.use_nodes = True
    t = m.node_tree; N, L = t.nodes, t.links.new; N.clear(); o = N.new('ShaderNodeOutputMaterial'); uv = N.new('ShaderNodeUVMap'); uv.uv_map = 'UVMap'; s = N.new('ShaderNodeSeparateXYZ'); L(uv.outputs[0], s.inputs[0])
    def M(op, *g):
        d = N.new('ShaderNodeMath'); d.operation = op; [L(x, d.inputs[i]) if hasattr(x, 'links') else setattr(d.inputs[i], 'default_value', x) for i, x in enumerate(g)]; return d.outputs[0]
    z = N.new('ShaderNodeValue'); f = z.outputs[0].driver_add('default_value').driver; f.expression = f'frame/{periyot}'; T = []                          # dikissiz: V'yi cembere, U+zaman'i da cembere sar (4B)
    for k, (du, dv, h, sc) in enumerate(((doseme[0], doseme[1], hiz, 1.), (doseme[0] * 2, doseme[1] * 2, hiz * 2, 1.))):
        au = M('MULTIPLY', M('SUBTRACT', M('MULTIPLY', s.outputs[0], du), M('MULTIPLY', z.outputs[0], h)), math.tau); av = M('MULTIPLY', M('MULTIPLY', s.outputs[1], round(dv)), math.tau); n = N.new('ShaderNodeTexNoise'); n.noise_dimensions = '4D'; n.inputs['Scale'].default_value = .55; n.inputs['Detail'].default_value = 1.5; c = N.new('ShaderNodeCombineXYZ'); L(M('COSINE', au), c.inputs[0]); L(M('SINE', au), c.inputs[1]); L(M('MULTIPLY', M('COSINE', av), 1.4), c.inputs[2]); L(c.outputs[0], n.inputs['Vector']); L(M('ADD', M('MULTIPLY', M('SINE', av), 1.4), k * 9.), n.inputs['W']); T.append(n.outputs[0])
    at = N.new('ShaderNodeAttribute'); at.attribute_name = 'Col'; g = M('ADD', M('MULTIPLY', T[0], .65), M('MULTIPLY', T[1], .45)); g = M('ADD', M('MULTIPLY', M('SUBTRACT', g, .55), 3.6), .5 + dolu); d = M('MULTIPLY', g, at.outputs['Alpha'])
    if kenar: lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .45; d = M('MULTIPLY', d, M('ADD', M('MULTIPLY', lw.outputs[1], kenar), 1 - kenar))      # kalkan: yuzun ortasi saydam, siluet dolu
    r = N.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; L(d, r.inputs[0]); r.inputs[1].default_value = esik; r.inputs[2].default_value = esik + .14; r2 = N.new('ShaderNodeMapRange'); L(d, r2.inputs[0]); r2.inputs[1].default_value = esik + .25; r2.inputs[2].default_value = esik + .8
    x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; q = [k for k in x.inputs if k.enabled]; L(r2.outputs[0], q[0]); q[1].default_value = (*renk, 1); q[2].default_value = (*cekirdek, 1); e = N.new('ShaderNodeEmission'); L(next(k for k in x.outputs if k.enabled), e.inputs[0]); e.inputs[1].default_value = guc; b = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader'); L(r.outputs[0], mx.inputs[0]); L(b.outputs[0], mx.inputs[1]); L(e.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0]); m.surface_render_method = 'BLENDED'; m.diffuse_color = (*renk, 1); return m
def patlama_agaci():
    """Stilize patlama topu, 1..Kare arasi buyur ve erir. Flipbook kaynagi ya da tek kare parcacik agi. Col: R kabarcik kimligi, G kabarma, B omur 0-1."""
    a = Agac('GN_VFX_Patlama', ['Biçim', ('Yarıçap', 'FLOAT', 1., .01, 100, 'DISTANCE'), ('Kabarcık', 'FLOAT', .42, 0, 2, 'FACTOR', 'yarıçapa oranla'), ('Sıklık', 'FLOAT', 1.5, .1, 10), ('Bölme', 'INT', 5, 1, 6), 'Zaman', ('Kare', 'INT', 16, 2, 500), ('Tohum', 'FLOAT', 0.), ('Malzeme', 'MATERIAL')])
    with a.bolum('Zaman'): t = a.en_az(a.en_cok((a.zaman['Frame'] - 1.) / (a['Kare'] - 1.), 0.), 1.); buyu = 1. - a.m('POWER', 1. - t, 3.); R = a['Yarıçap'] * (buyu * .85 + .15)
    with a.bolum('Kabarcık: 1 - uzaklık²'):
        g = a.n('MeshIcoSphere', {'Radius': 1., 'Subdivisions': a['Bölme']}); g = a.uv(g['Mesh'], g['UV Map']); g, c = a.yakala(g, 'POINT', P=('VECTOR', a.konum)); w = a['Tohum'] + t * .35; H = []
        for k in (1., 2.2): v = a.n('TexVoronoi', {'Vector': c.P, 'W': w + k, 'Scale': a['Sıklık'] * k}, voronoi_dimensions='4D'); d = v['Distance']; H.append((1. - d * d, v['Color']))
        h = H[0][0] + H[1][0] * .4; kim = a.n('SeparateColor', {0: H[0][1]})['Red']; g, e = a.yakala(g, 'POINT', H=('FLOAT', h), K=('FLOAT', kim)); g = a.n('SetPosition', {'Geometry': g, 'Position': c.P * ((1. + (e.H - .9) * a['Kabarcık'] * (t * .8 + .6)) * R) + a.xyz(0, 0, t * t * .35) * a['Yarıçap']})
    with a.bolum('Çıkış'): g = a.malzeme(a.yumusak(a.renk(g, e.K, a.aralik(e.H, .55, 1.3), t)), a['Malzeme'])
    return a.bitir(g)
def mat_patlama(ad):
    """Col.B omur: ates -> duman; gurultu esigiyle erir. Ton sayisi az, gecis sert."""
    import bpy; m = bpy.data.materials.new(ad)
    if not m.node_tree: m.use_nodes = True
    t = m.node_tree; N, L = t.nodes, t.links.new; N.clear(); o = N.new('ShaderNodeOutputMaterial'); at = N.new('ShaderNodeAttribute'); at.attribute_name = 'Col'; s = N.new('ShaderNodeSeparateColor'); L(at.outputs['Color'], s.inputs[0])
    def M(op, *g):
        d = N.new('ShaderNodeMath'); d.operation = op; [L(x, d.inputs[i]) if hasattr(x, 'links') else setattr(d.inputs[i], 'default_value', x) for i, x in enumerate(g)]; return d.outputs[0]
    isi = M('ADD', M('SUBTRACT', M('ADD', M('MULTIPLY', s.outputs[1], .55), .75), M('MULTIPLY', s.outputs[2], 1.55)), M('MULTIPLY', s.outputs[0], .25)); r = N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; E = r.color_ramp.elements
    for i, (p, c) in enumerate(((0., (.075, .062, .075)), (.22, (.16, .125, .13)), (.42, (.75, .1, .01)), (.62, (1., .33, .02)), (.86, (1., .8, .25)), (1.0, (1., .97, .8)))):
        e = E[i] if i < 2 else E.new(p); e.position = p; e.color = (*c, 1)
    L(isi, r.inputs[0]); e = N.new('ShaderNodeEmission'); L(r.outputs[0], e.inputs[0]); lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; L(M('ADD', M('MULTIPLY', M('SUBTRACT', 1., lw.outputs[1]), .55), .6), e.inputs[1])
    tc = N.new('ShaderNodeTexCoord'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.4; n.inputs['Detail'].default_value = 2.; L(tc.outputs['Object'], n.inputs[0]); al = M('GREATER_THAN', n.outputs[0], M('SUBTRACT', M('MULTIPLY', s.outputs[2], 1.25), .5)); b = N.new('ShaderNodeBsdfTransparent'); x = N.new('ShaderNodeMixShader'); L(al, x.inputs[0]); L(b.outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); return m
