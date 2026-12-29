# 006 - Yarı Gerçekçi (Semi-Realistic)
- Aile: Stilize 3B Oyun ve Karakter Estetiği [yorum]
- Tek cümlede tarz: Anatomi, ölçek ve mimari gerçeğe yakın kalır; yüz ayrıntısı, doku gürültüsü ve renk geçişleri okunurluk için bilerek sadeleştirilir [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 3 (Stylized PBR) ile malzemeyi ve kesintisiz gölgeyi paylaşır; 6'da vücut ve nesne oranı gerçeğe daha yakındır, abartı yüzde ve renkte kalır. 2 (Hand-Painted) ışığı dokuya boyar; 6'da ışık sahneden gelir [yorum].

## Oran
- Boy ayakta figürden ölçüldü: Miks önden **8.6 baş** (`gorunus/on.png`, saç tepesi yaklaşık y24, çene y115, ayak y805; 781/91), yandan **8.5 baş** (`gorunus/yan.png`, saç tepesi yaklaşık y25, çene y118, ayak y811; 786/93). Ortalama **8.5** [ölçüldü].
- Saç tepesi kapüşonun altında kaldığı için boy değeri yaklaşıktır; 0.3 baş kadar oynayabilir [yorum].
- Gerçek yetişkin yaklaşık 7.5 baştır; 8.5, uzun boylu kahraman oranıdır. Tarzın kendisi 7.5-8.5 arasında kalır [yorum].
- Göz/yüz eni `01-yuz.jpg` (Elizabeth): 59/236 = 0.25 ve 73/236 = 0.31, ortalama **0.28**; kirpik dahildir. Gerçekçi 0.20'den büyük, çizgi filmden küçüktür [ölçüldü].
- Miks'te aynı oran 18/57 = 0.32'dir (`gorunus/on.png` y70); yüz yalnız 57 piksel olduğu için kabadır [ölçüldü].
- Omuz genişliği baş boyunun **2.0** katıdır (181/91, `gorunus/on.png` y155). 3 numaradaki gibi şişirilmiş omuz yoktur [ölçüldü].
- Bacak boyu (kasıktan ayağa) tam boyun **%44**'üdür (347/781, `gorunus/on.png` kasık y458); bol pantolon kasığı aşağıda gösterir [ölçüldü].
- El/yüz oranı ölçülmedi: Miks'in eli kıvrık ve eldivenli, saç çizgisi kapalı [yorum].

## Form
- Köşelilik 0.35: beden ve yüz yumuşak geçişlidir; köşe yalnız kapüşondaki üçgen desende, kemerdeki cihazda ve makinede vardır [yorum].
- Ayrıntı 0.60: kas ve kumaş kıvrımı doğru yerdedir ama sayısı azaltılmıştır. Miks'in kolunda pazı, dirsek ve ön kol geçişi okunur, damar ve tüy yoktur (`02-vucut.png`) [yorum].
- Yüzde seçilmiş abartı: iri göz ve göz bebeği, temiz kaş, küçük burun; elmacık ve çene gerçekçi yerindedir (`01-yuz.jpg`) [yorum].
- Saç büyük kütledir, dış kenara az sayıda ince tel eklenir (`01-yuz.jpg` alına düşen perçem) [yorum].
- Mimaride gerçek ölçü korunur; pencere, kiremit ve kemer doğru orandadır, kir ve kırık azdır (`04-mekan.jpg`) [yorum].

## Gölge ve ışık
- Sayılabilir gölge basamağı yoktur, geçiş kesintisizdir (golge_ton 0) (`01-yuz.jpg` yanak, `02-vucut.png` kol) [yorum].
- Ten gölgesi **#BF8768** (`gorunus/on.png` x300 y268, kol), aydınlık ten **#F2BD93** (x282 y222) [ölçüldü].
- Tende gölge koyulaşırken kızarır: renk açısı 27°'den 21°'ye iner, doygunluk 39'dan 46'ya çıkar, parlaklık 95'ten 75'e iner [ölçüldü].
- Loş sahnede ten yine kırmızıya döner: Elizabeth'in aydınlık yanağı **#B49A9D** (`01-yuz.jpg` x290 y390), alın kenarı gölgesi **#5B3533** (x468 y290) [ölçüldü].
- Dış mekânda gölge mora kayar: aydınlık kule duvarı **#A15F67** (`04-mekan.jpg` x990 y300), gölgedeki duvar **#885665** (x314 y644) [ölçüldü].
- Geçiş yumuşaklığı 0.75; yalnız binaların yere düşürdüğü gölge keskin kenarlıdır (`04-mekan.jpg`) [yorum].
- Kenar ışığı 0.50: Elizabeth'in yüzünde ana ışık soğuk ve zayıf, kenar ışığı turuncudur, **#A43B15** (`01-yuz.jpg` x478 y410) [ölçüldü]. Miks'in sunumunda belirgin kenar ışığı yoktur [yorum].

## Çizgi
- Dış çizgi (kontur) yoktur; formu ışık, renk farkı ve arkadaki zemin ayırır (`01-yuz.jpg`, `03-nesne.jpg`) [yorum].
- Miks'in çevresindeki ince hat tarzın çizgisi değildir, resmî sayfanın sunum halesinden kalmıştır [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **36.2/100**, parlaklık **49.8/100**, kontrast (V p95 eksi p5) **77.3/100**; saydam zemin sayılmadı [ölçüldü].
- Kodla ayrılan ana renkler: #1F212E (%18.7), #827EA2 (%16.1), #4D3443 (%14.1), #615577 (%13.3), #AD9DB6 (%10.1), #8B534F (%8.6), #EABC9D (%7.3) [ölçüldü].
- Koyular nötr siyah değildir: lacivert (#1F212E) ya da mor-kahve (#4D3443) taraftadır. Koyu mor ile sıcak ten ve altın karşılıklı durur [ölçüldü].
- Karakterde iki renk ailesi vardır: sıcak kumaş **#FEF590** (`gorunus/on.png` x170 y175) ve bordo yelek **#8E5253** (x206 y308), soğuk pantolon **#6D5085** (x150 y430) [ölçüldü].
- Mekân karakterden soluktur: tek tek ölçülen doygunluk mekânda 25.4, vücutta 41.7'dir. Karakter bu farkla öne çıkar [ölçüldü].

## Yüzey
- Doku 0.50: kumaş dikişi, hafif deri lekesi ve kiremit sırası görünür; gözenek, ince lif ve gürültü bastırılmıştır (`01-yuz.jpg` yanak, `04-mekan.jpg` çatılar) [yorum].
- Ten yumuşaktır, gözenek yerine birkaç küçük leke taşır (`01-yuz.jpg` yanak) [yorum].
- Metal ve cilalı ahşap ortam ışığını dar bantlar hâlinde yansıtır: zeplinin aydınlık sarı yüzeyi **#F5B676** (`03-nesne.jpg` x500 y120), aynı gövdenin koyu paneli **#532A33** (x500 y400) [ölçüldü].
- Kumaş mattır; pantolon ışıkta **#6D5085**, bacak içinde **#30253C** olur (`gorunus/on.png` x150 y430 ve x130 y625) [ölçüldü].

## 2B'de kodla yapmak için
1. İskeleti gerçek anatomiyle kur: boy 7.5-8.5 baş, omuz 2.0 baş boyu; elleri ve ayakları büyütme [yorum].
2. Yüzü gerçekçi yerleştir, sonra yalnız gözü büyüt: göz/yüz 0.28 [ölçüldü].
3. Her malzemeye taban renk ver, kontur çizme [yorum].
4. Işık geçişini kesintisiz yap; ten gölgesini #F2BD93'ten #BF8768'e indir, yani koyulaştırırken renk açısını 6° kırmızıya kaydır [ölçüldü].
5. Koyu alanları siyah yerine #1F212E ya da #4D3443 yönünde doldur [ölçüldü].
6. Loş sahnede tek bir sıcak kenar ışığı ekle, ana ışığı soğuk tut [yorum].
7. Dokuyu büyük leke, dikiş ve sıra düzeyinde bırak; gözenek ve gürültü ekleme. Mekânın doygunluğunu karakterden düşük tut [yorum].

## Blender'da 3B yapmak için
1. Vücudu gerçek anatomi referansıyla kur, kas ve kıvrım sayısını azalt; önce 8 baş boyla başla [yorum].
2. Yüzde yalnız göz yuvasını ve göz küresini büyüt; burun, elmacık ve çeneyi gerçek yerinde tut [yorum].
3. Her malzemeyi `Principled BSDF` ile yap. Denenmemiş başlangıç değerleri: ten Roughness 0.5, kumaş 0.85, deri 0.55, pirinç Metallic 1 ve Roughness 0.3 [yorum].
4. Tende `Subsurface Weight` 0.15 ile başla (denenmemiş); hedef gölge #F2BD93'ten #BF8768'e kaymadır [yorum].
5. Doku haritasında ince gürültüyü sil: normal haritasında dikiş, kıvrım ve büyük kırışık kalsın, gözenek kalmasın [yorum].
6. Işık: soğuk ve geniş bir ana ışık, arkadan dar ve sıcak bir kenar ışığı, zayıf mor-mavi dolgu [yorum].
7. `Freestyle` ve ters çevrilmiş kabuk konturu kullanma [yorum].

## Olmazsa olmaz 3 özellik
1. Beden ve mekân gerçek ölçüsündedir; omuz 2.0 baş boyudur, abartı gözdedir (0.28) [ölçüldü].
2. Gölge kesintisizdir ve tende kırmızıya, dış mekânda mora kayar [ölçüldü].
3. Malzeme gerçek gibi davranır ama gözenek ve gürültü yoktur [yorum].

## Bozan 3 hata
1. Omzu, eli ya da kafayı büyütmek: 3 numaraya kayar [yorum].
2. Gözenek, kıl ve ince kir eklemek: düz gerçekçiliğe kayar, yüz ürkütücü durabilir [yorum].
3. Koyuları nötr siyah yapmak: mor-lacivert derinlik kaybolur [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: göz/yüz oranına (0.28), gözeneksiz tene ve sağ kenardaki turuncu ışığa bak. Sahne loştur, ten rengi için `gorunus/on.png` daha doğrudur [yorum].
- `02-vucut.png`: gerçek kol anatomisine ve az sayıda ama doğru yerdeki kumaş kıvrımına bak [yorum].
- `03-nesne.jpg`: zeplinde sıcak ışıklı yüzey ile bordo-mor koyuların karşıtlığına ve dar metal yansımalarına bak [yorum].
- `04-mekan.jpg`: gerçek ölçülü binalara, mor gölgeye ve karaktere göre soluk renge bak [yorum].

## Eksik ya da emin olunmayan
- Dört ana görsel iki eserden gelir: BioShock Infinite (yüz, nesne) ve Valorant (vücut, mekân). Araştırmada adı geçen Life is Strange örneklenmedi [yorum].
- Miks figürü küçüktür (boy 790 piksel). Yüz ve el ölçüleri bu yüzden kabadır; büyütülmedi.
- `02-vucut.png` ve üç görünüşün koyu mor zemini tarafımızdan saydam yapıldı. Çevrede kalan ince açık hat sunum halesidir, tarzın kenar ışığı ya da konturu değildir.
- `03-nesne.jpg` tek nesne değil, bulutlu bir sahneden zeplin kesitidir; renk ortalamasına gökyüzü de girer. Sol kenarda başka yapılardan parçalar görünür [yorum].
- `04-mekan.jpg` kuşbakışı bir tanıtım görselidir, göz hizasından iç mekân örneği yoktur. Özgün PNG, JPG'ye çevrildi.
- Roughness, metallic ve subsurface değerleri başlangıç önerisidir, denenmedi [yorum].
