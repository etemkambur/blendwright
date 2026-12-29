# -*- coding: utf-8 -*-
"""Geometry Nodes agacini kisa Python ile kurar, denetler, olcer. Blender 5.3.1.

    from gn import *
    a = Agac('GN_Dalga', [('Geometry','GEOMETRY'), 'Ölçü', ('Boy','FLOAT',.3,0,5,'DISTANCE','tepe yüksekliği')])
    with a.bolum('Dalga'):                                    # cerceve; her bolumun kendi Group Input'u olur
        p = a.konum                                           # alanlar islemle yazilir: + - * / ** % < > & | ~  .x .y .z
        z = a.m('SINE', p.x*3) * a['Boy']
        g = a.n('SetPosition', {'Geometry':a['Geometry'], 'Offset':a.xyz(0,0,z)})
    ob = uret(a.bitir(g), 'Dalga', me, Boy=.5)                # modifier'li nesne; bosluk yerine _
    print(olc(ob)); son = pisir(ob, 'SM_Dalga'); kaydet('dalga.blend')

n(tip, girdiler, **ozellik): tip on eksiz ('SetPosition', 'Math'). Donen dugum ilk cikisi gibi kullanilir; digerleri d['Is Hit'].
Girdi degeri: sayi, demet, alan, dugum, liste (coklu giris: ilk yazilan 0. sirada olur), menu icin arayuzdeki yazi ('Length').
a.rast nokta basina ayri sayi verir; herkese tek sayi icin kimlik=0. dil('en') sonrasi kurulan agaclar Ingilizce adlidir (gn_en.py).

EN: build, check and measure Geometry Nodes trees with short Python (tried in Blender 5.3.1). Full list: references/api.md.
    a = Agac(name, inputs)      a tree; an input is a panel name, or (name, type, default, min, max, subtype, tooltip)
    with a.bolum('Section'):    a frame, with its own Group Input node
    a.n('SetPosition', {...})   any node, without the GeometryNode/ShaderNode/FunctionNode prefix; + - * / ** % < > & | ~ .x .y .z work on fields
    ob = uret(a.bitir(g), 'Name', Input_name=value)     object with the modifier (_ stands for a space); olc(ob), pisir(ob, 'SM_Name'), kaydet(path)
a.rast gives one number PER POINT (ID = index). For one number shared by all pass kimlik=0; a per-point number linked to a single-value
input stops the build with 'gecersiz bag ...' (invalid link).
dil('en') before building: input names, panels, tooltips, frame labels and modifier warnings are English (table: gn_en.py). Turkish names still work in girdi/uret."""
import bpy, math, os
from contextlib import contextmanager
from mathutils import Vector
SOK = dict(FLOAT='Float', INT='Int', BOOLEAN='Bool', VECTOR='Vector', ROTATION='Rotation', MATRIX='Matrix', RGBA='Color', STRING='String', MENU='Menu', OBJECT='Object', COLLECTION='Collection', MATERIAL='Material', GEOMETRY='Geometry', IMAGE='Image')
YON = (0., 0., 1.)
DIL = 'tr'

def dil(d):
    """'tr' (varsayilan) ya da 'en': SONRA kurulan agaclarin girdi, panel, ipucu, cerceve ve uyari yazilari. EN: language of the trees built afterwards."""
    global DIL; assert d in ('tr', 'en'), d; DIL = d
def cevir(x, agac=None):
    """Turkce yazi -> secili dil. EN: a Turkish string in the current language."""
    if DIL != 'en' or not x: return x
    from gn_en import EN, OZEL
    return OZEL.get(agac, {}).get(x) or EN.get(x, x)
def karsiliklar(x):
    """Turkce adin Ingilizce karsiliklari (hangi dilde kuruldugu bilinmeden arama). EN: English candidates of a Turkish name."""
    from gn_en import EN, OZEL
    return [d[x] for d in (EN, *OZEL.values()) if x in d]

