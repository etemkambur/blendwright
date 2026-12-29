# -*- coding: utf-8 -*-
"""mimik_kapak.py: ayri halka olarak dikilmis goz kapagi (erkek_yuz.goz_tak ile kurulan yuzler).
Kapak kenari tahmin edilmez, agin kendisinden okunur: cebin dibindeki tek nokta N yuze degdigi icin bulunur, onun onundeki N*nt nokta halkadir.
Halka satirlari: 0..3 cep, 4..19 kenar kalinligi, 20.. on yuz (kapak kenarindan disari). Hesap goz cercevesinde yapilir: u disa, w yukari, f one; birim goz yaricapi."""
import numpy as np
from mimik import Izgara, ss, tepe, smax
NK, NC = 20, 4                                                                               # kenar + cep satiri, yalniz cep satiri
def halka_bul(v, l):
    """{'L': (ilk numara, N, nt), 'R': ...} ya da {}"""
    dg = np.bincount(l, minlength=len(v)); P = np.nonzero(dg > 200)[0]
    if len(P) != 2: return {}
    N = int(dg[P[0]]); k = int(P[1] - P[0] - 1)
    if dg[P[1]] != N or k % N or k // N <= NK + 20 or P[0] - k < 0: return {}
    return {('L' if v[p, 0] > 0 else 'R'): (int(p) - k, N, k // N) for p in P}
def g1(t, s): return np.exp(-(t / s) ** 2)
def suz(M, sig):
    """1B Gauss, uclar sabit uzar"""
    r = int(3 * sig) + 1; k = np.exp(-.5 * (np.arange(-r, r + 1) / sig) ** 2); return np.convolve(np.pad(M, r, 'edge'), k / k.sum(), 'valid')
class Halka:
    def __init__(s, v, bas, N, nt, goz, sg, kal=.14):
        """goz: [(nokta, ad)] bu tarafin goz nesneleri"""
        s.bas, s.N, s.nt, s.sg = bas, N, nt, sg; s.no = np.arange(bas, bas + N * nt + 1); H = v[bas:bas + N * nt].reshape(N, nt, 3) * [sg, 1, 1]
        # goz kuresi ve kapagin baktigi yon
        k = goz['goz'] * [sg, 1, 1]; x = np.linalg.lstsq(np.c_[2 * k, np.ones(len(k))], (k ** 2).sum(1), rcond=None)[0]; s.c = x[:3]; s.R = float(np.sqrt(x[3] + x[:3] @ x[:3])) * 1.055
        F = (H[:, NC] - H[:, 0]).mean(0) * [1, 1, 0]; F /= np.linalg.norm(F); s.F = F; s.U = np.array([-F[1], F[0], 0]); s.W = np.array([0, 0, 1.])
        q = s.cerceve(v[s.no]); s.q = q; Q = q[:-1].reshape(N, nt, 3); s.Q = Q; m = N // 2 + 1; s.ust = np.arange(N) < m; s.ustn = np.r_[np.repeat(s.ust, nt), False]
        # kapak kenarlari: on yuzun ilk satiri. es: kapak kenarina uzaklik (kendi sutununda), us_a: ust kapak payi (koselerde iki kapak birbirine erir)
        e = np.linalg.norm(Q[:, :, :2] - Q[:, NK:NK + 1, :2], axis=2); e[:, :NK] = 0; s.es = np.r_[e.ravel(), 0]; t = np.r_[np.linspace(0, 1, m), np.linspace(1, 0, m)[1:-1]]; k = .5 * ss(np.minimum(t, 1 - t), 0, .10); s.us_a = np.r_[np.repeat(np.where(s.ust, .5 + k, .5 - k), nt), .5]
        K = Q[:, NK, :2]; ko = [0, m - 1]; s.ui, s.ud = K[ko[0], 0], K[ko[1], 0]; s.us = np.linspace(s.ui - .6, s.ud + .6, 700)
        def eg(P): P = P[np.argsort(P[:, 0])]; return np.interp(s.us, P[:, 0], P[:, 1])
        U, A = eg(K[:m]), eg(np.r_[K[:1], K[m:][::-1], K[m - 1:m]]); du = s.us[1] - s.us[0]; ic = (s.us > s.ui) & (s.us < s.ud); o = (U + A) / 2; ap = np.where(ic, np.maximum(U - A, 0), 0); s.du, s.Ut, s.At = du, U, A; s.Ue, s.Ae = suz(U, .02 / du), suz(A, .02 / du); s.ap = suz(ap, .03 / du); s.apm = float(s.ap.max()); s.un = np.clip((s.us - s.ui) / (s.ud - s.ui), 0, 1)
        # yukseklik alanlari
        on = np.ones((N, nt), bool); on[:, :NK] = 0; bk = np.nonzero((np.abs(v * [sg, 1, 1] - s.c) < s.R * 3.6).all(1))[0]; bk = bk[(bk < bas) | (bk > bas + N * nt)]; b = s.cerceve(v[bk]); b = b[b[:, 2] > -1.3]; P = np.vstack([q[:-1][on.ravel()], b[np.hypot((b[:, 0] + .06) / 2.02, (b[:, 1] + .06) / 1.55) > 1.03]])
        g = s.g = Izgara(-2.6, 2.6, -2.2, 2.2, .025); F0 = g.enb(P[:, 0], P[:, 1], P[:, 2]); Uu, Aa = np.interp(g.X, s.us, s.Ue), np.interp(g.X, s.us, s.Ae); acik = (g.Z < Uu - .012) & (g.Z > Aa + .012) & (g.X > s.ui) & (g.X < s.ud); F0[acik] = -np.inf
        E = np.full((g.nx, g.nz), -np.inf)
        for ad, p in goz.items():
            if ad == 'iris': continue
            p = s.cerceve(p * [sg, 1, 1], ham=True); p = p[p[:, 2] > -.5]; E = np.maximum(E, g.enb(p[:, 0], p[:, 1], p[:, 2]))
        E = np.where(np.isfinite(E), E, g.bulan(E, .05)); s.E = g.bulan(E, .045)
        dolu = np.isfinite(F0); Fd = np.where(dolu, F0, g.bulan(F0, .06)); s.F0 = g.bulan(np.where(acik, -np.inf, Fd), .03)
        pay = np.where(dolu & ~acik, np.clip(Fd - s.E, .04, kal), -np.inf); s.pay = np.clip(g.bulan(pay, .10), .04, kal)
        # kapali kapak: kas altindan yanaga gerilen zar, goz kuresinin ustunde kapak kalinligi kadar onde
        uo = (s.ui + s.ud) / 2; du_ = (g.X - uo) / ((s.ud - s.ui) / 2 + .66); W = np.where(g.Z > 0, g.Z / (float(U[ic].max()) + .82), -g.Z / (.52 - float(A[ic].min()))); r = np.hypot(du_, W); s.r = r
        S = g.zar(np.where(acik, s.E, Fd), r < .93, 3000); S = g.bulan(S, .10); S = smax(S, g.bulan(s.E, .08) + s.pay * .70, .55); S = g.bulan(S, .11); s.S = g.bulan(smax(S, s.E + .055, .05), .04); s.M = 1 - ss(r, .62, 1.0); s.Fs = g.bulan(s.F0, .22)
    def cerceve(s, p, ham=False): p = (p if ham else p * [s.sg, 1, 1]) - s.c; return np.c_[p @ s.U, p @ s.W, p @ s.F] / s.R
    def dunya(s, d): return s.R * (d[:, :1] * s.U + d[:, 1:2] * s.W + d[:, 2:] * s.F) * [s.sg, 1, 1]
    def cizgi(s, kirp, ac, alt):
        """yeni kenar yukseklikleri (us boyunca)"""
        U, A, ap = s.Ue, s.Ae, s.ap; so = ap / s.apm; kap = .20 * ap; a = np.where(alt > 0, np.minimum(alt * so, .55 * ap), alt * so); a = a + (np.minimum(a, 0) * 0 + kap - a) * kirp; u = (kap - ap) * kirp + ac * so * (1 - kirp); return np.maximum(u, a - ap), a
    def tasi(s, kirp=0., ac=0., alt=0.):
        """ac, alt: uzunluk (dunya birimi). Doner: numara, yer degistirme (n,3) dunya"""
        g = s.g; q = s.q; u, w, f = q.T; Tu, Ta = s.cizgi(kirp, ac / s.R, alt / s.R); al = lambda M, x=u: np.interp(x, s.us, M); us_ = s.ustn; U, A = al(s.Ue), al(s.Ae)
        d = s.es; yan = tepe((np.maximum(np.maximum(s.ui - u, u - s.ud), 0) / .55) ** 2); fu = tepe((d / np.where(us_, 1.02, .90)) ** 2); ge = ss(d, .0, .28); uz = lambda T: al(suz(T, .30 / s.du)); dw = (np.where(us_, al(Tu), al(Ta)) * (1 - ge) + (uz(Tu) * s.us_a + uz(Ta) * (1 - s.us_a)) * ge) * fu * yan + kirp * np.where(us_, al(s.Ue - s.Ut), al(s.Ae - s.At)) * tepe((d / .15) ** 2) * yan; w2 = w + dw      # kosenin hizasinda uzaktaki deride kirik olmasin
        o = lambda M, z: g.okuB(M, u, z); yk = 1 - ss(d, .15, .60); f2 = f + (o(s.E, w2) - o(s.E, w)) * yk + (o(s.Fs, w2) - o(s.Fs, w)) * (1 - yk)
        kl = np.minimum(f - o(s.E, w), .10); ek = o(s.E, w2) + kl - f2; f2 = f2 + .5 * (ek + np.sqrt(ek * ek + 4e-4)) * ss(np.abs(dw), .0, .12) * ss(ek, -.06, 0)      # kureden payini korur
        S = o(s.S, w2); ks = np.interp(u, s.us, s.Ae + Ta); oluk = .009 * g1(w2 - ks, .070) * ss(kirp, .8, 1) * al(ss(s.ap / s.apm, 0, .5)); M = o(s.M, w2) * kirp; f2 = f2 * (1 - M) + (S - oluk) * M
        R = np.c_[np.zeros(len(u)), dw, f2 - f]; T = R[:-1].reshape(s.N, s.nt, 3).copy(); Q = s.Q; e = Q[:, NK]; te = T[:, NK]                     # kenar kalinligi ve cep, kendi sutunundaki on kenarla birlikte gider
        T[:, :NK] = te[:, None]
        if kirp > 0:                                                                         # kapaninca iki kenar birbirinin altina kivrilir: birlesme yerinde bosluk ve keskin kose kalmaz
            t = 1 - (np.arange(NC, NK) - NC) / (NK - NC); bo = ss(np.interp(e[:, 0], s.us, s.ap) / s.apm, .0, .35)[:, None]; sg = np.where(s.ust, -1, 1)[:, None]; H = np.zeros((s.N, NK - NC, 3)); wn = (e + te)[:, 1:2] + sg * .085 * np.sin(np.pi / 2 * t)[None] * bo; un = e[:, :1] + (Q[:, NC:NK, 0] - e[:, :1]) * (1 - bo)
            sy = g.okuB(s.S, un.ravel(), wn.ravel()).reshape(un.shape) - g.okuB(s.S, e[:, 0], (e + te)[:, 1])[:, None]; fn = (e + te)[:, 2:] + sy - .26 * (1 - np.cos(np.pi / 2 * t))[None] * bo; hed = np.stack([un, wn, fn], -1) - Q[:, NC:NK]; kk = (bo * kirp)[..., None]; T[:, NC:NK] = T[:, NC:NK] * (1 - kk) + hed * kk
        T[:, :NC] = te[:, None] * np.array([.0, .35, .7, .95])[None, :, None]; T[:, :NC, 2] = np.minimum(T[:, :NC, 2], 0)
        R[:-1] = T.reshape(-1, 3); R[-1] = 0; return s.no, s.dunya(R)
    def kanat(s, p):
        """goz akinin deri altinda kalan kanadini geri alir: kas kalkinca ic ustte deriden cikiyordu. Gorunen aciklik ve kenarinin .20 R cevresi degismez. p: dunya noktalari -> yer degistirme"""
        q = s.cerceve(p); return s.dunya(np.c_[np.zeros((len(p), 2)), -.40 * ss(s.kenar_uz(q), .20, .80)])
    def kenar_uz(s, q):
        """kapak acikligina uzaklik"""
        U, A = np.interp(q[:, 0], s.us, s.Ut), np.interp(q[:, 0], s.us, s.At); return np.hypot(np.maximum(np.maximum(s.ui - q[:, 0], q[:, 0] - s.ud), 0), np.maximum(np.maximum(q[:, 1] - U, A - q[:, 1]), 0))
    def renk(s, C):
        """kapali goz rengi: kirpik karasi, islak kenar ve kapak kivriminin golgesi silinir, yerine cevre ten gelir; birlesme yerinde yumusak kirpik golgesi kalir"""
        g = s.g; c = C[s.no].astype(float); R = c.copy(); e = np.linalg.norm(s.Q[:, :, :2] - s.Q[:, NK:NK + 1, :2], axis=2); e[:, :NK] = 0; e = np.r_[e.ravel(), 0]; us_ = s.ustn; sin = np.where(us_, .55, .30); al = e > sin; f = 1 - ss(e, sin, sin + .30); ku = np.interp(s.q[:, 0], s.us, ss(s.ap / s.apm, 0, .45))
        D = s.tasi(1.)[1]; w2 = s.q[:, 1] + (D @ s.W) / s.R; Ta = s.cizgi(1., 0, 0)[1]; ks = np.interp(s.q[:, 0], s.us, s.Ae + Ta); i, j = np.rint((s.q[al, 0] - g.x0) / g.e).astype(int), np.rint((w2[al] - g.z0) / g.e).astype(int); say = np.zeros((g.nx, g.nz)); np.add.at(say, (i, j), 1)
        for k in range(3): A = np.zeros((g.nx, g.nz)); np.add.at(A, (i, j), c[al, k]); A = np.where(say > 0, A / np.maximum(say, 1), -np.inf); bos = ~np.isfinite(A); A = g.zar(np.where(bos, g.bulan(A, .25), A), bos & (s.r < 1.2), 1500); A = g.bulan(A, .05); R[:, k] = c[:, k] * (1 - f) + g.okuB(A, s.q[:, 0], w2) * f
        go = .26 * g1(w2 - ks - .010, .060) * ku; R[:, :3] = R[:, :3] * (1 - go[:, None]) + np.array([.055, .028, .020]) * go[:, None]; return s.no, R
