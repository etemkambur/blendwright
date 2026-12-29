# -*- coding: utf-8 -*-
"""Etiketli pano (sistem Python + Pillow): python pano.py cikti.png KOLON YUKSEKLIK "dosya.png|etiket" ... [--baslik "Yazi"] ; '-' bos hucre. Dik ve yatik kareyi ayni satira esit sayida koy, yoksa bosluk kalir."""
def _yazi_tipi(boy, kalin=False):
    from PIL import ImageFont
    for f in (('segoeuib.ttf', 'arialbd.ttf', 'Arial Bold.ttf', 'DejaVuSans-Bold.ttf') if kalin else ('segoeui.ttf', 'arial.ttf', 'Arial.ttf', 'DejaVuSans.ttf')):
        try: return ImageFont.truetype(f, boy)
        except OSError: pass
    return ImageFont.load_default(boy)
import sys
from PIL import Image, ImageDraw, ImageFont
def yazi(b, kalin=True): return _yazi_tipi(b, kalin)
def pano(cikti, kolon, h, ogeler, zemin=(24, 25, 28), bosluk=8, baslik=None):
    H = []
    for o in ogeler:
        if o == '-': H.append((None, '')); continue
        y, _, e = o.partition('|'); im = Image.open(y).convert('RGB'); H.append((im.resize((round(im.width * h / im.height), h), Image.LANCZOS), e))
    S = [H[i:i + kolon] for i in range(0, len(H), kolon)]; e_h = 34; gen = lambda s: sum((a.width if a else h) + bosluk for a, _ in s) + bosluk
    W = max(gen(s) for s in S); ust = 56 if baslik else bosluk; T = Image.new('RGB', (W, ust + len(S) * (h + e_h + bosluk)), zemin); d = ImageDraw.Draw(T); y = ust
    if baslik: d.text((14, 10), baslik, font=yazi(28), fill=(240, 240, 240))
    for s in S:
        x = bosluk
        for a, e in s:
            if a: T.paste(a, (x, y)); d.text((x + 4, y + h + 4), e, font=yazi(18), fill=(225, 225, 225))
            x += (a.width if a else h) + bosluk
        y += h + e_h + bosluk
    T.save(cikti); print('PANO', cikti, T.size)
if __name__ == '__main__':
    a = sys.argv[1:]; b = None
    if len(a) < 4: sys.exit('Kullanim / usage: python pano.py cikti.png KOLON YUKSEKLIK "resim.png|etiket" ... [--baslik "Yazi"]  (out.png COLUMNS HEIGHT "image.png|label" ... [--baslik "Title"])')
    if '--baslik' in a: i = a.index('--baslik'); b = a[i + 1]; del a[i:i + 2]
    pano(a[0], int(a[1]), int(a[2]), a[3:], baslik=b)
