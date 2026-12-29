# -*- coding: utf-8 -*-
"""Dort ayakli yuruyus motoru. Kisit yok: her karede pati yeri formulden gelir, bacak iki kemikli IK ile hesaplanir, anahtar dogrudan kemige yazilir (Unity'ye oldugu gibi gider).

    G = dict(YURUYUS['yurume'], N=24, A=.55)               # ayak anlari, yerde kalma orani, kare, adim (H), kaldirma (H)
    B = Bacaklar(arm, ON, ARKA, H=.5)                      # H: cidago yuksekligi, m
    hiz = yaz_dongu(arm, 'yuru', G, B, govde, fps=30)      # govde(arm, f): faz 0..1 -> govde, bas, kuyruk pozu (ayaklardan ONCE)
    S = kayma(o, arm, G, B, hiz)                           # tabandaki gercek ag noktalarindan olcer
ON = (kurek, ust kol, on kol, el, parmak), ARKA = (uyluk, baldir, tarak, parmak); '.L' eklenmeden."""
import bpy, math, numpy as np
from math import sin, cos, pi
from mathutils import Vector, Matrix
V3 = lambda *a: np.array(a if len(a) == 3 else a[0], float)
bir = lambda a: np.asarray(a, float) / max(np.linalg.norm(a), 1e-12)
sm = lambda t: (lambda x: x * x * (3 - 2 * x))(np.clip(t, 0., 1.))
YURUYUS = {  # t: ayagin yere degme ani (dongu orani); df: yerde kalma; N: 30 fps kare; A: yerde alinan yol (H); kaldir: on, arka (H)
    'yurume': dict(t=dict(LH=0, LF=.16, RH=.50, RF=.66), df=.62, N=26, A=.50, kaldir=(.085, .07)),
    'tiris': dict(t=dict(LH=0, RF=0, RH=.50, LF=.50), df=.40, N=15, A=.70, kaldir=(.11, .09)),
    'dortnal': dict(t=dict(LH=0, RH=.15, RF=.47, LF=.65), df=.25, N=14, A=.75, kaldir=(.13, .10))}
def ayak(p, df, A, kal):
    """p: degmeden beri gecen dongu orani -> (ileri, yukari). Yerde sabit hiz, havada uc hizlari yerdekine esit; hizli yuruyuslerde 1,25 A ile sinirli, yoksa ayak bacagin yetismedigi yere savrulur."""
    p %= 1.
    if p < df: return A / 2 - A * p / df, 0.
    u = (p - df) / (1 - df); T = min((1 - df) / df, 1.25) * A; a, b, c, d = 2 * u ** 3 - 3 * u * u + 1, u ** 3 - 2 * u * u + u, -2 * u ** 3 + 3 * u * u, u ** 3 - u * u
    return -a * A / 2 - b * T + c * A / 2 - d * T, kal * sin(pi * u) ** 1.2
class Bacaklar:
    def __init__(s, arm, ON, ARKA, H, orta=(0., 0.), dar=1.):
        """orta: on ve arka ayagin yerdeki yolunun ortasi, durusa gore ileri kayma (H). dar: ayaklarin orta cizgiye yaklasmasi (1 = durus)."""
        s.arm, s.H, s.ad = arm, H, {}; b = arm.data.bones
        for y in 'LR':
            for k, L, o in (('F', ON, orta[0]), ('H', ARKA, orta[1])):
                n = [x + '.' + y for x in L]; q = [V3(b[x].head_local) for x in n] + [V3(b[n[-1]].tail_local)]; s.ad[y + k] = dict(n=n, q=q, L=[np.linalg.norm(u - v) for u, v in zip(q[1:], q)], uc=q[-1] * V3(dar, 1, 1) + V3(0, -o * H, 0), on=k == 'F')
def cevir(arm, ad, yon):
    """Kemigi en kisa donusle yon'e baktirir (kendi ekseninde burmaz)."""
    b = arm.pose.bones[ad]; m = b.matrix.copy(); d = (b.tail - b.head).normalized(); q = d.rotation_difference(Vector(bir(yon))); h = b.head.copy(); b.matrix = Matrix.Translation(h) @ q.to_matrix().to_4x4() @ Matrix.Translation(-h) @ m; bpy.context.view_layer.update()
