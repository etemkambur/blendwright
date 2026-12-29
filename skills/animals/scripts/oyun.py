# -*- coding: utf-8 -*-
"""Hayvanin oyun agi icin blendwright:retopology ustune eklenenler: goz yuvasi halkalari, eklem halkalari, egik bacak koku, ayri tutam agi, renk pisirme."""
import sys; sys.dont_write_bytecode = True
for y in ((__import__('os').environ.get('BLENDWRIGHT_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/retopology/scripts',):
    if y not in sys.path: sys.path.insert(0, y)
import bpy, bmesh, os, numpy as np
from mathutils import Vector
from retopo import *
OX, OY, OZ = V3(1, 0, 0), V3(0, 1, 0), V3(0, 0, 1); ara_ = lambda a, b, t: np.asarray(a, float) + t * (np.asarray(b, float) - np.asarray(a, float))
def goz_halka(F, c, R, bak, ust, alt, gen, egim, dis=1.36):
    """form.goz_yeri ile ayni olcu. Donen: (dis halka, kapak kenari, yuva dibi), 8'er nokta; hepsi form yuzeyinde. dis: govdedeki 2x2 deligin kenari olur."""
    c, bak = V3(c), bir(bak); u = bir(np.cross(OZ, bak)); w = np.cross(bak, u); tg = np.tan(np.radians(egim)); ph = np.arange(8) * np.pi / 4
    def bir_halka(o, der=None):
        P = []
        for f in ph:
            a = gen * np.cos(f); b = (ust if np.sin(f) > 0 else -alt) * np.sin(f) ** 2 + tg * a; q = c + R * o * (a * u + b * w)
            if der is None: h = F.isin(q + bak * 3 * R, -bak, 9 * R); P.append(h[0] if h else q + bak * R)
            else: P.append(q + bak * R * der)
        return P
    return bir_halka(dis), bir_halka(1.10), bir_halka(.97, .55)
def goz_ac(K, F, H, c, R, bak, ust, alt, gen, egim, dis=1.36, pay=.22):
    """Kisa yuzlu hayvanda goz deliginin ICINE dusen govde noktalarini (H) halkanin disina iter; yoksa halka komsularinin ustune katlanir. Donen: oran(p), 1 = kapak kenari egrisi."""
    c, bak = V3(c), bir(bak); u = bir(np.cross(OZ, bak)); w = np.cross(bak, u); tg = np.tan(np.radians(egim)); say = 0
    def oran(p):
        q = V3(p) - c; a = q @ u / R; b = q @ w / R - tg * a; k = ust if b > 0 else alt; return (abs(b) + np.sqrt(b * b + 4 * k * k * (a / gen) ** 2)) / (2 * k)
    for i in H:
        p = K.P[i]; o = oran(p)
        if o >= dis + pay or (p - c) @ bak < -.6 * R: continue
        q = p - c; yeni = dis + pay * (.5 + .5 * o / (dis + pay)); q = c + (q @ u * u + q @ w * w) * yeni / max(o, .2); q[0] = 0 if p[0] == 0 else max(q[0], .012 * F.boy); h = F.isin(q + bak * 3 * R, -bak, 9 * R)
        if h: K.P[i] = h[0]; K.P[i][0] = 0 if p[0] == 0 else K.P[i][0]; say += 1
    print('goz deliginden disari itilen nokta', say); return oran
def goz_yay(K, F, R, d_go, c, Rg, bak, tur, cap=2.8):
    """Goz halkasi yerine oturunca cevresindeki govde noktalarini komsu ortalamasina yayar (halka sabit), her turda goz yonunden forma dusurur. Duz yuzde burun-goz arasinin katlanmasini acar."""
    if not tur: return
    c, bak = V3(c), bir(bak); sab = set(d_go); kom = {}; n = len(R[0])
    for j, r in enumerate(R):
        for i, v in enumerate(r):
            kom[v] = [r[k] for k in (i - 1, i + 1) if 0 <= k < n] + [R[k][i] for k in (j - 1, j + 1) if 0 <= k < len(R)]
    ic = R[[j for j, r in enumerate(R) if d_go[7] in r][0]][[i for r in R for i, v in enumerate(r) if v == d_go[7]][0] + 1]                       # deligin ortasindaki kullanilmayan nokta
    oy = [v for v in kom if v not in sab and v != ic and np.linalg.norm(K.P[v] - c) < cap * Rg and v not in R[0]]
    for t in range(tur):
        Y = {}
        for v in oy:
            q = np.mean([K.P[k] for k in kom[v] if k != ic], axis=0); q = .5 * K.P[v] + .5 * q; q[0] = 0 if K.P[v][0] == 0 else max(q[0], 1e-4); Y[v] = q
        for v, q in Y.items():
            h = F.yakin(q); K.P[v] = h[0]; K.P[v][0] = 0 if q[0] == 0 else max(K.P[v][0], 1e-4)
def eklem(N, e=.028, ara=True):
    """Her ara noktada 3 halka (oncesi, eklem, sonrasi), arada 1."""
    M = []
    for a, b, c in zip(N, N[1:], N[2:]): M += ([ara_(a, b, .5)] if ara else []) + [b + e * bir(a - b), b, b + e * bir(c - b)]
    return M + [ara_(N[-2], N[-1], .5), N[-1]]
def uzuv(K, F, kok, kokH, M, bas, on, uc, tavan=1.6, kapak=True, T=None):
    K.otur_halka(kok, kokH); T = T or [bir(M[min(i + 1, len(M) - 1)] - M[max(i - 1, 0)]) for i in range(len(M))]; B = K.boru(kok, [halka(F, m, t, bas, 8, tavan=tavan) for m, t in zip(M, T)], on, hizala=True)
    if kapak: K.kapak(B[-1], F, on + '_uc', uc)
    K.dik(*kok, kok[0]); return B
def bacak_kok(F, y, zs, S, ic_pay=.045, xb=.004):
    """Egik kesit: karinla bacagin ic kivrimindan disaridaki omuz/kalcaya. zs: disaridaki yukseklik. S: H=1 formun olcegi."""
    q = F.isin((xb * S, y, -.1), OZ)[0]; son = [q]
    for x in np.arange(xb * S, .33 * S, .005 * S):
        q = F.isin((x, y, -.1), OZ)
        if q is None or q[0][2] < son[-1][2] - .065 * S: break
        son.append(q[0])
    ic = son[max(0, len(son) - 1 - int(ic_pay / .005))]; dis = F.isin((1., y, zs), -OX)[0]; c = (ic + dis) / 2; print('bacak koku: ic', np.round(ic / S, 3), 'dis', np.round(dis / S, 3)); return halka(F, c, np.cross(OY, dis - ic), ic - c, 8, tavan=1.35)
def renk_pisir(low, high, ad, klasor, boy, kf, nitelik='Renk'):
    """high'in nokta rengini low'un UV'sine EMIT ile pisirir."""
    import pisir as ps
    M = []
    for m in high.data.materials: M.append(m)
    m = bpy.data.materials.new('E_' + ad); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); e = t.nodes.new('ShaderNodeEmission'); c = t.nodes.new('ShaderNodeVertexColor'); c.layer_name = nitelik; o = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(c.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], o.inputs[0]); high.data.materials.clear(); high.data.materials.append(m)
    im = ps.pisir(low, high, 'EMIT', boy, 4, ad='R_' + ad, kf=kf); high.data.materials.clear(); [high.data.materials.append(x) for x in M]; return im
