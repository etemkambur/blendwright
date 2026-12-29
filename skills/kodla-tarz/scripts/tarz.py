"""tarz.py: 128 tarzlık arşivi okur, resmi arşivle karşılaştırır. Arşive hiçbir şey yazmaz.
  python -B tarz.py bul <kelime...> [--aile N] [--hepsi]   ad ya da tarifle tarz ara
  python -B tarz.py aile [N]                               aileler ya da bir ailenin tarzları
  python -B tarz.py ozet <no> [--kisa | --2b | --3b]       yapmak için gerekenler (2B ya da Blender adımlarıyla)
  python -B tarz.py kiyas <no> <no> [...]                  ayarlar ve olmazsa olmazlar yan yana
  python -B tarz.py yan <resim> <no> [no...] [--kit]       resim + arşiv görselleri tek görselde (<resim>_yan.jpg)
  python -B tarz.py olc <resim> <no>                       doygunluk, parlaklık, kontrast, ana renkler
Her komuta --en eklenirse çıktı İngilizce olur (kısa kart data/en.json dosyasından; tam kart kart.md yalnız Türkçe).
Arşiv görselleri telif yüzünden dağıtılmaz; kaynak bağlantıları data/tarzlar/NNN-*/kaynaklar.csv içindedir.
Arşivin yeri değiştiyse TARZ_KOK ortam değişkenini ver."""
import sys, os, re, csv, json, math, pathlib
sys.dont_write_bytecode = True
for _c in (sys.stdout, sys.stderr): _c.reconfigure(encoding='utf-8')  # type: ignore
KOK = pathlib.Path(os.environ.get('TARZ_KOK', pathlib.Path(__file__).resolve().parents[1] / 'data'))
BURA = pathlib.Path(__file__).resolve().parent.parent
RESIM = ('.png', '.jpg', '.jpeg', '.webp')
AYAR = [('kafa_boy', 'boy, kaç baş', 'height, in heads'), ('goz_yuz', 'göz eni / yüz eni', 'eye width / face width'),
        ('el_yuz', 'el / yüz', 'hand / face'), ('koselilik', 'köşelilik 0-1 (göz kararı)', 'angularity 0-1 (by eye)'),
        ('ayrinti', 'ayrıntı 0-1 (göz kararı)', 'detail 0-1 (by eye)'), ('golge_ton', 'gölge basamağı (0 = kesintisiz)', 'shadow steps (0 = smooth)'),
        ('golge_yumusak', 'gölge yumuşaklığı 0-1 (göz kararı)', 'shadow softness 0-1 (by eye)'), ('golge_hex', 'gölge rengi', 'shadow colour'),
        ('kontur', 'dış çizgi var mı', 'has outline (1 = yes)'), ('kontur_yuzde', 'çizgi kalınlığı, tam figür boyunun yüzdesi', 'line width, % of full figure height'),
        ('kontur_hex', 'çizgi rengi', 'line colour'), ('kontur_degisken', 'çizgi kalınlığı değişken mi', 'variable line width (1 = yes)'),
        ('doygunluk', 'doygunluk 0-100', 'saturation 0-100'), ('parlaklik', 'parlaklık 0-100', 'brightness 0-100'),
        ('kontrast', 'kontrast 0-100', 'contrast 0-100'), ('doku', 'doku 0-1 (göz kararı)', 'texture 0-1 (by eye)'),
        ('kenar_isigi', 'kenar ışığı 0-1 (göz kararı)', 'rim light 0-1 (by eye)')]
KULLANIM = """tarz.py: reads the 128-style archive and compares a picture with it. Writes nothing into the archive.
  python -B tarz.py bul|search <word...> [--aile N] [--hepsi]  find a style by name, description or game (--aile: family, --hepsi: all)
  python -B tarz.py aile [N]                               families, or the styles of one family
  python -B tarz.py ozet <no> [--kisa | --2b | --3b]       summary of one style (--kisa: short)
  python -B tarz.py kiyas <no> <no> [...]                  compare settings and must-haves
  python -B tarz.py yan <image> <no> [no...] [--kit]       image next to archive images (<image>_yan.jpg)
  python -B tarz.py olc <image> <no>                       saturation, brightness, contrast, main colours
Add --en to any command for English. If the archive is elsewhere, set the TARZ_KOK environment variable."""
SONUC = {'tuttu': 'worked', 'iyi': 'good', 'zayıf': 'weak', 'tarz tuttu, benzerlik zayıf': 'style worked, likeness weak', 'tarz yarım kaldı': 'style half done',
         'tarz tuttu, yüzü tarz gizliyor': 'style worked but hides the face', 'yüz sıradan çizgi filme döndü': 'face turned into a plain cartoon'}
