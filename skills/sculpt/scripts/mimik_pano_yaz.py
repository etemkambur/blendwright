"""pano_yaz.py <klasor> <ad> : satirlari tek panoda birlestirir, Turkce basliklari yazar (duz Python)"""
def _yazi_tipi(boy, kalin=False):
    from PIL import ImageFont
    for f in (('segoeuib.ttf', 'arialbd.ttf', 'Arial Bold.ttf', 'DejaVuSans-Bold.ttf') if kalin else ('segoeui.ttf', 'arial.ttf', 'Arial.ttf', 'DejaVuSans.ttf')):
        try: return ImageFont.truetype(f, boy)
        except OSError: pass
    return ImageFont.load_default(boy)
import sys, json, os; from PIL import Image, ImageDraw, ImageFont
k, ad = sys.argv[1:3]; L = json.load(open(os.path.join(k, '_%s.json' % ad), encoding='utf8')); R = [Image.open(os.path.join(k, '_%s_%d.png' % (ad, j))).convert('RGB') for j in range(len(L))]; w, h = R[0].size; kol = 4 if w <= 900 else 1; b = 44; sat = -(-len(R) // kol); P = Image.new('RGB', (w * kol + 10 * (kol - 1), (h + b) * sat), (28, 30, 33)); d = ImageDraw.Draw(P); f = _yazi_tipi(28)
for j, (r, y) in enumerate(zip(R, L)): x, z = (j % kol) * (w + 10), (j // kol) * (h + b); P.paste(r, (x, z + b)); d.text((x + 12, z + 4), y, font=f, fill=(240, 240, 240))
P.save(os.path.join(k, ad + '.png')); [os.remove(os.path.join(k, '_%s_%d.png' % (ad, j))) for j in range(len(L))]; os.remove(os.path.join(k, '_%s.json' % ad)); print(P.size)
