# Kodla sculpt

> Bu dosya [SKILL.md](SKILL.md) ile aynı içeriktir; konuşma Türkçeyse yalnız bunu ve `references/tr/` klasörünü oku. Kullanıcı hangi dilde yazıyorsa o dilde cevap ver.

Fırçayı elle sürmek yerine formu numpy ile iten fırçalar. Kural: **büyükten küçüğe git, her aşamada görsele bak, beğenmeden sonrakine geçme.** Son hakem kullanıcıdır.

## Başlangıç

Kullanıcının açık Blender penceresine asla dokunma; kopya üzerinde arka planda çalış. Çıktı ve betik `<çalışma klasörü>/<iş adı>/` altına, projeye aitse proje klasörüne gider.

`<skill>` bu skill'in klasörüdür (bu dosyanın durduğu yer). Komutlar `python` ile yazıldı; Windows'ta `python` yoksa `py -3` kullan.

```bash
blender -b --factory-startup -P job.py -- out
```

Uzun işi (yüz, vücut, saç, mimik) ortak sırayla başlat, aynı anda çok Blender bellek bitirir: `python "<skill>/scripts/blender_sira.py" --sure 600 --bekle 1500 -- --factory-startup --python-exit-code 1 -P job.py -- out`. Betik Blender'ı `BLENDER_EXE` değişkeninden, sonra PATH'ten, sonra olağan kurulum klasörlerinden bulur; Windows'ta sıraya sokar (en çok 3, ağır iş 1), macOS ve Linux'ta doğrudan çalıştırır. Bir örnek betiği başka klasöre kopyalayıp `blender_sira.py` olmadan çalıştıracaksan `BLENDWRIGHT_SKILLS` değişkenine blendwright skill'lerinin durduğu klasörü ver (`ornek_erkek_yuz.py`'de bunun yerine `sys.path` satırını yorumunda yazdığı gibi değiştir).

```python
import sys; sys.dont_write_bytecode = True
sys.path.insert(0, r"<skill>/scripts")
from heykel import *; from sahne import *
```

- `scripts/heykel.py`: fırçalar (dosya başında kullanım).
- `scripts/sahne.py`: kaba model, malzeme, boya, görsel tablosu, denetim.
- `scripts/kafa_yuz.py`: insan kafası, oran, yüz düzlemleri ve tek çağrıyla **bütün yüz** (kadın, köşeli, yuvarlak, uzun, yaşlı). `scripts/erkek_yuz.py`: **erkek yüzü**. **İnsan yüzü ya da kafası yapacaksan önce `references/tr/kafa.md` dosyasını oku**; örnekler `scripts/ornek_erkek_yuz.py` ve `scripts/ornek_kafa.py`.
- `scripts/mimik.py`: bitmiş erkek yüzüne ifade, göz kırpma ve ağız açma anahtarları. **Mimik yapacaksan önce `references/tr/mimik.md` dosyasını oku.**
- `scripts/goz_cevresi.py`: insan gözü ve sade kafa. **İnsan gözü yapacaksan önce `references/tr/goz.md` dosyasını oku**, örneği `scripts/ornek_goz.py`.
- `scripts/agiz.py`: insan ağzı ve dudak. **İnsan ağzı yapacaksan önce `references/tr/agiz.md` dosyasını oku**, örneği `scripts/ornek_agiz.py`.
- `scripts/kulak.py`: insan ve elf kulağı. **Kulak yapacaksan önce `references/tr/kulak.md` dosyasını oku**, örneği `scripts/ornek_kulak.py`.
- `scripts/burun.py`: insan burnu. **Burun yapacaksan önce `references/tr/burun.md` dosyasını oku**, örneği `scripts/ornek_burun.py`.
- `scripts/sac.py`: insan saçı, kaşı ve sakalı, hazır kafanın üstüne. **Saç, kaş ya da sakal yapacaksan önce `references/tr/sac.md` dosyasını oku**, örneği `scripts/ornek_sac.py`.
- `scripts/vucut.py`: insan vücudu, kafa ve el hariç. **Vücut yapacaksan önce `references/tr/vucut.md` dosyasını oku**, örneği `scripts/ornek_vucut.py`, Blender'sız hızlı önizlemesi `scripts/vucut_onizle.py`.
- `scripts/el.py`: insan eli (açık, yumruk, işaret eden), ayrı parça. **El yapacaksan önce `references/tr/el.md` dosyasını oku**, örneği `scripts/ornek_el.py`.
- `scripts/arac.py`: bölge seçme, kabuk (kask, zırh), panel, oluk, kusur doldurma, ayrıntı saklama. **Bunlardan biri gerekiyorsa `references/tr/arac.md` dosyasını oku**, örneği `scripts/ornek_kask.py`.
- `scripts/hacim.py`: fırçayla çıkmayan ince, kıvrımlı parçayı hacim alanı olarak kurma (kulak ve burun bununla yapılır).
- `scripts/ornek_balik.py`: baştan sona çalışan örnek. **Yeni işe başlamadan oku**, yapısını kopyala. İnsan yüzünde onun yerine `ornek_erkek_yuz.py`'yi (erkek) ya da `ornek_kafa.py`'yi (öteki tipler) kopyala: kafa, burun, kulak, ağız ve göz doğru sırada kurulur.
- `scripts/ornek_kaplumbaga.py`: plakalı kabuk, yassı yüzgeç, hücresel deri pulu ve boyalı deniz kaplumbağası (yaklaşık 1 dakika). **Kabuklu, plakalı ya da yüzgeçli hayvanda bunu kopyala.** Stilize, kullanıcı onayı yok; karın ve ön kenar plakaları sade. Oyun ağı: blendwright:retopology'nin `scripts/ornek_kaplumbaga_oyun.py` betiği.
- Örneğin istediği çağrılar `references/tr/api.md`'de. Eğri yardımcısı `egri`, `scripts/heykel.py`'dedir. `sahne.py` ile blendwright:retopology'nin `goruntu.py`'sinde ayrı ayrı `Goruntu` sınıfı vardır, ikisi farklıdır: ikisini birden çağırma.