EN = False
_EJ = {}


def T(tr, en): return en if EN else tr


def ej():
    """en.json: İngilizce kısa kartlar"""
    if not _EJ:
        p = KOK / 'en.json'
        _EJ.update({int(k): v for k, v in json.loads(oku(p if p.exists() else BURA / 'data' / 'en.json')).items()})
    return _EJ


def dur(m): sys.exit(T('HATA: ', 'ERROR: ') + m)


def duz(s): return s.translate(str.maketrans('çğıöşüâîûÇĞİIÖŞÜ', 'cgiosuaiucgiiosu')).lower()


def oku(p):
    if not p.exists(): dur(T(f'{p} yok. Skill klasörü eksik kopyalanmış olabilir; arşiv başka yerdeyse TARZ_KOK ver.', f'{p} not found. The skill folder may be incomplete; if the archive is elsewhere set TARZ_KOK.'))
    return p.read_text(encoding='utf-8-sig')


def tablo(p, ayrac): return {int(r['no']): r for r in csv.DictReader(oku(p).splitlines(), delimiter=ayrac)}


def indeks(): return tablo(KOK / 'INDEX.csv', ',')


def deneme(): return tablo(BURA / 'references' / 'deneme.csv', ';')


def klasor(no):
    g = sorted((KOK / 'tarzlar').glob(f'{no:03d}-*'))
    if not g: dur(T(f'{no} numaralı tarz yok (1-{max(indeks())}).', f'there is no style {no} (1-{max(indeks())}).'))
    return g[0]


def temiz(s): return re.sub(r'\s*\[(yorum|ölçüldü|kaynakta yazıyor)[^\]]*\]', '', s).strip()


def kisalt(s): return re.sub(r'\[kaynakta yazıyor[^\]]*\]', '[kaynaktan]', s).strip()


def kart(no): return oku(klasor(no) / 'kart.md')


def bolum(k, ad):
    m = re.search(r'^## ' + re.escape(ad) + r'[^\n]*\n(.*?)(?=^## |\Z)', k, re.M | re.S)
    return kisalt(m[1]) if m else T('(sayfada yok)', '(not in the card)')


def satir(k, ad):
    m = re.search(r'^- ' + ad + r':\s*(.+)$', k, re.M)
    return temiz(m[1]) if m else ''


def aileler():
    s = {}
    for m in re.finditer(r'^## (\d+)\. (.+?) \(\d+ tarz\)(.*?)(?=^## |\Z)', oku(KOK / 'AILELER.md'), re.M | re.S):
        ic = re.search(r'İçindeki tarzlar:\*\*(.+)', m[3])
        # parantez içindeki sayılar (16. yüzyıl, 2B) tarz numarası sanılmasın
        s[int(m[1])] = (m[2], [int(x) for x in re.findall(r'(?:^|,)\s*(\d+) \(', ic[1])] if ic else [])
    return s


def ad(no, ix): return ej()[no]['name'] if EN else ix[no]['ad']


def puan(no, d):
    r = d.get(no)
    if not r: return T('[deneme yok]', '[not tested]')
    return f"[portrait test: {SONUC.get(r['sonuc'], r['sonuc'])}]" if EN else f"[deneme: {r['sonuc']}]"


def maddeler(baslik, l): print(f'\n## {baslik}\n' + '\n'.join(f'{i}. {x}' for i, x in enumerate(l, 1)))


def aile_no(n):
    al = aileler()
    if n not in al: dur(T('aile 1-12 arasında', 'family must be 1-12'))
    return (ej()[al[n][1][0]]['family'] if EN else al[n][0]), al[n][1]


