# Kodla rig ve ağırlık

> Bu dosya [SKILL.md](SKILL.md) ile aynı içeriktir; konuşma Türkçeyse yalnız bunu ve `references/tr/` klasörünü oku. Kullanıcı hangi dilde yazıyorsa o dilde cevap ver.

Temiz oyun ağından Unity'de bükülen karaktere: düz deform iskeleti → otomatik ağırlık → sızıntı maskesi, orta çizgi, ara kemik → poz sınaması → tutup çekme kemikleri → FBX. Kural: **duran model hiçbir şey kanıtlamaz; her eklemi bük, sayıya da görsele de bak.**

## Başlangıç

Kullanıcının açık tuttuğu Blender penceresine ve Unity'sine dokunma; arka plan süreci kullan, kaynağı salt oku, kopyada çalış.

```bash
blender -b -t 8 --factory-startup --python-exit-code 1 -P is.py -- girdi.blend "C:/.../cikti"
```

- `scripts/ornek_govde.py`: denenmiş ve onaylanmış insan gövdesi; girdisi depo kökündeki `examples/govde.blend`. **İki ayaklıya bunu kopyalayarak başla**; kalite ölçütü budur (~5 sn). Yazdığı `Govde.fbx` yalnız rig'i sınamak için deneme klipleri (`Deneme`, `Kacin_L`) taşır; animasyon teslimi değildir.
- `scripts/ornek_dortayak.py`: yatay omurga, dört bacak, kulak, kuyruk; girdisi `examples/kopek.blend`. **Dört ayaklıya bunu kopyala.** Henüz onaylanmadı.
- **Başka gövde (bacaksız, tombul, kuş):** `ornek_govde.py`'den başla, `references/tr/agirlik.md` "Başka gövdeler" bölümünü oku.
- Arkada başka Blender işi varsa komutu `scripts/blender_sira.py` ile çalıştır: `python <skill>/scripts/blender_sira.py -- --factory-startup ...` (`-b` ve `-t` kendiliğinden eklenir; Windows'ta aynı anda en çok 3, ağır iş 1; macOS/Linux'ta doğrudan çalışır). `python` yoksa Windows'ta `py -3` kullan. `blender_sira.py` Blender'ı önce `BLENDER_EXE` değişkeninde, sonra PATH'te, sonra alışılmış klasörlerde arar.
- `scripts/rig.py`: araçlar. Dosya başındaki açıklama çağrı sırasını verir. Görseller `retopology/scripts/goruntu.py`'den gelir.
- `scripts/yuz.py`: yüz kemikleri, ağırlık, pozlar, sayılı sınama. `scripts/kafa_ag.py`: kapalı ağızlı sculpt kafadan oyun ağı (göz ve ağız halkaları, ağız içi, diş, dil, göz küresi). Örnek: `-P ornek_yuz.py -- <kafa.blend> <önbellek.npz> <çıktı>`; girdiyi kendin vermelisin: ağzı kapalı, yoğun bir sculpt kafa `.blend` dosyası ve seyreltme önbelleği olacak `.npz` yolu (dosya yoksa ilk çalıştırmada yazılır). blendwright:sculpt'taki `ornek_erkek_yuz.py`'nin yazdığı `kafa.blend` girdi olarak çalışır. Betik kafanın dudak çizgisini kendisi bulur. **Sayılar temiz olsa da duruş ve ağız açık resimlerine bak**; o kafada hâlâ bir pozda en çok 2 ters üçgen ve göze 0,26 mm batan bir kapak bildiriyor.
- `scripts/unity_dene.py`: FBX'i boş Unity projesinde dener. Ayar ve sorunlar: `references/tr/unity.md`.
- Eklem yerleri, geçiş genişlikleri, elle ağırlık: `references/tr/agirlik.md`. Auto-Rig Pro ve Mixamo aktarımı denenmedi.

**Hangi yol:** varsayılan bu skill'in düz iskeleti. Basit yüz (çene, dudak, kapak, göz, kaş, yanak) için `yuz.py`. Kullanıcı Auto-Rig Pro isterse ya da hazır kontrol paneli gerekirse ARP; o yol açık Blender penceresi ister.

