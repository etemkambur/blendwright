# Eklem yerleri ve elle ağırlık

Kaynak: beş video ve gövde denemesi. [video] hoca söyledi, [kare] kareden ölçüldü, [ek] öneri. **Videoların hiçbiri kaslı gövdede omuz, koltuk altı ve kasık çözümü göstermiyor;** o bölgeler için SKILL.md'deki denenmiş ayarlar geçerli.

## Eklem nereye

| Kemik | Ebeveyn | Baş (eklem) yeri | Kaynak |
|---|---|---|---|
| Hips | (root) | Orta çizgi, kalça eklemleri hizası ya da az üstü | [video] yer, [ek] hizası |
| Spine, Chest, UpperChest | zincir | Hips-boyun dibi arası 4 parça: 0.23/0.21/0.26/0.30; yandan omurga eğrisini izler, kesitin ortasının biraz arkasında | [kare] pay, [ek] eğri |
| Neck | UpperChest | Boyun dibi, C7 hizası | [kare] |
| Head | Neck | Kulak memesi/çene köşesi yüksekliği, kafa derinliğinin ~%54'ü | [kare] |
| Shoulder.L | UpperChest | Köprücük iç ucu, boyun dibinin yanında | [kare] |
| UpperArm.L | Shoulder.L | Omuz hizası yarı genişliğinin ~0.77'si; deltoidin **içinde**, akromiyonun 2-3 cm altında | [kare] oran, [ek] cm |
| LowerArm.L | UpperArm.L | Dirsek kesitinin ortası; hafifçe **arkada** (üst kol = ön kol boyu) | [video]+[kare] |
| Hand.L | LowerArm.L | Bileğin en dar kesitinin ortası; ucu orta parmak boğumuna | [ek] |
| Parmaklar ×5, 3'er | Hand.L | Boğum merkezleri: sırttaki çıkıntının **altında**, kesit ortasında. Baş parmağın ilk eklemi bilek yanında, tenarın içinde | [video] hacim ortası, [ek] yer |
| UpperLeg.L | Hips | Yarı kalça genişliğinin ~0.47'si yanda; kasık kıvrımı yüksekliğinde | [kare]+[ek] |
| LowerLeg.L | UpperLeg.L | Diz kapağı ortası hizasında kesit ortası; kalça-bilek çizgisinin ~0.03-0.05 bacak boyu **önünde** | [kare] |
| Foot.L | LowerLeg.L | Bilek kemikleri (malleol) hizası, yerden ~0.08 bacak boyu; topuktan ayak boyunun %25-30'u | [kare] yükseklik, [ek] derinlik |
| Toes.L | Foot.L | Ayak topu (parmakların bükülme çizgisi), ayak boyunun ~%70'i | [ek] |

- Eklem kesit ortasıdır: ekleme yakın dilimin sınır kutusu merkezi. Nokta ortalaması sık bölgeye kayar.
- Önden kalça-diz-bilek düz çizgi [video]. Kaslı bacak dıştan eğri görünse de kemik düz.
- Bağlama duruşu ~45° A-poz. El uyluktan, bacaklar birbirinden uzak: sızıntı buradan gelir [kare].
- Saç, kuyruk, kulak: kemiğin başı dönme noktasında, kafanın ya da kalçanın çocuğu [video].

## Başka gövdeler

Bacaksız, tombul, kısa kollu yaratıkta denendi:

- **Kök** gövdenin tabanında başlar; taban `Hips`'te kalır ki yerde kaymasın. Omurga `Hips, Spine, Chest, Head` yeter.
- **Omuz kemiği şart değil.** Boynu olmayan gövdede kaldırmak ve kol eklemini gövde yüzeyine yaklaştırmak gerilmeyi 2,4 kattan 1,4'e indirdi.
- **`govde` ayarı gerekir.** Isı yöntemi kolu karnın yanına kadar yayar. `uzuv_siniri(omuz, bilek, r, gec, once)`: `r` ≈ kol yarıçapının 1,3–1,5 katı, `gec` ≈ kol yarıçapı, `once` ≈ omuzun gövdeye girdiği pay. Yaratıkta (boy 0,93 m, kol yarıçapı ~0,06) `.085, .07, .05`.
- Bacak yoksa `orta` ve `ayri` verilmez.

## Geçiş genişlikleri (elle ağırlık verilecekse)

Isı yöntemi + `agirla` onaylı gövdede bunlara gerek bırakmadı. Elle düzeltme sırası: `ad, W = agirla(…)` → `W`'yi değiştir (`ad.index('Chest')` sütunu) → `W = sinirla(yanlari_ayir(nokta(o), W, ad))` → `yaz(o, arm, ad, W)` → `denetle` → `giydir`. Elle vermen gereken bölgede başlangıç değeridir. D = eklemdeki çap, L = kemik boyu, genişlik = 1'den 0'a toplam mesafe.