# ---- tutam kaynagi: govdede delik acilir, tutam o deligin kenarindan cikar (kulak gibi). Ayri kabuk degil, tek yuzey.
def _komsu(bm, f): return [g for e in f.edges for g in e.link_faces if g is not f]
def _yama(bm, e, alinmis, esik):
    """Tutamin govdeyi deldigi yuzler: tek parca, kenari tek basit halka. e: yuz -> tutam kesitine gore uzaklik (1 = kenar)."""
    Y = {f for f in e if e[f] < esik and f not in alinmis}
    if not Y: return None
    def parca(Y):
        en = set(); kal = set(Y)
        while kal:
            s = [kal.pop()]; a = set(s)
            while s:
                for g in _komsu(bm, s.pop()):
                    if g in kal: kal.discard(g); a.add(g); s.append(g)
            en = a if len(a) > len(en) else en
        return en
    for _ in range(12):
        Y = parca(Y); d = {g for f in Y for g in _komsu(bm, f) if g not in Y and g not in alinmis}; ek = {g for g in d if sum(h in Y for h in _komsu(bm, g)) >= 3}
        for v in {v for f in Y for v in f.verts}:                                   # kosede degen (papyon) nokta: aradaki yuzu de al
            k = [x for x in v.link_edges if sum(f in Y for f in x.link_faces) == 1]
            if len(k) > 2: ek |= {f for f in v.link_faces if f not in Y and f not in alinmis}
        cik = {f for f in Y if sum(g in Y for g in _komsu(bm, f)) <= 1} if len(Y) > 4 and not ek else set()
        if not ek and not cik: break
        Y = (Y | ek) - cik
    return Y