def bul(a):
    hepsi = '--hepsi' in a; a = [x for x in a if x != '--hepsi']; sec = None
    if '--aile' in a:
        i = a.index('--aile'); sec = aile_no(int(a[i + 1]))[1]; a = a[:i] + a[i + 2:]
    if not a: dur(T('aranacak kelime ver', 'give a word to search for'))
    # arşiv Türkçe ekli: kısa kök de tutsun (afişleri -> afişl)
    kel = [duz(x) for y in a for x in y.split() if len(x) > 1]; kel = [w if len(w) < 6 else w[:max(5, len(w) - 3)] for w in kel]
    tam = [duz(x) for y in a for x in y.split() if len(x) > 1]
    ix = indeks(); d = deneme(); s = []; t = {}
    for no in ix:
        k = kart(no); e = ej()[no]; isim = duz(' '.join([ix[no]['ad'], ix[no]['ingilizce_ad'], e['name'], *e['alias']]))
        cum = duz(satir(k, 'Tek cümlede tarz') + ' ' + e['line'])
        t[no] = (isim, cum, duz(k + ' '.join([e['name'], *e['alias'], e['line'], *e['must'], *e['breakers']])), e['line'] if EN else satir(k, 'Tek cümlede tarz'))
    # her sayfada geçen kelime (çizgi, renk) az, nadir kelime (oyun adı) çok sayılsın
    nadir = {w: math.log(1 + len(t) / (1 + sum(w in v[2] for v in t.values()))) for w in kel}
    for no in (sec or ix):
        isim, cum, govde, c = t[no]
        q = [(12 * (w in isim) + 8 * bool(re.search(rf'\b({re.escape(w)}|{re.escape(u)})\b', isim)) + 5 * (w in cum) + min(4, govde.count(w))) * nadir[w] for w, u in zip(kel, tam)]
        tut = sum(x > 0 for x in q)
        if tut: s.append((tut, sum(q) * (tut / len(kel)) ** 2, no, c))
    s.sort(key=lambda x: (-x[1], x[2]))
    if not s: print(T('Sonuç yok. Tarif kelimesi (çizgi, piksel, kil, gölge) ya da `aile` dene.', 'No result. Search by look (line, pixel, clay, shadow), artist or game, not by subject; or list the families with `aile`. For a game mood such as cozy or horror read references/oyun.md.')); return
    for tut, p, no, c in s[:None if hepsi else 8]: print(f"{no:3d} {ad(no, ix)} {puan(no, d)} ({tut}/{len(kel)} {T('kelime', 'words')})\n    {c[:230]}")
    if len(s) > 8 and not hepsi: print(T(f'... {len(s) - 8} sonuç daha (--hepsi)', f'... {len(s) - 8} more results (--hepsi)'))


def aile(a):
    ix = indeks(); d = deneme()
    if not a:
        for n in aileler(): t, l = aile_no(n); print(f'{n:2d} {t}: ' + ', '.join(str(x) for x in l))
        return
    t, l = aile_no(int(a[0]))
    print(t)
    for no in l: print(f'{no:3d} {ad(no, ix)} {puan(no, d)}')


def gorseller(no, alt='gorseller'):
    g = klasor(no) / alt
    return sorted(p for p in g.iterdir() if p.suffix.lower() in RESIM) if g.is_dir() else []


def kaynaklar(no, alt='gorseller'):
    """görsel klasörde yoksa: nereden bakılacağını yaz"""
    p = klasor(no) / 'kaynaklar.csv'
    print(T(f'{no}: arşiv görselleri telif yüzünden dağıtılmaz. Kaynaklar ({p}):', f'{no}: archive images are not shipped (copyright). Sources ({p}):'))
    for r in csv.DictReader(oku(p).splitlines()):
        if not r['dosya'].startswith(alt + '/'): continue
        kim = ', '.join(T(x, 'unknown' if x == 'bilinmiyor' else x) for x in (r['sanatci_veya_studyo'], r['yil']) if x)
        print(f"  {r['dosya']}: {r['eser']} ({kim}) " + ' '.join(x for x in (r['sayfa_adresi'], r['gorsel_adresi']) if x))
    print(T(f'  Görselleri {klasor(no) / alt} klasörüne koyarsan `yan` ve `ozet` onları kullanır.', f'  If you put the images into {klasor(no) / alt}, `yan` and `ozet` use them.'))


def ayarlar(r):
    bos = []
    print('\n## ' + T('Ayarlar', 'Settings'))
    for s, tr, en in AYAR:
        v = (r.get(s) or '').strip()
        if v: print(f'- {T(tr, en)}: {v}')
        else: bos.append(T(tr, en))
    if bos: print(T('- ÖLÇÜLMEDİ, uydurma: ', '- NOT MEASURED, do not invent: ') + '; '.join(bos))


