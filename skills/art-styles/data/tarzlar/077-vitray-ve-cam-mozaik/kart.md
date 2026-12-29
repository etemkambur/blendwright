# 77 - Vitray ve Cam Mozaik (Stained Glass)
- Aile: Tarihî Sanat Halk Sanatı ve Dekoratif Gelenekler [yorum]
- Tek cümlede tarz: kurşun çerçeveyle ayrılmış yarı saydam renkli cam parçaları, arkadan süzülen sıcak ışık ve simetrik desen [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 106 (Art Nouveau) da kalın dış, ince iç çizgi kullanır, ama rengi kâğıda basılı ve soluktur; 77'de renk ışığın kendisidir, her kalın çizgi bir cam parçasını tam kapatır ve iki yanında renk değişir (`01-yuz.jpg` x110 y300) [yorum].

Üç kol var: **boyalı kilise camı** (`01-yuz.jpg`, `02-vucut.jpg`), **Tiffany'nin damarlı camı** (`03-nesne.jpg`, `04-mekan.jpg`) ve **ekrandaki cam dünya** (`kit/gleamlight-mekan.jpg`, `kit/sovalye-film.jpg`). İlk kolda ayrıntıyı fırça, ikincide camın kendi damarı verir [yorum].

## Oran
- `kafa_boy` boş: `02-vucut.jpg` içindeki azizenin başında taç var, ayakları da öndeki cüppenin arkasında kalıyor [yorum].
- Göz/yüz boş: iki ana figürün yüzü de üç çeyrek dönüktür [yorum].
- Yüz uzun ovaldir; burun kaşla tek çizgide birleşir, ağız küçüktür (`01-yuz.jpg` x290 y380) [yorum].
- Göz badem biçimlidir, bebek köşeye kayar ve beyazı boş cam bırakılır (`01-yuz.jpg` x355 y370) [yorum].
- El yüze göre iridir ve parmaklar uzundur, çünkü jest uzaktan okunmalıdır (`kit/mujde-tam.jpg` x1300 y1540) [yorum].
- Figür panonun boyunu doldurur; mimari ince bir çerçeve olarak kalır (`kit/mujde-tam.jpg`) [yorum].

## Form
- Köşelilik 0.45: insan ve bitki yuvarlak parçalarla, çerçeve ve mimari düz parçalarla kurulur [yorum].
- Ayrıntı 0.85: küçük parça odakta toplanır, gök ve sütun büyük tek parça kalır (`04-mekan.jpg` x940 y1600) [yorum].
- Baş, el ve kitap ayrı birer camdır; parça sınırı anatomiyi izler (`01-yuz.jpg` x510 y620) [yorum].
- Parça içbükey dar köşeye girmez; kesilemeyecek yerde fazladan bir kurşun çizgi geçer (`02-vucut.jpg` x650 y430) [yorum].
- Çerçeve eşit adımla döner: kare en **48.2 px**, adım **80.5 px** (`04-mekan.jpg` y80) [ölçüldü].
- Lambada parça tüy yönünde uzar, bordürde tuğla gibi dizilir (`03-nesne.jpg` y900 ve y1175) [yorum].
- 3B'de gövde birbirine değmeyen eğri plakalara ayrılır, aradan arkası görünür (`kit/sovalye-film.jpg` x700 y730) [yorum].

## Gölge ve ışık
- golge_ton 0 ve gölge rengi boş: ışık arkadan geldiği için biçime düşen gölge yoktur [yorum].
- Koyuluk iki yoldan gelir: kurşun ışığı keser, boya kısar [yorum].
- En parlak yer boyasız camdır: alın **#CACEC3**, yanındaki kurşun **#0A0907** (`01-yuz.jpg`) [ölçüldü].
- Kumaş kıvrımı gölgeyle değil, camın üstüne çekilen siyah fırça çizgisiyle anlatılır (`01-yuz.jpg` x610 y720) [yorum].
- Tiffany hacmi camın içindeki geçişle verir: sütunun ışıklı yanı **#EAD4A4**, öbür sütunun ortası **#DCD5C3** (`04-mekan.jpg`) [ölçüldü].
- Gün batımı en açık ve en sıcak alandır: **#FFE772** (`04-mekan.jpg` x800 y1560) [ölçüldü].
- Kenar ışığı 0: filmdeki plakanın turuncu kenarı ışık değil camın rengidir, **#9B4A17** (`kit/sovalye-film.jpg`) [yorum].

## Çizgi
- İki ayrı çizgi vardır: kurşun **47 px**, fırça **8.3 px**; kurşun **5.7** kat kalındır (`01-yuz.jpg` y300 ve y380) [ölçüldü].
- 15. yüzyıl panosunda kurşun, pano eninin **%1.3**'i kadardır (`02-vucut.jpg`) [ölçüldü].
- Tiffany penceresinde ince kurşun görüntü eninin **%0.44**'si, sütun kenarındaki kalını **%0.78**'idir (`04-mekan.jpg`) [ölçüldü].
- Lambada kurşun **13.0 px**, yanındaki cam parçasının **0.11** katıdır (`03-nesne.jpg` y1175) [ölçüldü].
- Gleamlight'ta siyah şerit ekran boyunun **%0.76**'idir (`kit/gleamlight-mekan.jpg` y880) [ölçüldü].
- Kurşun hiçbir yerde boşlukta bitmez; ya başka kurşuna ya çerçeveye bağlanır [yorum].
- Fırça çizgisi incelip kalınlaşır, kurşun az oynar; kontur_degisken 1 [yorum].
- `kontur_yuzde` boş: tam görünen ayakta figür yok, yerine yukarıdaki pano oranı kullanılır [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **35.3/100**, parlaklık **38.6/100**, kontrast (V p95 eksi p5) **86.3/100** [ölçüldü].
- Kodla ayrılan ana renkler: #0A0C09 (%29.3), #303429 (%21.1), #5A4C34 (%11.0), #C1C1AB (%8.9), #A29E8A (%8.4), #7B735F (%7.4) [ölçüldü].
- Ortalama gerçek camdan koyu ve soluktur: `03-nesne.jpg` siyahtan griye geçen stüdyo fonu içerir, kurşun da her görselde yer kaplar [yorum].
- Leoben camı: mavi **#0BA6DE**, kırmızı **#AF0116**, yeşil **#2F5D39**, pembe **#DC9780** (`01-yuz.jpg`) [ölçüldü].
- Melle camı daha koyudur: mavi **#32418F**, kırmızı **#6A352E**, renksiz cam **#E9ECE2** (`02-vucut.jpg`) [ölçüldü].
- Lamba: tavus gözü **#0300DD**, tüy **#4B6D99**, şerit **#A8472B** ile **#FEBE73** arası (`03-nesne.jpg`) [ölçüldü].
- Hinds penceresi: çerçeve karesi **#FEC900**, yeşil levha **#257000** (`04-mekan.jpg`) [ölçüldü].
- Yan yana iki parça aynı renkse bile tonu biraz farklıdır (`03-nesne.jpg` y1175) [yorum].

## Yüzey
- Doku 0.60: cam düz boya değildir; damar, kabarcık, çizik ve leke taşır [yorum].
- Eski camda boya aşınmış, alttan ışık noktaları sızar (`02-vucut.jpg` x780 y1100) [yorum].
- Tiffany camında damar parça boyunca akar ve her parçada yönü değişir (`03-nesne.jpg` x1450 y800) [yorum].
- Kırmızı zeminde desen kazınarak açılır: siyah boya sürülür, kıvrım dal silinir (`kit/mujde-tam.jpg` x2000 y2250) [yorum].
- Kurşun mat ve koyudur, eklem yerinde lehim şişkinliği görünür (`04-mekan.jpg` x860 y1300) [yorum].

## 2B'de kodla yapmak için
1. Figürü önce kapalı bölgelere ayır: yüz, saç, el, kumaşın her büyük kıvrımı ayrı çokgen olsun; çokgenler arasında boşluk kalmasın [yorum].
2. Zemini `Voronoi` ile değil, figürün kenarından çerçeveye giden az sayıda çizgiyle böl; kurşun uçları hep birleşsin [yorum].
3. Her parçaya paletten bir renk ver (#0BA6DE, #AF0116, #2F5D39, #FEC900), sonra parlaklığını parça başına ±%8 oynat (denenmedi) [yorum].
4. Parça içine yönü rastgele, uzatılmış gürültü koy; tepe noktaları #CACEC3 tonuna yaklaşsın [yorum].
5. Bölge sınırlarını #0A0907 ile çiz: pano eninin %1.3'i kalınlık, uç ve birleşim yuvarlak [ölçüldü].
6. Yüz ve kıvrım çizgisini kurşundan 5.7 kat ince, ucu incelen fırçayla çiz [ölçüldü].
7. Parlaklığı kurşunun altından taşır: cam katmanını bulanıklaştırıp `screen` ile üste ekle, kurşunu en üste sert koy [yorum].
8. Çerçeve bordürünü kare en / adım = 48.2 / 80.5 oranıyla diz [ölçüldü].

## Blender'da 3B yapmak için
1. Desen eğrilerini `Curve` olarak çiz, `Fill` ile parçalara ayır; her parça ayrı ada olsun [yorum].
2. Kurşunu aynı eğrilerden üret: `Curve` bevel, H kesitli profil; eni parça eninin 0.11 katı (denenmedi) [yorum].
3. Cam için `Principled`: `Transmission` 0.8, pürüzlülük 0.25-0.40, renk #0BA6DE gibi doygun; kalınlığı `Solidify` ile 3 mm ver (denenmedi) [yorum].
4. Oyun motorunda saydamlık yerine `Emission` kullan: renk dokusu ışık dokusuyla çarpılsın, saydam sıralama sorunu çıkmaz [yorum].
5. Damar için gerdirilmiş `Noise` ve az `Voronoi` kabarcık; koordinatı parça başına `Random per Island` ile döndür [yorum].
6. Işığı camın arkasına koy: geniş `Area`, sıcak beyaz; önden dolgu ışığı çok az olsun, yoksa kurşun griye döner [yorum].
7. Karakterde gövdeyi eğri plakalara böl, aralarını açık bırak; önce tel kafesi kur, sonra camı tak (`kit/sovalye-tel-kafes.jpg`) [yorum].
8. Zemine renkli ışık lekesi düşür: `Cycles`'ta saydam gölge, oyunda `Light Cookie` ya da yansıtma dokusu [yorum].

## Olmazsa olmaz 3 özellik
1. Her renk parçasını kapatan koyu kurşun: #0A0907 [ölçüldü].
2. Arkadan gelen ışık: en açık yer camın içi, en koyu yer çizgi [kaynakta yazıyor].
3. Kurşun ile fırça arasında açık kalınlık farkı: 5.7 kat [ölçüldü].

## Bozan 3 hata
1. Camı düz renk doldurmak: sonuç kalın konturlu vektör çizime döner [yorum].
2. Resmi figürden habersiz rastgele çokgene bölmek: kırık cam olur, vitray olmaz [yorum].
3. Işığı önden vermek ve cisme gölge düşürmek: cam boyalı plastiğe benzer [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: burun çizgisi ile halenin çevresindeki kurşunun kalınlık farkına bak [yorum].
- `02-vucut.jpg`: mavi elbisenin kaç parçaya bölündüğüne ve kurşunun kol, kuşak ve kılıçta nereden geçtiğine bak [yorum].
- `03-nesne.jpg`: tüy parçalarının göze doğru küçülmesine ve renk sırasına bak [yorum].
- `04-mekan.jpg`: çiçekteki küçük parça ile göğün büyük parçası arasındaki farka bak [yorum].

## Eksik ya da emin olunmayan
- Ön, yan ve arka görünüş eksik; vitray tek yüzlü bir sanat, `kit/sovalye-film.jpg` dışında 3B figür yok.
- `kit/sovalye-film.jpg` ve `kit/sovalye-tel-kafes.jpg` film taramasıdır, kenarları yumuşaktır; ölçü için kullanılmadı.
- `03-nesne.jpg` için müzenin verdiği ad ve yıl doğrulanamadı; Tiffany'ye bağlanması desenine ve klasör notuna dayanır.
- `kit/gleamlight-mekan.jpg` yapımcı stüdyosu bulunamadı, yalnız yayıncı yazıldı.
- `01-yuz.jpg` içindeki kurşun ölçüsüne iki yandaki boyalı siyah kenar da girer; gerçek kurşun biraz daha ince olabilir.
- `02-vucut.jpg` pano eni kesit eğrisiyle değil ızgaradan gözle okundu.
- Pano ve pencerelerin restorasyonda eklenmiş kurşunları ayrılamadı.
