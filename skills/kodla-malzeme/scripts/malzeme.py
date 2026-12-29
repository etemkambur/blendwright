# -*- coding: utf-8 -*-
"""Kodla malzeme: PBR taban + kenar, kir, toz, cizik, renk oynamasi + stilize boyama. Blender 5.3.1, Cycles.

    from malzeme import *
    m = hazir('boyali', 'M_Kutu', boy=.4, yog=1024, renk='#3F6B4A')     # boy: nesnenin en uzun kenari (m), yog: piksel/m
    m.asinma(.5); m.kir(.4); m.toz(.3); nesne.data.materials.append(m.bitir())
Butun boylar METRE ve Object koordinatinda: nesnenin olcegi uygulanmis olsun. Renkler sRGB hex.
Kenar ve oyuk maskesi iki yoldan gelir: harita=None canli dugum (yavas, gurultulu); harita=ag_haritasi(...) onceden pisirilmis (hizli, temiz; UV ister)."""
import bpy, math, os, numpy as np
from mathutils import Vector
Soket = bpy.types.NodeSocket

def hx(h, a=1.):
    """'#885E36' (sRGB) -> dugumun istedigi dogrusal RGBA"""
    if not isinstance(h, str): return tuple(h)
    h = h.lstrip('#'); f = lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
    return tuple(f(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)) + (a,)
def srgb(c):
    """dogrusal -> 0-255 sRGB"""
    return [round(255 * (12.92 * v if v <= .0031308 else 1.055 * v ** (1 / 2.4) - .055)) for v in c[:3]]
def ton(h, k, doy=1.):
    """rengi k kat ac/koyult (dogrusal), doygunlugu doy ile carp"""
    r = np.array(hx(h)[:3]) * k; g = r @ (.2126, .7152, .0722); return tuple(np.clip(g + (r - g) * doy, 0, 1)) + (1.,)

# tur: (renk, metal, puruz, gecerli puruz araligi)
TABLO = {
    'celik': ('#C5C6C8', 1, .30, (.12, .55)), 'koyu_celik': ('#67686C', 1, .40, (.25, .60)), 'altin': ('#FFD06A', 1, .16, (.08, .45)),
    'pirinc': ('#C8AB62', 1, .36, (.15, .55)), 'bakir': ('#EDB397', 1, .32, (.15, .60)), 'boyali': ('#3F6B4A', 0, .42, (.25, .70)),
    'polimer': ('#2C2D30', 0, .58, (.35, .75)), 'kaucuk': ('#2E2D2C', 0, .82, (.70, .95)), 'cam': ('#F6F9F8', 0, .05, (.03, .30)),
    'deri': ('#6A4129', 0, .52, (.35, .75)), 'kumas': ('#50607A', 0, .90, (.80, 1.0)), 'ahsap': ('#8A5F3A', 0, .62, (.30, .85)),
    'beton': ('#97948C', 0, .88, (.75, .95)), 'tas': ('#7E7A72', 0, .82, (.65, .95)), 'cilt': ('#C08B72', 0, .48, (.35, .65)),
}

