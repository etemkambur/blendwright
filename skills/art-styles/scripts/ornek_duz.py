"""Örnek: 3B kurulan formu KONTURSUZ, DÜZ MÜREKKEP alanına çevirir (afiş, vektör, kâğıt kesme, siluet, serigrafi).
  py -3 -B ornek_duz.py cikti.png
Kopyala ve değiştir. Form blendwright:drawing'den gelir; burada yalnız ışığın mürekkebe nasıl bölündüğü var:
  D = normal . ışık ->  D < alt eşik ya da düşen gölge: koyu mürekkep | D > üst eşik: açık mürekkep | arası: ana renk.
English: turns a 3D form into flat ink areas without outlines (poster, vector, paper cut, silhouette). Copy and edit.
  D = normal . light -> below the low threshold or in cast shadow: dark ink; above the high one: light ink; else main colour."""
import sys, pathlib; sys.dont_write_bytecode = True
import os; sys.path.insert(0, str(pathlib.Path(os.environ.get('BLENDWRIGHT_SKILLS') or pathlib.Path(__file__).resolve().parents[2]) / 'drawing' / 'scripts'))
from malzeme import *
W, H, S = 700, 800, 2
A = np.empty((H*S, W*S, 3), np.float32); A[:] = rk('#e6d8b6'); YY = (np.arange(H*S)/S).astype(np.float32)


def maske(*cokgenler):
    """çokgenler (sayfa pikseli) -> keskin maske"""
    im = Image.new('L', (W*S, H*S), 0); d = ImageDraw.Draw(im)
    for p in cokgenler: d.polygon([(x*S, y*S) for x, y in p], fill=255)
    return np.asarray(im) > 0


def kademe(*d):
    """dikey kademe: (y, renk), (y, renk)... alanın içi açılır, kenarı keskin kalır"""
    x = [q[0] for q in d]; c = [lin(rk(q[1])) for q in d]
    return srgb(np.stack([np.interp(YY, x, [v[k] for v in c]) for k in range(3)], -1)).astype(np.float32)[:, None]


def bas(m, renk):
    """tek mürekkep geçişi: maskenin içini düz renkle ya da kademeyle doldurur"""
    A[m] = np.broadcast_to(renk, A.shape)[m] if isinstance(renk, np.ndarray) and renk.ndim == 3 else rk(renk)


# 1) katmanlar arkadan öne
bas(maske([(0, 0), (W, 0), (W, H), (0, H)]), kademe((0, '#d9822c'), (520, '#f3cf78')))
bas(maske([(0, 470), (150, 300), (250, 400), (430, 210), (560, 350), (W, 300), (W, H), (0, H)]), kademe((210, '#283745'), (620, '#8fa094')))
bas(maske([(0, 640), (W, 620), (W, H), (0, H)]), '#120e12')
# 2) form: 3B kur, tek kamerayla izdüşür
from scipy.interpolate import CubicSpline
y_ = np.linspace(0, 2.1, 90); r_ = CubicSpline([0, .35, .9, 1.5, 1.8, 2.1], [.8, 1., .95, .6, .42, .5])(y_)   # yumuşak profil; kırıklı profil gölge sınırını dalgalandırır
P = [torna((0, 0, 0), (0, 1, 0), [(0, 0), (0, .8, 1)] + list(zip(y_[1:-1], r_[1:-1])) + [(2.1, .5, 1), (2.1, .4, 1), (2.0, 0)], 120, ad='govde')]
K = Kam(W, H, (0, 3., -12), (0, 1., 0), fov=20); K.f = 1900.; q = K.iz([[0, 0, 0]])[0]; K.kay = (350-q[0], 690-q[1])
# ışık yönü ekran uzayında: x sağ, y yukarı, z göze doğru | light direction in screen space: x right, y up, z towards the viewer
Le = birim(np.array([.74, .42, .52])).astype(float); L3 = K.R.T @ np.array([Le[0], Le[1], -Le[2]])
B = sahne(P, K, S); D = B['N'] @ Le.astype(np.float32); g = golge(B, L3, boy=1500, pay=.02, yum=0) < .5
# 3) ışığı mürekkebe böl. Eşiği gözle ayarla: koyu alan formun üçte biri civarı olsun
var = B['var']; bas(var, '#b03a26'); bas(var & ((D < .10) | g), '#5e1a1a'); bas(var & (D > .90) & ~g, '#d8623a')
# 4) baskı greni, çok hafif
A = np.clip(A + np.random.default_rng(1).normal(0, .012, A.shape[:2])[..., None], 0, 1)
Image.fromarray((A*255).astype('uint8')).resize((W, H), Image.LANCZOS).save(sys.argv[1] if len(sys.argv) > 1 else 'ornek_duz.png')
