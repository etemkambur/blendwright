# API sözlüğü

`a` bir `Agac`, `ob` nesne, `t` ağaçtır. Ayrıca: `ad` isim, `tip` tür, `yol` yol, `tohum` rastgele tohumu, `malzeme` malzeme. Hazır ağaçlar `SKILL.md` içinde listelidir.

## Ağaçlar · `gn.py` (sınıf `Agac`, burada `a`)

| Çağrı | Anlamı |
|---|---|
| `Agac(ad, girdi=(), cikti=(), arac=False)` | yeni ağaç. Girdi: panel adı (sonu `-` ise kapalı) ya da `(ad, tip, varsayılan, en az, en çok, alt tip, açıklama)`; `cikti`: ek çıkışlar `[(ad, tip)]`; `arac`: node tool |
| `a.bolum(ad)` | `with` bloğu: kendi Group Input düğümü olan çerçeve |
| `a[ad]` | grup girdisi |
| `a.n(tip, gir=None, **oz)` | herhangi bir düğüm; `tip` ön eksiz, `gir` girdiler, `oz` düğüm özellikleri. `d[...]` başka çıkışı seçer |
| `a.ver(d, k, v)` | `d` düğümünün `k` girdisine değer ya da bağ verir; geçersiz bağda durur |
| `a.bitir(geo, **cikti)` | çıkışı bağlar, denetler (`denetle`), yerleştirir; ağacı döndürür |
| `a.grup(agac, gir=None)` | başka bir ağacı grup düğümü olarak koyar |

## Alanlar ve matematik · `gn.py`

| Çağrı | Anlamı |
|---|---|
| `a.konum, a.sira, a.normal, a.zaman` | konum, sıra numarası, normal, sahne zamanı |
| `a.m(op, *g)` | Math düğümü |
| `a.v(op, x, y=None, sc=None)` | Vector Math düğümü |
| `a.kiyas(op, x, y)` | Compare; `<`, `>`, `<=`, `>=` ve `x.esit(y)` de olur |
| `a.xyz(x=0, y=0, z=0)` | Combine XYZ |
| `a.sec(koşul, doğru, yanlış=None, tip=None)` | Switch: koşul doğruysa ilki, yanlışsa ikincisi |
| `a.aralik(x, b, c, d=0, e=1, tip='LINEAR')` | Map Range: `b..c` aralığını `d..e` aralığına |
| `a.kar(f, x, y, tip=None)` | Mix |
| `a.en_az(*g), a.en_cok(*g)` | en küçük, en büyük |
| `a.rast(x, y, tohum=0, kimlik=None, tip='FLOAT')` | Random Value: en az, en çok, tohum, kimlik. `kimlik=0` verilmezse nokta başına ayrı sayı |
| `a.gurultu(yer=None, olcek=1, ayrinti=2, w=None)` | sıfır çevresinde Noise Texture: konum, ölçek, ayrıntı, 4B değeri |
| `x.x, x.y, x.z, x.boy, x.birim, x.nokta(y), x.capraz(y)` | vektör bileşenleri, boy, birim vektör, nokta çarpımı, çapraz çarpım |

## Geometri · `gn.py`

| Çağrı | Anlamı |
|---|---|
| `a.oku(ad, tip='FLOAT')` | adlı öznitelik okur |
| `a.yaz(geo, ad, deger, tip='FLOAT', alan='POINT', secim=None)` | adlı öznitelik yazar; `alan` domain demek |
| `a.uv(geo, deger, ad='UVMap')` | UV yazar (FLOAT2 + CORNER) |
| `a.renk(geo, r=0, g=0, b=0, al=1, ad='Col', alan='CORNER')` | renk özniteliği yazar |
| `a.yakala(geo, alan='POINT', **k)` | Capture Attribute; `k`: `ad=(tip, alan)`; `(geometri, değerler)` döndürür |
| `a.at(deger, idx, alan='POINT', tip=None)` | Field at Index |
| `a.nesne(ob, ornek=False), a.koleksiyon(c, ayri=True)` | Object Info, Collection Info (RELATIVE) |
| `a.birlestir(*g), a.ornekle(nokta, ornek, **k), a.gercek(g)` | Join Geometry, Instance on Points, Realize Instances |
| `a.malzeme(g, m, secim=None)` | Set Material |
| `a.yumusak(g, aci=None)` | yumuşak gölgeleme; `aci` (radyan) üstündeki kenar sert kalır |
| `a.kutu_uv(g, karo=1, ad='UVMap')` | kutu izdüşümü UV, `karo` = 1 UV kaç metre |
| `a.profil(P, kapali=True)` | sabit köşe listesinden kesit eğrisi |
| `a.uyari(kosul, yazi, g)` | `kosul` doğruysa modifier üzerinde `yazi` uyarısı; geometriyi döndürür |
| `a.tekrar(sayi, **ogeler), a.simulasyon(**ogeler)` | Repeat ve Simulation bölgesi; `z.bitir(...)` kapatır |

