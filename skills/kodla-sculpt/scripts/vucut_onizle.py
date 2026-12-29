"""Vucudun Blender'siz hizli gri onizlemesi (~15 sn; numba ister). Ayar ararken bakmak icin; son gorseller Blender'dan.
py -3 vucut_onizle.py <tip> <cikti.png> [takim,takim] [m] [ayar=deger ...]          takim: genel govde omuz kol bacak diz ayak kasik. m: 2 bakmak icin
orn. py -3 vucut_onizle.py kadin C:/is/a.png genel,govde 2 kalca=1.12 bel=.82          -> C:/is/a_genel.png, C:/is/a_govde.png"""
import sys, os, time; sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, numba as nb
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
nb.set_num_threads(6)
@nb.njit(fastmath=True)
def orn(D, x, y, z):
    x = abs(x); nx, ny, nz = D.shape
    if x > nx - 1.01 or y < 0 or z < 0 or y > ny - 1.01 or z > nz - 1.01: return 9.
    i, j, k = int(x), int(y), int(z); a, b, c = x - i, y - j, z - k
    return ((D[i,j,k]*(1-a)+D[i+1,j,k]*a)*(1-b)+(D[i,j+1,k]*(1-a)+D[i+1,j+1,k]*a)*b)*(1-c)+((D[i,j,k+1]*(1-a)+D[i+1,j,k+1]*a)*(1-b)+(D[i,j+1,k+1]*(1-a)+D[i+1,j+1,k+1]*a)*b)*c
@nb.njit(parallel=True, fastmath=True)
def isin(D, ly, lz, h, o0, sx, sy, d, W, H, px, uz):
    P = np.zeros((H, W, 4), np.float32)
    for r in nb.prange(H):
        for c in range(W):
            u = (c - W / 2) * px; w = (r - H / 2) * px; ox = o0[0] + sx[0]*u - sy[0]*w; oy = o0[1] + sx[1]*u - sy[1]*w; oz = o0[2] + sx[2]*u - sy[2]*w; t = 0.; onc = 9.
            while t < uz:
                v = orn(D, (ox + d[0]*t) / h, (oy + d[1]*t - ly) / h, (oz + d[2]*t - lz) / h)
                if v < 0:
                    if onc < 8: t -= h * .7 * (-v) / (onc - v + 1e-9)
                    x, y, z = (ox + d[0]*t) / h, (oy + d[1]*t - ly) / h, (oz + d[2]*t - lz) / h
                    P[r, c, 0] = orn(D, x + 1, y, z) - orn(D, x - 1, y, z); P[r, c, 1] = orn(D, x, y + 1, z) - orn(D, x, y - 1, z); P[r, c, 2] = orn(D, x, y, z + 1) - orn(D, x, y, z - 1); P[r, c, 3] = t; break
                onc = v; t += h * .7 if v < 8 else h * 2
    return P
def bak(D, lo, h, yon, hedef, boy, W=460, H=640):
    """yon: kameranin durdugu yon. boy: karenin yuksekligi (m)"""
    f = -np.array(yon, float); f /= np.linalg.norm(f); yk = np.array([0, 0, 1.]) if abs(f[2]) < .95 else np.array([0, -1., 0]); sx = np.cross(f, yk); sx /= np.linalg.norm(sx); sy = np.cross(sx, f)
    P = isin(D, lo[1], lo[2], h, np.array(hedef, float) - f * 1.5, sx, sy, f, W, H, boy / H, 3.2); n = P[..., :3].astype(float); m = np.linalg.norm(n, axis=2); v = m > 0; n = n / np.maximum(m, 1e-9)[..., None]
    x, y, z = n @ sx, n @ sy, -(n @ f); L = lambda a, b, c: np.clip((x*a + y*b + z*c) / np.sqrt(a*a + b*b + c*c), 0, 1); g = .10 + .52 * L(-.55, .75, .55) + .20 * L(.8, .1, .5) + .10 * z + .16 * L(-.4, .6, .7) ** 18
    dz = P[..., 3]; s = 9 * W / 460; w = gf(v.astype(float), s); o = gf(np.where(v, dz, 0).astype(float), s) / np.maximum(w, 1e-3); g = g - np.clip((dz - o) * 7, -.05, .22)          # hafif cukur golgesi
    return np.where(v, np.clip(g, 0, 1), .22) ** .95 * 255
ON, UC, YAN, ARKA, A34 = (0, -1, 0), (.6, -.78, .1), (1, 0, 0), (0, 1, 0), (.62, .76, .1)
T = lambda c, b, *y: [(a, c, b) for a in y]
TAKIM = dict(genel=T((0, 0, .82), 1.75, ON, UC, YAN, A34, ARKA), govde=T((0, 0, 1.22), .78, ON, UC, YAN, A34, ARKA),
 omuz=T((.17, 0, 1.40), .34, ON, (.8, -.6, .1), YAN, (.75, .65, .1), ARKA, (.25, -.55, -.8), (.2, .5, -.85)) + [((.1, -.2, 1), (.1, 0, 1.4), .5)],
 kol=T((.35, 0, 1.2), .62, ON, YAN, ARKA, (-.85, 0, -.5), (.8, 0, .6)), bacak=T((.09, 0, .48), 1.06, ON, UC, YAN, A34, ARKA, (-1, 0, 0)),
 diz=T((.108, 0, .5), .3, ON, (-.7, -.7, 0), (.7, -.7, 0), YAN, ARKA), ayak=T((.12, -.06, .06), .32, (.15, -1, .5), (.05, -.12, 1), YAN, (-1, 0, 0), (0, 0, -1), ARKA, (.7, -.7, .4), (-.7, -.7, .3)),
 kasik=T((0, 0, .92), .45, ON, UC, YAN, A34, ARKA, (0, -.6, -.8), (0, .6, -.8), (.6, -.5, -.6)))
def tablo(D, lo, h, ad):
    W, H = dict(genel=(540, 860), govde=(640, 560), kol=(520, 640)).get(ad, (480, 480) if ad != 'bacak' else (360, 900))
    I = [bak(D, lo, h, *a, W, H) for a in TAKIM[ad]]
    if len(I) > 6: k = (len(I) + 1) // 2; I += [I[0] * 0] * (2 * k - len(I)); return np.vstack([np.hstack(I[:k]), np.hstack(I[k:])])
    return np.hstack(I)
if __name__ == '__main__':
    import vucut as V; ek = {a.split('=')[0]: float(a.split('=')[1]) for a in sys.argv[1:] if '=' in a}; ar = [a for a in sys.argv[1:] if '=' not in a]; tip, cik = ar[:2]; tk = (ar[2] if len(ar) > 2 else 'genel').split(','); m = int(ar[3]) if len(ar) > 3 else 2; t = time.time()
    if 'yum' in ek: ek['yum'] = int(ek['yum'])
    D, lo, h = V.vucut_alani(tip, m, **ek); print('alan', D.shape, 'h', h, 'sn %.1f' % (time.time() - t)); D = np.ascontiguousarray(D[int(round(-lo[0] / h)):].astype(np.float64))          # x=0'dan basla
    V.olc(D, lo, h, tip)
    for a in tk: Image.fromarray(tablo(D, lo, h, a).astype(np.uint8)).save(cik.replace('.png', '_%s.png' % a))
    print('toplam sn %.1f' % (time.time() - t))