## Sıra

| Aşama | Yapılacak | Fırça | Geçiş ölçütü |
|---|---|---|---|
| 1 Kaba | Parçaları ayrı kur, iç içe geçir, `birlestir` + `remesh`; köşeli formda kes | `kesit_govde`, `kure`, `uzuv`, `yassi`, `kes`, `kes_duz` | Siluet yandan tanınıyor |
| 2 Oran | Uçları çek, birleşimleri erit, yeniden `remesh` | `cek`, `uzat`, `yumusat` | Oran bitti, bir daha dönülmez |
| 3 İkincil | Göz çukuru, ağız, kas/kütle | `kil`, `ciz`, `sisir`, `kazi`, `sirt` | Yüz önden ve yakından okunuyor |
| 4 Ayrıntı | Pul, çizgi, kırışık | `cizgi`, `keskin`, `kis`, `ortustur` | Yakın planda temiz |
| 5 Göz ve boya | Göz ayrı nesne; boya son remesh'ten sonra | `goz`, `maske`, `boya` | Leke yok |

Betiği aşama aşama yaz: birinciyi yaz, çalıştır, görselini aç, sonra ikinciyi ekle. Her aşamada `kopya(h,"n_ad")` al ve `Goruntu.cek` ile **gri** görsel üret: üç çeyrek, yan, ön, yakın. Görseli Read ile aç ve referansla karşılaştır. Renk en son; renk form hatasını saklar.

## Hangi fırça

