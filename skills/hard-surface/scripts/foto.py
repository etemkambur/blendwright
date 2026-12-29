# -*- coding: utf-8 -*-
"""Referans fotografi araclari (Blender degil, sistem Python + Pillow + numpy).

  kutu        <foto>                      -> modelin fotograftaki sinir kutusunu (x0 y0 x1 y1) bulur, isaretli kopya yazar
  dondur      <foto> --aci A -o cikti     -> egik duran nesneyi duzeltir (A derece, saat yonunun tersi)
  izgara      <foto> --uc sol|sag --boy MM [--kutu x0 y0 x1 y1] [--z0 MM] [--kes y0 y1 z0 z1] [--ppmm N] -o cikti
                 -> fotografi yazim uzayina cevirir (on uc solda; Y = on uctan geriye mm, Z = yukari mm) ve mm izgarasi basar.
                    Profil noktalarini (y, z) bu goruntuden oku.  --kes ile bir bolgeyi buyut.
  karsilastir <foto> <Studyo klasoru> <Ad> --uc sol|sag [--kutu ...] [--boy MM] [--dy MM] [--dz MM] -o cikti
                 -> fotografi modelin ortografik goruntusuyle ayni olcege getirir: ustte fotograf + modelin kirmizi dis cizgisi
                    ve sari ic cizgileri, altta %50 karisim.

--uc: fotografta on ucun baktigi yan (sol profilde solda, sag profilde sagda).
--kutu : modelin fotograftaki sinirlari (piksel). Verilmezse fondan ayirarak bulunur (duz fonlu fotograflarda calisir).
--boy  : kutunun genisliginin gercekte kac mm oldugu (ya da kutudaki bilinen olcu).
"""
import argparse, json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
Image.MAX_IMAGE_PIXELS = None


def font(size, bold=False):
    for f in (('arialbd.ttf' if bold else 'arial.ttf'), 'segoeui.ttf'):
        try: return ImageFont.truetype(f, size)
        except Exception: pass
    return ImageFont.load_default(size)


def load(path):
    im = Image.open(path)
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA')
        bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im)
        return bg.convert('RGB'), np.array(im.split()[-1])
    return im.convert('RGB'), None