| Geçiş | Genişlik | Not |
|---|---|---|
| Omurga arası | 0.3-0.5 L | Geniş ve yumuşak |
| Hips ↔ UpperLeg | 1.0-1.3 D | Düzlem **kasık kıvrımı boyunca eğik** (dış kalça yüksek, iç kasık alçak). Gluteus Hips/UpperLeg paylaşımlı, kabaca 0.5 |
| UpperLeg.L ↔ UpperLeg.R | 0 | İç uylukta karşı bacağın payı kesin sıfır; orta çizgi Hips'e ait |
| Diz | 0.6-0.8 D | Diz kapağı arada rijit kalsın (0.5/0.5 civarı); arkadaki kıvrım keskin |
| Ayak bileği | 0.5-0.7 D | Topuk %100 Foot |
| Ayak topu | 0.5 × ayak kalınlığı | Tabanda dar, üstte geniş |
| UpperChest ↔ Shoulder ↔ UpperArm | 1.0-1.2 D | Düzlem omuz başından **koltuk altına eğik**. Göğüs/lat dış kenarı: çoğu göğüste, 0.2-0.3 UpperArm. Trapez: Shoulder 0.5'e kadar. Kürek üstü UpperChest'te |
| Dirsek | 0.6-0.8 D | İç (kıvrım) dar, dış geniş; olekranon ön kola bağlı |
| Bilek | 0.5 D + twist | C5 |
| Parmak boğumu | 0.5 D | Yan parmağa sızma sıfır |
| Boyun ↔ Kafa | 0.5-0.8 boyun çapı | Çene ve kulak **%100 Head** [video: çene hatası] |
| Göz, diş, dil, saç, kask | rijit | Head %100 [video] |

Eklem düzlemine göre pay: `sm(((P - eklem) @ yon) / genislik + .5)`; `sm` ve `yumusat` `rig.py`'de. Sıra: bölgelere 1 ver → eklemde gradyan → yumuşat → `sinirla`. Yumuşatmadan sonra yine `sinirla`, yoksa beşinci kemik geri doğar.

## Burulma

`agirla(burma=…)` kurar. Kalan en küçük çap (duruş = 1,00; içe / dışa):

| | 90° ön kol | 90° bilek | 150° ön kol | 150° bilek |
|---|---|---|---|---|
| Burma yok | 0,83 / 0,82 | 0,72 / 0,71 | 0,64 / 0,63 | 0,29 / 0,29 |
| 1 kemik | 0,92 / 0,92 | 0,92 / 0,92 | 0,80 / 0,79 | 0,80 / 0,79 |
| 2 kemik | 0,96 / 0,95 | 0,96 / 0,96 | 0,89 / 0,87 | 0,91 / 0,91 |

Dirsek üstü kaymaz, el bükülmesi burma kemiğine geçmez, nokta başına en çok 4 kemik. Blender'da kısıt sürer; Unity'de klibe pişer ya da `YarimKemik.cs` sürer.

## Ne bozulur

| Poz | Bakılacak bozulma |
|---|---|
| Kol 90° yana, 160° yukarı, tam aşağı | Koltuk altı çökmesi/ağ gibi gerilme, deltoidin göğse gömülmesi, latın kopması |
| Kol öne 90° + içe çapraz | Göğüs katlanması, kürek |
| Dirsek 90° ve 140° | Dış dirsek sivri ucu kaybı, iç kıvrımda kendine girme, pazı ezilmesi |
| Bilek ±80° burulma, ±70° bükme | Şeker kâğıdı |
| Yumruk | Boğum köşesi, yan parmağın kıpırdaması |
| Uyluk öne 100°, yana 60°, geriye 25° | Kasık çökmesi, kalça şişmesi, **karşı uyluğun kıpırdaması** |
| Diz 90°, 140° | Diz kapağı ezilmesi, baldırın uyluğa girmesi |
| Çömelme (kalça+diz+bilek) | Hepsi birden |
| Omurga her kemik 20° öne/yana/burma | Belde kırık çizgi yerine düzgün eğri |
| Kafa 70° yana, 40° aşağı | **Çene boyunda kalıyor mu**, boyun incelmesi |
| Kökü taşı | Geride kalan vertex/kemik |
| FPS: silah tutma pozu, kamera gözde | Dirsek ve bilek yakın plan; kol kesiği görünmesin |