def ozet(a):
    mod = [x for x in a if x.startswith('--')]; no = int([x for x in a if not x.startswith('--')][0]); k = kart(no); d = deneme(); r = tablo(KOK / 'AYARLAR.csv', ';').get(no, {})
    if EN:
        e = ej()[no]; print(f"# {no} {e['name']} ({e['family']})\n{e['line']}")
        maddeler('3 must-haves', e['must']); maddeler('3 things that break it', e['breakers'])
        if '--kisa' in mod: return
        ayarlar(r)
        def en_bolum(b): return kisalt(bolum(k, b)).replace('[ölçüldü]', '[measured]').replace('[yorum]', '[opinion]').replace('[kaynaktan]', '[from a source]')
        s = [('Colour', 'Renk')] + ([('Form', 'Form'), ('Shadow and light', 'Gölge ve ışık'), ('Surface', 'Yüzey'), ('Line', 'Çizgi')] if '--2b' in mod or '--3b' in mod else [])
        s += [('2D steps', "2B'de kodla yapmak için")] * ('--2b' in mod) + [('Blender steps', "Blender'da 3B yapmak için")] * ('--3b' in mod) + [('Missing or uncertain', 'Eksik ya da emin olunmayan')]
        print('\n(The sections below are quoted from the full card, whose text is Turkish. Follow them, and translate what you tell the user.)')
        for en, tr in s: print(f'\n## {en}\n' + en_bolum(tr))
        if not mod: print('\n(Add --2b or --3b for the build steps.)')
        print(f"\n## Look\nFull card: {klasor(no) / 'kart.md'}")
        g = gorseller(no) + gorseller(no, 'kit'); [print(f'Image: {p}') for p in g]
        if not g: print(f"Images are not shipped (copyright). Source links: {klasor(no) / 'kaynaklar.csv'}")
        return
    print(f"# {no} {ad(no, indeks())}\n{satir(k, 'Tek cümlede tarz')}\nYakını: {satir(k, 'En yakın benzeri ve ondan farkı')}")
    print('\n## Olmazsa olmaz 3\n' + bolum(k, 'Olmazsa olmaz 3 özellik') + '\n\n## Bozan 3 hata\n' + bolum(k, 'Bozan 3 hata'))
    q = d.get(no)
    if '--kisa' in mod:
        if q: print(f"\nPortre denemesi: {q['sonuc']}. Zayıf kalan: {q['zayif'] or 'yazılmadı'}.")
        return
    ayarlar(r)
    print('\n## Renk\n' + bolum(k, 'Renk'))
    if '--2b' in mod or '--3b' in mod:
        for b in ('Form', 'Gölge ve ışık', 'Yüzey'): print(f'\n## {b}\n' + bolum(k, b))
    if mod or (r.get('kontur') or '').strip() == '1': print('\n## Çizgi (yüzdenin ölçüldüğü figüre bak; boy oranı başka figürden olabilir)\n' + bolum(k, 'Çizgi'))
    if '--2b' in mod: print("\n## 2B adımlar\n" + bolum(k, "2B'de kodla yapmak için"))
    if '--3b' in mod: print("\n## Blender adımları\n" + bolum(k, "Blender'da 3B yapmak için"))
    if not mod: print('\n(Yapım adımları için --2b ya da --3b ekle.)')
    print('\n## Eksik ya da belirsiz\n' + bolum(k, 'Eksik ya da emin olunmayan'))
    if q: print(f"\n## Portre denemesi\nSonuç: {q['sonuc']}, çizenin puanı {q['puan'] or 'yok'}. Zayıf kalan: {q['zayif'] or 'yazılmadı'}.")
    print(f'\n## Bak\nSayfanın tamamı: {klasor(no) / "kart.md"}'); [print(f'Görsel: {p}') for p in gorseller(no)]; e = gorseller(no, 'kit')
    if e: print(f'Ek görseller ({e[0].parent}): ' + ', '.join(p.name for p in e))
    if not gorseller(no): print(f"Görseller telif yüzünden dağıtılmaz. Kaynak bağlantıları: {klasor(no) / 'kaynaklar.csv'}")


def kiyas(a):
    n = [int(x) for x in a]; r = tablo(KOK / 'AYARLAR.csv', ';'); ix = indeks()
    if len(n) < 2: dur(T('en az iki numara ver', 'give at least two numbers'))
    print(T('| Ayar | ', '| Setting | ') + ' | '.join(f'{x} {ad(x, ix)}' for x in n) + ' |\n|---' * 1 + '|---' * len(n) + '|')
    for s, tr, en in AYAR: print(f'| {T(tr, en)} | ' + ' | '.join((r.get(x, {}).get(s) or '?').strip() for x in n) + ' |')
    print(T('(? = ölçülmedi)', '(? = not measured)'))
    for x in n:
        if EN: maddeler(f'{x} must-haves', ej()[x]['must']); maddeler(f'{x} things that break it', ej()[x]['breakers']); continue
        k = kart(x); print(f'\n## {x} olmazsa olmaz\n' + bolum(k, 'Olmazsa olmaz 3 özellik') + f'\n\n### {x} gölge ve ışık\n' + bolum(k, 'Gölge ve ışık'))