| İstenen | Fırça |
|---|---|
| Yuvarlak kabartma ya da oyuk (elmacık, göz çukuru) | `ciz` |
| Kat kat kütle | `kil`, ardından `yumusat` |
| Dolgun, şişkin yer (dudak, kaş altı) | `sisir` |
| Yüzeyden çıkan kol, boynuz, dal | kaba aşamada `uzuv`; sonradan `h.ekle([uzuv(...)], vox)` ya da `uzat` |
| Erkek yüzü | `erkek_yuz`, bkz. `references/tr/kafa.md` |
| İnsan kafası, bütün yüz (kadın, köşeli, yuvarlak, uzun, yaşlı) | `yuz_kur`, bkz. `references/tr/kafa.md` |
| Mimik: gülümseme, kızgın, şaşkın, üzgün, iğrenme, göz kırpma, ağız açma | `mimik.py`, bkz. `references/tr/mimik.md` |
| İnsan gözü (açık, kapalı, yaşlı, kızgın...) | `goz_kur`, bkz. `references/tr/goz.md` |
| İnsan ağzı (kapalı, gülen, asık, yaşlı...) | `agiz_kur`, bkz. `references/tr/agiz.md` |
| İnsan ya da elf kulağı (kepçe, küçük, yaşlı...) | `kulak_kur`, bkz. `references/tr/kulak.md` |
| İnsan burnu (kemerli, kalkık, geniş, ince...) | `burun_kur`, bkz. `references/tr/burun.md` |
| İnsan saçı, kaş, sakal (kısa, yana taranmış, uzun, dalgalı, topuz, at kuyruğu; doğal, kalın, ince kaş; kirli, dolgun, yalnız bıyık) | `sac_kur`, `kas_kur`, `sakal_kur`, bkz. `references/tr/sac.md` |
| İnsan vücudu (ortalama, kaslı, ince, kilolu, kadın, yaşlı) | `vucut_kur`, bkz. `references/tr/vucut.md` |
| İnsan eli (sade, ince/kadın, kalın, yaşlı; açık, yumruk, işaret) | `el_kur`, bkz. `references/tr/el.md` |
| Kask, zırh, panel, oluk; kusur silme; ayrıntıyı koruyarak form değiştirme | `arac.py`, bkz. `references/tr/arac.md` |
| Hayvan ya da yaratık göz kapağı | aşağıdaki tarif |
| Göz çevresi gibi küçük bölgede çizim | `takim` |
| Yumuşak kıvrım | `kivrim` |
| Hayvan ya da yaratık kapalı dudağı, sıkı kenar | `cizgi`, sonra `kis` |
| Keskin yarık, çatlak | `keskin` |
| Düz yüzey kırma (kaya, ahşap, yüz düzlemi) | `kazi` |
| Keskin kenar | `sirt` |
| Kenar aşınması | `kenar_bul` noktalarına küçük `kazi` |
| Büyük parça kesme, düz şekil ekleme | `kes_duz`, `kes` |
| Yan yana iki parçadan yalnız biri (alt/üst göz kapağı) | kalacak parçayı `kilitle`, ötekini işle, `ac` |
| Yüzeyden parça çekme (hayvan kulağı, boyun) | çıkacak yeri `kilitle`, `ters`, `cek`, `ac` |
| Kabartma desen | deseni `kilitle`, `ters`, `sisir`, `ac` |

**Hayvan ve yaratık göz kapağı tarifi** (sıra önemli)
1. `ciz` ile sığ çukur, içine `kil` ile hafif kabartı, `yumusat`.
2. Kapak katlantısı ve göz çevresindeki **bütün izleri şimdi al** (`takim`); delik açılınca iz deliğin içine düşer.
3. Göz deliği, `T=takim(...)[0]` ve göz yarıçapı R ile: `h.kil(T([(-.42*R,0),(.42*R,0)]),.48*R,-.65*R,.8)`. Daha genişi kapağın iki yanında yarık bırakır.
4. Göz merkezi yüzeyden 0,87 × yarıçap içeride. `L=kapaklar(merkez,R,N)`, `h.ekle(L+[aynala(x) for x in L],vox)`, hafif `yumusat`.
5. `goz(merkez,R,bak,renk=...)` ile küreyi koy.

## Ölçüler

**Yüz (baş boyunun yüzdesi).** Baş gövdeyle bitişikse burundan solungaç/boyun hizasına kadarını baş say.

| İş | Yarıçap | Yükseklik / derinlik |
|---|---|---|
| Göz çukuru | %20–30 | kenar kabartma +%3, oyma −%8–15 |
| Göz küresi | %15 | merkez 0,87 × yarıçap içeride |
| Ağız çizgisi | %6–8, üstüne %4–5 | %3,5–5,5 + %2 |
| Dudak kili | %5–12 | **%0,8–1,5** |
| Kaş kenarı (`sirt`) | %7 | aci=30; kaş zaten kabarıksa |
| Elmacık kenarı (`sirt`) | %6 | önce `ciz` ile %3 kabart, sonra aci=17 |

**Gövde (gövde ya da kabuk boyunun yüzdesi)**