def tutam_kaynak(o, T, S, F, R=4, uc=.88, esik=1., ad='tutam', yakin=3):
    """o: govdenin oyun agi (sade forma oturmus). T: [(form.tutam olcusu, ayna mi, kip)]. kip 'kaynat': ucu bosta tutam, delikten cikar. 'kabart': yarisindan cogu govdeye yatik ya da ust uste binen tutam; delik acilmaz, govde disari itilir. F: tutamlarin KAYNASMIS oldugu yogun form.
    Govdenin tutam cevresini F'ye oturtur; tutam nesnesini doner (kok halkasi delik kenarinin ustunde). Delik burada acilmaz: once ikisini birlestirip UV'yi ac, sonra kaynat()."""
    from heykel import egri
    bm = bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); bm.verts.ensure_lookup_table(); fm = np.array([f.calc_center_median()[:] for f in bm.faces]); L = []; KB = []
    for (P, w, b, s), ayna, kip in T:
        for m in ((1, -1) if ayna else (1,)):
            M = np.array([m, 1, 1.]); Q = egri(np.c_[np.asarray(P) * M * S, np.broadcast_to(w, len(P)) * S, np.broadcast_to(b, len(P)) * S], 81); C = Q[:, :3]; y = np.gradient(C, axis=0); y /= np.linalg.norm(y, axis=1)[:, None]; u = np.asarray(s) * M; u = u - y * (y @ u)[:, None]; u /= np.linalg.norm(u, axis=1)[:, None]; n = np.cross(y, u) * m; (L if kip == 'kaynat' else KB).append((Q, y, u, n))
    def yer(l, p):
        """p'nin tutamdaki yeri: t, aci, kesite oran"""
        Q, y, u, n = l; i = int(np.argmin(np.linalg.norm(Q[:, :3] - p, axis=1))); d = p - Q[i, :3]; a, c = d @ u[i] / Q[i, 3], d @ n[i] / Q[i, 4]; return i / 80, np.arctan2(c, a), np.hypot(a, c) + (abs(d @ y[i]) / Q[i, 3] if i in (0, 80) else 0)
    if KB:                                                                          # kabartma: ortulen noktayi kendi normali boyunca yogun yuzeye cikar
        bm.normal_update(); it = {}
        for v in bm.verts:
            p = np.array(v.co)
            if any(np.linalg.norm(l[0][:, :3] - p, axis=1).min() < 1.5 * l[0][:, 3].max() and yer(l, p)[2] < 1.15 for l in KB) and not any(yer(l, p)[2] < .9 for l in L if np.linalg.norm(l[0][:, :3] - p, axis=1).min() < l[0][:, 3].max()):
                h = F.isin(p - np.array(v.normal) * .001 * S, v.normal, .12 * S)
                if h and h[1] @ np.array(v.normal) > 0: it[v] = Vector(h[0])
        for v, q in it.items(): v.co = q
        for _ in range(4):
            y_ = {v: v.co * .5 + sum((e.other_vert(v).co for e in v.link_edges), Vector()) * (.5 / len(v.link_edges)) for v in it}
            for v, q in y_.items(): v.co = Vector(F.yakin(q)[0])
        bm.normal_update(); fm = np.array([f.calc_center_median()[:] for f in bm.faces]); print('kabartilan nokta', len(it))
    E = []
    for l in L:
        k = np.flatnonzero(np.linalg.norm(fm[:, None] - l[0][None, ::8, :3], axis=2).min(1) < 2.2 * l[0][:, 3].max()); E.append({bm.faces[i]: yer(l, fm[i])[2] for i in k})
    sahip = {}
    for j, e in enumerate(E):
        for f, x in e.items():
            if x < sahip.get(f, (9e9,))[0]: sahip[f] = (x, j)
    yama = []; al = set()
    for j, e in enumerate(E):
        for es in (esik, 1.25, 1.6, 2.2):
            Y = _yama(bm, e, al | {f for f, (x, i) in sahip.items() if i != j and x < esik}, es)
            if Y and len(Y) >= 4: break
        assert Y, 'tutam %d govdeye degmiyor' % j
        yama.append(Y); al |= Y
    ic = set(); hk = []
    for Y in yama:
        kom = {}
        for f in Y:
            for x in f.loops:
                g = [h for h in x.edge.link_faces if h is not f]
                if not g or g[0] not in Y: kom[x.vert] = x.link_loop_next.vert               # yuzun donus yonunde: disaridan bakinca saat yonunun tersi
        v = next(iter(kom)); H = [v]
        while kom[H[-1]] is not v: H.append(kom[H[-1]]); assert len(H) <= len(kom), 'delik kenari basit halka degil'
        assert len(H) == len(kom), 'delik iki halkali: %d / %d' % (len(H), len(kom)); hk.append(H); ic |= {v for f in Y for v in f.verts} - set(H)
    # govdenin kok cevresi yogun forma
    cev = {v for H in hk for v in H}; d_ = set(cev)
    for _ in range(yakin): d_ |= {w for v in d_ for e in v.link_edges for w in e.verts}
    for v in d_ - ic:
        q, n_, _ = F.yakin(v.co)
        if np.linalg.norm(q - np.array(v.co)) < .035 * S * 1.5: v.co = Vector(q)
    tb = bmesh.new(); tk, kk = tb.verts.layers.int.new('tutam'), tb.verts.layers.int.new('kok'); ES = []
    for j, (l, H) in enumerate(zip(L, hk)):
        Q, y, u, n = l; N = len(H); Z = [yer(l, np.array(v.co)) for v in H]; t0 = np.minimum([z[0] for z in Z], uc - .15); a0 = np.unwrap([z[1] for z in Z]); yon = 1 if a0[-1] > a0[0] else -1
        sp = yon * 2 * np.pi * np.arange(N) / N; f0 = np.angle(np.exp(1j * (a0 - sp)).mean()); a1 = sp + f0; a0 = a1 + np.clip(np.angle(np.exp(1j * (a0 - a1))), -1.2, 1.2)
        W = [np.array([v.co[:] for v in H])]; SB = [None]
        for r in range(1, R + 1):
            x = r / R; tt = t0 + (uc - t0) * x ** .85; aa = a0 + (a1 - a0) * min(1, 1.4 * x); h_ = []; sb = []
            for t, a in zip(tt, aa):
                i = int(round(t * 80)); d = np.cos(a) * Q[i, 3] * u[i] + np.sin(a) * Q[i, 4] * n[i]; bo = np.linalg.norm(d); q = F.isin(Q[i, :3], d, 3 * bo); g = np.linalg.norm(q[0] - Q[i, :3]) if q else 9e9; sb.append(g > 1.6 * bo); g = bo if sb[-1] else g; h_.append(Q[i, :3] + d / bo * np.clip(g, .6 * bo, 1.6 * bo))
            W.append(np.array(h_)); SB.append(sb)
        for _ in range(3):                                                          # boyuna ve halka boyunca yumusat, yeniden oturt
            for r in range(1, R):
                X = W[r]; Y_ = .5 * X + .15 * (W[r - 1] + W[r + 1]) + .10 * (np.roll(X, 1, 0) + np.roll(X, -1, 0)); W[r] = np.array([p if z else F.yakin(p)[0] for p, z in zip(Y_, SB[r])])      # z: govdeye yatik yuz; en yakin yuzey govde olur, oturtma
        v = [[tb.verts.new(p) for p in h] for h in W]; tip = tb.verts.new(F.yakin(Q[80, :3])[0])
        for r, h in enumerate(v):
            for x in h: x[tk] = j + 1; x[kk] = 1 if r == 1 else -1 if r == 0 else 0
        tip[tk] = j + 1; dk = int(np.argmin(np.abs(np.angle(np.exp(1j * (a1 + np.pi / 2))))))
        for r in range(R):
            for i in range(N): tb.faces.new((v[r][i], v[r][(i + 1) % N], v[r + 1][(i + 1) % N], v[r + 1][i]))
            tb.edges.get((v[r][dk], v[r + 1][dk])).seam = True
        for i in range(N): tb.faces.new((v[R][i], v[R][(i + 1) % N], tip))
        ES.append([x.index for x in H]); print('tutam %2d: delik %2d yuz, halka %2d, ucgen %d' % (j, len(yama[j]), N, N * (2 * R + 1)))
    o['tutam_ic'] = [v.index for v in ic] or [-1]; o['tutam_yuz'] = [f.index for Y in yama for f in Y]; o['tutam_kenar'] = [i for e in ES for i in e]
    bm.normal_update(); bm.to_mesh(o.data); bm.free(); tb.normal_update(); me = bpy.data.meshes.new(ad); tb.to_mesh(me); tb.free(); t = bpy.data.objects.new(ad, me); bpy.context.scene.collection.objects.link(t); me.shade_smooth(); return t
