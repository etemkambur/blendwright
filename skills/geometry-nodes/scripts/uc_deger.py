# -*- coding: utf-8 -*-
"""Uc deger sinamasi: tara(ob) her girdiyi tek tek en az / en cok / sifir / bos nesne yapar, sonra eski haline alir. Cokme, NaN, bos ve patlamis geometri arar.
Pahali girdiler (cozunurluk, sayi) icin tavan={'Çözünürlük': 80}. bos_olabilir: bos cikmasi dogal girdiler."""
from gn import *
from gn import _dg
import numpy as np, time
def _bak(ob, boy0, en_cok, kat):
    r = olc(ob); s = []
    if r['toplam_ucgen'] > en_cok: return r, [f"{r['toplam_ucgen']} ucgen"]
    e = ob.evaluated_get(_dg()); gs = e.evaluated_geometry(); me = gs.mesh                      # gs degiskende kalmali, yoksa mesh silinir
    if me and len(me.vertices):
        V = np.empty(len(me.vertices) * 3, 'f'); me.vertices.foreach_get('co', V)
        if not np.isfinite(V).all(): s.append('NaN/sonsuz')
        elif boy0 and np.ptp(V.reshape(-1, 3), axis=0).max() > boy0 * kat: s.append('patladi: boy %.1f (once %.1f)' % (np.ptp(V.reshape(-1, 3), axis=0).max(), boy0))
    if any('BOS' in u for u in r['uyari']): s.append('bos')
    s += [u for u in r['uyari'] if 'BOS' not in u]; return r, s
def tara(ob, tavan={}, atla=(), en_cok=1_500_000, kat=30, sure=8.):
    m = next(x for x in ob.modifiers if x.type == 'NODES'); G = girdiler(m.node_group); _, s0 = _bak(ob, 0, en_cok, kat); e = ob.evaluated_get(_dg()); gs = e.evaluated_geometry(); me = gs.mesh; b0 = 0
    if me and len(me.vertices): V = np.empty(len(me.vertices) * 3, 'f'); me.vertices.foreach_get('co', V); b0 = float(np.ptp(V.reshape(-1, 3), axis=0).max())
    L = []; n = 0
    for ad, i in G.items():
        if any(ad == q or ad in karsiliklar(q) for q in atla) or i.socket_type == 'NodeSocketGeometry': continue
        p = getattr(m.properties.inputs, i.identifier); eski = p.value; eski = tuple(eski) if hasattr(eski, '__len__') and not isinstance(eski, str) else eski
        if i.socket_type in ('NodeSocketFloat', 'NodeSocketInt'):
            D = {i.min_value, min(i.max_value, next((v for q, v in tavan.items() if ad == q or ad in karsiliklar(q)), 1e9))} | ({0} if i.min_value <= 0 <= i.max_value else set()); D = [x for x in D if abs(x) < 1e6]
        elif i.socket_type == 'NodeSocketBool': D = [not eski]
        elif i.socket_type == 'NodeSocketVector': D = [(0., 0., 0.)]
        elif i.socket_type in ('NodeSocketObject', 'NodeSocketCollection', 'NodeSocketMaterial'): D = [None]
        else: continue
        for v in D:
            t = time.time(); p.value = int(v) if i.socket_type == 'NodeSocketInt' else v; ob.update_tag(); r, s = _bak(ob, b0, en_cok, kat); n += 1; t = time.time() - t
            if t > sure: s.append('yavas %.1f sn' % t)
            if s and s != s0: L.append(f'{ad}={v}: ' + ', '.join(s))
        p.value = eski; ob.update_tag()
    print(f'{m.node_group.name}: {n} deneme, {len(L)} bulgu', *L, sep='\n   '); return L
