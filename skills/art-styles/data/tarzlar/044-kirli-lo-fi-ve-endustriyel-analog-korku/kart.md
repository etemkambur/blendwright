# 44 - Kirli Lo-Fi ve Endüstriyel Analog Korku (Dirty Lo-Fi and Industrial Analog Horror)
- Aile: Karanlık Kontrast Noir Sürrealizm ve Grotesk [yorum]
- Tek cümlede tarz: düşük çözünürlüklü, noktalanmış ya da basamaklanmış dokular, paslı yeşil-siyah hava, kaba low-poly geometri ve keskin ışık düşüşüyle kurulan klostrofobik gerilim [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 8 (Retro PS1-N64) aynı az poligonu ve iri pikseli eski konsola benzemek için kullanır, orada her renk bulunur. 44'te iri piksel kir taşır: renk sayısı bilerek düşürülür, ara ton iki rengin noktalanmasıyla yapılır ve ışık bir lambanın dışında siyaha düşer. 45 (VHS) bozulmayı bütün kareye bant olarak yayar; 44'te görüntü sabit durur, kirli olan yüzeyin kendisidir [yorum].

Üç kol var: **renk indirilmiş endüstriyel oda** (`03-nesne.jpg`; Buckshot Roulette), **sıcak ve hasta iç mekân** (`01-yuz.jpg`, `04-mekan.jpg`, `kit/kirmizi-salon.jpg`, `kit/mutfak.jpg`; Mouthwashing) ve **ışık havuzlu gri depo** (`kit/sert-isik.jpg`; Machine Party) [yorum].

## Oran
- Boy ölçülmedi: `02-vucut.jpg` figürünün çenesi solunum maskesinin altında, `kit/koruyucu-giysi.jpg` figürünün başı kapüşonda [yorum].
- Yaklaşık değer: saç tepesinden maskenin alt ucuna bir baş sayılırsa figür **5.7** baştır; 696/123 (`02-vucut.jpg` y70, y193, y766). Maske çeneden aşağı taştığı için gerçek sayı biraz büyüktür [ölçüldü].
- Göz/yüz eni **0.23**: gözler 16 ve 17 piksel, yüz 72 piksel (`02-vucut.jpg` y128). Baş küçük olduğu için bir piksellik kayma sonucu 0.01 değiştirir [ölçüldü].
- Gövde sıradan insandır: omuz geniş değildir, tulum gövdeyi kutuya çevirir, belde yalnız kemer çizgisi vardır (`02-vucut.jpg`) [yorum].
- El ve parmak kabadır: tulumlu figürde parmaklar üç dört sivri parçada birleşir (`02-vucut.jpg` iki el) [yorum].
- El/yüz oranı ölçülmedi: el öne eğik, yüzün altı kapalı [yorum].

## Form
- Köşelilik 0.65: dış çizgi kısa düz parçalardan oluşur; kapüşon tepesi beş altı kenarla döner, bot burnu iki düz kesimdir (`kit/koruyucu-giysi.jpg`, `02-vucut.jpg`) [yorum].
- Tulumlu figür 702 yüzey, 1122 üçgen ve tek bir 256x256 dokudur [kaynakta yazıyor: https://sketchfab.com/3d-models/stylized-janitor-low-poly-npc-165fd87d69074ffd8d48ed4a33de82b0].
- Ayrıntı 0.55: model sadedir, cep, kırışık, dikiş ve sargı bezi yalnız dokuya çizilidir (`02-vucut.jpg` göğüs cebi, `01-yuz.jpg` bez) [yorum].
- Yüz ya gizlenir ya bozulur: maske, sargı ya da gözü oyuk baş kullanılır; ifade okunmaz (`01-yuz.jpg`, `02-vucut.jpg`, `03-nesne.jpg` x960 y390) [yorum].
- Oda eşya yığınıdır: sarkan kablo, istiflenmiş kutu, eski hoparlör ve boru görüşü kapatır (`03-nesne.jpg`) [yorum].

## Gölge ve ışık
- Işık basamaklı kesilmez, yumuşak iner; sonra renk azaltma onu lekeye çevirir. Bu yüzden golge_ton 0, yumuşaklık 0.50 [yorum].
- Tulum ışıkta **#5C6B6A** (`02-vucut.jpg` x355 y480), düz yüzde **#485555** (x380 y350), gölgede **#2A3137** (x360 y620) [ölçüldü].
- Bu gölgenin çoğu lambadan değil, dokuya boyanmış koyuluktan gelir (`02-vucut.jpg` baldır içi) [yorum].
- Işık havuzu serttir: duvarda **#F3F3F3** (`kit/sert-isik.jpg` x520 y600), havuzun dışında **#000000** (x1720 y80) [ölçüldü].
- Buckshot karesinin **%36**'sı V 26/255 altındadır; masanın arkasındaki boşluk tam **#000000** (`03-nesne.jpg` x800 y520) [ölçüldü].
- Mouthwashing siyaha düşmez, renge düşer: kırmızı salonda koltuk **#D72601** (`kit/kirmizi-salon.jpg` x600 y1220), yer **#3A0300** (x1000 y1000) [ölçüldü].
- Kenar ışığı 0.05: figürü fondan ayıran şerit yoktur [yorum].

## Çizgi
- Dış kontur yoktur (kontur 0); kenarı iri pikselin basamağı belli eder (`04-mekan.jpg` ekran çerçevesi) [yorum].
- Doku içinde koyu çizgi vardır: sargı bezinin kenarı ve tulumun dikişi elle çizilmiş gibi koyulaştırılır (`01-yuz.jpg`, `02-vucut.jpg`) [yorum].
- Masada tek piksel kalınlığında açık çizgiler oyun alanını ayırır; eğik çizgi merdiven gibi kırılır (`03-nesne.jpg`) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **39.9/100**, parlaklık **36.8/100**, kontrast (V p95 eksi p5) **99.2/100**; `02-vucut.jpg` gri stüdyo fonu da hesaptadır ve doygunluğu düşürür [ölçüldü].
- Kodla ayrılan ana renkler: #2B2524 (%26.1), #393938 (%17.4), #060101 (%13.8), #5A3112 (%12.3), #FC8344 (%8.7), #726A50 (%8.6) [ölçüldü].
- Masa örtüsü iki rengin noktalanmasıdır: bordo **#64454B** (`03-nesne.jpg` x930 y690) ve küf yeşili **#6E6B4B** (x1170 y720) [ölçüldü].
- Renk sayısı gerçekten azdır: renkler 24 birimlik kutulara bölününce karenin %90'ını Buckshot'ta **13**, Mouthwashing salonunda **91** kutu kaplar (`03-nesne.jpg`, `04-mekan.jpg`) [ölçüldü].
- Buckshot'ta tek açık renk eldir: **#C59089** (`03-nesne.jpg` x1140 y410); hoparlör bile **#222423** kadar koyudur (x180 y600) [ölçüldü].
- Hasta sıcak: sargı bezi **#FD9358**, bezin gölgesi **#A14B20**, açık et **#FD5922**, eski kan **#8F2613** (`01-yuz.jpg`) [ölçüldü].
- Sıcağın karşısına zeytin **#453F25** konur (`01-yuz.jpg` x80 y300); salonda döşeme **#553618**, bank **#403915**, tavan **#38272D**, duvar **#19252B** (`04-mekan.jpg`) [ölçüldü].
- Sahte gökyüzü karenin tek temiz rengidir: **#1D86EB** (`04-mekan.jpg` x1700 y560), bulut **#FEFEFE** (x1450 y520) [ölçüldü].

## Yüzey
- Doku 0.90: düz yüzey bile leke, küf ve gren taşır (`02-vucut.jpg`, `03-nesne.jpg`) [yorum].
- İri piksel ölçüsü Mouthwashing'te 4 ekran pikselidir; görüntü **640** sütunluk kareden büyütülmüştür (`04-mekan.jpg`) [ölçüldü].
- Buckshot'ta blok 2 pikseldir; görüntü **539** satırdır, yani 540'lık kare (`03-nesne.jpg`) [ölçüldü].
- Ara ton satranç tahtası dizilişli noktadır, gelişigüzel kum değildir (`04-mekan.jpg` x1960-x2040 y650-y780) [yorum].
- Tulumda pas ve yağ lekesi cep altında, dizde ve kolda durur: **#383D33** (`02-vucut.jpg` x350 y305); bot **#3C372E** (x335 y725), ten **#B2A18C** (x400 y105) [ölçüldü].

## 2B'de kodla yapmak için
1. Resmi 640x360 tuvalde çiz; en sonda en yakın komşu yöntemiyle 3 ya da 4 kat büyüt, yumuşatma açma [ölçüldü].
2. Paleti elle kur: #000000, #222423, #64454B, #6E6B4B, #C59089 ve bunların ara karışımları; toplam 16-24 renkte kal [ölçüldü].
3. Tek lamba seç; ışığın merkezinden uzaklığın karesiyle kararan bir maske çarp, dışını #000000 yap [yorum].
4. Yüzeylere önce büyük leke gürültüsü, sonra ince gren çarp; cep, köşe ve yer birleşiminde #383D33 ile koyulaştır [yorum].
5. 4x4 Bayer matrisiyle noktalayıp palete indir: her pikselde en yakın iki renkten birini seç [yorum].
6. Çizgi çekme; yalnız dikişi ve bez kenarını doku rengiyle koyulaştır, örnek #A14B20 [ölçüldü].
7. Yüzü maske, sargı ya da karanlıkla kapat; açıkta en çok tek göz bırak [yorum].
8. Vurgu için tek küçük alan ayır: açık el #C59089 ya da küçük yeşil gösterge [ölçüldü].

## Blender'da 3B yapmak için
1. Figürü 700-1200 üçgende tut, parmakları birleştir, `Shade Flat` ile `Shade Smooth`'u parça parça seç; ayrıntıyı modele değil dokuya koy (denenmedi) [yorum].
2. Tek 256x256 doku boya; kırışığın gölgesini de içine boya (#5C6B6A, #485555, #2A3137) ve `Image Texture`'ı `Closest` yap [ölçüldü].
3. `Principled BSDF`'te `Roughness` 0.9, `Specular IOR Level` 0.1 tut; metal bile mat ve paslı kalsın (denenmedi) [yorum].
4. Masanın üstüne tek `Spot` koy, `Blend` 0.3; `World` siyah olsun, ikinci lamba ekleme (denenmedi) [yorum].
5. Render boyutunu 640x360 yap, `Filter Size`'ı 0.01'e indir; kenar yumuşatma kapansın [ölçüldü].
6. Birleştirmede (compositor) 4x4 Bayer desenini ekleyip `Posterize` 6-8 adım uygula, sonra `Scale` düğümünü `Nearest` ile 4 kat büyüt (denenmedi) [yorum].
7. Duvara sarkan kablo, istif kutu ve boru diz; kamerayı masa yüksekliğinde sabitle (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Küçük kareden büyütülmüş iri piksel: 640x360 ya da 960x539 dolayı [ölçüldü].
2. Az renk ve iki rengin noktalanmasıyla yapılan ara ton (#64454B ile #6E6B4B) [ölçüldü].
3. Tek lambadan sonra hızla siyaha ya da tek renge düşen oda [kaynakta yazıyor].

## Bozan 3 hata
1. Temiz ve lekesiz doku kullanmak: 1'e (Low-Poly) ya da 8'e (Retro PS1) kayar [yorum].
2. Noktalamayı büyütmeden sonra yapmak: nokta bloktan küçük kalır ve sahte görünür [yorum].
3. Odayı eşit aydınlatmak ya da yüzü açık göstermek: gerilim gider [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: sargı kenarındaki basamaklı piksele, bezin turuncusuyla arkadaki zeytin duvarın karşıtlığına bak [yorum].
- `02-vucut.jpg`: tulumdaki gölgenin dokuya boyalı oluşuna, birleşik parmaklara ve köşeli bota bak [yorum].
- `03-nesne.jpg`: masadaki bordo-yeşil noktaya, tüfeğin birkaç düz lekeyle okunmasına ve arkadaki tam siyaha bak [yorum].
- `04-mekan.jpg`: sahte gökyüzünün parlaklığına karşı çevredeki kahverengi karanlığa ve duvardaki satranç noktalarına bak [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: ön, yan ve arka görünüş takımı.** `02-vucut.jpg` önden durur ama aynı modelin yan ve arka görüntüsü eldeki dosyalarda yok.
- `01-yuz.jpg` sargılı, kanlı ve yan yatmış bir yüzdür; açık, öne bakan bir yüz bulunamadı.
- `02-vucut.jpg` ticari oyundan değil, bir sanatçının yayımladığı modeldir. İri piksel ve noktalama onda yoktur, fonu stüdyo grisidir; tarzı yalnız model ve doku yönünden gösterir.
- `kit/koruyucu-giysi.jpg` modelinin adı ve iki modelin yılı bilinmiyor.
- Lethal Company ve Inscryption örneklenmedi; eldeki kareler arayüzlüydü.
- Noktalama matrisinin boyu (4x4) göz kararıdır, sayılmadı.
