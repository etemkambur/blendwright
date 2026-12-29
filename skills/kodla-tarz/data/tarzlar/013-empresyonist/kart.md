# 13 - Empresyonist (İzlenimci) 3D Fırça Akışı (Impressionist 3D Brushwork)
- Aile: Resimsel Boya Tuval ve Masal İllüstrasyonu [yorum]
- Tek cümlede tarz: 3B sahnenin tamamı kısa ve titrek fırça darbelerine bölünür; form, yan yana duran ayrı renklerin uzaktan karışmasıyla okunur [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 12 (Ekspresyonist Yağlı Boya). Darbenin en/boy oranı ayırmaz, **başa göre boyu** ayırır: 12'de bir darbe başın **0.448** katıdır, burada Van Gogh'ta **0.022**, Renoir'da **0.076** katı. Yani 12'nin darbesi 20 ve 5.9 kat büyüktür [ölçüldü].

İki kaynak var: oyun **11-11: Memories Retold** (`04-mekan.jpg`, `kit/kopru.jpg`, `kit/asker.jpg`) ve dönemin ressamları **Vincent van Gogh** (`01-yuz.jpg`, `03-nesne.jpg`) ile **Auguste Renoir** (`02-vucut.jpg`) [kaynakta yazıyor: kaynaklar.csv].

## Oran
- Ayakta kız çocuğu **4.8 baş**: saç tepesi y520, çene y2215, öndeki ayağın ucu y8740 (`02-vucut.jpg`). Kurdele sayılmadı [ölçüldü].
- Geride duran ayağın tabanı alınırsa 4.6 çıkar [ölçüldü].
- Bu bir çocuk oranıdır, tarzın kuralı değildir. Yetişkinde gerçek insan oranı kullanılır; `kit/asker.jpg` figürü gerçekçi ölçüdedir ama uyluktan kesiktir [yorum].
- Göz/yüz oranı ölçülmedi: `01-yuz.jpg` ve `02-vucut.jpg` yüzleri yarım dönüktür [yorum].
- El/yüz oranı ölçülmedi: kızın iki eli de nesne tutar, bilek dantelin altındadır (`02-vucut.jpg`) [yorum].
- Abartılan bir uzuv yoktur; tarz oranda değil yüzeydedir [yorum].

## Form
- Köşelilik 0.25: siluet yuvarlak ve kırıntılıdır; kenar düz çizgi yerine darbe uçlarından oluşur (`04-mekan.jpg` kule kenarı) [yorum].
- Ayrıntı 0.50: konu yakındaysa göz ve düğme seçilir, uzaktaysa tek darbeye iner (`02-vucut.jpg` yüz ve arkadaki çiçekler) [yorum].
- Darbe formun yönünü izler: alında kısa ve dağınık, sakalda çeneden dışa yelpaze, ceketin sol omzunda yatay (`01-yuz.jpg`) [yorum].
- Zemindeki darbe de yönlüdür: başın çevresinde eğilip başı sarar (`01-yuz.jpg` x3500 y300) [yorum].
- Oyunda mimari sade kutudur; pencere ve kiriş üç dört lekeyle geçilir (`04-mekan.jpg` sarı ev) [yorum].

## Gölge ve ışık
- Gölge basamaksızdır (golge_ton 0). Geçiş karıştırılarak değil, açık ve koyu darbelerin sayısı değiştirilerek yapılır; yumuşaklık 0.60 [yorum].
- Tende ışık **#E7DEC5** (`01-yuz.jpg` x2361 y866), orta ton **#C79F71** (x1650 y2000), gölge **#72533E** (x1250 y2150) [ölçüldü].
- Gölgenin içinde ikinci bir renk durur: aynı yanakta yaklaşık 110 piksel ötede yeşil **#515E4E** (`01-yuz.jpg` x1200 y2250) [ölçüldü].
- Yerdeki gölge düz leke değil, ayrı lacivert çizgilerdir: **#131D2F** (`kit/darbe-tarama.jpg` x198 y266), aralarından krem yer **#E7C38D** görünür (`03-nesne.jpg` x800 y1200) [ölçüldü].
- Oyunda ışık sıcak, gölge kahvedir: kule **#E8CFB1** (`04-mekan.jpg` x1290 y480), meydan gölgesi **#554336** (x800 y1000) [ölçüldü].
- Kenar ışığı 0.15: yalnız arkadan güneş alan sahnede, tüylü açık bir şerit olarak çıkar (`kit/kopru.jpg` korkuluğun üst kenarı) [yorum].

## Çizgi
- Çepeçevre dış kontur yoktur; kenarı renk farkı ve darbe ucu verir (`02-vucut.jpg` elbise, `04-mekan.jpg`) [yorum].
- İstisna `03-nesne.jpg`: ayakkabının tabanı ve yanı koyu, kalınlığı değişen bir darbeyle çizilir. Van Gogh'a özgüdür, Renoir'da ve oyunda görülmez [yorum].
- Göz kapağı ve kaş koyu kızıl kısa darbelerle kurulur, siyah kullanılmaz (`01-yuz.jpg` x2150 y1720) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **41.8/100**, parlaklık **53.2/100**, kontrast (V p95 eksi p5) **65.5/100** [ölçüldü].
- Kodla ayrılan ana renkler: #4E6D57 (%13.7), #755032 (%13.3), #184241 (%13.2), #B79771 (%12.5), #997754 (%12.4), #CCB490 (%12.3) [ölçüldü].
- Karşıt renkler karışmadan yan yana durur: petrol mavisi **#0D5375** (`01-yuz.jpg` x138 y1359) üstünde turuncu **#CF5205** (x657 y1190) ve yeşil **#0A704B** (x761 y783) [ölçüldü].
- Aynı turuncu öne taşınır: sakal **#DA5604** (`01-yuz.jpg` x2164 y3017). Zemin ile yüz bu yolla bağlanır [ölçüldü].
- Renoir'da ten açık kalır: **#E0CBAB**, yanak **#F6BC9C** (`02-vucut.jpg` x3450 y1650 ve x3500 y1850) [ölçüldü].
- Elbisenin mavisi ışıkta **#0D53B5**, gölgede **#05163E** (`02-vucut.jpg` x2610 y3551 ve x2750 y3450); koyusu bile siyah değil mavidir [ölçüldü].
- Yol krem **#CEC8AD**, çim **#3A6F61**, kurdele **#DB3205** (`02-vucut.jpg`) [ölçüldü].
- Nesnede deri **#A68146**, bağcık **#DDAF05**, köşedeki döşeme **#B32305** (`03-nesne.jpg`) [ölçüldü].
- Oyun paleti tozlu ve sıcaktır: çatı **#CA8C5E**, ev **#A74836**, tente **#98B968**, gök **#B1B0BE** (`04-mekan.jpg`) [ölçüldü].
- Oyun sahneyi tek ışık rengine boyayabilir: gök **#F0BED3**, askerin gölgedeki boynu **#441E15** (`kit/asker.jpg`) [ölçüldü].

## Yüzey
- Doku 0.90: bütün yüzey darbedir, düz boyalı alan yoktur (`01-yuz.jpg`, `03-nesne.jpg`) [yorum].
- **Nokta darbe:** başın 0.022 katı boyunda, 0.010 katı eninde; en/boy 0.43. Sekiz turuncu darbenin medyanı (`kit/darbe-nokta.jpg`) [ölçüldü].
- **Bahçe darbesi:** boy 0.076, en 0.024 baş; en/boy 0.31. Altı darbenin medyanı (`02-vucut.jpg` x285-1265 y1070-1460) [ölçüldü].
- **Tarama darbesi:** ince ve uzun, en/boy 0.12; boyu ayakkabının 0.073 katı. Sekiz çizginin medyanı (`kit/darbe-tarama.jpg`) [ölçüldü].
- **12 ile karşılaştırma:** Corinth'te altı darbenin medyanı boy 0.448, en 0.098 baş, en/boy 0.22. En/boy buradaki üç darbenin arasına düşer; ayırt eden yalnız başa göre büyüklüktür [ölçüldü].
- Renoir'da boya incedir, tuval örgüsü darbenin içinden görünür (`02-vucut.jpg` x200 y1300). Van Gogh'ta darbenin kenarında boya sırtı birikir (`kit/darbe-nokta.jpg`) [yorum].
- Oyunda yama daha iridir: siper duvarında en, başın 0.19 katı (`kit/asker.jpg` x714-757 ve x792-835) [ölçüldü].
- Oyun yaması düzdür, kabartısı yoktur; tek ucu fırça kılı gibi tırtıklıdır (`kit/kopru.jpg` korkuluk, `kit/asker.jpg` saç) [yorum].

## 2B'de kodla yapmak için
1. Önce renksiz bir plan çıkar: her pikselde renk, ton ve form yönü (alında dağınık, sakalda yelpaze) [yorum].
2. Tuvali orta tonda bir astarla kapla: petrol #0D5375 ya da krem #CEC8AD; aralardan görünsün [ölçüldü].
3. Darbe boyunu başın 0.022-0.076 katı, enini 0.010-0.024 katı tut; en/boy 0.31-0.43 arasında gezsin [ölçüldü].
4. Darbeleri üç geçişte bas: geniş taban, yön veren orta darbe, seyrek karşıt renk noktası [yorum].
5. Her darbenin rengini plandan al, tonunu ±20 derece ve parlaklığını ±%8 oynat; darbe içinde karıştırma (denenmedi) [yorum].
6. Son geçişte darbelerin %5-10'una karşıt rengi ver: #0D5375 üstüne #CF5205 (denenmedi) [yorum].
7. Yerdeki gölgeyi lekeyle değil, #131D2F renkli paralel çizgilerle yap; en/boy 0.12 [ölçüldü].
8. Yüzde darbeyi küçült, arka planda büyüt; siyah ve düz beyaz kullanma [yorum].

## Blender'da 3B yapmak için
1. Modeli sade tut. 11-11'in ekibi alttaki modelin kalitesini düşürünce boya etkisi durulmuş [kaynakta yazıyor: https://www.engadget.com/2018-11-15-11-11-memories-retold-paint-art-aardman.html].
2. Yüzeye `Distribute Points on Faces` ile nokta saç, her noktaya `Instance on Points` ile saydam uçlu darbe kartı koy (denenmedi) [yorum].
3. Kart enini figürde başın 0.010-0.024 katı, boyunu 0.022-0.076 katı yap; uzak duvarda 0.19 katına kadar büyüt [ölçüldü].
4. Kartı yüzey normaline yatır, yönünü eğri ya da UV teğetinden al; dönüşe ±15 derece rastlantı ver (denenmedi) [yorum].
5. Rengi alttaki yüzeyden oku (`Sample Nearest Surface`), `Random Value` ile tonu kaydır; malzemede `Emission` kullan ki kart ayrıca gölgelenmesin (denenmedi) [yorum].
6. Kartları silüetin %2-4 dışına taşır; kenar `kit/kopru.jpg` korkuluğu gibi tırtıklı kalsın (denenmedi) [yorum].
7. Titreme için rastlantı tohumunu her karede değil 3-4 karede bir değiştir (denenmedi) [yorum].
8. Tek sıcak güneş ve hafif sis kur; gölgeyi #554336 dolayında tut, siyaha düşürme [ölçüldü].

## Olmazsa olmaz 3 özellik
1. Sahnenin her yerinde kısa ve titrek darbe [kaynakta yazıyor].
2. Figürde başa göre küçük darbe: boy 0.022-0.076 baş [ölçüldü].
3. Karışmadan yan yana duran karşıt renkler ve renkli gölge [yorum].

## Bozan 3 hata
1. Darbeyi büyütmek: boy başın yarısına yaklaşınca 12'ye (Ekspresyonist) kayar [yorum].
2. Darbeyi tek renkten, yalnız ton farkıyla basmak: yağlı boya filtresi gibi durur, renk uzaktan karışmaz [yorum].
3. Bütün darbeleri aynı yöne çevirmek: form kaybolur, yüzey yağmur yemiş gibi görünür [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: alından sakala geçerken darbenin yönünün ve renginin nasıl döndüğüne, zemindeki turuncu noktalara bak [yorum].
- `02-vucut.jpg`: yüzün yumuşak, bahçenin iri darbeli boyanmasına; aynı resimde iki ayrı darbe boyu var [yorum].
- `03-nesne.jpg`: sağdaki gölgenin ayrı mavi çizgilerden kurulmasına bak [yorum].
- `04-mekan.jpg`: evlerin kenarının düz çizgi olmamasına, ışığın meydana lekeler hâlinde düşmesine bak [yorum].
- `kit/darbe-nokta.jpg` ve `kit/darbe-tarama.jpg`: iki darbe türünü yan yana karşılaştır [yorum].
- `kit/kopru.jpg`: korkuluğun üst üste binen yuvarlak yamalarına bak; darbe kartının 3B'deki hâli budur [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: ön, yan ve arka görünüş.** Üç açılı bir sayfa bulunamadı; bu grupta zorunlu değil.
- Darbe ölçüleri elle seçilen 6-8 belirgin darbeden alındı, bütün darbelerin ortalaması değildir. Üst üste binen darbeler ölçülemedi.
- Van Gogh'un çenesi sakalın altındadır; baş boyu sakal ucuna kadar alındı, bu yüzden başa oranı biraz küçük çıkar.
- Başa göre ölçüt resimlerde işler, oyunda tek başına yetmez: siper duvarındaki yama 12'nin darbesinden de geniştir. Oyunu 12'den ayıran, kabartının olmaması ve ışıklı palettir.
- `01-yuz.jpg` ve `03-nesne.jpg` sanat tarihinde Art İzlenimci sayılır; araştırma tanımı Van Gogh'u açıkça andığı için kullanıldı.
- Tanımda adı geçen Monet ve The Master's Pupil örneklenmedi.
- Engadget bilgisi yazının arama özetinden alındı, sayfanın kendisi açılmadı.
- Oyunun ışığı sahneden sahneye çok değişir; dört ana görselin ortalaması oyunun değil, karışımın ortalamasıdır.
