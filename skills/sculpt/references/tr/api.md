# Bir örneğin istediği çağrılar

Modül adı başlıkta; hepsi `scripts/` içinde. `h` = `Heykel`, `PN` = `h.yol`'dan gelen fırça izi, `r` = yarıçap. Temel çağırma: `from heykel import *; from sahne import *`.

## heykel.py

| Çağrı | Anlamı |
|---|---|
| `Heykel(obj, sim=True)` | sculpt sarmalayıcısı, X simetrili; `h.v` noktalar, `h.n` normaller |
| `h.yol(K, yon=None, adim=.02)` | `K` noktalarından geçen yüzey izi; `yon` = ışın yönü |
| `h.cek(c, delta, r)` | çekme (Grab) |
| `h.uzat(yol, r0, r1, vox)` | Snake Hook: uzuv uzatır, remesh eder |
| `h.kil(PN, r, h, sert=.3, bas=None)` | Clay Strips; `h`<0 oyar |
| `h.ciz(PN, r, h, bas=None)` | Draw: yuvarlak sırt ya da oyuk |
| `h.sisir(PN, r, h, tur=6, bas=None)` | Inflate |
| `h.yumusat(c, r, tur=5, guc=.5, PN=None, w=None)` | küre (`c`,`r`), iz (`PN`,`r`) ya da ağırlık `w` yumuşatır |
| `h.cizgi(PN, r, der, sik=.35, bas=None)` | Crease; `der`<0 sırt yapar |
| `h.kivrim(PN, r, der, sik=.35, bas=None), h.keskin(PN, r, der, bas=None), h.kis(PN, r, guc=.25, tur=4)` | yumuşak kıvrım, keskin yarık, sıkıştırma |
| `h.kazi(PN, r, guc=.8, tur=3, kip='kazi'), h.sirt(PN, r, aci=35)` | kazıma / doldurma / düzleme; iki düzlemli sırt |
| `h.kes_duz(nokta, normal, vox), h.kes(cokgen, yon, vox, derinlik=20, ekle=False)` | düzlem ya da çokgenle kesme |
| `h.kilitle(PN, r, sert=.6, guc=1), h.ters(), h.ac(), h.maske(izler, r)` | koru, ters çevir, kaldır; yalnız ağırlık |
| `h.ortustur(parcalar, kalinlik, geri=(0,1,0), us=1.3)` | üst üste pul; nokta başına yükseklik verir |
| `h.ekle(parcalar, vox), h.remesh(vox), h.takim(PN)` | parça kaynat, voxel remesh, noktada yerel takım |
| `egri(K, n)` | `K`'den geçen Catmull-Rom eğrisinde eşit aralıklı `n` nokta |
| `yumusak(t), plato(t, sert=.5), sivri(t)` | 1→0 düşüş eğrileri |

## sahne.py: şekil ve malzeme

| Çağrı | Anlamı |
|---|---|
| `temiz()` | boş sahne |
| `nesne(ad, V, F)` | nokta ve yüzlerden ağ nesnesi |
| `kesit_govde(ad, G, n=90, m=72)` | Y boyunca kapalı gövde; `G` satırı (y, z merkez, yarı boy, yarı en); nesne ve `R` verir |
| `kure(ad, merkez, olcu, n=48)` | küre ya da elipsoit |
| `uzuv(ad, K, r, taban=None, n=40, m=72)` | `K` boyunca `r` yarıçaplı yuvarlak uzuv |
| `yassi(ad, A, B, C, E, bombe=0, t0=.12, t1=.075, n=40)` | yassı parça; kök `A`-`B`, uç `C`-`E`; nesne, `P(u,v)`, yön, normal verir |
| `aynala(o), birlestir(L, ad)` | ayna kopyası; birleştirme (sonuncu ana parça) |
| `koordinat(o, f), kopya(h, ad), puruzsuz(o)` | koordinat değiştirme, aşama kopyası, yumuşak gölge |
| `malzeme(ad, renk, puruz=.35, nitelik=None), boya(o, C, puruz=.33)` | malzeme; nokta rengini `Renk` niteliğine yazar |
| `goz(konum, R, bak, iris=.7, kabarik=.06, parilti=True, cift=True, renk=None, dikey=False)` | ayrı göz nesneleri; liste verir |
| `kapaklar(merkez, R, N, ust=.54, alt=-.63, kalin=1)` | üst ve alt kapak boruları |
| `boru(v, Q, rad, sim=True), ss(x, a, b), mix(c, d, w)` | boya yardımcıları: eğriye uzaklık, yumuşak geçiş, karışım |

## sahne.py: görüntü ve denetim

| Çağrı | Anlamı |
|---|---|
| `Goruntu(klasor, en=720, boy=560)` | görüntü tablosu alıcı |
| `g.cek(ad, nesneler, acilar, renkli=False, kolon=2)` | tek tablo `ad.png`; açı (ad, yön[, hedef, `kat`]); `kat`<1 yaklaştırır |
| `UCCEYREK, YAN, ON, ARKA, UST` | hazır bakış yönleri |
| `denetim(o)` | nokta, parça, açık kenar, sıfır yüz yazar ve döndürür |

Bu `Goruntu`, blendwright:retopology'nin `goruntu.py`'sindeki değildir (kurucusu başka, yöntemleri `tel` ve `kiyas`).

## İnsan parçası modülleri

| Çağrı | Anlamı |
|---|---|
| `kafa_yuz.yuz_kur(tip='erkek', ...)` | bütün kafa; `h,N` verir; bkz. `references/tr/kafa.md` |
| `erkek_yuz.erkek_yuz(govde={}, goz={}, asim=1.)` | erkek yüzü; `o,N,c` verir |
| `goz_cevresi.goz_kur(h, tip='sade', iris=None, boyali=True, yer={})` | insan gözü; `S,N` verir |
| `agiz.agiz_kur(h, tip='sade'), agiz.dudak_boya(h, D)` | ağız, dudak boyası |
| `kulak.kulak_kur(h, tip='sade'), burun.burun_kur(h, tip='sade', vox=None)` | kulak, burun |
| `sac.Kafa(o), sac.sac_kur(Y, 'kisa'), sac.kas_kur(Y, 'dogal'), sac.sakal_kur(Y, 'tam')` | saç, kaş, sakal; her biri liste verir |
| `vucut.vucut_kur(tip='sade', m=4, asama=3, ad=None)` | kafasız ve elsiz vücut; `h` verir |
| `el.el_kur(tip='sade', poz='rahat'), el.el_boya(h), el.sol_el(h)` | sağ el, boya, sola çevirme |

## arac.py

| Çağrı | Anlamı |
|---|---|
| `cokgen_alan(C, yon), bant_alan(K, en), ada(h), yalniz(h, x)` | bölge ya da parça seçme |
| `kabuk(h, A), panel(h, A, t, pah, merkez), oluk(h, A, en, der, merkez)` | kabuk, plaka, oluk; bkz. `references/tr/arac.md` |
| `yasla(h, nokta, normal), dolgu(h, x), belirgin(h), ayir(h), geri(h, K), cek_bagli(h, c, delta, r)` | yaslama, doldurma, güçlendirme, ayrıntı saklama, tek uzvu çekme |