class Mal:
    def __init__(s, ad, boy=1., yog=1024, harita=None, renk='#808080', metal=0., ruf=.5, tohum=0.):
        eski = bpy.data.materials.get(ad)
        if eski: bpy.data.materials.remove(eski)
        s.m = bpy.data.materials.new(ad); s.nt = s.m.node_tree; s.b = next(n for n in s.nt.nodes if n.type == 'BSDF_PRINCIPLED'); s.tur = None
        s.boy, s.ince, s.harita, s.tohum = boy, 2.5 / yog, harita, tohum       # ince: dokuda secilebilen en kucuk ayrinti
        s.renk, s.metal, s.ruf, s.nor, s.gecir, s.isi = hx(renk), metal, ruf, None, None, None
        s.obj = s.n('ShaderNodeTexCoord').outputs['Object']; s.geo = s.n('ShaderNodeNewGeometry'); s._k = {}
    # ---- dugum kisayollari: girdi soket ya da sayi olabilir
    def n(s, tip, girdi=None, **oz):
        n = s.nt.nodes.new(tip)
        for k, v in oz.items(): setattr(n, k, v)
        for k, v in (girdi or {}).items(): s.bag(v, n.inputs[k])
        return n
    def bag(s, v, soket):
        if isinstance(v, Soket): s.nt.links.new(v, soket)
        else: soket.default_value = v
    def f(s, op, a, b=0., sik=True): return s.n('ShaderNodeMath', {0: a, 1: b}, operation=op, use_clamp=sik).outputs[0]
    def carp(s, *a):
        x = a[0]
        for y in a[1:]: x = s.f('MULTIPLY', x, y)
        return x
    def ters(s, a): return s.f('SUBTRACT', 1., a)
    def ara(s, x, a, b, c=0., d=1., yum=True):
        """x'i a..b araligindan c..d'ye tasir (sinirli); yum: yumusak gecis"""
        n = s.n('ShaderNodeMapRange', interpolation_type='SMOOTHSTEP' if yum else 'LINEAR')
        for i, v in enumerate((x, a, b, c, d)): s.bag(v, n.inputs[i])
        return n.outputs[0]
    def mix(s, t, a, b, mod='MIX'):
        """renk karisimi. Mix dugumunde ayni adda soketler var: sira 0 oran, 6 A, 7 B, cikis 2"""
        n = s.n('ShaderNodeMix', data_type='RGBA', blend_type=mod); [s.bag(v, n.inputs[i]) for i, v in ((0, t), (6, a), (7, b))]; return n.outputs[2]
    def mixf(s, t, a, b): n = s.n('ShaderNodeMix', data_type='FLOAT'); [s.bag(v, n.inputs[i]) for i, v in ((0, t), (2, a), (3, b))]; return n.outputs[0]
    def rampa(s, x, duraklar, mod='LINEAR'):
        n = s.n('ShaderNodeValToRGB', {'Fac': x}); r = n.color_ramp; r.interpolation = mod
        while len(r.elements) < len(duraklar): r.elements.new(.5)
        for e, (p, c) in zip(r.elements, sorted(duraklar)): e.position = p; e.color = hx(c)
        return n.outputs['Color']
    # ---- desenler
    def yer(s, esnet=(1, 1, 1), don=(0, 0, 0), boz=0., bozboy=.05):
        """Object koordinati (m). esnet < 1 olan eksende desen uzar. boz: metre olarak egrilme"""
        v = s.obj
        if boz:
            g = s.n('ShaderNodeTexNoise', {'Vector': v, 'Scale': 1 / bozboy, 'Detail': 2.}); d = s.n('ShaderNodeVectorMath', {0: g.outputs['Color'], 1: (.5, .5, .5)}, operation='SUBTRACT').outputs[0]
            e = s.n('ShaderNodeVectorMath', {0: d}, operation='SCALE'); e.inputs['Scale'].default_value = boz * 2; v = s.n('ShaderNodeVectorMath', {0: v, 1: e.outputs[0]}, operation='ADD').outputs[0]
        m = s.n('ShaderNodeMapping', {'Vector': v, 'Location': (s.tohum * 7.3, s.tohum * 3.1, s.tohum * 5.7), 'Rotation': don, 'Scale': esnet}); return m.outputs[0]
    def gur(s, boy, det=3., kaba=.5, v=None, renk=False):
        """boy: leke boyu (m). Dokuda gorunmeyecek kadar kucukse buyutulur."""
        n = s.n('ShaderNodeTexNoise', {'Vector': v or s.yer(), 'Scale': 1 / max(boy, s.ince), 'Detail': min(det, max(0., math.log2(max(boy, s.ince) / s.ince) + .5)), 'Roughness': kaba}); return n.outputs['Color' if renk else 'Fac']
    def bump(s, yuk, derinlik, dogrultu=1.):
        """derinlik: siyah-beyaz arasi gercek yukseklik (m). Distance'in 5.x varsayilani 0,001: hep elle yazilir."""
        n = s.n('ShaderNodeBump', {'Height': yuk, 'Distance': derinlik, 'Strength': dogrultu})
        if s.nor: s.bag(s.nor, n.inputs['Normal'])
        s.nor = n.outputs[0]
    # ---- agdan gelen maskeler (0-1)
    def _har(s, kanal):
        if 'h' not in s._k: s._k['h'] = s.n('ShaderNodeSeparateColor', {0: s.n('ShaderNodeTexImage', image=s.harita).outputs[0]}).outputs
        return s._k['h'][kanal]
    def _ao(s, d, n=8): return s.n('ShaderNodeAmbientOcclusion', {'Distance': d}, samples=n).outputs['AO']
    def kenar(s, r=None, genis=.7):
        """disbukey kenar 1, duz ve icbukey 0. Bevel dugumu icbukey koseyi de yakar; oyugu yakin AO siler. genis: 5 kat genis ikinci tarama, yuvarlak donusleri de yakalar."""
        if s.harita and not r: return s._har(0)
        r = r or kenar_boy(s.boy); x = None
        for R, g, a0, a1 in ((r, 1., .62, .88), (r * 5, genis, .93, .995)):      # genis taramada AO esigi siki: yoksa duz yuzeye degen borunun cevresine hale cizer
            b = s.n('ShaderNodeBevel', {'Radius': R}, samples=8).outputs[0]; k = s.carp(s.ara(s.n('ShaderNodeVectorMath', {0: b, 1: s.geo.outputs['Normal']}, operation='DOT_PRODUCT').outputs['Value'], .995, .90), s.ara(s._ao(R * 1.6), a0, a1), g); x = s.f('MAXIMUM', x, k) if x else k
        return x
    def oyuk(s): return s._har(1) if s.harita else s.ters(s._ao(oyuk_boy(s.boy)))
    def yukari(s): return s.n('ShaderNodeSeparateXYZ', {0: s.geo.outputs['Normal']}).outputs[2]
    def bolge(s, B):
        """[((x,y,z), yaricap), ...] noktalarina yakinlik: elin, kilifin, zeminin surttugu yer. Object koordinati."""
        x = None
        for c, r in B:
            d = s.n('ShaderNodeVectorMath', {0: s.obj, 1: c}, operation='DISTANCE').outputs['Value']; k = s.ara(d, r, r * .25); x = s.f('MAXIMUM', x, k) if x else k
        return x
    # ---- katmanlar
    def ustune(s, t, renk=None, metal=None, ruf=None):
        """t maskesiyle uste yeni malzeme koyar: uc kanal birlikte degisir"""
        if renk is not None: s.renk = s.mix(t, s.renk, hx(renk) if not isinstance(renk, Soket) else renk)
        if metal is not None: s.metal = s.mixf(t, s.metal, metal)
        if ruf is not None: s.ruf = s.mixf(t, s.ruf, ruf)
        if s.gecir is not None and metal is not None: s.gecir = s.mixf(t, s.gecir, 0.)              # camin ustundeki kir isik gecirmez, yoksa renkli cam olur
    def oynama(s, g=.12, r=.08, boy=None):
        """genis renk ve puruz oynamasi: tek renk yuzey plastik durur"""
        a = s.gur(boy or s.boy / 4, 4., .55); s.renk = s.mix(1., s.renk, s.rampa(s.ara(a, .3, .7), [(0, (1 - g,) * 3 + (1,)), (1, (1 + g * .6,) * 3 + (1,))]), 'MULTIPLY'); s.ruf = s.f('ADD', s.ruf, s.ara(s.gur((boy or s.boy / 4) * .6, 5., .6), .3, .7, -r, r))
    def asinma(s, g=.5, renk='#BFC0C2', metal=1., ruf=.32, astar=None, bolge=None, derin=None):
        """g 0-1. Kenar x parcali gurultu; bolge verilirse asinma orada toplanir. astar: boya altindaki ara kat rengi."""
        k = s.kenar(); iri = s.ara(s.gur(s.boy / 5, 3.), .36, .62); ufak = s.ara(s.gur(s.boy / 40, 5., .62), .3, .7, 0., 1., False); yer = s.f('ADD', s.carp(s.bolge(bolge), .62), s.carp(iri, .38)) if bolge else iri
        t = s.f('ADD', s.f('MULTIPLY', k, s.ara(yer, 0., 1., .30, 1.)), s.f('MULTIPLY', s.f('SUBTRACT', ufak, .5, False), .55, False), False)
        if bolge: t = s.f('ADD', t, s.carp(s.bolge(bolge), .22), False)                 # surtunen yer biraz one gecer; duz yuzeyin ortasi icin soyul()
        e = .90 - .55 * g
        if astar: s.ustune(s.ara(t, e - .07, e - .04), astar, 0., .6)
        a = s.ara(t, e, e + .035)
        if metal == 1.: ruf = s.ara(ufak, .2, .8, ruf - .08, ruf + .12)
        s.ustune(a, renk, metal, ruf)
        if derin: s.bump(s.ters(s.ara(t, e - .07, e + .01)), derin)
        return a
    def soyul(s, bolge, g=.5, renk='#B9B8B6', astar='#7A3E2A', boy=None, derin=.00025, metal=1., ruf=.36):
        """Duz yuzeyde pul pul kalkmis boya: darbe yerleri. asinma() yalniz kenari soyar. bolge: [(nokta, yaricap)], yaricaplari farkli ver. g: bolgenin ne kadari soyuk. boy: pul boyu (m)."""
        n = s.ara(s.gur(boy or s.boy / 19, 5., .62), .28, .72, 0., 1., False); t = s.f('ADD', s.carp(s.bolge(bolge), .55), s.carp(n, .60), False); e = 1.01 - .30 * g
        if astar: s.ustune(s.ara(t, e - .055, e - .04), astar, 0., .7)
        a = s.ara(t, e, e + .02); s.ustune(a, renk, metal, s.ara(n, .3, .9, ruf - .06, ruf + .10)); s.bump(s.ters(s.ara(t, e - .06, e - .035)), derin); return a
    def pas(s, g=.4, renk='#7A3F20', koyu='#3E2118', bolge=None):
        """celigin oyugunda, dibinde ve verilen bolgelerde iki tonlu pas: metal degil, mat, hafif kabarik"""
        a = s.gur(s.boy / 12, 5., .65); b = s.gur(s.boy / 45, 4., .6); t = s.f('ADD', s.carp(s.oyuk(), .55), s.f('MULTIPLY', a, .75, False), False)
        if bolge: t = s.f('ADD', t, s.carp(s.bolge(bolge), .35), False)
        t = s.ara(s.f('ADD', t, s.f('MULTIPLY', s.f('SUBTRACT', b, .5, False), .35, False), False), .80 - .5 * g, .98 - .5 * g); s.ustune(t, s.mix(s.ara(b, .38, .62), hx(koyu), hx(renk)), 0., .86); s.bump(s.carp(t, b), .00015); return t
    def isik(s, renk='#FFB040', t=1., guc=3.):
        """kendi isigi: alev, lamba, ekran. t: maske. Dokuya renk x t piser; guc malzemede kalir (Unity: _EmissionColor)."""
        s.isi = s.mix(t, (0, 0, 0, 1), renk if isinstance(renk, bpy.types.NodeSocket) else hx(renk)); s.isi_guc = guc
    def cizik(s, g=.4, renk=None, metal=None, ruf=None, uzun=None, en=None, bolge=None, yon=None):
        """Duz, ince, iki ucu sivri cizikler: her Voronoi hucresinde rastgele bir duzlem yuzeyi keser. Gurultunun esik cizgisi KULLANMA: kivrilir, sac gibi durur. yon: (x,y,z) verilirse cizikler ona dik toplanir."""
        L0 = uzun or s.boy / 4; x = None; V = lambda op, a, b=(0, 0, 0), c=0: s.n('ShaderNodeVectorMath', {0: a, 1: b}, operation=op).outputs[c]
        for i, k in enumerate((1., .55, .3)):
            L = L0 * k; v = s.yer((1, 1, 1), (i * 1.1, i * .7, i * 1.9)); n = s.n('ShaderNodeTexVoronoi', {'Vector': v, 'Scale': 1 / L}, feature='F1'); d = V('SUBTRACT', v, n.outputs['Position']); q = V('SUBTRACT', n.outputs['Color'], (.5, .5, .5))
            if yon: q = V('ADD', V('SCALE', q), tuple(yon))
            c = s.n('ShaderNodeSeparateColor', {0: n.outputs['Color']}).outputs; R = s.ara(c[1], 0., 1., .25 * L, .6 * L, False); u = s.f('DIVIDE', V('LENGTH', d, c=1), R, False); w = s.f('MULTIPLY', s.ters(u), en or max(s.boy * .0008, s.ince * .28), False)
            e = s.f('ABSOLUTE', V('DOT_PRODUCT', d, V('NORMALIZE', q), 1), sik=False); t = s.carp(s.f('LESS_THAN', e, w), s.ara(c[2], 1 - g, 1.02 - g, 0., 1.), s.ara(c[0], 0., 1., .3, 1.)); x = s.f('MAXIMUM', x, t) if x else t
        x = s.carp(x, s.ara(s.f('ADD', s.gur(s.boy / 3, 2.), s.carp(s.bolge(bolge), .3)) if bolge else s.gur(s.boy / 3, 2.), .42, .62)); s.ustune(x, renk, metal, ruf if ruf is not None else s.f('ADD', s.ruf, .15)); return x
    def kir(s, g=.5, renk='#33281D', ruf=.88, bolge=None):
        """oyukta biriken kir: metal degildir, her seyi orter"""
        o = s.oyuk(); a = s.gur(s.boy / 9, 5., .6); t = s.f('ADD', o, s.f('MULTIPLY', s.f('SUBTRACT', a, .5, False), .9, False), False)
        if bolge: t = s.f('ADD', t, s.carp(s.bolge(bolge), .55), False)
        t = s.carp(s.ara(t, .72 - .5 * g, 1.02 - .5 * g), .55 + .4 * g); s.ustune(t, renk, 0., ruf); return t
    def toz(s, g=.4, renk='#A39682', ruf=.95):
        """yalniz yukari bakan yuze konar, oyukta kalinlasir"""
        t = s.carp(s.ara(s.yukari(), .35, .95), s.ara(s.f('ADD', s.gur(s.boy / 7, 5., .6), s.carp(s.oyuk(), .4)), .62 - .35 * g, .95 - .3 * g), .35 + .5 * g); s.ustune(t, renk, 0., ruf); return t
    def bitir(s):
        s.ruf = s.ara(s.ruf, .04, .98, .04, .98, False) if isinstance(s.ruf, Soket) else s.ruf
        s.bag(s.renk, s.b.inputs['Base Color']); s.bag(s.metal, s.b.inputs['Metallic']); s.bag(s.ruf, s.b.inputs['Roughness'])
        if s.nor: s.bag(s.nor, s.b.inputs['Normal'])
        if s.gecir is not None: s.bag(s.gecir, s.b.inputs['Transmission Weight'])
        if s.isi: s.bag(s.isi, s.b.inputs['Emission Color']); s.b.inputs['Emission Strength'].default_value = s.isi_guc
        return s.m