class Alan:
    """Bir cikis soketi. Islemler yeni dugum ekler."""
    def __init__(s, a, so): s.a, s.so = a, so
    @property
    def tip(s): return s.so.type
    def _i(s, op, b, ters=False):
        x, y = (b, s) if ters else (s, b); v = [_vek(k) for k in (x, y)]
        if op == 'MULTIPLY' and v[0] != v[1]: return s.a.v('SCALE', x if v[0] else y, sc=y if v[0] else x)
        if op == 'DIVIDE' and v == [True, False]: return s.a.v('SCALE', x, sc=1 / y if isinstance(y, (int, float)) else s.a.m('DIVIDE', 1., y))
        return s.a.v(op, x, y) if any(v) else s.a.m(op, x, y)
    def __add__(s, b): return s._i('ADD', b)
    def __radd__(s, b): return s._i('ADD', b, True)
    def __sub__(s, b): return s._i('SUBTRACT', b)
    def __rsub__(s, b): return s._i('SUBTRACT', b, True)
    def __mul__(s, b): return s._i('MULTIPLY', b)
    __rmul__ = __mul__
    def __truediv__(s, b): return s._i('DIVIDE', b)
    def __rtruediv__(s, b): return s._i('DIVIDE', b, True)
    def __pow__(s, b): return s.a.m('POWER', s, b)
    def __mod__(s, b): return s.a.m('FLOORED_MODULO', s, b)
    def __floordiv__(s, b): return s.a.m('FLOOR', s / b)
    def __neg__(s): return s * -1.
    def __abs__(s): return s.a.v('ABSOLUTE', s) if _vek(s) else s.a.m('ABSOLUTE', s)
    def __lt__(s, b): return s.a.kiyas('LESS_THAN', s, b)
    def __le__(s, b): return s.a.kiyas('LESS_EQUAL', s, b)
    def __gt__(s, b): return s.a.kiyas('GREATER_THAN', s, b)
    def __ge__(s, b): return s.a.kiyas('GREATER_EQUAL', s, b)
    def esit(s, b): return s.a.kiyas('EQUAL', s, b)
    def __and__(s, b): return s.a.n('BooleanMath', {0: s, 1: b}, operation='AND')
    def __or__(s, b): return s.a.n('BooleanMath', {0: s, 1: b}, operation='OR')
    def __invert__(s): return s.a.n('BooleanMath', {0: s}, operation='NOT')
    def __bool__(s): raise TypeError('alan if/and/or icinde kullanilamaz; & | ~ ve a.sec(...) kullan')
    def _e(s, i):
        k = ('ayir', s.so.node.name, s.so.identifier, s.a._b)
        if k not in s.a._on: s.a._on[k] = s.a.n('SeparateXYZ', {0: s})
        return s.a._on[k]['XYZ'[i]]
    x = property(lambda s: s._e(0)); y = property(lambda s: s._e(1)); z = property(lambda s: s._e(2))
    boy = property(lambda s: s.a.v('LENGTH', s)); birim = property(lambda s: s.a.v('NORMALIZE', s))
    def nokta(s, b): return s.a.v('DOT_PRODUCT', s, b)
    def capraz(s, b): return s.a.v('CROSS_PRODUCT', s, b)
class Dugum(Alan):
    def __init__(s, a, d): s.d = d; o = [x for x in d.outputs if x.enabled and x.type != 'CUSTOM']; super().__init__(a, o[0] if o else None)
    def __getitem__(s, k): return Alan(s.a, _sok(s.d.outputs, k))