| İş | Yarıçap | Yükseklik / derinlik |
|---|---|---|
| Sırt çizgisi (solungaç) | %3 | %1,2 |
| Pul (binmeli, `ortustur`) | %5 | %1 |
| Plaka (bitişik: kabuk, zırh) | ortaya `kil` %9–13 | %1,5 |
| Plaka sınırı | `cizgi` %4, `yumusat` tur=2, `cizgi` %1,9 | %1,2 + %0,9 |
| Yüzgeç çizgisi | %1,7 | %1 |
| Yassı parça ucu | yarı kalınlık ≥ %2,7 | uç çekme %4–6 |

Voxel: kaba %0,8, oran %0,5, yüz %0,4, ayrıntı %0,3. Az noktayla başla, yalnız ayrıntı gerekince sıklaştır: sık ağda çekme yamulur, yumuşatma işlemez, kesme çok yavaşlar. **Voxel, kullanılacak en küçük fırça yarıçapının dörtte birini geçmesin.**

## Fırça alışkanlıkları

- Her `kil` sonrası hafif `yumusat` (tur 5). Parça birleşimini eritirken tur 30–60; voxel küçüldükçe daha çok tur gerekir.
- Kaba parçanın merkezini gövdenin **içine** göm. Dışarıda kalırsa altında oyuk kalır, yumuşatma kapatmaz.
- Boyun gibi eğik parçanın altını `taban` ile değil `kes_duz` ile kes.
- Çizgiye kalem baskısı ver: `bas=lambda t: np.sin(np.pi*np.clip(t,0,1))**.8`. Baskı fırça boyunu da küçültür, iz ucu sivrilir. Uçta sıfıra inmeyen baskı halka bırakır.
- Çekilen yerin ağı gerilir; üstünde çalışmadan önce aynı voxel'le `remesh` et.
- `kes` ve `kes_duz`'ü seyrek ağda (gövdenin %1,5–2,5'i) yap, sonra sıklaştır.
- `kazi(kip='doldur')` yuvarlak yüzeyde taşar; `pay` için −0,05 ile başla.
- Çatlağı kısa düz parçalarla çiz; tek eğri kurtçuk gibi durur.
- Tekrarlanan parçalara küçük rastgelelik (yer ±%0,2, boy ±%5) ve yarım adım kaydırma ver.
- Yan yüzeydeki iz için `yon=(1,0,0)` kullan; ağız gibi dönen iz için `yon=None`.
- Form değiştikten sonra yeni `yol` almadan önce `h.bvh=None` yaz; yoksa iz eski yüzeye oturur.
- Aynı oluktan ikinci kez geçerken ilk `PN`'i kullan. Yeniden `yol` alırsan iz oluğun dibine değil kenarına oturur ve çift çizgi çıkar.
- İki parçanın farklı renkte birleştiği yere (boyun–kabuk) `cizgi` çek; renk sınırı çizginin içinde kalır.
- `remesh` nokta sırasını bozar; nokta başına dizileri (`H`, maske) sonra hesapla.

## Döşeli plakalar

Kaplumbağa kabuğu, pul plakası, parçalı zırh ya da taş döşeme için. `scripts/ornek_kaplumbaga.py`'den alındı.

