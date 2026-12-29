# 73 - Japon Pop-Kitsch ve Superflat (Japanese Pop-Kitsch & Superflat)
- Aile: Grafik Tasarım Afiş ve Mimari Minimalizm [yorum]
- Tek cümlede tarz: Takashi Murakami estetiğine yakın; aşırı doygun, parlak, ironik ve absürt tüketim ile oyuncak kültürü görselliği [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 71 (Pop-Art) da ucuz tüketim malını konu alır ama nokta tramı, siyah kontur ve yırtık kâğıt kullanır; 73'te yüzey pürüzsüzdür, tram yoktur, kontur ya hiç yoktur ya da şeklin kendi renginin koyusudur. 67 (Bauhaus) düz renkte aynıdır ama cansız geometri dizer; 73'te bulut, silgi, ot ve tepe bile yüz taşır [yorum].

İki kol var. **Düz kol** (`01-yuz.jpg`, `04-mekan.jpg`, `kit/loco-zemin.jpg`, `kit/parappa.jpg`): kâğıt kesiği gibi tek renk şekil, gölge yok. **Oyuncak kol** (`02-vucut.jpg`, `03-nesne.jpg`, `kit/wattam.jpg`, `gorunus/*.jpg`): aynı düz desen parlak plastik üstüne basılır, gölgeyi yalnız sahne ışığı verir [yorum].

## Oran
- Prens **3.1 baş**: kafa silindirinin tepesi y133, altı y318, ayak y704; anten sayılmadı (`02-vucut.jpg`) [ölçüldü].
- Kral **8.8 baş**: saç rulosunun tepesi y75, çene y181, ayak y1006; taç sayılmadı (`gorunus/on.jpg`). Aynı ailede iki uç oran yan yanadır, ayara Prens yazıldı [ölçüldü].
- Kafa yana yatırılmış silindirdir: eni boyunun **2.5** katı, etek ucunun **2.1** katı (`02-vucut.jpg`) [ölçüldü].
- Kralın saç rulosu yüzünün **5.3** katı enindedir (`gorunus/on.jpg` y115): komiklik tek parçanın yana uzatılmasından çıkar [ölçüldü].
- Göz/yüz eni Prens'te **0.13**: iki göz de 21 piksel, yüz paneli 156 piksel (`02-vucut.jpg` y165) [ölçüldü].
- Pembe yaratıkta **0.18**: iki göz de 75 piksel, gövde 415 piksel (`01-yuz.jpg` y360) [ölçüldü].
- Ağız gözün **2.2** katı boydadır ve düz bir elipstir (`01-yuz.jpg` y428-y600) [ölçüldü].
- El/yüz oranı ölçülmedi: Prens'in eli parmaksız bir bilyedir, Kral'ın elleri kavuşuktur [yorum].

## Form
- Köşelilik 0.10: daire, hap, damla, yonca, dalgalı kenar (`04-mekan.jpg` çalılık) [yorum].
- Tek istisna komik diken: Kral'ın zikzak yakası ve üçgen burnu (`kit/kral-yuz.jpg`) [yorum].
- Ayrıntı 0.35: gövde tek parçadır; ayrıntı küçük çiçek, yonca ve konfeti olarak boşluğa serpilir (`01-yuz.jpg`, `kit/wattam.jpg`) [yorum].
- Yüz, gövdeye göre çok küçük ve basittir: sarı yaratıkta iki nokta ve bir yay (`04-mekan.jpg` x770 y80) [yorum].
- Eş merkezli halka ana süstür: top gövdesinde yeşil, beyaz, kırmızı, sarı, mavi sırayla döner (`03-nesne.jpg`) [yorum].
- Her şey yan yana ve eşit önemdedir: baykuş, ot, bulut ve insan aynı sadelikte çizilir (`04-mekan.jpg`) [yorum].

## Gölge ve ışık
- Düz kolda gölge basamağı 0'dır; pembe gövdenin üstü **#E4195B**, 340 piksel altı **#E4195B**: aynı renk (`01-yuz.jpg` y420 ve y760) [ölçüldü].
- Bu yüzden `golge_ton` 0 yazıldı, `golge_hex` ve `golge_yumusak` boş bırakıldı: buradaki 0, yumuşak geçiş değil gölgenin yokluğudur [yorum].
- Derinlik gölgeyle değil solmayla gelir: uzaktaki bitki soluk nane **#CFE8E4**, ön çalılık **#8E97C2** (`01-yuz.jpg`) [ölçüldü].
- İki saydam şekil üst üste binince kesişim yeni bir ton olur: mavi şeridin çayırla karıştığı yer **#BEDBAD** (`04-mekan.jpg` x1000 y135) [ölçüldü].
- Oyuncak kolda fotoğraf ışığı vardır: elbise ışıkta **#AEE566**, ortada **#A0DB5A**, sol kenarda **#689534** (`02-vucut.jpg`). Bu tarzın değil stüdyonun gölgesidir [ölçüldü].
- Kenar ışığı 0.05: yalnız plastik parlaması (`02-vucut.jpg` anten topu) [yorum].

## Çizgi
- Kontur 0: `01-yuz.jpg` ve `04-mekan.jpg` içinde hiçbir şeklin dış hattı yok, renk doğrudan renge değer [yorum].
- Çizgi yalnız yüzde ve otta kalır: gülümseme yayı, otun kıvrık ucu (`04-mekan.jpg`) [yorum].
- Kardeş kol PaRappa konturludur ama siyah değildir: turuncu şapkanın **#F93F02** çizgisi kendi koyusu **#811602** (`kit/parappa.jpg`) [ölçüldü].
- Bu çizgi kalındır: 10.2 piksel, kesitin boyunun **%1.6**'si; portreden alındığı için ayara yazılmadı [ölçüldü].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **31.1/100**, parlaklık **87.4/100**, kontrast (V p95 eksi p5) **67.1/100** [ölçüldü].
- Kodla ayrılan ana renkler: #E7E8F1 (%42.3), #CEF09A (%14.8), #FFFFFF (%13.6), #E4195B (%8.4), #6FA309 (%7.0), #F8B91C (%4.9) [ölçüldü].
- Doygunluk ortalaması düşük çıkar çünkü üç görselin büyük bölümü beyaz ya da açık gri zemindir (`01-yuz.jpg` boşluğu **#FFFFFF** eserin kendi boşluğudur, `02-vucut.jpg` ile `03-nesne.jpg` zemini stüdyodur) [ölçüldü].
- Şekillerin kendisi çok doygundur: pembe **#E4195B**, sarı **#F8B91C** (`01-yuz.jpg`), şapka **#F93F02** (`kit/parappa.jpg`) [ölçüldü].
- Koyu bölge siyah değil aynı rengin dibidir: pembenin ağzı **#680001** (`01-yuz.jpg` x405 y510) [ölçüldü].
- Yeşil tek başına üç kat kurar: gök **#CEF09A**, çalılık **#6FA301**, ön toprak **#004C01** (`04-mekan.jpg`) [ölçüldü].
- Tamamlayıcı çift küçük nesnede: yeşil elbise **#A0DB5A** ile mor bacak **#7C367B**, tepede kırmızı top **#EC352B** (`02-vucut.jpg`) [ölçüldü].
- Halka sırası: **#ADD364**, beyaz, **#FD756A**, **#F7E564**, **#85DFFE**; gövde **#E7E9F5** (`03-nesne.jpg`) [ölçüldü].
- Şeker tonu: pembe krema **#FE6DE6**, gök **#55EDFD** (`kit/wattam.jpg`); mor mavi zemin **#718ADE** (`kit/loco-zemin.jpg`) [ölçüldü].

## Yüzey
- Doku 0.05: fırça, kâğıt ve kir yoktur (`01-yuz.jpg`) [yorum].
- Doygun desen dokunun yerini alır: Kral'ın saçında koyu zemin **#130E14** üstünde nokta, dalga ve göz biçimli bezeme (`kit/kral-yuz.jpg`) [ölçüldü].
- Oyuncak kolda yüzey yarı mat plastiktir, parlama yumuşak ve küçüktür (`02-vucut.jpg` elbise) [yorum].
- Gerçek kumaş şakası: Kral'ın pelerini parlak kadifedir, altındaki vücut plastik kalır (`gorunus/arka.jpg`) [yorum].

## 2B'de kodla yapmak için
1. Zemini #FFFFFF ya da #CEF09A ile tek renk doldur; geçiş kullanma [ölçüldü].
2. Arkaya soluk büyük bitki şekilleri koy (#CFE8E4), öne doygun dalgalı çalılık (#6FA301) ve koyu toprak (#004C01) [ölçüldü].
3. Kahramanı tek kapalı eğriyle çiz (#E4195B ya da #F8B91C); kontur ve gölge ekleme [ölçüldü].
4. Yüzü üç şekille kur: beyaz daire içinde #680001 göz bebeği, gözün 2.2 katı boyda düz elips ağız [ölçüldü].
5. İnsan gerekiyorsa 3.1 baş çiz; kafayı eni boyunun 2.5 katı bir hap yap, eli bilye, bacağı ince çubuk bırak [ölçüldü].
6. Nesneyi eş merkezli halkayla süsle: #ADD364, beyaz, #FD756A, #F7E564, #85DFFE [ölçüldü].
7. Gökte iki üç saydam kıvrımlı şerit geçir, opaklığı 0.3 dolayında tut; kesişimde renk karışsın [yorum].
8. Boşluklara dört yapraklı yonca, küçük çiçek ve konfeti serp; bir sıradan eşyaya da (silgi, şişe, bulut) yüz ver [yorum].

## Blender'da 3B yapmak için
1. Parçaları temel cisimle kur: yatık `Cylinder` (ucu yuvarlatılmış) kafa, kesik koni elbise, küre el; boy 3.1 baş [ölçüldü].
2. Düz kol için her malzemeyi `Emission` yap, ışık kurma; renkler #E4195B, #F8B91C, #6FA301 [ölçüldü].
3. Oyuncak kol için `Principled BSDF`, `Roughness` 0.35-0.45, `Metallic` 0; tabana desensiz tek renk ver (denenmedi) [yorum].
4. Halka ve çizgi deseni için ayrı malzeme dilimi kullan ya da `Gradient Texture` `Spherical` + `Constant` rampa ile bas; kenar keskin kalsın [yorum].
5. Yüzü geometriyle yontma: düz panele göz ve ağzı ince levha olarak yapıştır, burnu küçük koni yap (`02-vucut.jpg`) [yorum].
6. Işığı büyük ve yumuşak iki `Area` ile ver, zemini #E7E9F5 dolayında aydınlık bırak; gölge rengini siyaha indirme (denenmedi) [yorum].
7. Kamerayı düz kolda `Orthographic` ve tam yandan koy; katmanları derinlikte ayrı düzlemlere diz [yorum].
8. `View Transform`'u `Standard` yap; kontur istersen `Solidify` ters kabuğa siyah değil #811602 gibi ana rengin koyusunu ver (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Gölgesiz, kontursuz, tek renk doygun şekil: #E4195B üstte de altta da aynı [ölçüldü].
2. Her şeyin yüzü olması ve o yüzün üç basit şekille kurulması [yorum].
3. Tek bir oranın komik derecede uzatılması: kafa eni boyunun 2.5 katı, saç rulosu yüzün 5.3 katı [ölçüldü].

## Bozan 3 hata
1. Siyah kontur ve nokta tramı eklemek: 71'e (Pop-Art) kayar [yorum].
2. Rengi kirletmek ya da yüzeye fırça ve kâğıt dokusu koymak: oyuncak parlaklığı gider [yorum].
3. Yüzü sevimli anime yüzüne çevirmek (büyük parlak göz, saç teli): absürt donukluk kaybolur; Prens'in gözü yüzünün yalnız 0.13 katıdır [ölçüldü].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: pembe gövdenin baştan aşağı aynı renkte kalmasına, ağzın siyah değil koyu kızıl olmasına bak [yorum].
- `02-vucut.jpg`: kafanın yana yatık silindir oluşuna, yüzün düz bir panele basılmasına bak [yorum].
- `03-nesne.jpg`: her çıkıntıda tekrar eden halka sırasına ve Prens ile topun boy farkına bak [yorum].
- `04-mekan.jpg`: üç yeşilin üç uzaklık kurmasına, saydam şeritlerin kesişimine bak [yorum].
- `gorunus/yan.jpg`: ön yüzde ekranı kaplayan saç rulosunun yandan yalnız renkli bir daire olmasına bak [yorum].
- `kit/parappa.jpg`: çizginin siyah değil, altındaki rengin koyusu oluşuna bak [yorum].

## Eksik ya da emin olunmayan
- Murakami'nin kendi eseri örneklenmedi: elde görseli yok. Superflat kolu, tanımda adı geçen oyunlardan çıkarıldı.
- `01-yuz.jpg` bir insan yüzü değil, oyundaki pembe ağızlı engeldir; tarzda insan yüzüne en yakın örnek `kit/kral-yuz.jpg`.
- `02-vucut.jpg`, `03-nesne.jpg` ve `gorunus` görselleri oyun karesi değil, 2026'da ön siparişe açılan figürlerin ürün fotoğrafıdır; reklam çerçevesi kesildi. Oyundaki model daha düz ve gölgesizdir.
- `03-nesne.jpg` kesiminde topun en alt ucu dışarıda kaldı (kenardaki reklam çizimini almamak için).
- `gorunus/yan.jpg` 90 dereceye çok yakındır ama kesin ölçülmedi. Üç görünüş aynı figürdür (Kral), kollar kavuşuktur.
- Kral'ın saç tepesi tacın altında tam görünmez; boyda saç rulosunun üst kenarı tepe sayıldı.