## Sıra

| Aşama | Yapılacak | Geçiş ölçütü |
|---|---|---|
| 1 Ağ | Ölçek ve konum uygulanmış, metre, -Y'ye bakar, solu +X, x=0 simetri, eklemde en az 3 halka, uyluklar ayrı | `agirla` konum hatası vermiyor |
| 2 İskelet | `iskelet` (en alta `Root` ekler) → `iskelet_denetle` (insanda `insan=True`) | Eklemler etin içinde, tek kök |
| 3 Ağırlık | `agirla` → uzak sürüm ve giysiye `giydir`, göz/kask/silaha `rijit` | Ağırlıksız 0, en çok 4 kemik, "bölgesi boş kemik" uyarısı yok ya da nedeni belli |
| 4 Büküm | Pozları yaz, `sina`, `poz_sayfasi` | Yön hatası 0, incelme ≥ 0,80; **yakın plan ve LOD1 sayfası açıldı** (`poz_sayfasi(G, o1, …)`) |
| 5 Kontrol | `kontrol` → `ik_denetle` | Duruş sapması < 1 mm, diz doğru yöne |
| 6 Çıkış | `animasyon` (hareket başına bir kez), `fbx(klipler=…)`, `unity_kontrol`, `unity_dene.py` | Generic'te en çok 0,01 mm fark, klip sayısı doğru |

Ağırlığı 4. aşamadan önce beğenme. Bir ayarı değiştirince 3 ve 4'ü baştan çalıştır; saniyeler sürer.

## İskelet kuralları

