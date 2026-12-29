# Kodla retopoloji, UV ve bake

> Bu dosya [SKILL.md](SKILL.md) ile aynı içeriktir; konuşma Türkçeyse yalnız bunu ve `references/tr/` klasörünü oku. Kullanıcı hangi dilde yazıyorsa o dilde cevap ver.

Yoğun formdan oyun ağı: kesit halkaları → adlı kafes → bir kez böl → yüzeye oturt → dikiş ve UV → normal + AO pişir (taban rengi isteğe bağlı). Kafesin kendisi uzak sürümdür, bölünmüş hâli yakın sürüm; ikisi tek doku setini kullanır. Kural: **eklemden geçen halkaları elle seç, aralığı kod düzeltsin.** Gevşetme yanlış bağlantıyı düzeltmez.

## Başlangıç

Kullanıcının açık tuttuğu Blender penceresine dokunma; arka plan süreci kullan. Kaynak sculpt'ı salt oku, kopyada çalış.

```bash
blender -b -t 8 --factory-startup --python-exit-code 1 -P is.py -- "C:/.../cikti"
```

- `blender` PATH'te yoksa ya da arkada başka Blender işi varsa: `python <skill>/scripts/blender_sira.py -- --factory-startup --python-exit-code 1 -P is.py -- ...`. Blender'ı önce `BLENDER_EXE` değişkeninde, sonra PATH'te, sonra alışılmış klasörlerde arar. `python` yoksa Windows'ta `py -3` kullan.
- `scripts/ornek_basit.py`: ayakta duran küçük yaratık, zincirin tamamı (~20 sn). **İki ayaklıya bunu kopyalayarak başla.**
- `scripts/ornek_dortayak.py`: yatay gövde, dört bacak, kulak, kuyruk (~40 sn). **Dört ayaklıya bunu kopyala**; kuş ve balıkta denenmedi. Henüz onaylanmadı.
- `scripts/ornek_govde.py`: denenmiş ve onaylanmış insan gövdesi; girdisi depo kökündeki `examples/form.blend`. El, parmak, omuz, kasık ve ayak bağlantısı buradan alınır; kalite ölçütü budur.
- `scripts/ornek_kaplumbaga_oyun.py`: deniz kaplumbağası, yassı yüzgeç, kabuk kenarı halkası, taban rengi bake'i, ayrı göz, FBX; girdisi blendwright:sculpt'ın `scripts/ornek_kaplumbaga.py` betiğinin yazdığı dosya. **Yüzgeç, kabuk ya da boyalı sculpt için bunu kopyala.** Onaylanmadı, Unity'de denenmedi, iskeletle bükülmedi ve temiz değil: çoğu ön yüzgeç kökünde ve uzak sürümde 5 sorun yazar (dosya başında listeli).
- `scripts/retopo.py` ağ, `uv.py` UV, `pisir.py` bake ve FBX, `goruntu.py` görsel. Dosya başlarındaki açıklama kullanımı gösterir; örneğin istediği çağrılar `references/tr/api.md`'de. `goruntu.py` ile blendwright:sculpt'ın `sahne.py`'sinde ayrı ayrı `Goruntu` sınıfı vardır, ikisi farklıdır: ikisini birden çağırma. Eğri yardımcısı `egri` blendwright:sculpt'ın `scripts/heykel.py`'sindedir. Örnekler kütüphaneyi tam yoldan çağırır; kopyan iş klasöründe çalışır.
- **Gerçek form:** örnekteki form bölümünün yerine `form = yukle(r'...\sculpt.blend', 'Nesne')`. Modifier'ları ve konumu işlenmiş kopyayı verir, açık kenarı söyler.
- **Kafa, yüz, el gibi parçada halka sayısı ve kutup yeri için** `references/tr/akis.md`.

## Sıra

| Aşama | Yapılacak | Geçiş ölçütü |
|---|---|---|
| 1 Form | Tek parça, kapalı, ölçeği uygulanmış, metre, x=0 simetri. Göz, diş, giysi ayrı nesne | Açık kenar 0; eklem noktaları yazılı |
| 2 Kafes | Ayakta gövde `yarim_halka`, yatay gövde `orta_halka`; ikisini `govde` örer; uzuv `halka` + `boru(hizala=True)`; uç `kapak`, `yarim_kapak` | Tel görselde halkalar eklemden dik geçiyor, burulma yok |
| 3 Sürümler | `nesne` → `bol` → `surumler` → `denetle` | `SORUN YOK` ya da kalan her yer yakından görüldü ve yazıldı |
| 4 UV | Kafese `dik(...)`, `ac`, `uv_denetle`, `uv_tasi` | Üst üste 0, ölçek oranı < 2 |
| 5 Bake | `hepsi(low, form, klasor, ad, 2048)`; boyalı sculpt: `renk='Renk'` ekle | Bake sorunsuz ve `kiyas` görseli forma benziyor |
| 6 Büküm | Dirsek, diz, omuz, kalça 90° bükülür | Hacim çökmüyor |