def yan(a):
    from PIL import Image
    kit = '--kit' in a; a = [x for x in a if x != '--kit']; alt = 'kit' if kit else 'gorseller'
    if len(a) < 2: dur(T('resim ve en az bir numara ver', 'give an image and at least one number'))
    im = Image.open(a[0]).convert('RGB'); H = 1000; im.thumbnail((900, H)); sut = []
    for x in a[1:]:
        g = gorseller(int(x), alt)[:8 if kit else 4]
        if not g: kaynaklar(int(x), alt)
        for p in g: q = Image.open(p); q = q.convert('RGBA'); z = Image.new('RGBA', q.size, (128, 128, 128, 255)); z.alpha_composite(q); z = z.convert('RGB'); z.thumbnail((420, H // 2 - 5)); sut.append(z)
    if not sut: print(T('Yan yana görsel üretilmedi.', 'No side-by-side picture was made.')); return
    n = (len(sut) + 1) // 2; t = Image.new('RGB', (im.width + 10 + n * 430, H), (40, 40, 40)); t.paste(im, (0, 0))
    for i, z in enumerate(sut): t.paste(z, (im.width + 10 + i // 2 * 430, i % 2 * (H // 2 + 5)))
    o = pathlib.Path(a[0]); o = o.with_name(o.stem + '_yan.jpg'); t.save(o, quality=90); print(o)


def olc(a):
    import numpy as np
    from PIL import Image
    im = Image.open(a[0]).convert('RGBA'); im.thumbnail((800, 800)); x = np.asarray(im, np.float32); m = x[..., 3] > 128; c = x[..., :3][m] / 255
    v = c.max(1); s = np.where(v > 0, (v - c.min(1)) / np.maximum(v, 1e-6), 0); r = tablo(KOK / 'AYARLAR.csv', ';')[int(a[1])]
    b = {'doygunluk': s.mean() * 100, 'parlaklik': v.mean() * 100, 'kontrast': (np.percentile(v, 95) - np.percentile(v, 5)) * 100}
    for k, d in b.items():
        h = (r.get(k) or '').strip(); f = '' if not h else T(f' | arşiv {float(h):.1f} | fark {d - float(h):+.1f}', f' | archive {float(h):.1f} | diff {d - float(h):+.1f}') + (T(' <- bak', ' <- check') if abs(d - float(h)) > 15 else '')
        print(f"{T(k, {'doygunluk': 'saturation', 'parlaklik': 'brightness', 'kontrast': 'contrast'}[k])}: {d:.1f}{f}")
    q = Image.fromarray((c[None] * 255).astype('uint8')).quantize(8, kmeans=2); p = q.getpalette() or []; n = c.shape[0]
    print(T('ana renkler: ', 'main colours: ') + ', '.join(f'#{p[3*i]:02X}{p[3*i+1]:02X}{p[3*i+2]:02X} ' + T(f'%{100*k/n:.0f}', f'{100*k/n:.0f}%') for k, i in sorted(q.getcolors() or [], reverse=True)))  # type: ignore
    print(T('Arşiv sayısı dört farklı sahnenin ortalamasıdır; boş zeminli resim soluk çıkar. Karar gözle verilir.', 'The archive number is the average of four different scenes; a picture with an empty background comes out pale. Judge by eye.'))


if __name__ == '__main__':
    K = {'bul': bul, 'search': bul, 'aile': aile, 'ozet': ozet, 'kiyas': kiyas, 'yan': yan, 'olc': olc}
    argv = [x for x in sys.argv[1:] if x != '--en']; EN = len(argv) < len(sys.argv) - 1
    yardim = T(__doc__, KULLANIM)
    if not argv or argv[0] not in K: print(yardim); sys.exit(0 if not argv else 2)
    try: K[argv[0]](argv[1:])
    except (IndexError, ValueError, KeyError, OSError) as h: dur(T(f'eksik ya da yanlış argüman ({h}). Kullanım:\n', f'missing or wrong argument ({h}). Usage:\n') + yardim)
