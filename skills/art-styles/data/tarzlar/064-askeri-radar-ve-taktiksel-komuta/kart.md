# 64 - Askeri Radar ve Taktiksel Komuta Monitörü (Military Radar & Tactical Command Monitor)
- Aile: Veri Sensör Teknik Arayüz ve Bilimsel Görselleştirme [yorum]
- Tek cümlede tarz: dünya karakter ya da mekânla değil, vektör harita, füze yörüngesi, radar taraması ve düşük çözünürlüklü sensör ekranıyla gösterilir [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 104 (Harita ve Kartografya) eski kâğıt, kıyı taraması ve el yazısı kullanır; 64'te harita ışıklı ekrandır, kıyı taranmaz parlar ve üstündeki her simge anlık bir durumu söyler [yorum].
- 61'den (Vektör Tel Kafes) farkı: orada çizgi nesnenin kendisini kurar; burada çizgi bir yerin ya da birimin işaretidir, nesne hiç çizilmez (`02-ornek.jpg` gemiler ok ve kare) [yorum].

Üç kol var: **vektör savaş haritası** (`01-ornek.jpg`, `04-ornek.jpg`), **komuta terminali** (`02-ornek.jpg`, `kit/duskers-terminal.jpg`), **kötü sensör ekranı** (`03-ornek.jpg`) [yorum].

## Oran
- Uygulanmaz: efekt tarzı [yorum].
- Simge ile dünya aynı ölçekte değildir: bir radar anteni İzlanda kadar büyük çizilir (`01-ornek.jpg` x200 y300) [yorum].
- Radar çemberi karenin büyük parçasıdır: çapı kare boyunun **%75** kadarı (`01-ornek.jpg` sağdaki) [ölçüldü].

## Form
- Uygulanmaz: efekt tarzı [yorum].
- Köşelilik 0.70: kıyı kırık düz parçalardan, simge üçgen, kare ve altıgenden kurulur; yalnız menzil ve patlama tam dairedir [yorum].
- Ayrıntı 0.50: kıyı girintili çıkıntılı, kara ve deniz içi boştur (`04-ornek.jpg` Grönland) [yorum].
- Kesişen radar çemberleri birleşir: ortak alandaki yay silinir, dışta tek sınır kalır (`01-ornek.jpg` x580 y445) [yorum].
- Birim tek renkli çizgi simgedir: anten, üçgen silo, gemi; yalnız şehir dolu karedir (`04-ornek.jpg` x380 y345, `01-ornek.jpg`) [yorum].
- Füze yolu düz çizgi değil yaydır, ucunda küçük mermi durur (`04-ornek.jpg` x420 y270) [yorum].
- Sensör kolunda biçim tamamlanmaz: nesnenin yalnız ses döndüren kenarı görünür (`03-ornek.jpg` iki yay) [yorum].

## Gölge ve ışık
- Gölge yok (golge_ton 0), yumuşaklık 0.00, kenar ışığı 0.00: her şey ekranın kendi ışığıdır [yorum].
- Kıyı denize doğru parlar: kıyıda **#141395**, açıkta **#000062**; hale **18 px**, kare eninin **%1.9** kadarı (`04-ornek.jpg` Batı Afrika kıyısı) [ölçüldü].
- Parlama kara yanında daha koyudur (**#18163B**) ve çabuk söner; kara içi neredeyse siyahtır: **#101028** (`04-ornek.jpg` Afrika) [ölçüldü].
- Bir tarafın alanı kıyıdan güçlü parlar: mavi tarafın denizi **#2122D2** (`04-ornek.jpg` batı Akdeniz) [ölçüldü].
- Görülen yer aydınlıktır: radar içindeki deniz **#2F5792**, dışındaki **#151547** (`01-ornek.jpg`) [ölçüldü].
- Aynı düşman şehri radar içinde **#A24C69**, dışında **#331016** renktedir (`01-ornek.jpg`) [ölçüldü].
- Patlama düz beyaz dairedir: çekirdek **#FFFFFF**, tek başına duranı **25 px** çapta, çevresi tarafın renginde söner (`04-ornek.jpg`) [ölçüldü].
- Sensör kolunda ekran tek ışık kaynağıdır: ekran içi parlaklık **13.9**, dışı **1.7** (`03-ornek.jpg`) [ölçüldü].

## Çizgi
- Çizgi var, eşit kalınlıktadır ve bitene kadar değişmez [yorum].
- Radar çemberi **4.5 px**, kare boyunun **%0.42** kadarı (`01-ornek.jpg`) [ölçüldü].
- Pano çerçevesi **2.1 px**, rengi #DEFEFD; düğme çerçevesi **3.5 px** (`02-ornek.jpg`) [ölçüldü].
- Kıyı ve ülke sınırı çemberden ince ve soluktur; çember her şeyin üstünde durur (`01-ornek.jpg`) [yorum].
- Kesik çizgi "plan" demektir: kalın beyaz kesik seçili yol, ince turkuaz kesik olası yollardır (`02-ornek.jpg`) [yorum].
- Kontur yüzdesi boş: ayakta figür yok [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **63.7/100**, parlaklık **24.3/100**, kontrast (V p95 eksi p5) **77.3/100** [ölçüldü].
- Kodla ayrılan ana renkler: #030303 (%45.7), #0D1122 (%14.4), #000062 (%12.7), #2D3C90 (%10.3), #2A314D (%6.2), #57948C (%4.3) [ölçüldü].
- V 10 altı pikseller **%15**, **%84**, **%87**, **%6** (`01-ornek.jpg` ... `04-ornek.jpg` sırasıyla): harita kolu lacivert dolu, terminal ve sensör kolu siyahtır [ölçüldü].
- Renk taraf söyler: dost şehir **#6BEB8E**, dost toprak **#4A906E**, uyarı **#FA1A3C** (`01-ornek.jpg`) [ölçüldü].
- Haleler toplanarak karışır: kırmızı taraf **#FC829F**, denize taşınca pembe **#FE56DA**, yeşil taraf **#4BFE5D**, denizde turkuaz **#4FFBD2** (`04-ornek.jpg`) [ölçüldü].
- Terminalde renk nesnenin türüdür: oyuncu **#49FBFE**, yıldız **#FDD704**, istasyon **#17FE10**, seçili düğme **#0366D4**, zemin **#04070B** (`02-ornek.jpg`) [ölçüldü].
- Sensörde renk yoktur, yalnız sıcak beyaz vardır: güçlü yankı **#FDF8E4**, zayıf yankı **#88857B**, boş su **#0A0A13** (`03-ornek.jpg`) [ölçüldü].
- Kabin kızıl siyah kalır: **#120401** (`03-ornek.jpg`) [ölçüldü].

## Yüzey
- Doku 0.35: harita kolunda sıfıra yakın, sensör kolunda yüksektir; sayı üç kolun ortası [yorum].
- Sensör gürültüsü yatay lekedir: leke eni boyunun **2** katı (`03-ornek.jpg`) [ölçüldü].
- Güçlü yankı azdır: ekranın yalnız **%1.8** kadarı parlaktır, yankı yayı **18 px** kalınlıktadır (`03-ornek.jpg`) [ölçüldü].
- Terminalde yatay tarama çizgisi ve çok soluk ızgara vardır; ekranın kenarı biraz kararır (`02-ornek.jpg`) [yorum].
- Kâğıt çıktı da tarza girer: yeşilimsi kâğıt **#8B947B**, oyuk **#2F3626**, **25 px** aralıklı ince ızgara (`kit/denizalti-kagit.jpg`) [ölçüldü].

## 2B'de kodla yapmak için
1. Zemini seç: harita için deniz #000062, kara #101028; terminal için #04070B [ölçüldü].
2. Kıyıyı kırık düz parçalarla çiz. Denize doğru 18 px (950 px'lik karede) hale ver, rengi #141395 değerinden #000062 değerine indir [ölçüldü].
3. Radar alanlarını birleştir (union), içini aydınlat, dış sınırını 4.5 px beyaz çiz; dışarıdaki her şeyi aynı renkte ama karanlık bas [ölçüldü].
4. Birimleri 5-6 hazır simgeyle göster; tek renk çizgi, yalnız şehir dolu; altında küçük büyük harfli yazı [yorum].
5. Füzeyi yay yap, arkada kalan izi inceltmeden soldur, ucuna 6-8 px mermi koy [yorum].
6. Patlamayı beyaz düz daire çiz, çevresine tarafın renginde geniş hale ekle ve haleleri toplayarak karıştır [yorum].
7. Terminal kolunda ekranı 2.1 px'lik #DEFEFD çerçevelerle panolara böl; seçili olanı #0366D4 ile doldur [ölçüldü].
8. Sensör kolunda yatayda 2 kat uzun gürültü üret, eşikle, yankıyı 18 px kalınlıkta ve kırık kenarlı bas [ölçüldü].

## Blender'da 3B yapmak için
1. Haritayı düz bir düzlemde `Curve` nesneleriyle kur; kamera `Orthographic` ve tam tepeden baksın [yorum].
2. Çizgilere `Bevel Depth` ver: çember kare boyunun %0.42 kadarı, kıyı bunun yarısı; malzeme düz `Emission` [ölçüldü].
3. Kıyı halesini `Geometry Proximity` uzaklığından hesapla, `Color Ramp` ile #141395 → #000062 yap (denenmedi) [yorum].
4. Radar alanını `SDF` ya da `Mesh Boolean` birleşimiyle kur; alan içini `Mix` düğümünde #2F5792, dışını #151547 seç [ölçüldü].
5. Füze yolunu `Trim Curve` ile büyüt, ucuna simgeyi `Instance on Points` ile koy (denenmedi) [yorum].
6. Ekranı kabin içinde göstereceksen haritayı ayrı renderla, monitör düzlemine `Emission` dokusu yap; kabine başka lamba koyma [yorum].
7. Bu durumda ekran karenin %22 kadarını kaplasın, kabin rengi #120401 dolayında kalsın [ölçüldü].
8. `View Transform` `Standard`; `Glare` yalnız patlama ve seçili çizgide (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Olay harita, simge ve sensör izi üzerinden anlatılır; insan ve mekân doğrudan görünmez [kaynakta yazıyor].
2. Görüş alanı ışıktır: radar içi #2F5792, dışı #151547 [ölçüldü].
3. Her renk tek bir anlam taşır: dost #6BEB8E, uyarı #FA1A3C, seçili #0366D4 [ölçüldü].

## Bozan 3 hata
1. Arazi dokusu, uydu fotoğrafı ya da kabartma eklemek: komuta ekranı değil atlas görünür [yorum].
2. Süs için anlamsız gösterge doldurmak: göz hedefi bulamaz, film arayüzüne döner [yorum].
3. Sensör ekranını temiz ve net yapmak: belirsizlik kaybolur, gerilim de gider [yorum].

## Görsellerde nereye bakmalı
- `01-ornek.jpg`: iki radar alanının birleşmesine ve sınırın dışında şehirlerin kararmasına bak [yorum].
- `02-ornek.jpg`: kalın beyaz kesik yol ile ince turkuaz kesik yolların farkına, köşeli parantezli tuş adlarına bak [yorum].
- `03-ornek.jpg`: neyin görüldüğünün anlaşılmamasına, yalnız iki yayın parlamasına bak [yorum].
- `04-ornek.jpg`: füze yaylarına ve patlama halelerinin deniz mavisiyle karışıp renk değiştirmesine bak [yorum].

## Eksik ya da emin olunmayan
- Efekt tarzıdır; yüz, vücut, ön, yan ve arka görünüş aranmadı.
- `01-ornek.jpg` ve `04-ornek.jpg` aynı oyundandır (DEFCON). `04-ornek.jpg` küçüktür (950 px); çizgi kalınlığı ondan ölçülmedi.
- Dönen süpürme kollu klasik yeşil radar ekranı örneği yok; tanımdaki "radar taraması" burada menzil çemberiyle gösteriliyor.
- `kit/observation-nisangah.jpg` karma örnektir: yeşil nişangâh tarza uyar, arkasındaki gerçekçi istasyon uymaz.
- `kit/denizalti-kagit.jpg` ekran değil kâğıttır ve 104'e yaklaşır.
- Yalnız durağan görsel var; tarama hızı ve titreme ölçülmedi.