def iki_kemik(A, B, l1, l2, yon):
    """A: kok, B: hedef. Orta eklem 'yon' tarafina cikar. Donen: orta eklem, erisim orani (1'i asarsa bacak yetismedi)."""
    d = B - A; u = np.linalg.norm(d); e = u / (l1 + l2); u2 = min(u, .999 * (l1 + l2)); d = d / u; a = (l1 * l1 - l2 * l2 + u2 * u2) / (2 * u2); h = math.sqrt(max(l1 * l1 - a * a, 0)); o = V3(yon) - d * (V3(yon) @ d); return A + d * a + bir(o) * h, e
def bas(B, k, p, G, erisim):
    """Bir bacagi p fazina gore yerlestirir. p: degmeden beri gecen oran."""
    c = B.ad[k]; arm, H, n, L, q, on = B.arm, B.H, c['n'], c['L'], c['q'], c['on']; df = G['df']; il, yk = ayak(p, df, G['A'] * H, G['kaldir'][0 if on else 1] * H); P = arm.pose.bones; w = (p - df) / (1 - df)      # w: havada gecen oran
    kalk = sm((p / df - .68) / .32) if p < df else 1 - sm(w / .62)                                      # topuk kalkar, havada geri iner
    ucY = 14 * sin(pi * sm((w - .55) / .45)) if p >= df else 0                                          # basmadan once parmak ucu yukari
    par = q[-1] - q[-2]; t0 = math.atan2(-par[2], -par[1]); ta = t0 + math.radians((34 if on else 38) * kalk - ucY)      # parmak acisi: 0 yatay
    if p >= df: ta += math.radians((32 if on else 22) * sin(pi * min(w / .75, 1)))                         # havada pati geriye sarkar
    uc = c['uc'] + V3(0, -il, yk); mt = uc - L[-1] * V3(0, -cos(ta), -sin(ta))
    el = q[-2] - q[-3]; e0 = math.atan2(el[1], -el[2]); ea = e0 + math.radians(((30 if on else 22) * kalk) + ((38 if on else 16) * sin(pi * min(max(w, 0) / .8, 1)) if p >= df else 0)) - math.radians(G.get('dik', 6) * (1 - 2 * min(p / df, 1)) if p < df else 0)      # tarak: yerden kalkarken one yatar
    bl = mt - L[-2] * V3(0, sin(ea), -cos(ea)); bl[0] = mt[0] + (q[-3] - q[-2])[0]
    if on:                                                                                              # kurek: bacak one giderken ust ucu geride kalir
        k_ = math.radians(G.get('kurek', 13)) * (il / (G['A'] * H / 2)); b = P[n[0]]; h = b.head.copy(); b.matrix = Matrix.Translation(h) @ Matrix.Rotation(-k_, 4, 'X') @ Matrix.Translation(-h) @ b.matrix; bpy.context.view_layer.update(); n, L = n[1:], L[1:]
    A = V3(P[n[0]].head); J, e = iki_kemik(A, bl, L[0], L[1], (0, 1, 0) if on else (0, -1, 0)); erisim.append((e, k, round(p, 2))); cevir(arm, n[0], J - A); cevir(arm, n[1], bl - V3(P[n[1]].head)); cevir(arm, n[2], mt - V3(P[n[2]].head)); cevir(arm, n[3], uc - V3(P[n[3]].head))
