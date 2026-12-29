# 115 - Supercell Tarzı Temiz Mobil 3B (Supercell-Style Clean Mobile 3D)
- Aile: Stilize 3B Oyun ve Karakter Estetiği [yorum]
- Tek cümlede tarz: Tombul ve kısa gövde, büyük kafa ve eller, yuvarlatılmış kalın kenarlar, temiz renk ve küçük ekranda okunan siluet [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 10 (Chibi) daha küçüktür (2.2 baş) ve yüzü boştur; 115'te yüz yapılıdır, kaş ve çene serttir. 3 (Stylized PBR) aynı yumuşak ışığı kullanır ama malzemesi daha ayrıntılıdır [yorum].

## Oran
- Arbaletli savaşçı ayakta yaklaşık **3.4 baş** (`02-vucut.png`, saç tepesi y94, çene y300, ön ayak y787; 693/206). Miğfer kanatları sayılmadı. Bacakları açık olduğu için değer kabadır [ölçüldü].
- Archer Queen'in başı tacın altındadır: taç tepesinden sayılırsa 3.7, görünen saçtan sayılırsa 5.1 baş çıkar (`gorunus/on.png`, taç y2, saç y95, çene y278, ayak y1027). Bu yüzden ortalamaya katılmadı [ölçüldü].
- Göz/yüz eni `01-yuz.jpg` (Ram Rider): 230/676 = 0.34 ve 164/676 = 0.24, ortalama 0.29; `gorunus/on.png` (Archer Queen): 46/154 = 0.30 ve 51/154 = 0.33, ortalama 0.31. İkisinin ortalaması **0.30**, kirpik dahildir [ölçüldü].
- El/yüz oranı ölçülmedi: iki karakterde de parmaklar kapalıdır [yorum].
- El ve bilek kalındır, ayak bileği incelmez; ama bu iki karakterde eller tanımın söylediği kadar büyük değildir (`gorunus/on.png`) [yorum].

## Form
- Köşelilik 0.15: her kenar geniş pahla yuvarlanır, metal ve taş bile keskin bitmez (`03-nesne.png`) [yorum].
- Ayrıntı 0.45: az sayıda iri parça vardır; her parçada tek bir küçük süs bulunur (`03-nesne.png` perçin ve kabartma) [yorum].
- Saç iri tutamlardan oluşur, tutamın üstünde birkaç yumuşak oluk vardır (`02-vucut.png`) [yorum].
- Kaş ayrı ve kalın bir parçadır, yüz ifadesini uzaktan o taşır (`01-yuz.jpg`) [yorum].
- Silah gövdeden geniştir ve siluetin bir yanını tek başına kurar (`02-vucut.png`) [yorum].

## Gölge ve ışık
- Basamak yoktur (golge_ton 0), geçiş çok yumuşaktır; yumuşaklık 0.85 (`01-yuz.jpg` alın ve çene) [yorum].
- Işıktaki ten **#F9B48D** (`01-yuz.jpg` x470 y270), çene gölgesi **#4C2B15** (x430 y1000) [ölçüldü].
- Tende gölge grileşmez, doyar: doygunluk 43'ten 72'ye çıkar, parlaklık 98'den 30'a iner, renk açısı 22-24°'de kalır [ölçüldü].
- Yanakta kızıl bir bölge vardır: **#A45141** (`01-yuz.jpg` x245 y715) [ölçüldü].
- Kenar ışığı 0.45: ana ışık sıcak, kenar soğuktur; yüzün sol kenarı **#927374** (`01-yuz.jpg` x160 y700) [ölçüldü].
- Binada gölge maviye kayar: gölgedeki gri taş **#2D4269** (`03-nesne.png` x378 y768) [ölçüldü].

## Çizgi
- Kontur yoktur; parçalar renk farkı ve temas gölgesiyle ayrılır [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **49.5/100**, parlaklık **46.7/100**, kontrast (V p95 eksi p5) **85.5/100** [ölçüldü].
- Kodla ayrılan ana renkler: #1A201F (%21.3), #42341C (%14.9), #494A4E (%12.3), #7B4726 (%10.5), #B7693D (%10.1), #EBA05A (%8.6), #658927 (%8.3) [ölçüldü].
- Koyu tonların bir bölümü `01-yuz.jpg` gece zemininden ve `04-mekan.jpg` ağaç altlarından gelir [yorum].
- Karakter bir ana renkle tanınır: kızıl saç **#F55D3C** (`02-vucut.png` x400 y125); mor saç **#5A3898** (`gorunus/on.png` x478 y125) ile yeşil elbise **#405B2B** (x540 y480) [ölçüldü].
- Altın her görselde vurgudur: **#FFCB3D** (`03-nesne.png` x657 y628) [ölçüldü].

## Yüzey
- Doku 0.15: ten, saç ve kumaş temizdir; yakında çok ince bir örgü ya da çizik görünür (`gorunus/on.png` elbise, `03-nesne.png` altın) [yorum].
- Tanım "dokusuz" der, tanıtım renderlarında ise ince doku vardır; oyun içinde küçük boyda kaybolur [yorum].
- Metal yumuşak parlar: boyun halkası ışıkta **#EFF09F** (`01-yuz.jpg` x430 y1230), yanda **#AF8651** (x240 y1140) [ölçüldü].
- Çim, kısa ve kalın tek tek yapraklardır: ışıkta **#7FBF39** (`02-vucut.png` x400 y790), gölgede **#40832B** (x540 y760) [ölçüldü].

## 2B'de kodla yapmak için
1. Figürü 3.4 baş kur; baş, silah ve ayakkabıyı büyüt, boynu kısalt [ölçüldü].
2. Bütün köşeleri yuvarla; yarıçap parça eninin yaklaşık %15-25'i olsun (öneridir, ölçülmedi) [yorum].
3. Her parçaya tek temiz renk ver; karakter başına bir ana renk, bir karşıt renk ve altın kullan [yorum].
4. Geniş ve yumuşak geçişli gölge koy: tende #F9B48D'den #4C2B15'e, rengi doyurarak [ölçüldü].
5. Karşı kenara ince ve soğuk ışık ekle [yorum].
6. Parçaların değdiği yere koyu temas gölgesi çiz [yorum].
7. Görseli 64-96 piksele küçült; karakter ve silah hâlâ tanınmıyorsa ayrıntı sil [yorum].

## Blender'da 3B yapmak için
1. Kaba kütleyi 3-3.5 baş kur, her şeyi kalın tut; ince parça bırakma [yorum].
2. Sert parçalarda geniş `Bevel` (3-4 bölüm) ve `Subdivision Surface` kullan [yorum].
3. `Principled BSDF`: düz Base Color, Roughness 0.45-0.6; metalde Roughness 0.3 (başlangıç önerisi, denenmemiş) [yorum].
4. Ten için düşük `Subsurface` ver, yanağa kızıl bölge boya [yorum].
5. Büyük ve yumuşak sıcak ana ışık, arkadan soğuk kenar ışığı kur [yorum].
6. AO'yu renkli yap: tende koyu kahve, taşta mavi [yorum].
7. Oyun kamerasını yukarıdan ve uzaktan kur, orada test et; kafa ve silah okunmuyorsa büyüt [yorum].

## Olmazsa olmaz 3 özellik
1. Kısa gövde ve büyük baş (yaklaşık 3.4 baş) [ölçüldü].
2. Geniş yuvarlatılmış kenarlar ve kalın parçalar [yorum].
3. Temiz ve doygun renk, gölgede de doygun kalan ton (tende doygunluk 43'ten 72'ye) [ölçüldü].

## Bozan 3 hata
1. İnce parça, sivri kenar ve küçük süs: telefonda titrer ve okunmaz [yorum].
2. Gri ya da siyah gölge: renk kirlenir, plastik görünür [yorum].
3. Gözü çok büyütüp yüzü boşaltmak: 10 numaraya kayar [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: parça gibi duran kaşa, yanaktaki kızıl bölgeye ve sol kenardaki soğuk ışığa bak [yorum].
- `02-vucut.png`: baş, silah ve bacak oranına, saç tutamlarının kalınlığına bak [yorum].
- `03-nesne.png`: altın ve taşın yuvarlak kenarlarına, gölgedeki maviye bak [yorum].
- `04-mekan.jpg`: ağaçların yuvarlak yığınlar hâlinde okunmasına, yolun ve evlerin açık tonla ayrılmasına bak [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: yan görünüş.** `gorunus/yarim-yan.jpg` tam yandan değildir ve Crow'un peluş oyuncağıdır.
- Arka görünüş de (`gorunus/arka.jpg`) aynı peluştur. Yalnız kafa ve gövde kütlesine bakılır; yüzeyi, rengi ve oturan oranı 115'i temsil etmez.
- `gorunus/on.png` Archer Queen'dir, peluşla aynı karakter değildir; üç görünüş birbirini tutmaz.
- Baş oranı tek karaktere dayanır ve kabadır.
- Görseller tanıtım renderıdır; oyun içi modelin doku ve poligon düzeyi daha düşük olabilir [yorum].
- `gorunus/on.png` Supercell'in kendi sitesinden değil, bir topluluk arşivinden alınmıştır; yılı bilinmiyor. `01-yuz.jpg` ışığı renklidir.
- Brawl Stars'tan oyun modeli örneklenmedi.