6\. aşama iskelet ister; onaylı gövdede denendi, kasık dışında ağ doğru büküldü. Bükülmeden "animasyona hazır" deme.

## Kafes kuralları

- **Kol deliğinin alt kenarı koltuk altının biraz altında, gövdenin üstünde dursun** (örnekte boyun %6'sı). Tam kıvrımdaysa nokta kola yapışıp perde gibi köprü kurar; yukarıdaysa kırışık çıkar. Koltuk altını formdan ölç: kolla gövde arasındaki boşluğun en yüksek noktası. Birkaç değeri bake almadan döngüyle tara, `denetle` ile seç.
- **Uyluklar kasığa kadar ayrı olsun.** Sculpt'ta yapışıksa kasık noktası alçakta kalır ve bacak açılınca perde gibi gerilir. Formda ayır ya da kasık noktasını elle kaldır (1,7 m gövdede 4,5 cm); bake'ten önce.
- **Karşılıklı kenar sayısı eşit olsun.** Uzuv çevresi 8 ya da 10, yarım gövde 8, parmak 4 (bölününce iki katı). Yarım halka 4'ün katı aralık, kapak çift nokta ister.
- **Eklem en az 3 halka:** büküm çizgisi ve iki yanı.
- **Uca yakın küçük halka:** pati, kulak, kuyruk ucunda son eklemle uç nokta arasına bir halka daha koy; yoksa uzak sürümde uç sivri kalır.
- **Burulma:** `hizala=True` ver. Elle sıralıyorsan bütün halkalar aynı yönden başlayıp aynı yöne dönsün.
- **Işın kendi uzvunda kalsın:** `halka(tavan=...)` uzağa kaçan ışını keser. Omuz kesitinde 1,35, uzuvda 2,2.
- **Ayrıntıyı ağa koyma.** Kas çizgisi, damar, pul dokuya gider; siluete çıkan şey ağa girer.
- **Simetrisiz parça:** `Kafes(ayna=False)`.

## Yatay gövde (dört ayaklı)

`yarim_halka` yalnız yatay keser; yatay gövdede halka burundan kuyruğa dolanır ve hata vermez. Yerine:

1. `orta_halka(F, (0,y,z), (0,1,e), OZ)`: gövdeye dik yarım kesit, 0 sırt, 8 karın. `e` kesiti boyna dik yatırır. `tavan` (varsayılan: ortanca ışının 1,35 katı) bacağa kaçan ışını keser; geniş ve yassı kesitte (kabuk, vatoz, yassı balık) yanları da keser: yükselt (`tavan=9`) ve uzuvsuz bir form kopyasına ışın at.
2. `K.govde(R, [(halka_no, ilk_sütun), ...])`: gövdeyi örer, her uzuv için 2×2 hücrelik deliği açar, 8 noktalık kök halkayı verir. Delik bir halka öncesinden bir halka sonrasına uzanır; o üç halka uzvun genişliğini kaplasın.
3. Bacak kökü eğik halkadır: karnın altındaki iç kıvrımdan omuz ya da kalça dışına. İç ucu kıvrımdan biraz içeride, karnın üstünde dursun.
4. Kuyruk, hortum gibi orta çizgideki uzuv: `K.orta_uzuv`, `n=4` yarım halkalarla. `K.boru` orta çizgide kullanılmaz.
5. Dikiş: çene ve karın orta çizgisi, boyun halkası, uzuv kökleri, her delikten karın çizgisine kısa bağ. Sırt dikişsiz kalır.

## Yüzgeç, kabuk ve ayrı göz

`scripts/ornek_kaplumbaga_oyun.py`'den alındı.

- **Gövde halkaları:** yüzgeci **olmayan** bir sculpt kopyasına ışın at, yoksa ışın yüzgeç boyunca kaçar.
- **Kabuk kenarı halkası:** sık bir yarım kesit al (`orta_halka(..., 64, tavan=9, esit=0)`), en geniş noktayı 4 numaralı nokta yap, 0–4 ve 4–8 arasını yay boyuna göre aralıkla. Her halkanın kenarda bir noktası olur.
- **Yüzgeç:** deliği 4. sütunda aç (`(halka_no, 4)`), kökü kenarın hemen altında kalır. Yüzgecin orta çizgisi boyunca `halka(F, c, teget, (0,0,1), 8, tavan=3.0, esit=.6)` halkaları, sonra `boru(hizala=True)` ve `kapak`. Kenarın hemen dışına bir halka koy, yoksa bir yüz kenarı keser.
- **Kabuk dikişi:** kenar boyunca burundan kuyruğa tek dikiş (`K.dik(*[r[4] for r in R])`, iki uç kapağından da geçer) kabuk üstünü tek ada yapar. Yüzgeçte: kök halkası ile ön ve arka kenar.
- **İnce parçada uzak sürüm:** oturtma bir yüzü ters çevirir ya da katlarsa `surumler` daha kısa oturtma uzaklıklarını dener, en iyisini tutar.
- **Ayrı göz küresi:** bake'e girmez. Seyrek UV küresi yap (16×10, uzakta 10×6), UV'yi bakış yönünde düz izdüşür, arka yarıyı tek beyaz piksele yolla, küçük doku çiz (iris, gözbebeği, ışık noktası, 256 px), kendi malzemesini ver ve gözleri bake'ten **sonra** her sürüme birleştir (iki malzeme yuvası). `fbx_yaz` ile çıkar.

## Yüzeye oturtma

`surumler`'e verilen bölge fonksiyonları: +X noktası alır, True/False döner; öbür yarıya kendiliğinden uygulanır.

| | Nerede | Ne yapar |
|---|---|---|
| `dar` | Bitişik parmak, ayak parmağı | Uzağa bakmaz; nokta komşu parmağa atlamaz. Bu bölgede uzaklık ve kırışık ölçülmez, **gözle bak** |
| `kirisik` | Koltuk altı gibi derin kıvrım | Yüzeye geri çekmeden yumuşatır. Önce halkanın yerini düzelt, kalanına uygula. **Eli dışarıda bırak**, başparmak dibini ezer |
| `kilit` | Dudak kenarı, göz kapağı | Nokta kaymaz, yalnız yüzeye oturur |

## UV

- Dikiş bütün parçayı ayırmalı: uzuv kökünde halka + iç yüzde tek boy çizgisi. Gövde yandan ön/arka, el sırt/avuç, ayak üst/taban.
- Yüz, göğüs ortası, el sırtı ve ön baldırdan dikiş geçirme.
- Yöntem `MINIMUM_STRETCH`: gövdede ölçek yayılımı 0,84–1,18; `ANGLE_BASED` 0,50–1,51 verdi.
- Sert kenar varsa orada dikiş de olmalı.
- `uv_tasi`, uzak sürümün noktaları yakın sürümün ilk noktaları olduğu için çalışır. Araya nokta ekleme ya da birleştirme girerse bozulur; önce onları bitir.
- Hedef yoğunluk (öneri): üçüncü şahıs 512–1024, birinci şahıs el 1024–2048 piksel/m.

## Bake

- `hepsi` noktaya göre şişen kafes kurar. Sabit pay iki yandan da kaybettirir: küçükse ışın formun içinden başlar (koyu oval leke), büyükse komşu parmağa çarpar.
- `hepsi(..., uzak=lod1)` iki sürümü de üçgenler ve aynı malzemeyi verir. **Unity'ye bu üçgenli ağlar gider;** yeniden üçgenlenirse gölge kayar. Tel görsel için kopyayı bake'ten önce al.
- Çıktı: `Ad_normal.png` ve yarı boyda `Ad_ao.png`. Blender malzemesine yalnız normal bağlanır; AO Unity'de Occlusion yuvasına gider.
- Normal: 16 bit, Non-Color, +X +Y +Z. Unity bu yönü kullanır, yeşili çevirme.
- Uzak sürüm ayrı pişirilmez, aynı dokuyu alır.
- **Taban rengi (isteğe bağlı):** `hepsi(..., renk='Renk')` formun o renk niteliğini (blendwright:sculpt'ın `boya`'sı adını `Renk` koyar) `Ad_basecolor.png`'ye (sRGB) pişirir ve malzemeye bağlar. `renk` verilmezse boya taşınmaz. Görselleri paketle ya da `.blend`'in yanında tut.
- **Oyun FBX'i:** `fbx_yaz(yol, [lod0, lod1])`, `hepsi`'den sonra (ağlar o zaman üçgenlidir): yalnız seçilen ağlar, `apply_scale_options='FBX_SCALE_ALL'`, `mesh_smooth_type='FACE'`, `use_tspace=True`, varsayılan eksenler (-Z ileri, Y yukarı), dokular dosyanın yanına kopyalanır (`gom=True` gömer).
- Öteki nesneler render'dan gizlenmeli, yoksa AO'da siyah alan çıkar; `pisir` bunu yapar.

## Belirti → düzeltme

| Görünen | Sebep | Düzeltme |
|---|---|---|
| Koyu, keskin sınırlı oval leke | Işın formun içinden başlıyor | `kafes(...)`; elle `cage_extrusion` verme |
| Parmaklar birbirine karışmış | Nokta komşu yüzeye oturmuş | O bölgeyi `dar` yap |
| Koltuk altında kırışık | Delik kenarı kıvrımın üstünde ya da form orada gerçekten keskin | Halkayı aşağı al; kalana `kirisik` |
| Koltuk altında perde, köprü | Delik kenarı tam kıvrımda, nokta kola yapışmış | Halkayı biraz daha aşağı, gövdeye al |
| Kolda spiral giden tel | Halkalar farklı noktadan başlıyor | `hizala=True` |
| `ters bakan piksel` | Parmak arası gibi karşılığı olmayan yer | `temizle` düz normale çeker; %1'i aşınca sorun yazılır, o bölgeye bak |
| `N dortgen katlanmis` | Dar yerde sıkışan nokta | Yazılan yere yakından bak; halka sayısını azalt ya da aralığını aç |
| `N acik kenar` | Eksik yüz ya da x'i 0 olmayan orta nokta | Yazılan yere bak; ağız bilerek açıksa `denetle(acik=True)` |
| `isin bosa gitti` | Kesit merkezi formun dışında | Merkezi formun içine al |
| `dikis kenari agda yok` | `dik`'e komşu olmayan nokta verilmiş | Aradaki noktaları da yaz |
| Betik dakikalarca takılıyor | Döngüde tek tek `v.co` yazıp `v.normal` okumak | `foreach_get` / `foreach_set` |
| Topuk, parmak ucu köşeli | Az halka; doku silueti düzeltmez | Oraya halka ekle |
| Üçgen bütçesi tutmuyor | Uzak sürüm kafesin kendisi | Halka ya da çevre sayısını azalt; ara sürüm için kafesi seyrelt |
| İnce parçada (yüzgeç, kulak, yaprak) uzak sürümde ters ya da katlanmış yüz | Uzak sürümün oturtması karşı yüze ulaşmış | `surumler` daha kısa oturtma uzaklığıyla yeniden dener, en iyisini tutar ve yazar; kalan varsa parçayı `dar` yap |
| Yassı gövdenin yanları kafeste kesik | `orta_halka` `tavan` | Yükselt: `tavan=9` |
| Uzak sürümde sapma büyük | Seyrek ağ dolgun formu kesiyor | %3'e kadar normal; siluete bak |
| Arkadan görsel kapkara | Işık sabit | `Goruntu` ışığı kamerayla döndürür |

## Teslim

1. `denetle`, `uv_denetle` ve bake çıktısını oku. `SORUN YOK` yalnız ölçüleni görür: bir koltuk altı kırışığını ilk denetim kaçırdı, görsel yakaladı. **`tel` ve `kiyas` görsellerini aç; el, koltuk altı, kasık, ayak için yakın kadraj ekle.**
2. Kullanıcıya form | düz ağ | dokulu ağ karşılaştırmasını, üçgen sayılarını ve kalan kusurları gönder.
3. FBX ve Unity onaydan **sonra**. Kullanıcı baştan FBX istediyse teslimle birlikte yaz; henüz onaylanmadığını ve Unity'de denenmediğini söyle.
4. Kullanıcının düzeltmesini yukarıdaki tabloya bir satır olarak ekle.

## Sınır

- Onaylı gövdede kalanlar: parmak arası, kasık ve ayak parmağında katlanmış birkaç dörtgen; topuk köşeli; uzak sürümde koltuk altında ters yüz ve küçük UV binmesi.
- Göz çukuru ve ağız halkasız geçilirse yüz yalnız doku ayrıntısı alır; mimik gerekiyorsa yetmez. Ayrı göz küresi bu zincire girmez, kendi UV'si elle verilir.
- Kafa bu araçlarla denenmedi. Gövde iskeletle büküldü ve Unity'ye girdi. `references/tr/akis.md`'deki yüz sayıları videolardan; kodla kurulmadı.
