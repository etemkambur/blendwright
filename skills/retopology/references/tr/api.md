# Bir örneğin istediği çağrılar

Modül adı başlıkta; hepsi `scripts/` içinde. `F` = `Form`, `K` = `Kafes`, noktalar metre cinsinden numpy 3'lü vektör. Çağırma: `from retopo import *; from uv import *; from pisir import *; from goruntu import Goruntu`.

## retopo.py: form ve örnekleme

| Çağrı | Anlamı |
|---|---|
| `yukle(blend, ad)` | dosyayı açar, `ad` nesnesinin modifier ve konumu işlenmiş kopyasını verir |
| `Form(o)` | kaynak yüzey; `.boy` kutu köşegeni, `.olcek` = `boy`/2 |
| `F.isin(p, d, uz=9.)` | `p`'den `d` yönüne ışın: (nokta, normal, uzaklık) ya da None |
| `F.yakin(p)` | en yakın yüzey noktası: (nokta, normal, uzaklık) |
| `halka(F, c, yon, bas, n, bas_i=0., sik=96, esit=.7, tavan=2.2)` | `c`'den geçen, `yon`'a dik kesitte `n` nokta; `bas_i` numaralı nokta `bas` yönüne bakar |
| `yarim_halka(F, z, y0=0., n=8, sapma=lambda t: 0., esit=.75, sik=64)` | ayaktaki gövdenin yatay yarım kesiti: önden arkaya `n`+1 nokta |
| `orta_halka(F, c, yon, bas, n=8, tavan=1.35, esit=.7)` | x=0'ı kesen halkanın +X yarısı: 0 `bas` yönünde, `n` karşısı |
| `bir(a), V3(x, y, z)` | birim vektör, nokta |

## retopo.py: kafes

| Çağrı | Anlamı |
|---|---|
| `Kafes(ayna=True)` | boş kafes; `ayna` ise yalnız +X yarısı kurulur |
| `K.n(ad, p=None)` | adlı noktanın numarası (`p` verilirse kurar ya da taşır) |
| `K.p(i), K.yuz(*i)` | `i` noktasının yeri; yüz ekle |
| `K.govde(R, delik=())` | üst üste yarım halkaları örer; `delik` = [(halka, sütun)] 2×2 boşluk bırakır, 8 noktalık kenarlarını verir |
| `K.boru(bas, halkalar, on, hizala=False)` | var olan `bas` halkasından nokta listeleri boyunca boru; bütün halkaları verir |
| `K.kapak(H, F, on, yon, a=None)` | halkayı dörtgen ızgarayla kapatır; ızgarayı verir |
| `K.yarim_kapak(H, F, on, yon)` | yarım halkayı kapatır (tepe, dip); `G[sütun][sıra]` ızgarasını verir |
| `K.orta_uzuv(G, H, on, F, uc)` | `yarim_kapak` ızgarasından orta çizgide uzuv (kuyruk) |
| `K.otur_halka(kok, H)` | var olan halkayı `H` noktalarına taşır |
| `K.dik(*yol)` | komşu noktalardan geçen dikiş yolu işaretler |
| `K.nesne(ad)` | aynalanmış ağ nesnesi |

## retopo.py: sürümler

| Çağrı | Anlamı |
|---|---|
| `bol(o, ad)` | dikişleri koruyarak bir kez böler |
| `surumler(lod0, lod1, F, tur=24, dar=None, kirisik=None, kilit=None, uz=None)` | `lod0`'ı gevşetir, noktalarını `lod1`'e verir, ikisini oturtur |
| `denetle(o, F, ad='', dar=None, sinir=None, acik=False)` | ölçüleri yazar, sorun listesini döndürür; `sinir` mm |

## uv.py

| Çağrı | Anlamı |
|---|---|
| `ac(o, yontem='MINIMUM_STRETCH', cozunurluk=2048, pay=8, tur=60)` | dikişlerden açar ve paketler; `pay` = piksel boşluğu |
| `uv_denetle(o, cozunurluk=2048, pay=8, resim=None)` | UV ölçülerini yazar, sorunları döndürür |
| `uv_tasi(lod0, lod1)` | UV'yi uzak sürüme kopyalar |

## pisir.py

| Çağrı | Anlamı |
|---|---|
| `hepsi(low, high, klasor, ad, boy=2048, ao_ornek=48, uzak=None, renk=None)` | üçgenler, normal + AO pişirir (`renk` varsa taban rengi de), denetler, PNG yazar |
| `pisir_renk(low, high, klasor, ad, boy=2048, nitelik='Renk', kf=None, ornek=4)` | yalnız taban rengi |
| `fbx_yaz(yol, nesneler, gom=False)` | o ağların oyun FBX'i |

## goruntu.py

| Çağrı | Anlamı |
|---|---|
| `Goruntu(klasor, o, px=800)` | `o` nesnesine göre kadrajlayan görüntü alıcı |
| `G.tel(o, ad, *kad, kol=3)` | üçgenlenmemiş ağın tel tablosu |
| `G.kiyas(form, low, doku, ad, *kad)` | form, düz ağ ve dokulu ağ yan yana; `doku` = `hepsi`'ye verilen ad |
| `G.kadraj['el'] = (yon, hedef, genislik)` | kendi kadrajın; hazır olanlar `on` `arka` `yan` `ust` `alt` |

Bu `Goruntu`, blendwright:sculpt'ın `sahne.py`'sindeki değildir (kurucusu başka, yöntemi `cek`); ışıkları sahnede kalır, ötekiyle render almadan önce `G.isik` nesnelerini sil. Eğri yardımcısı `egri(K, n)` blendwright:sculpt'ın `scripts/heykel.py`'sindedir.