def kaynat(o, govde_n, F=None):
    """tutam_kaynak'la birlesmis agda (join + UV sonrasi) deligi acar, kok halkasini kenara diker. UV kosede durdugu icin bozulmaz. F verilirse kaynak cizgisi iki yandaki birer sirayla birlikte yumusatilip F'ye oturtulur. Yeni govde nokta sayisini doner."""
    bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); bm.faces.ensure_lookup_table(); kk = bm.verts.layers.int['kok']; V = list(bm.verts); K = [v for v in V[govde_n:] if v[kk] == -1]; H = [V[i] for i in o['tutam_kenar']]; assert len(K) == len(H)
    uz = max((a.co - b.co).length for a, b in zip(K, H)); assert uz < 1e-4, 'kok halkasi kenara oturmuyor: %g' % uz
    ic = [V[i] for i in o['tutam_ic'] if i >= 0]; bmesh.ops.delete(bm, geom=[bm.faces[i] for i in o['tutam_yuz']], context='FACES_ONLY'); bmesh.ops.weld_verts(bm, targetmap=dict(zip(K, H))); bmesh.ops.delete(bm, geom=[v for v in ic if v.is_valid], context='VERTS')
    te = [e for e in bm.edges if not e.link_faces]; bmesh.ops.delete(bm, geom=te, context='EDGES') if te else None
    if F:
        Z = {v for v in H if v.is_valid}; Z |= {e.other_vert(v) for v in Z for e in v.link_edges}
        for _ in range(6):
            bm.normal_update(); y = {v: v.co * .5 + sum((e.other_vert(v).co for e in v.link_edges), Vector()) * (.5 / len(v.link_edges)) for v in Z}
            for v, q in y.items(): h = F.yakin(q); v.co = Vector(h[0]) if h[1] @ np.array(v.normal) > .3 else q
    ac_ = sum(len(e.link_faces) != 2 for e in bm.edges); n = govde_n - len(ic); bm.normal_update(); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth(); print('kaynadi: acik/cok yuzlu kenar', ac_, 'govde nokta', n); assert not ac_, 'delik kapanmadi'; return n
def kok_iceri(o, d):
    """Kabuk olarak kalan tutamda (uzak surum) kok halkasini tutamin icine dogru, govdenin altina iter."""
    bm = bmesh.new(); bm.from_mesh(o.data); kk = bm.verts.layers.int['kok']; X = {}
    for v in bm.verts:
        if v[kk] == -1: X[v] = [e.other_vert(v).co - v.co for e in v.link_edges if e.other_vert(v)[kk] == 1]
    for v, k in X.items():
        if k: y = sum(k, Vector()); v.co -= y.normalized() * d
    bm.to_mesh(o.data); bm.free()