kenar_boy = lambda boy: float(np.clip(boy * .0065, .0008, .015))    # asinma seridinin boyu
oyuk_boy = lambda boy: float(np.clip(boy * .08, .004, .25))

# ------------------------------------------------------------------ hazir malzemeler (yuzey desenleri gercek boyda)
def hazir(tur, ad=None, boy=.3, yog=1024, harita=None, renk=None, ruf=None, tohum=0., eksen=0):
    """TABLO'daki tur + kendi ince deseni. eksen: ahsap damarinin gittigi eksen (0 x, 1 y, 2 z)."""
    R, met, P, _ = TABLO[tur]; s = Mal(ad or 'M_' + tur, boy, yog, harita, renk or R, float(met), ruf if ruf is not None else P, tohum); s.tur = tur; r0 = s.renk
    if tur in ('celik', 'koyu_celik', 'altin', 'pirinc', 'bakir'):
        s.oynama(.06, .05); s.ruf = s.f('ADD', s.ruf, s.ara(s.gur(.0006, 2., .6, s.yer((.012, 1, 1))), .3, .7, -.025, .025))        # taslama yonu: ince, uzun
        if tur in ('pirinc', 'bakir'): s.ustune(s.carp(s.ara(s.gur(boy / 6, 5., .6), .5, .72), .35), ton(renk or R, .55, 1.25), None, s.f('ADD', s.ruf, .14))    # kararma
    elif tur == 'boyali':
        s.oynama(.10, .05); s.bump(s.gur(.0035, 1.), .00006)                   # portakal kabugu
    elif tur == 'polimer':
        s.oynama(.08, .05); s.bump(s.gur(.0009, 1.), .00010)
    elif tur == 'kaucuk':
        s.oynama(.10, .04); s.bump(s.gur(.0016, 3., .6), .00010)
    elif tur == 'cam':
        s.gecir = 1.; s.b.inputs['IOR'].default_value = 1.5; s.ruf = s.ara(s.gur(boy / 4, 5., .6), .45, .75, s.ruf, s.ruf + .10)    # parmak izi, bulanik leke
    elif tur == 'deri':
        v = s.yer(boz=.0008, bozboy=.004); k = s.n('ShaderNodeTexVoronoi', {'Vector': v, 'Scale': 1 / max(.0022, s.ince * 1.6)}, feature='DISTANCE_TO_EDGE').outputs['Distance']; c = s.ara(k, 0., .22)
        s.oynama(.22, .07, boy / 3); s.renk = s.mix(s.carp(s.ters(c), .55), s.renk, ton(renk or R, .35)); s.ruf = s.f('ADD', s.ruf, s.carp(s.ters(c), .15)); s.bump(c, .00028)
    elif tur == 'kumas':
        a = max(.0011, s.ince * .8); q = s.n('ShaderNodeSeparateXYZ', {0: s.yer(boz=.0006, bozboy=.01)}).outputs; w = [s.f('SINE', s.f('MULTIPLY', q[i], math.pi / a, False), sik=False) for i in range(3)]
        o = s.f('ADD', s.f('MULTIPLY', w[0], w[2], False), s.f('MULTIPLY', w[1], w[2], False), False); c = s.ara(o, -.9, .9)
        s.oynama(.16, .03, boy / 3); s.renk = s.mix(s.ara(c, 0., .7, .5, 0.), s.renk, ton(renk or R, .4)); s.bump(c, .00035); s.b.inputs['Sheen Weight'].default_value = .25; s.b.inputs['Sheen Roughness'].default_value = .5
    elif tur == 'ahsap':
        e = [1., 1., 1.]; e[eksen] = .07; ha = max(.007, s.ince * 3.5); v = s.yer(tuple(e), boz=.012, bozboy=.09); w = s.n('ShaderNodeVectorMath', {0: v, 1: tuple(0. if i == eksen else (.031, -.047, .038)[i] for i in range(3))}, operation='SUBTRACT').outputs[0]; w = s.n('ShaderNodeVectorMath', {0: w, 1: tuple(0. if i == eksen else 1. for i in range(3))}, operation='MULTIPLY').outputs[0]
        d = s.n('ShaderNodeVectorMath', {0: w}, operation='LENGTH').outputs['Value']; h = s.f('FRACT', s.f('MULTIPLY', d, 1 / ha, False)); h = s.carp(s.ara(h, 0., .78), s.ara(h, 1., .86))       # yil halkasi: yavas koyulur, birden acilir
        e[eksen] = .025; lif = s.gur(.0022, 3., .6, s.yer(tuple(e)))
        s.renk = s.mix(s.carp(h, s.ara(s.gur(boy / 4, 2.), .35, .65, .35, .8)), ton(renk or R, 1.2), ton(renk or R, .45, 1.1)); s.renk = s.mix(s.ara(lif, .52, .72, 0., .55), s.renk, ton(renk or R, .3)); s.oynama(.12, .06); s.ruf = s.f('ADD', s.ruf, s.carp(h, .10)); s.bump(s.ters(s.ara(lif, .5, .75)), .00025); s.bump(s.ters(h), .00012)
    elif tur in ('beton', 'tas'):
        s.oynama(.16, .04, boy / 3); o = s.n('ShaderNodeTexVoronoi', {'Vector': s.yer(boz=.004, bozboy=.02), 'Scale': 1 / max(.014, s.ince * 3)}, feature='F1').outputs['Distance']; del_ = s.carp(s.ara(o, .26, .12), s.ara(s.gur(.05, 2.), .5, .62))
        if tur == 'tas': b = s.gur(.045, 6., .62); s.bump(b, .010); s.renk = s.mix(s.ara(b, .58, .40, 0., .55), s.renk, ton(renk or R, .4)); s.renk = s.mix(s.ara(s.gur(.09, 3.), .55, .68, 0., .5), s.renk, hx('#8F7F66'))
        else: s.renk = s.mix(s.carp(del_, .8), s.renk, ton(renk or R, .3)); s.bump(s.ters(del_), .0025); s.bump(s.gur(.004, 3., .6), .0004)
    elif tur == 'cilt':
        k = s.n('ShaderNodeTexVoronoi', {'Vector': s.yer(), 'Scale': 1 / max(.0014, s.ince * 1.6)}, feature='F1').outputs['Distance']; s.renk = s.mix(s.ara(s.gur(boy / 8, 4., .6), .45, .7, 0., .35), s.renk, hx('#B8604E')); s.oynama(.05, .06); s.bump(s.ters(k), .00010)
        s.b.inputs['Subsurface Weight'].default_value = .15; s.b.inputs['Subsurface Scale'].default_value = .008
    s.renk0 = r0; return s

