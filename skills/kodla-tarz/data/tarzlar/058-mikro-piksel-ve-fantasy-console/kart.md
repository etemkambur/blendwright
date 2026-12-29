# 58 - Mikro-Piksel ve Fantasy Console (Micro-Pixel & Fantasy Console, 4-Color / 8x8)
- Aile: Piksel Voxel ve Düşük Çözünürlüklü Retro [yorum]
- Tek cümlede tarz: Game Boy ya da Pico-8 gibi çok dar bir piksel alanında, 2-4 renkle, okunabilirliği en üste koyan çizim [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 57 (1-Bit ve Dithering) iki renkle çalışır, ara tonu noktalamayla üretir ve ekranı büyük olabilir; 58'de sınır alanın kendisidir: karakter 16x16'ya, dünya 8x8 karoya sığar ve ara ton ayrı bir renktir [yorum].

İki kol var: **dört tonlu Game Boy** (`02-vucut.png`, `03-nesne.png`, `04-mekan.png`, `kit/portre.png`, `kit/gb-oyuncu.png`) ve **iki renkli mikro ekran** (`kit/minit-oda.jpg`, `kit/gato-mekan.jpg`). İkinci kol 57 ile sınırdaştır; onu burada tutan şey noktalama değil, küçük alandır [yorum].

## Oran
- Mumya **1.7 baş**: kafa tepesi y565, çene y610, taban y640 (`03-nesne.png`, sol üstteki kare). Kafa 9, gövde ve bacak birlikte 6 sanat pikselidir [ölçüldü].
- Bir pikselin kayması bu oranı 0.2 kadar değiştirir; sayı bu boyda ancak yaklaşık anlam taşır [yorum].
- Göz/yüz eni **0.12**: göz 1, yüz 8 sanat pikselidir ve iki göz aynıdır (`kit/gb-oyuncu.png`, ilk kare y8) [ölçüldü].
- Ork **16x16** sanat pikselini baştan sona doldurur (`02-vucut.png` x105-x185, y15-y95) [ölçüldü].
- Kol ve bacak ayrı parça değildir: el 1-3 piksellik beyaz leke, ayak iki kısa siyah çizgidir (`02-vucut.png` üst sıra) [yorum].
- Omuz, bel ve boyun yoktur; kafa doğrudan gövdeye oturur (`03-nesne.png` mumya) [yorum].
- El/yüz oranı ölçülmedi: el birkaç pikseldir, bilek ve parmak ayrılmaz [yorum].

## Form
- Köşelilik 0.60: her kenar basamaklıdır, ama siluet köşeleri 1-2 piksel kırpılarak yuvarlatılır (`03-nesne.png` jöle ve kafatası) [yorum].
- Ayrıntı 0.30: her karakterde tek ayırt edici işaret kalır; orkta sivri kulak, büyücüde kıvrık şapka, mumyada yatay şerit (`02-vucut.png`, `03-nesne.png`) [yorum].
- Kütle önce siluettir: yarasa yalnız siyah leke ve iki beyaz noktadır, içinde başka bilgi yoktur (`03-nesne.png` y250-y310) [yorum].
- Yüz 4-6 pikselle kurulur: jölede yalnız iki siyah kare göz vardır (`03-nesne.png` x107 ve x132, y687) [yorum].
- Yön, simetri bozularak verilir: yandan bakışta tek göz kalır, kask ya da gaga dışarı taşar (`02-vucut.png` sağ dört sütun) [yorum].
- Yürüyüş iki karedir: gövde 1 piksel iner, ayağın biri kısalır (`kit/gb-oyuncu.png`, 1. ve 2. kare) [yorum].
- Büyük nesne aynı dilin büyütülmüşüdür, piksel büyümez: mantar kaide yaklaşık 31 sanat pikseli en kaplar (`04-mekan.png` x390-x575) [yorum].

## Gölge ve ışık
- Sprite'ta tek gölge basamağı vardır (golge_ton 1), kenarı serttir, yumuşaklık 0.00 [yorum].
- Işık **#FCFAFC** (`02-vucut.png` x305 y55), gölge **#BCBABC** (x383 y308) [ölçüldü].
- Gölge 1 piksel kalınlıkta, konturun hemen içinde ve alt kenarda durur; ortadaki alan boş bırakılır (`03-nesne.png` jöle, x95 ve y710) [yorum].
- Mekânda dört ton işi bölüşür: **#E0F8D0** yürünen yer, **#88C070** çim ve duvar, **#346856** gölge, **#000000** çizgi ve derin gölge (`04-mekan.png`) [ölçüldü].
- Yere düşen gölge damalı noktayla verilir: mantar kaidenin altında ve ağaç dibinde bir piksel dolu, bir piksel boş (`04-mekan.png` x400 y700) [yorum].
- Portrede boş alan çoktur, bu yüzden ten ile gölge arasına damalı geçiş şeridi girer (`kit/portre.png` kol kenarı) [yorum].
- Parlama tek küçük açık lekedir (`04-mekan.png` mantarın tepesi, x497 y440). Kenar ışığı 0.00 [yorum].

## Çizgi
- Kontur 1 sanat pikselidir; mumyanın boyunun **%6.67**'si eder: 5/75 (`03-nesne.png` x60-x65) [ölçüldü].
- Rengi paletin en koyu tonudur: **#040204** (`02-vucut.png` x545 y22) [ölçüldü].
- Kalınlık değişmez, çizgi incelemez; köşede piksel atlanır ve çizgi çaprazdan bağlanır (`03-nesne.png` mumyanın kafası) [yorum].
- Hayalet ve alev konturunu gri çizer; "saydam ya da ışıklı" anlamı yalnız bundan gelir (`03-nesne.png` y330-y480) [yorum].
- Kontur koyu zeminde siyah boşlukla değiştirilir: Minit'te karakterin çevresindeki yer çizgisi silinir (`kit/minit-oda.jpg` x570 y780) [yorum].

## Renk
- Üç ana görselin eşit ağırlıklı ortalaması (yüz görseli eksik): doygunluk **18.3/100**, parlaklık **54.6/100**, kontrast (V p95 eksi p5) **99.2/100** [ölçüldü].
- Kodla ayrılan ana renkler: #95938A (%25.1), #030103 (%21.5), #FCFAFC (%20.9), #88C070 (%9.9), #BCBCBC (%8.9), #346856 (%6.2) [ölçüldü].
- `03-nesne.png` sayfasının gri zemini **#95938A** de bu ortalamaya girer; o renk paletin parçası değil, sprite'ın arkasındaki boş alandır [ölçüldü].
- Deadeus karesinde yalnız **4** ayrı renk vardır: #E0F8D0, #88C070, #346856, #000000 (`04-mekan.png`) [ölçüldü].
- Zindan sayfasında jöle **#FCFAFC**, küre **#BCBABC**, yarasa **#040204**: üç nesne de aynı üç tondan seçilir [ölçüldü].
- Portre aynı fikri biraz daha soluk yeşille kurar: ten **#BCDAB6**, atlet **#52875F** (`kit/portre.png` x50 y380 ve x270 y330) [ölçüldü].
- İki renkli kolda ara ton hiç yoktur: **#FFFFFF** ve **#000000** (`kit/minit-oda.jpg`) [ölçüldü].
- Renk malzemeyi anlatmaz: çim ile ev duvarı aynı #88C070 tonudur, ayıran şey desendir (`04-mekan.png`) [yorum].

## Yüzey
- Doku 0.15: yüzey boş ya da tekrar eden bir karodur; fırça, kâğıt ve gürültü yoktur [yorum].
- Kare **160x144** sanat pikselidir ve 8x8 karolara tam bölünür (`04-mekan.png`) [ölçüldü].
- 360 karonun 105'i farklıdır, yani **%29**; geri kalanı tekrardır (`04-mekan.png`) [ölçüldü].
- Minit'in ekranı **160x90** sanat pikselidir (`kit/minit-oda.jpg`, bir piksel 12 ekran pikseli) [ölçüldü].
- Malzeme tek desenle anlatılır: kiremitte basamaklı şerit, yolda altıgen taş, yaprakta kırık damalar (`04-mekan.png`) [yorum].

## 2B'de kodla yapmak için
1. 160x144 boyunda, indeksli (0-3) bir dizi aç; renk değil yalnız ton numarası yaz [ölçüldü].
2. Dünyayı 8x8 karolarla diz; önce 20-30 karo çiz, aynalayarak çoğalt [yorum].
3. Karakteri 16x16'ya otur: kafa 9, gövde ve bacak 6 satır; en dış sıra kontur olsun [ölçüldü].
4. Yüzü iki 1x2 siyah gözle kur; ağız ve burun ancak yer kalırsa eklensin [yorum].
5. Gölgeyi konturun içinden 1 piksel, alt ve tek yan kenara koy (#BCBABC); orta alanı boş bırak [yorum].
6. Paleti en son bağla: 0 #E0F8D0, 1 #88C070, 2 #346856, 3 #000000 [ölçüldü].
7. Karakterin durduğu zemini en açık ve desensiz tut; koyu desen kenarlarda kalsın [yorum].
8. Tam sayı katıyla, en yakın komşu (nearest) yöntemiyle büyüt; 5 ya da 6 kat, yumuşatma kapalı [yorum].

## Blender'da 3B yapmak için
1. Kamerayı `Orthographic` yap, çözünürlüğü 160x144, yüzdeyi 100 ayarla (denenmedi) [yorum].
2. Modeli 16 piksele göre sadeleştir: kafa boyun %60'ı, boyun yok, el tek küp, göz iki kare yüz [yorum].
3. Malzemede `Shader to RGB` + `Constant` rampa kur; iki basamak yeter: #FCFAFC ve #BCBABC [ölçüldü].
4. Kenar yumuşatmayı kapat: EEVEE örneği 1, `Filter Size` 0.00 (denenmedi) [yorum].
5. Konturu tam 1 piksel yapmak için `Freestyle` kalınlığını 1.0 px, rengini #040204 seç (denenmedi) [yorum].
6. Compositor'da görüntüyü gri tona indir, dört duraklı `Constant` `Color Ramp` ile #000000, #346856, #88C070, #E0F8D0 renklerine bağla (denenmedi) [yorum].
7. Zemini 8x8'lik görsellerle kapla, doku düğümünde `Closest` seç; bir karo tam 8 render pikseline otursun [yorum].
8. `View Transform` `Standard` olsun; çıkan kareyi Blender dışında nearest ile 6 kat büyüt, bozuk pikseli elle düzelt [yorum].

## Olmazsa olmaz 3 özellik
1. En çok 4 renk; karede beşinci renk yok (`04-mekan.png`: 4) [ölçüldü].
2. 16x16 içine sığan, tek işaretle tanınan siluet (`02-vucut.png`) [ölçüldü].
3. Tek piksellik, kalınlığı değişmeyen en koyu ton kontur [yorum].

## Bozan 3 hata
1. Farklı piksel boylarını karıştırmak ya da sprite'ı döndürmek: ızgara bozulur, donanım hissi gider [yorum].
2. Küçük alana noktalama ve ara ton doldurmak: 16x16 karakter lekeye döner, 57'ye kayar [yorum].
3. Beşinci renk, yarı saydamlık ya da ışıma eklemek: 109'a (Hi-Bit Pixel Art) kayar [yorum].

## Görsellerde nereye bakmalı
- `02-vucut.png`: dört karakterin yalnız siluetten ayrılmasına; aynı karakterin ön, arka ve yan karesinde kaç pikselin değiştiğine bak [yorum].
- `03-nesne.png`: sandık, iksir, kılıç ve kalkanın tek işarete inmesine; hayaletin gri konturuna bak [yorum].
- `04-mekan.png`: ortadaki karakterin çevresinin en açık ton bırakılmasına ve karo tekrarına bak [yorum].
- `kit/portre.png`: aynı dört rengin büyük alanda damalı geçişle nasıl çoğaldığına bak [yorum].
- `kit/gb-oyuncu.png`: iki karelik yürüyüşe ve 1 piksellik göze bak [yorum].
- `kit/minit-oda.jpg`: karakterin yer çizgisini silerek öne çıkmasına bak [yorum].
- `kit/gato-mekan.jpg`: iki renkle kaya, metal ve makinenin yalnız desenle ayrılmasına bak [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: 01-yuz.** Eldeki tek iyi portre 512x512 pikseldir, arşivin alt sınırı 800'dür. Görsel büyütülmedi, `kit/portre.png` olarak kondu. Tam sayı katlı nearest büyütme piksel çizimini bozmaz; karar kullanıcınındır.
- **EKSİK: ön, yan ve arka görünüş.** `kit/gb-oyuncu.png` ve `02-vucut.png` üç yönü de içerir, ama tek karakter 16x16 sanat pikselidir ve 500 piksel sınırına ulaşmaz.
- Portre bir ekran boyudur (512x512), mikro sprite değildir; oran sayıları ondan alınmadı.
- `02-vucut.png`, `03-nesne.png` ve `kit/portre.png` için yapan kişi ve yıl bulunamadı; itch.io görsel adresinden sayfasına ulaşılamadı.
- `03-nesne.png` JPEG benzeri hafif renk kirliliği taşır; piksel kenarları tam temiz değildir.
- `kit/gb-oyuncu.png` içindeki parlak yeşil, saydamlık anahtarıdır; palete katma.
- Pico-8 (16 renk, 128x128) örneği yok; Downwell ve Baba Is You da örneklenmedi.