def _vek(x): return x.tip in ('VECTOR', 'RGBA', 'ROTATION') if isinstance(x, Alan) else isinstance(x, (tuple, list, Vector))
def _sok(ss, k):
    if isinstance(k, int): return [x for x in ss if x.enabled][k]
    b = [x for x in ss if x.identifier == k and x.enabled] or [x for x in ss if x.name == k and x.enabled]
    for q in ([] if b else karsiliklar(k)):                                       # Ingilizce kurulan agacta Turkce adla arama
        b = [x for x in ss if x.name == q and x.enabled]
        if b: break
    if len(b) != 1: raise KeyError(f"{ss[0].node.bl_idname if len(ss) else '?'} '{k}': {len(b)} eslesme; acik soketler: {[(x.name, x.identifier) for x in ss if x.enabled]}")
    return b[0]

class Agac:
    """girdi listesi: 'Panel adi' ya da (ad, tip, varsayilan, en az, en cok, alt tip ya da '', aciklama). cikti: ek cikislar [(ad, tip)]."""
    def __init__(s, ad, girdi=(), cikti=(), arac=False):
        s.t = bpy.data.node_groups.new(ad, 'GeometryNodeTree'); s.t.is_modifier = not arac; s.t.nodes.clear(); s._on = {}; s._b = None; s.bolumler = []; s.ad = ad; I = s.t.interface; panel = None; s.atla = []
        I.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
        for k in cikti: I.new_socket(cevir(k[0], ad), in_out='OUTPUT', socket_type='NodeSocket' + SOK[k[1]])
        for k in girdi:
            if isinstance(k, str): panel = I.new_panel(cevir(k.rstrip('-'), ad), default_closed=k.endswith('-')); continue      # 'Ad-' kapali baslar
            k = tuple(k) + (None,) * (7 - len(k)); i = I.new_socket(cevir(k[0], ad), in_out='INPUT', socket_type='NodeSocket' + SOK[k[1]], parent=panel)
            if k[5]: i.subtype = k[5]
            for q, v in (('min_value', k[3]), ('max_value', k[4]), ('default_value', k[2])):
                if v is not None: setattr(i, q, v)
            if k[6]: i.description = cevir(k[6], ad)
            if k[1] in ('FLOAT', 'INT', 'BOOLEAN') and not (k[6] or '').startswith('alan'): i.structure_type = 'SINGLE'   # aciklama 'alan' ile baslarsa oznitelik baglanabilir
        s.cik = s.n('NodeGroupOutput')
    @contextmanager
    def bolum(s, ad):
        ad = cevir(ad, s.ad); e = s._b; s._b = ad; s.bolumler.append(ad) if ad not in s.bolumler else 0
        try: yield s
        finally: s._b = e
    def __getitem__(s, ad):                                                        # grup girdisi
        k = ('gir', s._b)
        if k not in s._on: s._on[k] = s.n('NodeGroupInput')
        return Alan(s, _sok(s._on[k].d.outputs, ad))
    def n(s, tip, gir=None, **oz):
        for o in ('GeometryNode', 'ShaderNode', 'FunctionNode', ''):
            try: d = s.t.nodes.new(o + tip); break
            except RuntimeError: d = None
        if d is None: raise KeyError('boyle dugum yok: ' + tip)
        d['bolum'] = s._b or ''
        for k, v in oz.items(): setattr(d, k, v)
        for k, v in (gir or {}).items(): s.ver(d, k, v)
        return Dugum(s, d)
    def ver(s, d, k, v):
        if isinstance(d, Dugum): d = d.d
        i = _sok(d.inputs, k)
        for w in (v[::-1] if isinstance(v, list) else [v]):                          # son baglanan 0. siraya gecer: ters bagla
            if w is None: continue
            if isinstance(w, Alan):
                l = s.t.links.new(w.so, i)
                if not l.is_valid: raise RuntimeError(f'gecersiz bag {w.so.node.bl_idname}.{w.so.name} ({w.so.type}) -> {d.bl_idname}.{i.name} ({i.type})')
            else:
                try: i.default_value = w
                except (TypeError, ValueError) as e: raise TypeError(f'{d.bl_idname}.{i.name} = {w!r}: {e}')
    # --- kisa yazimlar ---
    def m(s, op, *g, **k): return s.n('Math', dict(enumerate(g)), operation=op, **k)
    def v(s, op, a, b=None, sc=None):
        d = s.n('VectorMath', {k: x for k, x in ((0, a), (1, b), ('Scale', sc)) if x is not None}, operation=op); return d
    def kiyas(s, op, a, b):
        t = 'VECTOR' if _vek(a) or _vek(b) else 'INT' if all((x.tip == 'INT') if isinstance(x, Alan) else type(x) is int for x in (a, b)) else 'FLOAT'
        return s.n('Compare', {0: a, 1: b if t != 'FLOAT' or isinstance(b, Alan) else float(b)}, data_type=t, operation=op)
    def xyz(s, x=0., y=0., z=0.): return s.n('CombineXYZ', {0: x, 1: y, 2: z})
    def sec(s, k, dogru, yanlis=None, tip=None):                                     # kosul ? dogru : yanlis
        tip = tip or next({'VALUE': 'FLOAT'}.get(x.tip, x.tip) if isinstance(x, Alan) else 'VECTOR' if _vek(x) else 'FLOAT' for x in (dogru, yanlis) if x is not None)
        return s.n('Switch', {k_: x for k_, x in (('Switch', k), ('True', dogru), ('False', yanlis)) if x is not None}, input_type=tip)
    def aralik(s, x, a, b, c=0., d=1., tip='LINEAR'): return s.n('MapRange', {'Value': x, 'From Min': a, 'From Max': b, 'To Min': c, 'To Max': d}, interpolation_type=tip)
    def kar(s, f, a, b, tip=None): tip = tip or ('VECTOR' if _vek(a) or _vek(b) else 'FLOAT'); return s.n('Mix', {'Factor': f, 'A': a, 'B': b}, data_type=tip)
    def en_az(s, *g): r = g[0]; [r := s.m('MINIMUM', r, x) for x in g[1:]]; return r
    def en_cok(s, *g): r = g[0]; [r := s.m('MAXIMUM', r, x) for x in g[1:]]; return r
    def rast(s, a, b, tohum=0, kimlik=None, tip='FLOAT'): return s.n('RandomValue', {k: x for k, x in (('Min', a), ('Max', b), ('Seed', tohum), ('ID', kimlik)) if x is not None}, data_type=tip)
    def gurultu(s, yer=None, olcek=1., ayrinti=2., w=None, **k): return s.n('TexNoise', {q: x for q, x in (('Vector', yer), ('Scale', olcek), ('Detail', ayrinti), ('W', w)) if x is not None}, noise_dimensions='4D' if w is not None else '3D', normalize=False, **k)   # sifir cevresinde
    konum = property(lambda s: s.n('InputPosition')); sira = property(lambda s: s.n('InputIndex')); normal = property(lambda s: s.n('InputNormal')); zaman = property(lambda s: s.n('InputSceneTime'))
    def oku(s, ad, tip='FLOAT'): return s.n('InputNamedAttribute', {'Name': ad}, data_type=tip)
    def yaz(s, geo, ad, deger, tip='FLOAT', alan='POINT', secim=None): return s.n('StoreNamedAttribute', {k: x for k, x in (('Geometry', geo), ('Selection', secim), ('Name', ad), ('Value', deger)) if x is not None}, data_type=tip, domain=alan)
    def uv(s, geo, deger, ad='UVMap'): return s.yaz(geo, ad, deger, 'FLOAT2', 'CORNER')
    def renk(s, geo, r=0., g=0., b=0., al=1., ad='Col', alan='CORNER'): return s.yaz(geo, ad, s.n('CombineColor', {0: r, 1: g, 2: b, 3: al}), 'FLOAT_COLOR', alan)
    def yakala(s, geo, alan='POINT', **k):
        """g, c = a.yakala(geo, 'FACE', N=('VECTOR', a.normal)) ; sonra c.N"""
        d = s.n('CaptureAttribute', {'Geometry': geo}, domain=alan)
        for ad, (tip, x) in k.items(): d.d.capture_items.new(tip, ad); s.ver(d, ad, x)
        return d['Geometry'], type('Y', (), {ad: d[ad] for ad in k})
    def nesne(s, ob, ornek=False): return s.n('ObjectInfo', {'Object': ob, 'As Instance': ornek}, transform_space='RELATIVE')
    def koleksiyon(s, c, ayri=True): return s.n('CollectionInfo', {'Collection': c, 'Separate Children': ayri, 'Reset Children': ayri}, transform_space='RELATIVE')
    def birlestir(s, *g): return s.n('JoinGeometry', {'Geometry': list(g)})
    def ornekle(s, nokta, ornek, **k): return s.n('InstanceOnPoints', {'Points': nokta, 'Instance': ornek, **{q.replace('_', ' '): x for q, x in k.items()}})
    def gercek(s, g): return s.n('RealizeInstances', {'Geometry': g})
    def at(s, deger, idx, alan='POINT', tip=None): return s.n('FieldAtIndex', {'Value': deger, 'Index': idx}, data_type=tip or ('FLOAT_VECTOR' if _vek(deger) else 'FLOAT'), domain=alan)
    def yumusak(s, g, aci=None):                                                     # aci (radyan) verilirse ustundeki kenar sert
        g = s.n('SetShadeSmooth', {'Mesh': g, 'Shade Smooth': True}, domain='FACE')
        return g if aci is None else s.n('SetShadeSmooth', {'Mesh': g, 'Selection': s.n('InputMeshEdgeAngle')['Unsigned Angle'] > aci, 'Shade Smooth': False}, domain='EDGE')
    def malzeme(s, g, m, secim=None): return s.n('SetMaterial', {k: x for k, x in (('Geometry', g), ('Material', m), ('Selection', secim)) if x is not None})
    def kutu_uv(s, g, karo=1., ad='UVMap'):                                          # metre basina 1/karo; orneklemeden ONCE cagir, desen parcayla doner
        p = s.konum; n = abs(s.n('InputNormal')['True Normal']); ust = (n.z >= n.x) & (n.z >= n.y); return s.uv(g, s.sec(ust, s.xyz(p.x, p.y), s.sec(n.x > n.y, s.xyz(p.y, p.z), s.xyz(p.x, p.z))) / karo, ad)
    def profil(s, P, kapali=True):
        """Kose listesinden kesit egrisi. Kapali kesit ACIK cizgi olarak kurulur (son nokta = ilk): UV dikisi bozulmaz, sonra Merge by Distance."""
        P = [(*p, 0.)[:3] for p in P]; P = P + P[:1] if kapali else P; k = s.n('IndexSwitch', data_type='VECTOR'); [k.d.index_switch_items.new() for _ in range(len(P) - len(k.d.index_switch_items))]; s.ver(k, 0, s.sira); [s.ver(k, i + 1, p) for i, p in enumerate(P)]
        return s.n('SetPosition', {'Geometry': s.n('ResampleCurve', {'Curve': s.n('CurvePrimitiveLine'), 'Mode': 'Count', 'Count': len(P)}), 'Position': k})
    def uyari(s, kosul, yazi, g):
        """kosul dogruysa modifier'da uyari gosterir. Geometri akisina baglanir, yoksa hesaplanmaz."""
        w = s.n('Warning', {'Show': kosul, 'Message': cevir(yazi, s.ad)}, warning_type='WARNING'); return s.sec(w, g, g, 'GEOMETRY')
    def grup(s, agac, gir=None): d = s.t.nodes.new('GeometryNodeGroup'); d.node_tree = agac; d['bolum'] = s._b or ''; [s.ver(d, k, v) for k, v in (gir or {}).items()]; return Dugum(s, d)
    def _bolge(s, tur, liste, ogeler):
        i = s.n(tur + 'Input'); o = s.n(tur + 'Output'); i.d.pair_with_output(o.d); c = getattr(o.d, liste); var = [x.name for x in c]
        for ad, x in ogeler.items():
            tip, x = x if isinstance(x, tuple) and isinstance(x[0], str) else ('GEOMETRY', x)
            if ad not in var: c.new(tip, ad)
            s.ver(i, ad, x)
        return Bolge(s, i, o)
    def tekrar(s, sayi, **ogeler): z = s._bolge('Repeat', 'repeat_items', ogeler); s.ver(z.i, 'Iterations', sayi); return z
    def simulasyon(s, **ogeler): return s._bolge('Simulation', 'state_items', ogeler)
    def bitir(s, geo, **cikti):
        s.ver(s.cik, 'Geometry', geo); [s.ver(s.cik, k.replace('_', ' '), v) for k, v in cikti.items()]
        denetle(s.t); yerlestir(s.t, s.bolumler); return s.t