def auto_box(rgb, alpha=None, thr=28):
    a = np.asarray(rgb).astype(np.int32)
    if alpha is not None and alpha.min() < 128:
        mask = alpha > 128
    else:
        h, w = a.shape[:2]; k = max(4, min(h, w) // 40)
        corners = np.concatenate([a[:k, :k].reshape(-1, 3), a[:k, -k:].reshape(-1, 3), a[-k:, :k].reshape(-1, 3), a[-k:, -k:].reshape(-1, 3)])
        bg = np.median(corners, axis=0)
        mask = np.abs(a - bg).sum(axis=2) > thr * 3
    # tek tuk gurultuyu at: satir / sutun basina en az %0,4 dolu olsun
    cols = np.where(mask.sum(axis=0) > max(2, mask.shape[0] * 0.004))[0]
    rows = np.where(mask.sum(axis=1) > max(2, mask.shape[1] * 0.004))[0]
    if len(cols) == 0 or len(rows) == 0: raise SystemExit('Nesne fondan ayrilamadi; --kutu ver.')
    return int(cols[0]), int(rows[0]), int(cols[-1]) + 1, int(rows[-1]) + 1


def get_box(args, rgb, alpha):
    if args.kutu: return tuple(args.kutu)
    b = auto_box(rgb, alpha)
    print('kutu (otomatik):', *b)
    return b


def cmd_kutu(args):
    rgb, alpha = load(args.foto); b = get_box(args, rgb, alpha)
    d = ImageDraw.Draw(rgb); d.rectangle(b, outline=(255, 0, 0), width=max(2, rgb.width // 500))
    out = args.o or os.path.splitext(args.foto)[0] + '_kutu.png'
    rgb.save(out); print('boyut', rgb.size, '->', out)


def cmd_dondur(args):
    rgb, alpha = load(args.foto)
    rgb.rotate(args.aci, expand=True, resample=Image.BICUBIC, fillcolor=(255, 255, 255)).save(args.o); print(args.o)


def normalized(args, rgb, alpha, ppmm):
    """Fotografi kutuya kirpar, on ucu sola alir, ppmm olcegine getirir. Doner: goruntu (kenar payli), (ox, oy) = kutunun sol ust kosesi."""
    x0, y0, x1, y1 = get_box(args, rgb, alpha)
    f = ppmm * args.boy / float(x1 - x0)
    pad = int(round(12 * ppmm))
    im = rgb.resize((int(round(rgb.width * f)), int(round(rgb.height * f))), Image.LANCZOS)
    bx0, by0, bx1, by1 = [int(round(v * f)) for v in (x0, y0, x1, y1)]
    canvas = Image.new('RGB', (bx1 - bx0 + 2 * pad, by1 - by0 + 2 * pad), (255, 255, 255))
    canvas.paste(im, (pad - bx0, pad - by0))
    if args.uc == 'sag': canvas = canvas.transpose(Image.FLIP_LEFT_RIGHT)
    return canvas, pad


def cmd_izgara(args):
    rgb, alpha = load(args.foto)
    ppmm = args.ppmm or min(10.0, 1900.0 / args.boy)
    im, pad = normalized(args, rgb, alpha, ppmm)
    Hb = im.height - 2 * pad                                   # kutu yuksekligi (px)
    zh = Hb / ppmm                                             # kutu yuksekligi (mm)
    z0 = args.z0
    Y = lambda y: pad + y * ppmm
    Z = lambda z: pad + Hb - (z - z0) * ppmm
    if args.kes:
        ya, yb, za, zb = args.kes
        k = args.ppmm_kes or min(24.0, 1900.0 / max(yb - ya, 1))
        box = (int(Y(ya)), int(Z(zb)), int(Y(yb)), int(Z(za)))
        sub = im.crop(box).resize((int((yb - ya) * k), int((zb - za) * k)), Image.LANCZOS)
        im = Image.new('RGB', (sub.width + 80, sub.height + 60), (255, 255, 255)); im.paste(sub, (70, 10))
        ppmm = k
        Y = lambda y: 70 + (y - ya) * k
        Z = lambda z: 10 + sub.height - (z - za) * k
        yr = (ya, yb); zr = (za, zb)
    else:
        yr = (-10, args.boy + 10); zr = (z0 - 10, z0 + zh + 10)
    d = ImageDraw.Draw(im, 'RGBA')
    step = 10 if ppmm < 6 else (5 if ppmm < 14 else 2)
    major = 50 if step == 10 else (10 if step == 5 else 10)
    f1 = font(15, True)
    v = int(yr[0] // step * step)
    while v <= yr[1]:
        big = (v % major == 0)
        d.line([Y(v), 0, Y(v), im.height], fill=(0, 120, 255, 170 if big else 70), width=2 if big else 1)
        if big or step <= 5 and v % (step * 2) == 0: d.text((Y(v) + 3, 2), 'y%d' % v, font=f1, fill=(0, 60, 200, 255))
        v += step
    v = int(zr[0] // step * step)
    while v <= zr[1]:
        big = (v % major == 0)
        d.line([0, Z(v), im.width, Z(v)], fill=(255, 40, 40, 170 if big else 70), width=2 if big else 1)
        if big or step <= 5 and v % (step * 2) == 0: d.text((3, Z(v) - 17), 'z%d' % v, font=f1, fill=(200, 0, 0, 255))
        v += step
    im.save(args.o)
    print('izgara: %.2f px/mm, adim %d mm, kutu yuksekligi %.1f mm (z %.1f .. %.1f) -> %s' % (ppmm, step, zh, z0, z0 + zh, args.o))


def cmd_karsilastir(args):
    rgb, alpha = load(args.foto)
    meta = json.load(open(os.path.join(args.klasor, 'meta.json'), encoding='utf-8'))[args.ad]
    side = 'left' if args.uc == 'sol' else 'right'
    k = meta[side]
    ren = Image.open(os.path.join(args.klasor, '%s_%s.png' % (args.ad, 'sol' if side == 'left' else 'sag'))).convert('RGB')
    rena = Image.open(os.path.join(args.klasor, '%s_%s_a.png' % (args.ad, 'sol' if side == 'left' else 'sag'))).convert('RGBA')
    Wd, Hd = ren.size; c = k['c']; rx = k['right']; up = k['up']; sc = k['scale']
    ppmm = Wd / (sc * 1000.0)

    def px(p):
        v = [p[i] - c[i] for i in range(3)]
        return (Wd / 2 + sum(v[i] * rx[i] for i in range(3)) / sc * Wd, Hd / 2 - sum(v[i] * up[i] for i in range(3)) / sc * Wd)
    lo, hi = meta['lo'], meta['hi']
    mx, _ = px((0, lo[1], 0)); rxp, _ = px((0, hi[1], 0)); _, top = px((0, 0, hi[2]))
    x0, y0, x1, y1 = get_box(args, rgb, alpha)
    boy = args.boy or meta['len'] * 1000.0
    f = ppmm * boy / float(x1 - x0)
    ph = rgb.resize((int(round(rgb.width * f)), int(round(rgb.height * f))), Image.LANCZOS)
    # on uc: kutunun on tarafindaki kenari -> modelin on ucu;  kutunun ustu -> modelin ustu
    bx_m = (x0 if args.uc == 'sol' else x1) * f; by_t = y0 * f
    sgn = -1.0 if args.uc == 'sol' else 1.0
    ox = mx - bx_m - sgn * args.dy * ppmm
    oy = top - by_t - args.dz * ppmm
    placed = Image.new('RGB', (Wd, Hd), (255, 255, 255)); placed.paste(ph, (int(round(ox)), int(round(oy))))
    a = rena.split()[-1].point(lambda v: 255 if v > 100 else 0)
    edge = ImageChops.difference(a.filter(ImageFilter.MaxFilter(5)), a.filter(ImageFilter.MinFilter(5)))
    g = ren.convert('L').filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 26 else 0)
    inner = ImageChops.multiply(g, a.filter(ImageFilter.MinFilter(9)))
    A = placed.copy()
    A.paste(Image.new('RGB', (Wd, Hd), (255, 215, 0)), mask=inner)
    A.paste(Image.new('RGB', (Wd, Hd), (255, 0, 0)), mask=edge)
    Bm = Image.blend(placed, ren, 0.5)
    out = Image.new('RGB', (Wd, Hd * 2 + 8), (30, 30, 30)); out.paste(A, (0, 0)); out.paste(Bm, (0, Hd + 8))
    d = ImageDraw.Draw(out)
    d.text((10, 6), 'fotograf + model cizgisi (kirmizi dis, sari ic)   olcek %.2f px/mm' % ppmm, font=font(22, True), fill=(200, 0, 0))
    d.text((10, Hd + 14), '%50 karisim', font=font(22, True), fill=(200, 0, 0))
    out.save(args.o)
    print('karsilastir: fotograf kutusu %d px = %.1f mm; model boyu %.1f mm -> %s' % (x1 - x0, boy, meta['len'] * 1000.0, args.o))


def main():
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('kutu'); p.add_argument('foto'); p.add_argument('--kutu', type=int, nargs=4); p.add_argument('-o')
    p = sp.add_parser('dondur'); p.add_argument('foto'); p.add_argument('--aci', type=float, required=True); p.add_argument('-o', required=True)
    p = sp.add_parser('izgara'); p.add_argument('foto'); p.add_argument('--uc', choices=('sol', 'sag'), required=True)
    p.add_argument('--boy', type=float, required=True); p.add_argument('--kutu', type=int, nargs=4); p.add_argument('--z0', type=float, default=0.0)
    p.add_argument('--kes', type=float, nargs=4); p.add_argument('--ppmm', type=float); p.add_argument('--ppmm_kes', type=float); p.add_argument('-o', required=True)
    p = sp.add_parser('karsilastir'); p.add_argument('foto'); p.add_argument('klasor'); p.add_argument('ad')
    p.add_argument('--uc', choices=('sol', 'sag'), required=True); p.add_argument('--kutu', type=int, nargs=4); p.add_argument('--boy', type=float)
    p.add_argument('--dy', type=float, default=0.0); p.add_argument('--dz', type=float, default=0.0); p.add_argument('-o', required=True)
    args = ap.parse_args()
    {'kutu': cmd_kutu, 'dondur': cmd_dondur, 'izgara': cmd_izgara, 'karsilastir': cmd_karsilastir}[args.cmd](args)


if __name__ == '__main__':
    main()