- **Eklem etin ortasında, bükülmenin olduğu yerde.** Omuz: deltoidin içinde, şişkinliğin ortası değil. Kalça: yarı kalça genişliğinin ~%47'si yanda.
- **Diz hafif önde, dirsek hafif arkada dursun.** Dümdüz uzuvda IK yönü bilemez; `kontrol` durur ve söyler.
- **Bükülme yönü** (`K`'nin son değeri): +X dönüşü kemiğin ucunu oraya götürür. Ön kol öne, baldır arkaya, parmak avuca, omurga öne, yatay omurga aşağı.
- Yalnız `.L` yazılır, `.R` kendiliğinden kurulur. Orta kemikler x=0'da. Her zincir köke bağlı.
- **Unity adlarını kullan** (`Hips, Spine, Chest, UpperChest, Neck, Head, Shoulder, UpperArm, LowerArm, Hand, UpperLeg, LowerLeg, Foot, Toes, Thumb1…Little3`): 52 kemiğin hepsini Humanoid kendi eşledi.
- **En altta `Root` durur** (`iskelet` kendiliğinden koyar): yerde, dönüşsüz, ağırlıksız. `Hips` ve kontrol kemikleri onun çocuğudur. `K`'ye yazma. Eski rig'e `kok_ekle(arm)`.
- **Karakterin yer değiştirmesi `Root`'ta, gövdenin inip kalkması ve yatması `Hips`'te.** Kaçınma: `it(arm, 'Root', (1.2, 0, 0))`; ayak hedefleri birlikte gider. Çömelme ve yerinde yürüyüşte `Root` kıpırdamaz. Yolu `Hips`'e yazarsan Unity'de karakter yerinde kalır, görüntüsü kayar.
- Kendi anahtar yazan kodunda `Hips` **konumunu** da yaz (`if not b.bone.use_connect`). `if not b.parent` artık yalnız `Root`'u bulur, çömelme sessizce kaybolur.
- Rigify oyun iskeleti olarak kullanılmaz; deform kemikleri kontrol kemiklerine bağlıdır.

## Ağırlık kuralları

`agirla` sırayla uygular; hepsinin nedeni gövde denemesinde görüldü:

| Ayar | Ne yapar | Gövdedeki değer |
|---|---|---|
| `ayri` | El bacağı, ön bacak arka bacağı alamaz. Sağ-sol ayrımı kendiliğinden | kol \| bacak |
| `yum` | Isı yönteminin pürüzünü alır | 3 tur |
| `orta` | Bacak payını orta çizgiden uzaklığa göre kısar. Olmadan orta çizginin %86'sı bacaklara gitti, kasık derisi 16,7 kat uzadı | geçiş 0,13 m, ortada 0,2 |
| `yarim.ust` | Eklem başına yarı dönen **ara kemik** ve payını aldığı kemikler | omuz, dirsek, kalça, diz |
| `yarim.guc` | Ara kemiği koltuk altında ve kasıkta kısar. Her yerde tam güç koltuk altını sivriltti, kaba eti çizgiledi | 0,1–1 ve 0,15–1 |
| `yarim.ek` | Yalnız kalça bölgesine ek yumuşatma | 10 tur |
| `yarim.son` | Ara kemikten sonra son yumuşatma. Kısa, kalın uzuvda dirseği eritir: 8'de 0,74, 4'te 0,78, 1'de 0,85 | 4 (köpek ve kısa kol 1–2) |
| `govde` | Kolun gövdeye yayılan payını keser, gövdeyi omurga boyunca yeniden dağıtır (`uzuv_siniri`, `govde_ver`) | kullanılmaz; tombul gövdede gerekir |
| `burma` | `dict(kemik={'LowerArm': 'Hand'}, n=2)`: ön kola `LowerArmTwist1/2` ekler, elin kendi eksenindeki dönüşünün 1/3 ve 2/3'ünü alırlar. Yazılmazsa eklenmez | insan ve maymunsu elde açık; `n=1` 150°'de çapı 0,80'e indirir |
| `tam` | Topuk %100 ayağa. %30'u baldırdayken çömelmede 3 cm kaydı | z 0,045–0,095 m |

- **Metre değerleri 1,7 m'lik insana göredir.** Başka boyda uzuv kalınlığıyla ölçekle: `orta` geçişi ≈ uyluk çapının 0,8'i. `yum`, `son`, `ek` ise halka turudur: ağ iki kat sıksa turu iki katına çıkar.
- `yarim.guc` alt sınırı 0,1 kaslı insan içindir. Yuvarlak gövdede 0,5'ten başla.
- **Sınamada Preserve Volume kapalıdır**, `yaz` böyle kurar. Açıkken Blender güzel gösterir, Unity göstermez.
- Ara kemik deri kemiğidir, FBX'e gider; onu süren kısıt gitmez. Unity'de `klipler` ile çıkan Generic klip hareketi zaten taşır, betik gerekmez. Humanoid klip onu atar: `blendwright:animation`'un `KlipAyar.cs`'siyle koru (FBX'in yanında `.json` ister) ya da karaktere `YarimKemik.cs` ekle. Bu eğrisi olmayan klipte de (başka karakterden aktarılan) yol `YarimKemik.cs`'dir. Uzakta duran basit düşmana ara kemik koyma: `yarim=None`.
- Uyluklar ağda kasığa kadar ayrı değilse `kasik_ac`; asıl yeri bake'ten önce, retopolojide.
- Isı yöntemi tutmazsa (`agirliksiz nokta > 0`; ayrı parçalar, açık uç): `agirla(..., vekil=.012)`. Voksel kopyaya ağırlık verip asıl ağa aktarır; sayı, iki uzuv arasındaki boşluktan küçük olsun. Kopya bir parçayı kaybederse ya da tutmazsa durup söyler.
- Üst üste geçen ayrı parça (kol borusu, zırh) eklemde aralanır; ağırlık bunu kapatmaz. Parçayı birleştir ya da üst üste bindir.

## Poz sınaması

- İnsanda en az: kol yana, yukarı, öne; dirsek 90 ve 135; bilek; yumruk; uyluk öne, geri, yana; diz 90 ve 135; çömelme; öne eğilme. Dört ayaklıda: her bacak ileri-geri, baş, kambur, kuyruk, oturma.
- **Her poza `YON` ver.** Kol arkaya giderken bile hacim ve incelme sayısı normal çıktı; hatayı görsel yakaladı.
- `uzakta`: oynayan uzuvdan 4 yarıçap uzaktaki kayma. Boyun %2'sini geçerse sızıntı sayılır (onaylı gövdede en çok %1,6); kol kalkınca karnın ya da kafanın sürüklendiğini bu yakalar.
- `sina` ve `poz_sayfasi` IK'yi geçici kapatır. Elle poz kurarken önce `ik(arm, kontrol, 0)`; IK açıkken döndürdüğün kemik kıpırdamaz.
- `don(arm, kemik, derece)` menteşe; `'Y'` kendi ekseninde burma; `X/Y/Z` vektörü dünya ekseni.
- İncelme yalnız bükülmenin dış yüzünde ölçülür. Onaylı değerler: omuz 0,82–0,97, dirsek135 0,87, diz135 0,83, çömelme hacmi −%4,9.
- Yakın kadraj aç: omuz önden ve arkadan, dirsek yandan, kasık önden ve alttan, kaba et arkadan, yumruk.

## Hareket ve çıkış

```python
animasyon(arm, 'Bekle_Loop', KARE1, dongu=True); animasyon(arm, 'Kacin_L', KARE2)
fbx(C + '/Kar.fbx', arm, [o, o1], klipler=['Bekle_Loop', 'Kacin_L'])      # tek dosya, iki klip; yanına Kar.json
unity_kontrol(C + '/unity_kontrol.json', o, 'Kar.fbx', {'Bekle_Loop': [0, 30], 'Kacin_L': [0, 6, 14, 24]}, insan=True)
```

- `klipler` verilmezse yalnız bağlı hareket gider ve `NOT: … yalnız` satırı çıkar; o satırı görünce dur, eksik var mı bak.
- Çok kareli gerçek oyun hareketi (yürüyüş, koşu, yumruk) için `blendwright:animation`. Buradaki `animasyon` rig'i denemek içindir.

## Belirti → düzeltme

| Görünen | Sebep | Düzeltme |
|---|---|---|
| Kasıkta perde | Orta çizgi bacaklarda ya da uyluklar yapışık | `orta`; ağda `kasik_ac` |
| Çömelmede kasık sivri sarkıyor | `orta` tabanı 0 | 0,2. 0,5'te tek bacak yine gerer |
| Koltuk altı sivri, kaba et çizgili | Ara kemik orada tam güçte | `yarim.guc` ile kıs, `yarim.ek` ile yumuşat |
| Dirsek, diz dıştan eziliyor | Ara kemik yok ya da halka az | `yarim.ust`; ağda eklem başına 3 halka |
| El oynayınca bacak oynuyor | Isı komşuya sızmış | `ayri` grubuna ekle; duruşta eli uyluktan uzak tut |
| Kol kalkınca karın, sırt ya da kafa sürükleniyor (`uzak yer surukleniyor`) | Kolun payı gövdeye yayılmış; `orta` bunu çözmez | `agirla(govde=dict(zincir=[…], sinir={'UpperArm': uzuv_siniri(omuz, bilek, r, gec)}))` |
| `bolgesi neredeyse bos kemik` | O yeri komşu kemik almış ya da ağ orada yok | Gövde kemiğiyse `govde`; ağ yoksa (kafasız gövdede Head) normal |
| Çene boyunla dönüyor | Kafa karışık ağırlıkta | Aynı ağdaysa `tam=[('Neck','Head',f)]`; ayrı nesneyse `rijit` |
| Saç, göz, kask esniyor | Rijit parça karışık ağırlıkta | `rijit` (bütün nesneyi tek kemiğe yazar) |
| Çömelince topuk kalkıyor | Topukta baldır payı | `tam=[('LowerLeg','Foot',…)]` |
| Bilek burunca şeker kâğıdı | Tek kemik burulmayı taşıyor | `agirla(burma=…)`. 150°'de bileğin en dar çapı 0,29 → 0,91 |
| Unity Humanoid'de ön kol fazla burulu | Unity'nin kendi `lowerArmTwist` payı (0,5) burma kemiğine ekleniyor | 0 yap (`KlipAyar.cs` ve `Dene.cs` yapar) |
| Humanoid'de burma, ara ya da yüz kemiği kıpırdamıyor | Humanoid klip insan kemiği olmayanı almaz | `blendwright:animation`'un `KlipAyar.cs`'si (maskede `Hips` altını açar) ya da betikle sür |
| Göz kapanınca kapak göze batıyor | Kapak düz iniyor | Göz merkezi çevresinde döner, açı sütun sütun (`kapak_acilari`) |
| Açık ağız baklava gibi | Çene payı köşeye doğrusal iniyor | `yuz.py`'deki eliptik dudak payı |
| Ağız açılınca çene altı yırtılıyor | Çene ile boyun arası keskin | `yay` ile yumuşak dolgu |
| Unity'de kapalı göz kapağı koyu | Normal kemikle döner, kapak ise gözün üstünde kayar | `kapak_normali` + `sekil_json` + `KapakNormal.cs` (`references/tr/unity.md`) |
| Unity'de göz köşesinde delik | Yüz ters; Unity arka yüzü çizmez, Blender gösterir | Unity yakın planına bak, `serit(ters=…)` |
| `TERS YONE gidiyor` | Pozun işareti ya da kemiğin bükülme yönü ters | Önce `K`'deki yön, sonra derece işareti |
| `IK acilinca durus bozuluyor` | Uzuv düz ya da yön kemiği yanlış | Eklemi 1–2 cm öne/arkaya çek |
| Unity'de eklem Blender'dan ince | Ara kemik oynamıyor (`KlipAyar.cs`'siz Humanoid ya da eğrisi olmayan klip) ya da Preserve Volume açık kalmış | `KlipAyar.cs` ya da `YarimKemik.cs` |
| Kalça inip kalkmıyor, çömelme yok | `Hips` konumuna anahtar yazılmamış (kemik artık `Root`'un çocuğu) | `anahtarla` kullan ya da `use_connect` denetimi |
| Unity'de klip eksik | `fbx` `klipler` olmadan çağrılmış | `klipler=[…]` ya da `'hepsi'` |
| Humanoid'de karakter kayıyor | Kök hareketi klipten ayrılmış | Bake Into Pose üçü de açık, Original |

## Teslim

1. `TOPLAM SORUN YOK` çıksa da `ozet` ve `yakin` görsellerini aç.
2. Kullanıcıya poz sayfasını, yakın planı ve varsa hareket videosunu gönder; kalan kusuru yaz.
3. Gerçek oyun projesine alma onaydan **sonra**. Deneme `unity_dene.py`'nin boş projesinde yapılır.
4. Kullanıcının düzeltmesini yukarıdaki tabloya bir satır olarak ekle.

## Sınır

- Onaylı gövdede kalanlar: kol tam yukarıda omzun arkasında küçük çukur; dirsek ve diz tam kapanınca iç yüzde kat (deri deriye değiyor).
- Bacaksız tombul yaratıkta kalanlar: kol tam yukarıda omuz üstünde küçük kıvrım, koltuk altında çentik.
- Ayrı parçalı model yalnız basit bir robotta sınandı.
- Yüz tek bir insan kafasında denendi (kafa gövdeye bağlı değil; LOD, UV, doku, kırışık ve düzeltme şekli yok). Yüz Humanoid avatarda denenmedi. Başka kafada `YarimKemik.cs`'deki `kapakAcisi` elle girilir.
- `yuz_sina` denenen kafada poz başına 1-6 ters üçgen yazar (dudak ve kapak kıvrımı, 29 bin üçgende); Unity yakın planında görünmüyor. Sayı artarsa bak.
- Kapak normali yalnız göz kırpmaya göre düzeltilir: yarı kapalıda ortalama 1,2°, kızgında 2,4°, aşağı bakışta 4,2° sapma kalır, gözle görünmüyor.
- Mixamo ve başka hazır animasyon, gerçek bir oyun projesi, kuş, balık, altı bacaklı denenmedi.