class Bolge:
    """z = a.tekrar(4, Geometry=g, x=('FLOAT',0.)) ; z['x'] icerideki deger ; r = z.bitir(Geometry=.., x=..) ; r['x'] sonuc. Simulasyonda z['Delta Time']."""
    def __init__(s, a, i, o): s.a, s.i, s.o = a, i, o
    def __getitem__(s, k): return s.i[k]
    def bitir(s, **k): [s.a.ver(s.o, ad, v) for ad, v in k.items()]; return s.o

# ---------- yerlesim ----------
def _boy(d):
    if d.hide: return 34
    g = [x for x in d.inputs if x.enabled and not x.hide]; c = [x for x in d.outputs if x.enabled and not x.hide]
    return 40 + 22 * (len(g) + len(c)) + 62 * sum(x.type in ('VECTOR', 'ROTATION') and not x.is_linked and d.type not in ('GROUP_INPUT',) for x in g) + 26 * len([p for p in d.bl_rna.properties if p.identifier in ('data_type', 'domain', 'operation', 'mode', 'interpolation_type', 'transform_space', 'input_type', 'solver', 'noise_dimensions', 'distribute_method')])
def yerlestir(t, bolumler=()):
    """Bolumleri soldan saga dizer; bolum icinde sutun = cikisa uzaklik. Bagli matematik dugumlerini kucultur."""
    for d in t.nodes:
        if d.type in ('MATH', 'VECT_MATH', 'BOOLEAN_MATH', 'SEPXYZ', 'COMBXYZ') and all(x.is_linked or not x.enabled for x in d.inputs): d.hide = True
        if d.type == 'GROUP_INPUT':
            for o in d.outputs: o.hide = not o.is_linked
    X = 0.
    for b in [''] + list(bolumler) + [None]:
        N = [d for d in t.nodes if d.type != 'FRAME' and ((d.type == 'GROUP_OUTPUT') if b is None else d.type != 'GROUP_OUTPUT' and d.get('bolum', '') == b)]
        if not N: continue
        ad = {d.name for d in N}; sonra = {d.name: set() for d in N}
        for l in t.links:
            if l.from_node.name in ad and l.to_node.name in ad: sonra[l.from_node.name].add(l.to_node.name)
        der = {}
        def derin(k, yol=()):
            if k in der: return der[k]
            if k in yol: return 0
            r = max([derin(q, yol + (k,)) + 1 for q in sonra[k]] or [0]); der[k] = r; return r
        [derin(k) for k in ad]; mx = max(der.values()); Y = {}; sut = {}
        for d in N: sut.setdefault(der[d.name], []).append(d)
        cer = None
        if b: cer = t.nodes.new('NodeFrame'); cer.label = b; cer.label_size = 28; cer.use_custom_color = True; h = sum(map(ord, b)) % 7 / 7; cer.color = (.13 + .1 * h, .17, .25 - .1 * h)
        for k in sorted(sut):
            S = sorted(sut[k], key=lambda d: -(sum(Y[q] for q in sonra[d.name] if q in Y) / max(1, len([q for q in sonra[d.name] if q in Y])))); y = 0.
            for d in S: Y[d.name] = y; d.width = max(d.width, 170 if d.type != 'REROUTE' else 16); d.parent = cer; d.location = (X + (mx - k) * 230, y); y -= _boy(d) + 26
        X += (mx + 1) * 230 + 90
    return t

