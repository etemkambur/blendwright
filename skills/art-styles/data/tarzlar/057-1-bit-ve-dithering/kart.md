# 57 - 1-Bit ve Dithering (1-Bit and Dithering)
- Aile: Piksel Voxel ve Düşük Çözünürlüklü Retro [yorum]
- Tek cümlede tarz: yalnız iki renk; gölge, hacim ve ton geçişi nokta desenlerinin sıklığıyla çözülür [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 58 (Mikro-Piksel) de çok az renk kullanır ama minik karakterleri düz lekeyle doldurur. 57'de ara ton noktadan doğar: aynı kazanda siyah payı sırayla **%23**, **%50**, **%78** olur (`03-nesne.jpg`) [ölçüldü].

## Oran
- Tarz oran dayatmaz; burada gerçek yüz, tombul kozmonot ve gerçek ölçekli gemi yan yana durur (`01-yuz.jpg`, `02-vucut.jpg`, `04-mekan.jpg`) [yorum].
- AYARLAR'da `kafa_boy` boş: tek tam boy figür kasklı, saç tepesi ve çene görünmez (`02-vucut.jpg`) [yorum].
- Kozmonotun boyu **5.0 kask**tır: kask tepesi y35, boyun halkası y195, taban y830; bu baş sayısı değildir (`02-vucut.jpg`) [ölçüldü].
- Göz/yüz **0.22**: iki göz de 115 px, yüz 517 px, y505 (`01-yuz.jpg`). Gerçek insan oranına yakındır; göz köşesi noktalar içinde eridiği için birkaç piksel oynar [ölçüldü].
- El küçük ve incedir, eldivenin içinde kalır; el/yüz ölçülmedi (`02-vucut.jpg`) [yorum].

## Form
- Köşelilik 0.60: gemi ve tren düz kenarlı az poligonlu kütledir, yüz ve duman yuvarlaktır (`03-nesne.jpg`, `04-mekan.jpg`) [yorum].
- Ayrıntı 0.65: perçin, kayış, tahta arası tek tek seçilir; ama gölgeye düşen yüzey bomboş kalır (`02-vucut.jpg`, `04-mekan.jpg` x300 y700) [yorum].
- Form önce siyah-beyaz leke olarak okunur: vizör siyah, giysi beyaz; duman siyah, baca beyaz (`02-vucut.jpg`, `03-nesne.jpg`) [yorum].
- Kıvrım kısa, sivri uçlu siyah kamadır, gri geçiş değildir (`02-vucut.jpg` kol ve kasık) [yorum].
- Yüzde ayrı çizgi yoktur; burun ve dudak yalnız nokta yoğunluğundan çıkar (`01-yuz.jpg`) [yorum].

## Gölge ve ışık
- Boya olarak tek gölge rengi vardır: **#333319** (1 ton, geçiş 0.00) (`04-mekan.jpg`) [ölçüldü].
- Göz yine de beş ton görür: düz beyaz, %23, %50, %78 siyah desen, düz siyah (`03-nesne.jpg` kazan) [ölçüldü].
- İki desen türü vardır. Düzenli ızgara: eşit aralıklı nokta ve dama (`01-yuz.jpg` fon, `03-nesne.jpg`) [yorum].
- Dağınık nokta: ışık havuzunun kenarı kum gibi seyrelir (`04-mekan.jpg` x1100 y780) [yorum].
- Işık az ve yönlüdür: güvertede açık renk karenin **%20**'sidir, kalanı koyudur (`04-mekan.jpg`) [ölçüldü].
- Kenar ışığı 0.00: ayrı bir kenar parlaması yok, kenarı çizgi taşır (`04-mekan.jpg`) [yorum].

## Çizgi
- Kontur var (1), mekânda açık renktir: **#E5FFFE**, koyu zeminin üstünde (`04-mekan.jpg`) [ölçüldü].
- Kalınlığı **1 oyun pikseli**dir (görselde 2 px) ve uzaklıkla değişmez (`04-mekan.jpg` x906) [ölçüldü].
- Çizgi yalnız yüzeyin yön değiştirdiği ya da iki nesnenin ayrıldığı yere girer: sandık kenarı, tahta arası (`04-mekan.jpg`) [yorum].
- Işıklı yüzeyde çizgi tersine döner, koyu olur (`04-mekan.jpg` x900 y680 döşeme) [yorum].
- World of Horror'da çizgi siyahtır, elle çizilmiş gibi incelip kesilir (`kit/world-of-horror.jpg`) [yorum].
- Çizginin boya göre yüzdesi boş: çizgisi ölçülebilen tam boy figür yok [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **23.0/100**, parlaklık **42.2/100**, kontrast (V p95 eksi p5) **94.9/100** [ölçüldü].
- Kodla ayrılan ana renkler: #2E2C2A (%37.3), #8F97A9 (%18.4), #ECF8F5 (%14.1), #390B0B (%9.3), #68655E (%5.9), #000000 (%5.5) [ölçüldü].
- Bu listede iki yabancı renk var: `02-vucut.jpg`'nin koyu grisi **#2A2A2A** ve `03-nesne.jpg`'nin mavi grisi **#8F97AA** 3B görüntüleyicinin fonudur, geniş yer kaplar, tarza ait değildir [ölçüldü].
- Asıl kural görsel başına iki renktir: güvertede piksellerin **%99.5**'i #333319 ya da #E5FFFE olur (`04-mekan.jpg`) [ölçüldü].
- Çiftler: koyu bordo **#390B0B** ile kırık beyaz **#E5F0EA** (`01-yuz.jpg`); siyah **#000000** ile beyaz **#FFFFFF** (`03-nesne.jpg`) [ölçüldü].
- Kozmonotta vizör **#0E0E0E**, giysi **#FAFAFA** (`02-vucut.jpg`) [ölçüldü].
- Koyu renk saf siyah olmak zorunda değildir; hafif renkli koyu ile soğuk açık, ekranı eski monitöre yaklaştırır (`04-mekan.jpg`) [yorum].

## Yüzey
- Doku 0.90: yüzeyin bütün dokusu nokta desenidir, malzeme rengi yoktur (`03-nesne.jpg`) [yorum].
- Obra Dinn'in yerel eni **800 piksel**dir; bir nokta görselde 2x2 bloktur (`04-mekan.jpg`) [ölçüldü].
- Yüzde nokta daha iridir: **4.2 px**, bu yüzden desen uzaktan bile seçilir (`01-yuz.jpg`) [ölçüldü].
- Trende desen dokuya boyanmıştır: noktalar yüzeyle birlikte eğilir ve uzakta küçülür. Gemide desen ekrana bağlıdır, hep aynı boydadır (`03-nesne.jpg`, `04-mekan.jpg`) [yorum].

## 2B'de kodla yapmak için
1. 800x450 gri tuval aç; bütün sahneyi önce gri tonla çiz [ölçüldü].
2. Karşıtlığı aç: en açık ve en koyu bölgeler düz kalsın, desen yalnız ara tonlara düşsün [yorum].
3. Nesneler için 4x4 ya da 8x8 Bayer eşik matrisi uygula; matrisi ekrana sabitle [yorum].
4. Işık havuzu ve duvar için mavi gürültü eşiği kullan, kenar kum gibi dağılsın [yorum].
5. Eşiği geçen piksele #E5FFFE, geçmeyene #333319 yaz; üçüncü renk ekleme [ölçüldü].
6. Nesne kenarlarına 1 piksel çizgi koy: koyu zeminde açık, açık zeminde koyu [ölçüldü].
7. En yakın komşuyla 2 ya da 4 kat büyüt; ara boya küçültme, desen hareli çıkar [yorum].

## Blender'da 3B yapmak için
1. Az poligonlu modeli gri `Diffuse` ile aydınlat, tek sert `Sun` ya da `Spot` kullan [yorum].
2. `Shader to RGB` çıktısını `Math: Greater Than` ile Bayer dokusunun değeriyle karşılaştır (denenmedi) [yorum].
3. Bayer dokusunu `Texture Coordinate > Window` ile ver, `Interpolation` `Closest` olsun; desen ekrana sabitlenir (denenmedi) [yorum].
4. Tren gibi boyalı görünüm istersen deseni UV'ye pişir ve dokuyu yine `Closest` oku [yorum].
5. Kenar çizgisi için `Freestyle` ya da normal ve derinlik farkından kenar maskesi al, kalınlık 1 px (denenmedi) [yorum].
6. Render'ı 800x450 al, `Filter Size` 0.01, `View Transform` `Standard` (denenmedi) [yorum].
7. Son adımda iki duraklı `Constant` rampayla #333319 ve #E5FFFE rengine indir [ölçüldü].

## Olmazsa olmaz 3 özellik
1. Karede yalnız iki renk (güvertede piksellerin %99.5'i) [ölçüldü].
2. Ara tonun nokta sıklığıyla kurulması [kaynakta yazıyor].
3. Keskin piksel: nokta ve çizgi tam piksele oturur, yumuşatma yok (`04-mekan.jpg`) [yorum].

## Bozan 3 hata
1. Üçüncü bir gri ya da yarı saydam piksel eklemek; `kit/iki-kozmonot.jpg`'de görüntüleyici ışığı beyazı griye çevirdiği için etki zayıflar [yorum].
2. Her yeri desenle doldurmak: düz siyah ve düz beyaz kalmazsa form okunmaz [yorum].
3. Deseni bulanık büyütmek: noktalar griye karışır, tarz sıradan siyah-beyaz resme döner [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: alnın düz açık rengine, yanağın dış kenarında noktanın adım adım sıklaşmasına bak [yorum].
- `02-vucut.jpg`: vizördeki yuvarlak parlamaya ve diz üstündeki iki sıra desene bak [yorum].
- `03-nesne.jpg`: kazanda yukarıdan aşağı beş basamağı say [yorum].
- `04-mekan.jpg`: soldaki sandığın yalnız çizgiyle, ortadaki duvarın yalnız noktayla anlatılmasına bak [yorum].

## Eksik ya da emin olunmayan
- Ön, yan ve arka görünüş yok; kozmonot hafif dönük olduğu için `gorunus` klasörüne konmadı.
- Kozmonot ve tren modellerinin yapanı ve yılı bulunamadı; sayfa olarak yalnız sitenin ana adresi yazıldı. `kit/iki-kozmonot.jpg` için de aynı.
- Bir Obra Dinn karesi (`ode1`) kullanılmadı: ayaktaki iki figürün giysisi seçilmiyor, çıplak gibi okunabiliyor.
- `02-vucut.jpg` ve `03-nesne.jpg` görüntüleyicide yumuşatılmış karelerdir; nokta kenarlarında ara gri pikseller vardır.
- `01-yuz.jpg`'de köşelerde oyunun küçük arayüz simgeleri kaldı.
- Yüzdeki 4.2 px değeri tam sayı değil; görsel oyundan farklı oranda büyütülmüş olabilir.