## Çalıştırma ve ölçme · `gn.py`

| Çağrı | Anlamı |
|---|---|
| `dil(d)` | `'en'`: sonra kurulan ağaçların adları, ipuçları, çerçeveleri ve uyarıları İngilizce (`gn_en.py`); varsayılan `'tr'` |
| `uret(t, ad, veri=None, **k)` | `t` ağacı modifier olan yeni nesne; anahtar = girdi adı, boşluk yerine `_` |
| `girdi(ob, **k)` | girdi ayarlar; sınır dışı sayı kırpılır; sayı girdisine yazı verilirse öznitelik adıdır |
| `girdiler(t)` | ağacın girdileri, ada göre |
| `olc(ob), uyarilar(ob), ucgen(me)` | sayılar ve uyarılar (sözlük), modifier uyarıları, üçgen sayısı |
| `pisir(ob, ad=None, en_cok=1_000_000, yuvalar=None, bagla=True)` | sonucu yeni ağ nesnesine pişirir; `en_cok` = üçgen sınırı, `yuvalar` = malzeme yuvaları, `bagla` = sahneye bağla |
| `egri(ad, P, tip='POLY', kapali=False, yaricap=None)` | noktalardan eğri nesnesi (`yaricap` kullanılmıyor) |
| `temiz(), kaydet(yol), denetle(t)` | boş sahne; .blend kaydet; ağacı denetle |

## Eğri yardımcıları · `egri.py`

| Çağrı | Anlamı |
|---|---|
| `bol(a, c, aralik)` | her eğriyi yaklaşık `aralik` uzunluğunda tam sayı parçaya böler |
| `supur(a, yol, kesit, karo, tur=None, olcek=1)` | kesiti yol boyunca süpürür, UV'li; `tur` U'yu tam tekrara yuvarlar |
| `kapak(a, yol, kesit, karo, olcek=1)` | iki uca düz kapak |
| `govde(a, yol, kesit, karo, tur=None, olcek=1)` | `supur` + `kapak`, tek kapalı kabuk; UV ölçeksiz kesitten hesaplanır |
| `zemine(a, g, zemin, pay=0, yumusat=0)` | geometriyi zemin nesnesine oturtur |

## Görsel, sınama, çıkış · `cek.py`, `uc_deger.py`, `disari.py`

| Çağrı | Anlamı |
|---|---|
| `Sahne(en=640, boy=480).cek(yol, O=None, yon=(1,-1.4,.8), yakin=1)` | `O` nesnelerinin hızlı EEVEE resmi; `yon` = bakış yönü, `yakin` = yakınlık |
| `mat(ad, renk, puruz=.7, metal=0, isik=0), mat_col(ad, taban, R, G, B), mat_izgara(ad)` | sade malzeme; köşe rengiyle karışan malzeme; UV damalı denetim |
| `tara(ob, tavan={}, atla=())` | her girdiyi uçlara iter; `tavan` değeri sınırlar, `atla` girdi atlar |
| `denetim(o, uv=True, kapali=False), hazirla(o)` | sayılar + `SORUN` listesi; üçgenleme |
| `carpisma(o), seyrelt(o, ucgen, ad)` | dışbükey çarpışma ağı; Decimate ile LOD |
| `fbx_yaz(O, yol, hareket=False), ozet(o), geri_oku(yol, once)` | FBX yazar; yazmadan önceki özet; geri okuyup kıyaslar (bkz. `g6-cikis.md`) |
| `unity_yaz(nesneler, yol)` | örnekleri Unity yer listesi (JSON) olarak yazar |
