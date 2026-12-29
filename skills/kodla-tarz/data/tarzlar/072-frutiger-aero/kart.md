# 72 - Frutiger Aero (Frutiger Aero)
- Aile: Grafik Tasarım Afiş ve Mimari Minimalizm [yorum]
- Tek cümlede tarz: parlak cam ve su yüzeyi, saydam düğme, baloncuk, yemyeşil çimen ve açık mavi gökyüzüyle iyimser gelecek görünümü [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 87 (Y2K Blobject) da şişkin ve parlaktır ama yansıması gümüş kromdur, zemini soyuttur. 72'de malzeme renkli ve yarı saydamdır, parlaklık üstte keskin beyaz leke ile altta içten gelen açık ışımadır ve arkada her zaman gökyüzü, su ya da çimen durur. 11 (Toyetic) opak plastiktir, 72'nin alt ışıması onda yoktur [yorum].

İki kol var. **Doğa ve jel kol** (`01-yuz.jpg`, `02-vucut.png`, `04-mekan.png`): doygun mavi, yeşil, turkuaz. **Beyaz ürün kolu** (`03-nesne.png`): renksiz beyaz plastik, küçük yuvarlak düğme, gri ayak [yorum].

## Oran
- Boy **3.3 baş**: turkuaz figürün kafa tepesi y169, kafa altı y298, tabanı y601; 432/129 (`02-vucut.png`) [ölçüldü].
- Yeşil figür de **3.3 baş**: yaprak sayılmadan y830, y959, y1262; 432/129 (`02-vucut.png`). On figür aynı kalıptan çıkar [ölçüldü].
- Kafa tam küredir: en/boy **0.99** (`02-vucut.png`) [ölçüldü].
- Armut biçimli gövdenin en geniş yeri kafanın **1.26** katıdır ve alttadır; omuz yoktur (`02-vucut.png` turkuaz) [ölçüldü].
- Bacak kafanın **0.96** katı uzunlukta tek bir damladır; ayak, diz ve ayakkabı ayrılmaz (`02-vucut.png`) [ölçüldü].
- Göz/yüz eni **0.19**: sol 39/193, sağ 34/193 (`01-yuz.jpg` y145). Yüz birkaç derece dönüktür, ortalama alındı [ölçüldü].
- Göz dikey elipstir, boyu eninin **1.8** katıdır (`01-yuz.jpg` y110-y182) [ölçüldü].
- El/yüz oranı ölçülmedi: el yoktur, kol yuvarlak uçla biter (`02-vucut.png`) [yorum].

## Form
- Köşelilik 0.10: küre, armut, damla, elips. Sert köşe yalnız ürünün gövdesinde ve cam evin çerçevesinde kalır (`03-nesne.png`, `kit/cam-ev.jpg`) [yorum].
- Ayrıntı 0.45: gövde altı parçadan ibarettir, ayrıntıyı üstüne basılmış desen taşır: kabarcık, nokta tramı, kıvrılan şerit, bulut (`02-vucut.png`) [yorum].
- Parçalar birbirine değmeden durur: kafa ile gövde, gövde ile bacak arasında dar boşluk vardır (`02-vucut.png` yeşil figür y959-y972) [yorum].
- Ağız ve burun yoktur; ifade gözün ve kolun duruşundan gelir (`01-yuz.jpg`, `kit/gokyuzu.png`) [yorum].
- Çayır, yumuşak tümseklerden kurulur; arasına beyaz rüzgâr türbini, altıgen halka ve dev meyve serpilir (`04-mekan.png`) [yorum].
- Ufuk ortaya yakındır: üstten **0.46** (`04-mekan.png` y555), göğe geniş yer kalır [ölçüldü].

## Gölge ve ışık
- Gölge kesintisiz geçiştir (golge_ton 0), yumuşaklık 0.80 [yorum].
- Geçiş alışılmışın tersidir: en koyu bant ortanın üstünde, alt taraf açıktır. Baretin altından aşağı: parlama **#96BCDA** (y112), koyu bant **#0085C5** (y146), alt ışıma **#80C3D0** (y198) (`01-yuz.jpg`) [ölçüldü].
- Aynı kural turkuaz figürde renk de değiştirir: üst **#8DDDFD**, gövde **#1BD1F5**, ayak ucu **#5EF0D1** (`02-vucut.png`) [ölçüldü].
- Yeşilde parlama **#B7FDA6**, taban **#4CF021**, dış kenar **#37C503** (`02-vucut.png`): koyu yer siyaha değil daha doygun yeşile gider [ölçüldü].
- Beyaz parlama biçimlidir: üst kenarı keskin, alt kenarı eriyen kubbe; her parçanın tepesinde ayrı bir tane vardır (`02-vucut.png`) [yorum].
- Kenar ışığı 0.55: kafanın alt kenarında, dış hattın birkaç piksel içinde kalın beyaz yay döner (`01-yuz.jpg`) [yorum].
- Güneş kadrajdadır: yıldız biçimli ışın ve göğe dizilmiş ince mercek halkaları (`kit/gokyuzu.png` sağ üst, `kit/su.jpg`) [yorum].

## Çizgi
- Siyah kontur yok; formu dış kenarın bir ton koyulaşması ayırır (`02-vucut.png`, `01-yuz.jpg`) [yorum].
- Arayüz öğesi istisnadır: cam düğme ve yazı lacivert kalın dış hat ile içinde açık ikinci hat taşır (`kit/cam-arayuz.jpg` sayaç ve enerji çubuğu) [yorum].
- Gökyüzünde kontur gibi değil desen gibi duran çizgi vardır: kıvrılan saydam şerit ve ona paralel nokta sıraları (`04-mekan.png` üst, `kit/gokyuzu.png`) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **53.7/100**, parlaklık **73.7/100**, kontrast (V p95 eksi p5) **64.3/100** [ölçüldü].
- Kodla ayrılan ana renkler: #5CAA1C (%29.0), #E5E2E5 (%18.3), #51C0F9 (%11.8), #B2B5B1 (%9.5), #6B6155 (%8.6), #2296C9 (%8.2) [ölçüldü].
- Ortalamayı `03-nesne.png` düşürür: ürün neredeyse renksizdir. Doğa kolu tek başına daha doygundur [yorum].
- Gök tepede **#2F87D6**, ufukta **#A9D4EE** (`kit/gokyuzu.png` y60 ve y740): aşağı indikçe açılır [ölçüldü].
- Ufka yakın gök **#3DBEF9**, göl **#5AC3F1** (`04-mekan.png`): su göğün rengini tekrarlar [ölçüldü].
- Çayır güneşte **#2AB62D**, ağaç gölgesinde **#2B9C11** (`04-mekan.png`) [ölçüldü].
- Uzak tepe griye değil turkuaza kayar: **#26C7AF** (`04-mekan.png` x600 y460) [ölçüldü].
- Havuz **#2AA2E7**, kum **#EDE5E2** (`kit/su.jpg`) [ölçüldü].
- Her figür tek ana renktedir; sarı figür **#FFFA0E** (`02-vucut.png` x1330 y430) [ölçüldü].
- Ürün kolu: yan yüz **#DFDFDF**, ön panel **#AEAEAE**, ayak **#535353** (`03-nesne.png`). Tek renk noktası kırmızı güç ve mavi ev simgesidir [ölçüldü].

## Yüzey
- Doku 0.15: karakterde pürüz yoktur, yüzey jel ya da ıslak cam gibidir (`02-vucut.png`) [yorum].
- Doku yalnız doğadadır: kısa çimen, yaprak, suda ağ gibi beyaz ışık çizgileri (`04-mekan.png`, `kit/su.jpg`) [yorum].
- Desen saydam baskıdır: göğdeki ve yeşil figürün gövdesindeki nokta ızgarası bir kenara doğru sönerek kaybolur (`02-vucut.png` x2260 y1080) [yorum].
- Cam yapı neredeyse görünmezdir, yalnız beyaz çerçevesi ve açık yeşil döşemesi okunur (`kit/cam-ev.jpg`) [yorum].
- Baloncuğun içi boştur; yalnız kenarı ve tek parlama noktası çizilir (`kit/su.jpg`) [yorum].

## 2B'de kodla yapmak için
1. Zemini dikey geçişle doldur: tepede #2F87D6, ufukta #A9D4EE; ufku üstten 0.46 yüksekliğe koy [ölçüldü].
2. Alta #2AB62D yuvarlak tümsekler çiz, gölge yerine #2B9C11 kullan; uzak tepeyi #26C7AF yap [ölçüldü].
3. Figürü 3.3 baş kur: tam daire kafa, armut gövde, dört damla uzuv; parçalar arasında dar boşluk bırak [ölçüldü].
4. Her parçaya dikey üç duraklı geçiş ver: üstte #0085C5, ortada bir ton açık, altta #80C3D0 [ölçüldü].
5. Üstüne beyaz kubbe koy: parçanın eninin üçte ikisi kadar, üstte opaklık 0.8, altta 0; alt içe beyaz ince yay ekle [yorum].
6. Kontur çekme; dış kenarda ana rengin koyusuyla dar bir iç gölge bırak [yorum].
7. Göğe saydam kıvrımlı şerit, sönen nokta ızgarası, 5-10 içi boş baloncuk ve bir yıldız ışınlı güneş koy [yorum].
8. Düğmeyi hap biçimi yap: lacivert dış hat, içinde açık hat, üst yarıda düz bir parlama kesimi [yorum].

## Blender'da 3B yapmak için
1. Kafayı `UV Sphere`, gövde ve uzuvları `Subdivision` uygulanmış damla olarak kur; boy 3.3 baş, parçaları birleştirme [ölçüldü].
2. Doğa kolu malzemesi: `Principled BSDF`, `Roughness` 0.05, `Coat Weight` 1.0, `Transmission` 0.2-0.4; taban #1BD1F5 ya da #4CF021 (denenmedi) [yorum].
3. Alt ışımayı ışıktan bekleme: `Texture Coordinate` Z değerini `Color Ramp`'e bağla, #0085C5 üstte, #80C3D0 altta olsun; bir kısmını `Emission`'a ver (denenmedi) [yorum].
4. Üstteki keskin beyaz kubbe için tepeye büyük bir `Area` ışık koy, yansıması tek parça ve kenarı belirgin olsun [yorum].
5. Kenar yayını `Layer Weight` `Fresnel` çıkışını dar bir rampadan geçirip beyaz ekleyerek ver (denenmedi) [yorum].
6. Göz için #005CBB renginde, eninin 1.8 katı boyda, hafif gömülü iki elips yerleştir; ağız ekleme [ölçüldü].
7. Dünyayı #2F87D6 ile #A9D4EE arasında geçişli kur; zemine kısa çimen parçacığı, arkaya su düzlemi ve beyaz türbin koy [ölçüldü].
8. Baloncuğu `Transparent` ile `Glossy` karışımı ince küre yap; `View Transform` `Standard` olsun ki doygun mavi solmasın (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Ters geçişli jel parlaklık: üstte beyaz kubbe, ortada #0085C5, altta #80C3D0 [ölçüldü].
2. Gökyüzü, su ve çimenin aynı karede olması (#3DBEF9, #5AC3F1, #2B9C11) [ölçüldü].
3. Saydam katman: baloncuk, cam, sönen nokta ızgarası ve ışık şeridi [yorum].

## Bozan 3 hata
1. Alt tarafı koyulaştırmak: malzeme jel olmaktan çıkar, 11'deki opak oyuncak plastiğe döner [yorum].
2. Gümüş krom yansıma koymak: 87'ye (Y2K Blobject) kayar [yorum].
3. Rengi kirletmek, gri sis ya da siyah gölge koymak: iyimser hava bozulur; bu tarzda uzak bile turkuazdır [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: alındaki beyaz kubbeye, gözlerin arasındaki koyu banda ve çenedeki beyaz yaya bak [yorum].
- `02-vucut.png`: aynı kalıbın on renkte nasıl boyandığına, parçaların arasındaki boşluğa ve baskı desenlere bak [yorum].
- `03-nesne.png`: beyaz gövdenin yumuşak köşesine, kumandadaki yuvarlak düğmelere ve tek mavi simgeye bak [yorum].
- `04-mekan.png`: çayır, göl ve türbinin aynı doygunlukta durmasına, sol üstte ve sağ üstte göğe işlenmiş nokta ızgarasına bak [yorum].
- `kit/su.jpg`: güneşin yıldız ışınına, havadaki baloncuk ve sarı balıklara bak [yorum].
- `kit/cam-arayuz.jpg`: sol alttaki sıra yazısının ve enerji çubuğunun cam gibi iki hatlı çizilmesine bak [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: ön, yan ve arka görünüş.** Eldeki tek dönüş sayfası (adaylar klasöründeki andr3, Android robotu) figür başına yaklaşık 100 pikseldir ve düz çizimdir, kullanılmadı.
- Windows Vista ve 7 Aero arayüzü ile Wii menüsü örneklenmedi: elde görseli yok. Cam arayüz yalnız `kit/cam-arayuz.jpg` üstünden anlatıldı.
- Doğa kolunun bütün görselleri tek oyundandır (Frutiger Space). Oyun dönemin eseri değil, o görünümü bugün yeniden kuran bir yapımdır; henüz çıkmadı, 2027 tarihi Steam sayfasındaki plandır.
- `01-yuz.jpg` içinde baş yaklaşık 193 piksel enindedir; büyük bir yüz görseli bulunamadı. Baret saçın yerini tutmaz, boy bu görselden ölçülmedi.
- `03-nesne.png` çizim değil gerçek ürün fotoğrafıdır; 2006 konsolun çıkış yılıdır, fotoğrafın tarihi bilinmiyor.