# ---------- denetim ----------
def denetle(t):
    """Gecersiz bag, bos cikti, islevsiz geometri dugumu. Hata varsa durur."""
    t.update_tag(); bpy.context.view_layer.update(); s = [f'gecersiz bag {l.from_node.name}.{l.from_socket.name} -> {l.to_node.name}.{l.to_socket.name}' for l in t.links if not l.is_valid]
    cik = next((d for d in t.nodes if d.type == 'GROUP_OUTPUT'), None)
    if cik is None or not cik.inputs[0].is_linked: s.append('cikti bos: Group Output.Geometry bagli degil')
    for d in t.nodes:
        if d.type not in ('GROUP_OUTPUT', 'FRAME', 'GROUP_INPUT') and d.outputs and 'Input' not in d.bl_idname[-6:] and not any(o.is_linked for o in d.outputs): s.append(f'bosta dugum: {d.bl_idname} ({d.name}, bolum "{d.get("bolum", "")}")')
    if s: raise RuntimeError(t.name + ': ' + '; '.join(s))
def girdiler(t): return {i.name: i for i in t.interface.items_tree if i.item_type == 'SOCKET' and i.in_out == 'INPUT'}
def girdi(ob, **k):
    """Modifier girdisi. 'Panel_boyu' = 'Panel boyu'. Sinir disi sayi KIRPILIR (Blender Python'dan yazilani kirpmaz). Metin, sayi girdisine verilirse oznitelik adidir."""
    m = ob if isinstance(ob, bpy.types.Modifier) else next(x for x in ob.modifiers if x.type == 'NODES'); G = girdiler(m.node_group)
    for ad, v in k.items():
        i = G.get(ad) or G.get(ad.replace('_', ' ')) or next((G[q] for q in karsiliklar(ad.replace('_', ' ')) if q in G), None)
        if i is None: raise KeyError(f'{m.node_group.name}: "{ad}" yok; var: {list(G)}')
        p = getattr(m.properties.inputs, i.identifier)
        if isinstance(v, str) and i.socket_type in ('NodeSocketFloat', 'NodeSocketInt', 'NodeSocketBool', 'NodeSocketVector', 'NodeSocketColor'): p.type = 'ATTRIBUTE'; p.attribute_name = v; continue
        if hasattr(i, 'min_value') and isinstance(v, (int, float)) and not isinstance(v, bool):
            w = min(max(v, i.min_value), i.max_value)
            if abs(w - v) > 1e-6 * max(1., abs(v)): print(f'UYARI {ad}: {v} sinir disi, {w} yapildi')
            v = int(w) if i.socket_type == 'NodeSocketInt' else w
        p.value = v
    m.id_data.update_tag(); return ob