def yaz_dongu(arm, ad, G, B, govde, fps=30):
    """0..N karelerine anahtar yazar (N = 0'in ayni). Donen: kok hizi, m/sn."""
    sc = bpy.context.scene; arm.animation_data_create(); arm.animation_data.action = bpy.data.actions.new(ad); arm.animation_data.action.use_fake_user = True; N = G['N']; sc.render.fps = fps; sc.frame_start, sc.frame_end = 0, N; er = []; onc = {}
    for b in arm.pose.bones: b.rotation_mode = 'QUATERNION'
    for f in range(N + 1):
        for b in arm.pose.bones: b.matrix_basis = Matrix()
        bpy.context.view_layer.update(); govde(arm, f / N); bpy.context.view_layer.update()
        for k in ('LH', 'RH', 'LF', 'RF'): bas(B, k, (f / N - G['t'][k]) % 1., G, er)
        for b in arm.pose.bones:
            if 'Half' in b.name: continue
            q = b.rotation_quaternion.copy()
            if b.name in onc and q.dot(onc[b.name]) < 0: b.rotation_quaternion = q = -q      # isaret atlamasi ara karede takla attirir
            onc[b.name] = q.copy(); b.keyframe_insert('rotation_quaternion', frame=f)
            if not b.bone.use_connect: b.keyframe_insert('location', frame=f)      # Hips Root'un cocugudur; konumu yazilmazsa govde inip kalkmaz
    from bpy_extras import anim_utils
    for fc in anim_utils.action_get_channelbag_for_slot(arm.animation_data.action, arm.animation_data.action_slot).fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
    m = max(er); hiz = G['A'] * B.H * fps / (G['df'] * N); arm.animation_data.action['hiz_m_sn'] = hiz; arm.animation_data.action['erisim'] = m[0]; print('%s: %d kare, hiz %.2f m/sn, en uzun bacak erisimi %.3f (%s, p=%.2f)%s' % (ad, N, hiz, m[0], m[1], m[2], '' if m[0] < .995 else '   <-- BACAK YETISMIYOR: A kucult ya da govdeyi alcalt')); return hiz
def kayma(o, arm, G, B, hiz, fps=30, kalin=.022):
    """Yerdeki karelerde tabandaki ag noktalari: kok 'hiz' ile ilerlese yerinde kalmali. Parmak ucu yarisi olculur (topuk kalkar). mm."""
    sc = bpy.context.scene; b0 = o.data.vertices; P0 = np.empty(len(b0) * 3); b0.foreach_get('co', P0); P0 = P0.reshape(-1, 3); S = []
    def al(): e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); m = e.to_mesh(); P = np.empty(len(m.vertices) * 3); m.vertices.foreach_get('co', P); e.to_mesh_clear(); return P.reshape(-1, 3)
    kare = []
    for f in range(G['N']): sc.frame_set(f); kare.append(al())
    for k, c in B.ad.items():
        u = c['q'][-1]; m = np.flatnonzero((np.abs(P0[:, 0] - u[0]) < .10 * B.H) & (np.abs(P0[:, 1] - u[1] - .045 * B.H) < .055 * B.H) & (P0[:, 2] < kalin * B.H)); on = None; kx = []; zz = []
        for f in range(G['N']):
            p = (f / G['N'] - G['t'][k]) % 1.
            if p > G['df'] * .66: on = None; continue
            y = kare[f][m].mean(0) - V3(0, hiz * f / fps, 0); zz.append(kare[f][m][:, 2].min()); kx += [np.linalg.norm((y - on)[:2])] if on is not None else []; on = y
        print('  %s: %d taban noktasi, kare basina kayma en cok %.2f mm, taban yuksekligi %.1f..%.1f mm' % (k, len(m), 1000 * max(kx), 1000 * min(zz), 1000 * max(zz))); S += ['%s kayiyor' % k] if max(kx) > .004 * B.H else []; S += ['%s taban yerden %.1f mm' % (k, 1000 * max(abs(min(zz)), abs(max(zz))))] if max(abs(min(zz)), abs(max(zz))) > .015 * B.H else []
    return S
def don_dunya(arm, ad, x=0, y=0, z=0):
    """Kemigi basi etrafinda armatur eksenlerinde dondur (derece). x: + burun asagi... isareti pozda dogrula."""
    b = arm.pose.bones[ad]; h = b.head.copy(); R = Matrix.Rotation(math.radians(z), 4, 'Z') @ Matrix.Rotation(math.radians(y), 4, 'Y') @ Matrix.Rotation(math.radians(x), 4, 'X'); b.matrix = Matrix.Translation(h) @ R @ Matrix.Translation(-h) @ b.matrix; bpy.context.view_layer.update()
def tasi(arm, ad, d): b = arm.pose.bones[ad]; b.matrix = Matrix.Translation(Vector(d)) @ b.matrix; bpy.context.view_layer.update()