def denetle(tur_ya_mal, renk=None, metal=None, ruf=None):
    """Taban degerin fiziksel araligi. Donen: sorun listesi. Kaplama (koyu_celik: oksit, nitrur) bilerek acik metalden koyudur: F0 0,08-0,20."""
    t = tur_ya_mal.tur if isinstance(tur_ya_mal, Mal) else tur_ya_mal; R, M, P, A = TABLO[t]; c = srgb(hx(renk or (tur_ya_mal.renk0 if isinstance(tur_ya_mal, Mal) else R))); M = M if metal is None else metal; P = P if ruf is None else ruf; S = []; lum = np.dot(c, (.2126, .7152, .0722))
    if M not in (0, 1): S.append('metal %.2f: 0 ya da 1 olmali' % M)
    if M == 1 and t == 'koyu_celik' and not 80 <= lum <= 124: S.append('kaplamali metal parlakligi %d: 80-124' % lum)
    if M == 1 and t != 'koyu_celik' and lum < (165 if t == 'pirinc' else 180): S.append('ham metal parlakligi %d: en az %d' % (lum, 165 if t == 'pirinc' else 180))
    if M == 0 and t != 'cam' and (max(c) < 30 or max(c) > 243): S.append('metal olmayan renk %s: 30-243 disinda' % c)
    if not A[0] <= P <= A[1]: S.append('puruz %.2f: %s icin %.2f-%.2f' % (P, t, *A))
    return S