def uret(t, ad, veri=None, **k):
    o = bpy.data.objects.new(ad, veri or bpy.data.meshes.new(ad)); bpy.context.scene.collection.objects.link(o); m = o.modifiers.new(t.name, 'NODES'); m.node_group = t; girdi(o, **k); return o
def _dg(): bpy.context.view_layer.update(); d = bpy.context.evaluated_depsgraph_get(); d.update(); return d
def uyarilar(ob): return [f'{w.type}: {w.message}' for m in ob.modifiers if m.type == 'NODES' for w in m.node_warnings]      # yalniz asil nesnede dolu; gecersiz bagi SOYLEMEZ
def ucgen(me): return sum(len(p.vertices) - 2 for p in me.polygons)
def olc(ob):
    """Gerceklestirmeden once cagir: ornek x ucgen toplamini verir. Bos sonuc icin 'BOS' yazar."""
    dg = _dg(); e = ob.evaluated_get(dg); gs = e.evaluated_geometry(); r = dict(nokta=0, yuz=0, ucgen=0, ornek=0, ornek_ucgen=0, bulut=0, egri=0)
    if gs.mesh: r.update(nokta=len(gs.mesh.vertices), yuz=len(gs.mesh.polygons), ucgen=ucgen(gs.mesh))
    if gs.pointcloud: r['bulut'] = len(gs.pointcloud.points)
    if gs.curves: r['egri'] = len(gs.curves.curves)
    on = {}
    for i in dg.object_instances:
        if i.is_instance and i.parent and i.parent.original == ob:
            d = i.object.data; r['ornek'] += 1
            if isinstance(d, bpy.types.Mesh): k = d.as_pointer(); on[k] = on[k] if k in on else ucgen(d); r['ornek_ucgen'] += on[k]
    r['toplam_ucgen'] = r['ucgen'] + r['ornek_ucgen']; r['uyari'] = uyarilar(ob)
    if not (r['nokta'] or r['ornek'] or r['bulut'] or r['egri']): r['uyari'].append('BOS cikti')
    return r