1. Sınırları üstten görünüşte çizgi listesi olarak yaz (x ≥ 0, fırçalar aynalar): kenar kuşağının iç çizgisi, orta sıranın yanındaki zikzak, enine çizgiler, kenar plakalarının kısa ayraçları.
2. Her çizgiyi sık örnekle (kabuk boyunun her %1,2'sinde bir nokta).
3. Plaka başına kubbe: her plaka merkezine `ciz`, yarıçap yaklaşık plakanın yarı eni, yükseklik %1,6.
4. Sınırlar, `h.yol(..., (0,0,1))` ile üstten düşürülür: `cizgi` yarıçap %2,8, derinlik %1; üst yüze `yumusat` tur=2; yeniden `cizgi` yarıçap %1,2, derinlik %0,6. Her geçişten önce `h.bvh=None`.
5. Boya: her nokta için en yakın sınır noktasına üstten uzaklığı al ve rengi ona bağla (koyu dikiş, açık orta, tek ince büyüme halkası).

## Belirti → düzeltme

| Görünen | Sebep | Düzeltme |
|---|---|---|
| Boncuk boncuk çizgi | İz noktalara basılmış ya da ağ kaba | `cizgi`/`kil` kullan, kendi nokta döngünü yazma; voxel'i küçült |
| Pul madeni para gibi | Yükseklikler toplanmış | `ortustur` |
| İnsan dudağı | Dudak kili fazla | Baş boyunun %0,8–1,5'ine in |
| Parmak gibi uç | `cek` fazla ya da yarıçap dar | Uç çekme %4–6, yarıçap ≥ %6 |
| Tırtıklı ince kenar | Kenar voxel'e göre ince | Ucu kalınlaştır, remesh sonrası hafif yumuşat |
| Ağız tırtıklı | Olası: oluktan sonra remesh ya da ağ kaba | Ağzı son ve en ince remesh'ten sonra kes |
| Yüzeyde yatay basamak izi | Voxel izi | Remesh sonrası `h.yumusat(w=np.ones(len(h.v)),tur=4)` |
| Model karede küçük | Uzun gövde | Açıya hedef ve `kat` ver: `("yan",YAN,(x,y,z),.72)` |
| Modelin bir yanı kesik | `kat` küçük ya da hedef kaymış | 1'in altındaki `kat` kamerayı yaklaştırır: büyüt ve eksik kalan yanın ortasına hedef ver; uzun hayvanın üst görünüşü için `("ust",(0,-.001,1),(0,-.03,0),.86)` |
| Baş çıplak top gibi | İkincil form atlanmış | Kaş kemeri, yanak, ense için `kil`; boyun kıvrımı için `cizgi` |
| İz ucu küt ya da halkalı | Baskı uçta sıfır değil | `bas` için yukarıdaki kalıp |
| Komşu parça da oynuyor | Fırça iki parçaya değiyor | Kalacak parçayı `kilitle` |
| Fırça hiçbir şey yapmıyor | Kilit açık kalmış | `h.ac()` |
| Oluğun dibi boyanmıyor | İz eski yüzeyde kalmış | `h.maske([(P-N*derinlik,N)],r)` |
| Kenar basamaklı, doğranmış | `sirt` açısı büyük ya da yer düz | Önce `ciz` ile kabart, açıyı düşür |
| Taşan parçanın arkasında yırtık gibi dikiş | Adım noktaları normale göre seçmiş; ön itilmiş, arka kalmış | Seçimi konuma göre yap ve yumuşak söndür |
| Göz fırlak | Küre az gömülmüş | Merkez 0,87 × yarıçap içeride |
| Boyada leke | Boya ize bağlı | `ortustur`'un döndürdüğü yüksekliğe bağla |
| İnce parçanın arkası bozuldu | Arka yüz de çekilmiş | `kil`/`cizgi` yalnız ön yüzü iter; `cek` iki yüzü birden iter |

## Teslim

1. `denetim(o)`: `parca` 1, `acik_kenar` 0 olmalı. Bu sayım yırtık dikişi ve katlanmayı görmez; parçaların birleştiği yere alttan ve arkadan yakın bak (burunda `kirik(o)` 0 olmalı).
2. Aşama tablosu: her aşama için görselde ne gördüğün ve neyi düzelttiğin, birer cümle.
3. Kullanıcıya gri ve renkli tabloyu gönder, zayıf bulduğun yerleri kendin söyle.
4. Düzeltmesini aldığın kuralı bu dosyadaki ilgili tabloya bir satır olarak ekle.

## Sınır

- Sonuç yüz binlerce noktalı sculpt'tır, oyun modeli değildir; oyuna girecekse retopoloji ve bake gerekir.
- Gerçek kişiye benzeyen yüzde bu yöntem denenip tutmuş değil; kullanıcıya baştan söyle.
- `ortustur` yalnız o çağrının yüksekliğini döndürür; birden çok çağrıyı `np.maximum` ile birleştir. `geri` yönü boyunda aşağıdır.
- Kaya ve ahşap denendi, sonraya bırakıldı ("texture ile yapılan işler"); kumaş dersi henüz işlenmedi. Yeni konu `references/tr/<konu>.md` olarak eklenir. Kaya formu tutuyor, çatlak ve kenar aşınması henüz doğal değil.
- `kazi` ve `sirt` videodan değil Blender kılavuzundaki tariften yazıldı.
