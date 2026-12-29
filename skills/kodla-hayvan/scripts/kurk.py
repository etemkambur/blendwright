# -*- coding: utf-8 -*-
"""Sculpt'a yatik kurk tutami damgasi. H2 notundaki kodun Blender'da denenmis hali.

    KP, KY = kilavuz noktalar ve yonler                       # 15-30 tane, +X yarisinda; boydan boya akis
    i = aday(h, f, rng, 6000)                                 # f(v)->True: kurk olacak yer
    isler = dok(h, i, KP, KY, boy=lambda v: ..., rng=rng)     # araligi kendiliginden: 1.1 x en
    H = tutam_bas(h, isler, .16)                              # nokta basina kabartma doner (boyada ise yarar)"""
import numpy as np
bir = lambda a: a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-9)
yum = lambda x: (lambda t: t * t * (3 - 2 * t))(np.clip(x, 0, 1))
def genislik(t, tepe=.35, kok=.55): t = np.clip(t, 0, 1); a = kok + (1 - kok) * np.sin(np.pi / 2 * np.minimum(t / tepe, 1)); b = np.cos(np.pi / 2 * np.clip((t - tepe) / (1 - tepe), 0, 1)) ** .8; return np.where(t < tepe, a, b)
def akis(P, N, kP, kY, us=3): D = np.linalg.norm(P[:, None] - kP[None], axis=2); w = 1 / np.maximum(D, 1e-4) ** us; Y = (w[..., None] * bir(kY)[None]).sum(1); return bir(Y - N * (Y * N).sum(1)[:, None])
def seyrelt(P, r, rng, oncelik=None):
    s = rng.permutation(len(P)); s = s if oncelik is None else s[np.argsort(-oncelik[s], kind='stable')]; al = []
    for i in s:
        if not al or (np.linalg.norm(P[al] - P[i], axis=1) > np.minimum(r[al], r[i])).all(): al.append(i)
    return np.array(al, int)
def aday(h, f, rng, n=6000): i = np.nonzero((h.v[:, 0] > .004) & f(h.v))[0]; return rng.choice(i, min(n, len(i)), replace=False)
def dok(h, i, KP, KY, boy, rng, oran=2.5, ara=1.1, oynat=.22):
    """Adaylari seyreltir; her tutama (nokta, normal, yon, boy, en) verir. boy(v)->uzunluk."""
    P, N = h.v[i], h.n[i]; L = boy(P) * rng.uniform(.88, 1.12, len(P)); W = L / oran; Y = akis(P, N, np.asarray(KP, float), np.asarray(KY, float)); Y = bir(Y + oynat * rng.normal(size=Y.shape)); k = seyrelt(P, ara * W, rng); k = k[np.argsort((P[k] * Y[k].mean(0)).sum(1))]; return [(P[j], N[j], Y[j], L[j], W[j]) for j in k]
def tutam_yuk(v, p, n, y, L, W, kiv=.10, oluk=2, der=.22):
    y = bir(y - n * (y @ n)); s = np.cross(n, y); d = v - p; t = (d @ y) / L; b = np.clip(t, 0, 1); e = (d @ s) - kiv * L * np.sin(np.pi * b * 1.3); q = e / (W / 2 * np.maximum(genislik(b), 1e-3)); ic = (t > 0) & (t < 1) & (np.abs(q) < 1) & (np.abs(d @ n) < W)
    return np.where(ic, np.clip(1 - q * q, 0, 1) ** .6 * yum(b / .45) * (1 - der * (.5 - .5 * np.cos(np.pi * q * oluk)) * np.sin(np.pi * b)), 0)
def tutam_bas(h, isler, yuk, kip=None):
    """Ondeki, arkadakinin yerine gecer (yukseklik toplanmaz). isler akis yonunde sirali olmali: dok() siralar."""
    H = np.zeros(len(h.v)); v0, n0 = h.v.copy(), h.n.copy()
    for j, (p, n, y, L, W) in enumerate(isler[::-1]):
        for m in ((1, -1) if h.sim else (1,)):
            a = np.array([m, 1, 1]); i = np.nonzero((np.abs(v0 - p * a) < L * 1.1).all(1))[0]; i = i[(n0[i] @ (n * a)) > .05]; kv = (-1) ** j * .10 * (m if h.sim else 1)
            k = tutam_yuk(v0[i], p * a, n * a, y * a, L, W, kv) * yuk * W; H[i] = np.where(k > .15 * yuk * W, np.maximum(k, H[i] * .35), np.maximum(H[i], k))
    h.v = v0 + n0 * (H * (1 - h.m))[:, None]; h.nor(); h.bvh = None; return H