def pisir(ob, ad=None, en_cok=1_000_000, yuvalar=None, bagla=True):
    """Sonucu bagimsiz agla yeni nesneye yazar. Ornek kaldiysa ya da cok buyukse durur; bos malzeme yuvasini atar. yuvalar: LOD'larda ayni sira."""
    r = olc(ob)
    if r['ornek']: raise RuntimeError(f"{ob.name}: {r['ornek']} ornek gercek degil ({r['ornek_ucgen']} ucgen olur). Realize ac ya da unity_yaz kullan")
    if not r['yuz']: raise RuntimeError(f"{ob.name}: yuz yok {r}")
    if r['ucgen'] > en_cok: raise RuntimeError(f"{ob.name}: {r['ucgen']} ucgen, sinir {en_cok}")
    dg = _dg(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); me.name = ad or ob.name + '_ag'
    P = [me.materials[p.material_index] if p.material_index < len(me.materials) else None for p in me.polygons]; M = yuvalar or [m for m in dict.fromkeys(me.materials) if m in P]
    if any(M): ix = [M.index(m) if m in M else 0 for m in P]; me.materials.clear(); [me.materials.append(m) for m in M]; me.polygons.foreach_set('material_index', ix)
    if 'Col' in me.color_attributes: me.color_attributes.active_color_name = 'Col'; me.color_attributes.render_color_index = me.color_attributes.find('Col')
    me.update(); o = bpy.data.objects.new(me.name, me); o.matrix_world = ob.matrix_world
    if bagla: bpy.context.scene.collection.objects.link(o)
    return o
def egri(ad, P, tip='POLY', kapali=False, yaricap=None):
    c = bpy.data.curves.new(ad, 'CURVE'); c.dimensions = '3D'; s = c.splines.new(tip)
    if tip == 'BEZIER':
        s.bezier_points.add(len(P) - 1)
        for b, p in zip(s.bezier_points, P): b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'
    else:
        s.points.add(len(P) - 1); [setattr(b, 'co', (*p, 1)) for b, p in zip(s.points, P)]
        if tip == 'NURBS': s.use_endpoint_u = True; s.order_u = 4
    s.use_cyclic_u = kapali; o = bpy.data.objects.new(ad, c); bpy.context.scene.collection.objects.link(o); return o
def temiz(): bpy.ops.wm.read_factory_settings(use_empty=True); return bpy.context.scene
def kaydet(yol): bpy.ops.file.pack_all() if bpy.data.images else None; bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(yol), compress=True); print('kaydedildi', yol)