# ------------------------------------------------------------------ stilize: elle boyanmis gorunum
BOYA = {   # koyu (oyuk), orta, acik, kenar isigi. Koyu uc siyah degil: doygun ve renkli
    'tahta': ('#4A2418', '#8E5530', '#BE8448', '#E6BC7C'), 'demir': ('#22242E', '#4C525E', '#727C86', '#AEBBC0'), 'pirinc': ('#6A3A16', '#BE8428', '#E6BA4C', '#FBE8A0'),
    'tas': ('#3B3A48', '#6E6C74', '#93918E', '#C6BEAC'), 'cilt': ('#8C4236', '#CE8463', '#ECB08A', '#FBD2AE'), 'kumas': ('#28305A', '#4A64A0', '#7296C4', '#A8C8E0'), 'deri': ('#3C1C18', '#7A4028', '#A8643C', '#D69A62'), 'yaprak': ('#1E3E34', '#46783A', '#86A848', '#CBD880'),
}
def stilize(renk, ad=None, boy=.5, yog=512, harita=None, z=None, ruf=.75, metal=0., firca=.5, kenar=.6, oyuk=.8, ust=.5, gecis=.5, damar=None, tahta=0., allik=None, tohum=0.):
    """Butun golge tek degere toplanir (0 koyu, 1 acik), deger BOYA paletinden gecer: koyulasinca renk de kayar, camur olmaz.
    z: (alt, ust) yukseklik gecisi icin; gecis, ust (yukari bakan yuz acik), firca, kenar, oyuk: 0-1 guc. damar: ahsap cizgisinin ekseni 0-2. tahta: parca basina ton farki. allik: (renk, guc, bolgeler) ciltte eklem, el, ayak kizarmasi."""
    P = BOYA[renk] if isinstance(renk, str) else renk; s = Mal(ad or 'S_' + str(renk), boy, yog, harita, P[1], metal, ruf, tohum); s.tur = None; T = lambda *a: s.f(*a, False)
    v = .5; q = s.n('ShaderNodeSeparateXYZ', {0: s.obj}).outputs
    if z: v = T('ADD', v, s.ara(q[2], z[0], z[1], -.22 * gecis, .22 * gecis))
    v = T('ADD', v, s.ara(s.yukari(), -1., 1., -.30 * ust, .30 * ust, False))
    # firca izi: egrilmis Voronoi hucrelerinin duz tonu; iki boy, ust uste
    for b, g in ((boy / 7, .20), (boy / 16, .11)):
        c = s.n('ShaderNodeTexVoronoi', {'Vector': s.yer((1, 1, .55), (.5, .3, .2), boz=b * .35, bozboy=b * .8), 'Scale': 1 / b, 'Smoothness': .25}, feature='SMOOTH_F1').outputs['Color']; v = T('ADD', v, s.ara(s.n('ShaderNodeSeparateColor', {0: c}).outputs[0], 0., 1., -g * firca, g * firca, False))
    if tahta: v = T('ADD', v, s.ara(s.geo.outputs['Random Per Island'], 0., 1., -tahta, tahta, False))
    v = T('SUBTRACT', v, s.f('MULTIPLY', s.ara(s.oyuk(), .10, .75), .75 * oyuk))
    if damar is not None:                                      # cizgi: koyu iz + hemen yaninda acik iz
        e = [1., 1., 1.]; e[damar] = .10; k = boy / 9; n = T('SUBTRACT', s.n('ShaderNodeTexNoise', {'Vector': s.yer(tuple(e), boz=k * .12, bozboy=k * 2), 'Scale': 1 / k, 'Detail': 1.}).outputs[0], .5); par = s.ara(s.gur(boy / 5, 1.), .40, .58)
        v = T('SUBTRACT', v, s.carp(s.ara(s.f('ABSOLUTE', n), .030, .010), par, .34)); v = T('ADD', v, s.carp(s.ara(s.f('ABSOLUTE', T('SUBTRACT', n, .045)), .022, .006), par, .16))
    s.deger = v; s.renk = s.rampa(v, [(.06, P[0]), (.50, P[1]), (.92, P[2])])
    if allik: s.renk = s.mix(s.carp(s.bolge(allik[2]), s.ara(s.gur(boy / 10, 2.), .3, .6, .6, 1.), allik[1]), s.renk, s.mix(1., s.renk, hx(allik[0]), 'MULTIPLY'))
    k = s.carp(s.kenar(), s.ara(s.gur(boy / 8, 2.), .36, .58, .25, 1.), kenar); s.renk = s.mix(k, s.renk, hx(P[3])); s.ruf = s.f('SUBTRACT', ruf, s.carp(k, .12)); return s
