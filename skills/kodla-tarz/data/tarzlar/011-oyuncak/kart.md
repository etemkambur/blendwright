# 11 - Oyuncak / Parlak Plastik (Toyetic Glossy Plastic)
- Aile: Stilize 3B Oyun ve Karakter Estetiği [yorum]
- Tek cümlede tarz: enjeksiyon plastiği parlaklığı, güvenli yuvarlak kenar, eklem yeri görünen modüler parça ve vitrin figürü rengi [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 9 (Dijital Kil) elle bastırılmıştır, parmak izi ve çukur taşır, parçaları kaynaşır. 11 kalıptan çıkmıştır: yüzey cam gibi düzdür, parçalar arasında ince bir ek çizgisi ya da eklem vardır, parlama kesintisiz şerittir [yorum].

**9 ile ayırma testi:** 80x80 px düz yüzey parçasında ince pürüz burada **0.7** (`02-vucut.png` eldiven), **0.9** (`03-nesne.png` kuyruk) ve **2.2**'dir (`01-yuz.jpg` yanak, fotoğraf kumu dahil); aynı ölçü 9 numaranın kilinde 7.2-8.9 çıkar (9 kartı, Yüzey). Gözle: iki parçanın buluştuğu yere bak, ek çizgisi varsa oyuncak, sürülmüşse kil [yorum].

Üç kol var: **gerçek oyuncak** (`01-yuz.jpg`), **parlak robot** (`02-vucut.png`, `03-nesne.png`) ve **tuğla dünyası** (`04-mekan.jpg`; daha köşeli, daha az parlak) [yorum].

## Oran
- Astro Bot **2.1 baş**: kask tepesi y146, kask altı y687, ayak ucu y1309 (`02-vucut.png`); anten sayılmadı, kask başın kendisidir [ölçüldü].
- Bacakları açık durduğu için bu boy, dik duruşa göre biraz kısa çıkar [yorum].
- Işıklı göz / ekran eni **0.22**: göz x612-x721, ekran x501-x1006 (`02-vucut.png`). Yüz hafif dönük olduğu için `goz_yuz` alanı boş bırakıldı [ölçüldü].
- El/yüz oranı ölçülmedi: `02-vucut.png`'de eller eldivenle kaplı [yorum].
- Gövde baştan dar bir fıçıdır; kol ve bacak ince bir mafsalla başlar, ortada şişer, uçta daralır (`kit/eklem.png`) [yorum].
- `01-yuz.jpg`: boyun kısa bir silindirdir, burun ve kulak yoktur; göz iki oval, ağız tek yaydır [yorum].

## Form
- Köşelilik 0.25: robot ve figür yuvarlak, tuğla köşelidir; ama tuğlanın kenarı da çok dar yuvarlatılmıştır (`kit/tugla-eki.jpg`) [yorum].
- Ayrıntı 0.45: büyük formlar boştur, ayrıntı eklem, vida, düğme ve ızgarada toplanır (`03-nesne.png` x680 y760) [yorum].
- Her parça ayrı kalıptan çıkmış gibidir: gövde, mafsal, bant ve ayak ucu üst üste geçer (`kit/eklem.png`) [yorum].
- Saç da tek plastik parçadır; ucu yuvarlak dişlerle biter, tel yoktur (`01-yuz.jpg` x860 y700) [yorum].
- Tuğlalar arasındaki ek **2.5 px**, yani tuğla sütununun eninin **%2.7**'si (`04-mekan.jpg` x650 y440) [ölçüldü].
- Ölçü birimi görünür: aynı düğme her tuğlada aynı boydadır (`kit/tugla-eki.jpg`) [yorum].

## Gölge ve ışık
- Gölge kesintisiz geçer (golge_ton 0), yumuşaklık 0.80 [yorum].
- Yeşil plastikte üst ışık **#47D75F** (`02-vucut.png` x330 y650), taban **#30CE5C** (x400 y570), alt gölge **#0F4B03** (x480 y900) [ölçüldü].
- Gölge griye kaçmaz: yeşilin doygunluğu 77'den 96'ya çıkar, renk açısı 136°'den 110°'ye, sarı yeşile kayar [ölçüldü].
- Beyaz plastikte ışık **#E9E1DE** (`02-vucut.png` x700 y190), gölge **#6D6761** (x850 y980); gölge hafif sıcak gridir [ölçüldü].
- Parlama kesintisiz ve kendi renginden kopuktur: berede siyah **#030302** yanında **#FEFFE5** (`01-yuz.jpg` x510 y380 ve x920 y260) [ölçüldü].
- Yansıma ışığın biçimini taşır: ekranın üst kenarında ince kavisli mavi şerit durur (`02-vucut.png` x820 y225) [yorum].
- Kenar ışığı 0.55: kaskın sol kenarında turkuaz, sağında beyaz ince şerit (`02-vucut.png` x560 y230) [yorum].
- Tuğlada parlama solgundur: silindir üstünde **#C3B079** (`04-mekan.jpg` x920 y970) [ölçüldü].

## Çizgi
- Kontur yoktur (kontur 0); kalınlık ve renk boştur [yorum].
- Çizgi işini ek yeri görür: parça sınırında dar koyu oyuk, yanında açık kenar parıltısı vardır (`kit/tugla-eki.jpg`) [yorum].
- Yüz çizgi değil baskıdır: göz, ağız ve sakal noktası düz mürekkeple basılıdır, kenarı keskindir (`01-yuz.jpg`) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **53.5/100**, parlaklık **58.0/100**, kontrast (V p95 eksi p5) **95.7/100**. İki görsel saydam zeminli ölçüldü [ölçüldü].
- Kodla ayrılan ana renkler: #555EA5 (%26.7), #0C0B07 (%17.2), #373D56 (%11.9), #D2E5F9 (%11.8), #887668 (%10.6), #973107 (%7.2) [ölçüldü].
- Beyaz gövdeye tek ana renk eklenir: göğüs **#003DAC** (`02-vucut.png` x900 y780), kuyruk **#0070FA** (`03-nesne.png` x330 y540) [ölçüldü].
- Işıklı parça en açık doygun renktir: **#0ADBFA** (`03-nesne.png` x860 y545); gövdenin altı koyu gridir: **#494136** (x900 y720) [ölçüldü].
- Kazak kırmızısı **#FF2A1D** (`01-yuz.jpg` x1060 y1480), yüz ışığı **#FF8C35**, yüz gölgesi **#873203**; fotoğraf sarı ampul ışığındadır, renkler sıcağa kaymıştır [ölçüldü].
- Tuğlada her parça tek renktir: zeytin **#9E8236**, sarı **#EECB4B**, fon **#6061A4** (`04-mekan.jpg`) [ölçüldü].

## Yüzey
- Doku 0.05: boya, fırça ve kumaş izi yoktur; düz plastik pürüzü 0.7-2.2 arasındadır [yorum].
- Deri ceket bile kalıplanmış plastiktir: pürüzü baskı desenidir, kırışığı yuvarlaktır (`01-yuz.jpg` x400 y1540) [yorum].
- Kullanılmışlık izi çok ince çiziktir ve yalnız parlama içinde görünür (`kit/tugla-eki.jpg` gri taş üstü) [yorum].
- İkinci malzeme az kullanılır: mafsalda krom, ekranda siyah cam, tabanda mat gri (`kit/eklem.png`, `03-nesne.png`) [yorum].

## 2B'de kodla yapmak için
1. Figürü 2.1 baş kur; başı, gövdeyi ve her kol parçasını ayrı yuvarlak şekil olarak çiz [ölçüldü].
2. Parçalar arasında boşluk bırak: koyu ince oyuk, parça eninin %2.7'si [ölçüldü].
3. Her parçaya tek renk ver; gölgeyi aynı renk tonunda koyult (#30CE5C → #0F4B03), gri karıştırma [ölçüldü].
4. Parlamayı kenarı temiz, kavisli tek şerit olarak koy; koyu plastikte neredeyse beyaz yap (#FEFFE5) [ölçüldü].
5. Siluetin bir kenarına #0ADBFA renginde 2-4 px kenar ışığı çek [yorum].
6. Göz, ağız ve deseni düz baskı gibi en üste koy; gölge altından geçsin [yorum].
7. Yüzeye gürültü ve doku ekleme; ayrıntıyı vida, düğme ve ızgarada topla [yorum].
8. Zemine figürün soluk yansımasını koy (`02-vucut.png` ayak altı) [yorum].

## Blender'da 3B yapmak için
1. Her parçayı ayrı nesne yap: gövde, mafsal küresi, bant, uç; hiçbirini `Remesh` ile kaynaştırma [yorum].
2. Kenarı `Bevel` ile yuvarla: robotta parça eninin %10-20'si, tuğlada %1-2'si, `Segments` 3-4; üstüne `Subdivision Surface` 2 (denenmedi) [yorum].
3. Parçalar arasında parça eninin %2.7'si kadar gerçek boşluk bırak; koyuluğu ışık kendisi yapar [ölçüldü].
4. `Principled BSDF`: `Metallic` 0, `Roughness` 0.15-0.25, `IOR` 1.5, `Coat Weight` 0.3, `Coat Roughness` 0.05; `Bump` bağlama (denenmedi) [yorum].
5. Renkli plastikte `Subsurface Weight` 0.05 kullan; tuğlada `Roughness` 0.30 ve yalnız `Roughness`'a bağlı çok ince çizik dokusu (denenmedi) [yorum].
6. Göz ve ağzı ayrı UV'li `Image Texture` maskesiyle bas, `Interpolation` `Linear`; ışıklı gözde `Emission` #0ADBFA, gücü 3-5 (güç denenmedi) [yorum].
7. Işık: üstte uzun dar `Area` (yansıyan şerit bundan çıkar), önde yumuşak dolgu, arkada iki yanda turkuaz ve beyaz kenar ışığı (denenmedi) [yorum].
8. Fon tek renk olsun (#6061A4 gibi), zemin `Roughness` 0.2 ile hafif yansıtsın; kamera 70-85 mm. Yansıma boşsa dünya ışığına stüdyo `HDRI` koy (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Pürüzsüz plastik ve kesintisiz parlama şeridi [kaynakta yazıyor].
2. Eklem ve ek yeri görünen ayrı parçalar (ek, parça eninin %2.7'si) [ölçüldü].
3. Yuvarlatılmış güvenli kenar ve parça başına tek doygun renk [kaynakta yazıyor].

## Bozan 3 hata
1. Yüzeye çukur, parmak izi ya da gürültü koymak: 9'a (Dijital Kil) kayar [yorum].
2. Parçaları kaynaştırmak: oyuncak değil, 115'e (Supercell) benzeyen yumuşak karakter olur [yorum].
3. Yansıyacak ışık koymamak: plastik mat ve gri kalır [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: beredeki parlamanın deseni silmesine, yüzün yalnız baskı olmasına bak [yorum].
- `02-vucut.png`: diz ve omuz mafsalına, kaskın kenarındaki turkuaz şeride bak [yorum].
- `03-nesne.png`: beyaz, mavi, siyah cam ve kromun ayrı parçalarda durmasına bak [yorum].
- `04-mekan.jpg`: tuğla eklerine ve kenarlardaki ince açık çizgiye bak [yorum].

## Eksik ya da emin olunmayan
- Ön, yan ve arka görünüş yok: adaylarda aynı figürün üç açısı bulunmuyor.
- `goz_yuz` ve `el_yuz` boş: iki yüz de hafif dönük, eller eldivenli.
- Boy tek figürden, geniş duruşlu Astro Bot'tan ölçüldü. Playmobil ve LEGO figürü baştan ayağa görünmüyor.
- Destek görselleri yeni eser değil, aynı üç kaynağın yakın kesitidir; toplam dört aday vardı.
- `01-yuz.jpg` gerçek oyuncak fotoğrafıdır, sıcak ışık renkleri kaydırır; arkadaki bulanık figürler renk ortalamasına girer. Çekim yılı bulunamadı.
- Pürüz ölçüsü piksel üstündendir; görselin ölçeği ve sıkıştırması değiştirir. Yalnız kaba karşılaştırma için kullan.
- Astro Bot görsellerinin tam sayfa adresi kayıtlarda yok, sitenin ana adresi yazıldı.
