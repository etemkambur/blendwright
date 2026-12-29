# 74 - Brütalist Monolitizm (Brutalist Monolithism)
- Aile: Grafik Tasarım Afiş ve Mimari Minimalizm [yorum]
- Tek cümlede tarz: dokusu neredeyse sıfır dev çıplak beton kütleler, çok keskin ışık ve insanı küçülten mimari ölçek [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 108 (Steril Beyaz ve Renk Kodlaması) da çıplak düz duvarlarla kurulur ama duvarı beyazdır ve tek ana renk yol gösterir; 74'te duvar gri ya da siyaha yakındır, yolu renk değil ışık ve ölçek gösterir. 1 (Low-Poly) aynı az çokgeni renkli ve sevimli küçük formlarda kullanır, 74 onu kareden taşan tek bir blokta kullanır [yorum].

İki kol var. **Işık kolu** (`kit/sert-isik.jpg`, `kit/isik-cercevesi.jpg`, `kit/kuyu.jpg`): dokusuz blok, neredeyse siyah beyaz, biçimi yalnız ışık açar. **Sisli beton kolu** (`02-vucut.jpg`, `04-mekan.jpg`, `kit/vinc.jpg`, `kit/oda.jpg`): lekeli beton, kapalı gök, pas. `01-yuz.jpg` ve `03-nesne.jpg` ikisinin arasındadır: sert güneş, yeşil sis, sarı makine [yorum].

## Oran
- `kafa_boy` ayarı boş bırakıldı: `02-vucut.jpg` figürünün çizme tabanı ekranın altında kalıyor, öteki tam boy figürler eğilmiş ya da asılı [yorum].
- Yardımcı ölçü, tulumlu adam **en az 4.4 baş**: saç tepesi y41, çene y226, karenin altı y860 (`02-vucut.jpg`). Gerçek boy bundan biraz fazladır; baş gövdeye göre iridir [ölçüldü].
- Göz/yüz eni **0.31**: soldaki göz 59, kulaksız yüz 190 piksel (`01-yuz.jpg` y235 ve y250). Yalnız bu karakter içindir; `02-vucut.jpg` ve `kit/oda.jpg` yüzlerinde göz, çukurun içinde ince bir aralıktır [ölçüldü].
- İnsan mekânda karenin yüksekliğinin **%5.4**'i kadardır: köprüdeki turuncu giysili figür 58 piksel (`04-mekan.jpg`) [ölçüldü].
- İnsan nesnede de küçüktür: makine kabini, üstünde asılı duran figürün en az **6.2** katıdır ve karenin altından taşar (`03-nesne.jpg`) [ölçüldü].
- Pencere kat aralığının **%29**'u kadar yüksektir, gerisi sağır duvardır (`04-mekan.jpg` x200) [ölçüldü].
- El/yüz oranı ölçülmedi: `02-vucut.jpg` elleri yana dönük, `01-yuz.jpg` elinin yalnız kenarı görünüyor [yorum].

## Form
- Köşelilik 0.95: kutu, levha, basamak, yarık. Eğri yalnız silindir kulede (`04-mekan.jpg` x985 y395) ve makinenin yuvarlatılmış kolunda var (`03-nesne.jpg`) [yorum].
- Ayrıntı 0.35: büyük blok boştur, ayrıntı tekrar eden küçük parçadan gelir: pencere sırası, basamak, korkuluk (`04-mekan.jpg`, `kit/sert-isik.jpg`) [yorum].
- Kütle bölünmez: tek duvar karenin bir kenarından ötekine gider, üst ya da alt ucu görünmez (`04-mekan.jpg` arka duvar, `kit/kuyu.jpg`) [yorum].
- Pencere çıkıntı değil oyuktur; çerçevesi, camı ve pervazı yoktur (`04-mekan.jpg`) [yorum].
- Aynı parça derinliğe doğru küçülerek dizilir: ışık çerçeveleri iç içe en az yedi kez tekrarlanır (`kit/isik-cercevesi.jpg`) [yorum].
- Karakter az çokgenlidir: saç kalın köşeli levhalar hâlinde (`01-yuz.jpg`), kafanın dış hattı kırık düz çizgilerden oluşur (`02-vucut.jpg`) [yorum].

## Gölge ve ışık
- Sayılabilir gölge basamağı 0'dır: bir yüzün içinde ton kesintisiz akar, bant yoktur (`01-yuz.jpg` alın ve boyun). Sertlik basamaktan değil, gölgenin sınırından gelir [yorum].
- Gölge yumuşaklığı 0.20: düşen gölgenin kenarı keskin, yüzdeki geçiş biraz yumuşaktır [yorum].
- Işık alan yüz **#FAFFFD**, hemen yanındaki boşluk **#262022**: iki uç aynı kenarda buluşur (`kit/sert-isik.jpg` (1330,640) ve (1250,700)) [ölçüldü].
- Işık almayan blok **#2F2D30**, onun da arkası **#100F14**: biçim karanlıkta bile iki yakın tonla seçilir (`kit/sert-isik.jpg`) [ölçüldü].
- Güneşli zemin **#FBE2C4**, bina gölgesi **#728564**: gölge siyah değil yeşildir ve kocaman düz kenarlı bir şerittir (`01-yuz.jpg`) [ölçüldü].
- Ten **#FFE4D3**, çene altındaki gölge **#998560** (`01-yuz.jpg`) [ölçüldü].
- Kapalı havada gölge zayıflar, derinliği sis kurar: yakın duvar **#4E585A**, orta kule **#626A6D**, uzak duvar **#8F999A**, gök **#ACB6B8** (`04-mekan.jpg`) [ölçüldü].
- Kenar ışığı 0.05: karakteri fondan ayıran parlak hat yoktur, açık zemin önünde koyu saç ayırır (`01-yuz.jpg`) [yorum].

## Çizgi
- Kontur 0: hiçbir figürde ve binada dış çizgi yok, kenarı ton farkı kurar (`02-vucut.jpg`, `04-mekan.jpg`) [yorum].
- Çizgi gibi görünen şey derz ve çatlaktır: duvar panellerinin arasındaki ince koyu hat (`kit/sert-isik.jpg` sağ üst) [yorum].
- İnce çizgiyi nesneler verir: korkuluk, halat, vinç kolu; kalın kütlenin önünde tek başına durur (`kit/vinc.jpg`) [yorum].
- Kaş ve kirpik koyu, köşeli düz şekillerdir; bu doku boyasıdır, kontur değildir (`01-yuz.jpg`) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **31.4/100**, parlaklık **43.7/100**, kontrast (V p95 eksi p5) **84.3/100** [ölçüldü].
- Kodla ayrılan ana renkler: #2B3A34 (%21.4), #4B5952 (%16.0), #111913 (%14.8), #698167 (%14.6), #8F997D (%11.5), #ADB2AC (%8.2) [ölçüldü].
- Bu listedeki yeşil iki oyundan yalnız birinin sisinden gelir; `04-mekan.jpg` ve `kit/sert-isik.jpg` neredeyse renksizdir [yorum].
- Beton nötr gri değildir, hafif soğuk ya da yeşile çalar: aydınlıkta **#B3C1B8**, gölgede **#677168** (`kit/vinc.jpg`), kapalı odada **#323A2E** (`02-vucut.jpg`) [ölçüldü].
- Sis rengi **#53755D**; makinenin betonla aynı tonda duran tavanı **#C1BD9F** (`03-nesne.jpg`) [ölçüldü].
- Renk insana ve makineye ayrılır: kazak **#FFCE7E**, saç **#44948F** ve **#030D1A** (`01-yuz.jpg`), tulum **#114455** (`02-vucut.jpg`), makine gövdesi **#886B2A**, koyusu **#7E6E3A** (`03-nesne.jpg`) [ölçüldü].
- Karanlık odada baş lamba gibi parlar: **#FEFF99** (`kit/oda.jpg`), koridorda sönük hâli **#C4C292** (`02-vucut.jpg`) [ölçüldü].
- Mekândaki tek sıcak ton pas: **#423A35**; boşluklar siyaha yakın **#162019** (`04-mekan.jpg`) [ölçüldü].

## Yüzey
- Doku 0.45: iki kolun ortalamasıdır. Işık kolunda duvar düz boyalı gibidir, sisli beton kolunda leke ve gözenek açıkça görünür [yorum].
- Araştırma notu dokuyu "neredeyse sıfır" der; bu `kit/sert-isik.jpg` için doğru, `04-mekan.jpg` için değildir: köprü ve blok duvarı koyu benekli betondur [yorum].
- Doku çözünürlüğü düşüktür: yakındaki duvarda kare kare pikseller seçilir (`02-vucut.jpg` arka duvar, `03-nesne.jpg` tavan kenarı) [yorum].
- Beton mattır, yansıma yoktur; dikey akıntı izi ve kalıp çizgisi taşır (`kit/vinc.jpg`) [yorum].
- Makine boyası blok blok aşınmıştır, aşınma pürüzsüz değil basamaklıdır (`03-nesne.jpg`) [yorum].

## 2B'de kodla yapmak için
1. Zemini #ACB6B8 ile doldur; ufka doğru hafif koyulaşan tek geçiş yeter, bulut çizme [yorum].
2. Üç derinlik katmanı aç ve her birine tek düz renk ver: uzak #8F999A, orta #626A6D, yakın #4E585A [ölçüldü].
3. Yakın katmana karenin üç kenarından taşan tek bir dikdörtgen koy; bütün çizgilerini aynı kaçış noktasına götür [yorum].
4. Üstüne pencere ızgarası diz: oyuk yüksekliği kat aralığının %29'u, içi #162019 rengine yakın, çerçevesiz [ölçüldü].
5. Işık için tek yön seç; ışık alan çokgeni #FAFFFD, yanındakini #262022 ile doldur, arayı bulanıklaştırma [ölçüldü].
6. İnsanı en son ekle: kare yüksekliğinin %5.4'i boyunda, #FFCE7E ya da benzeri tek sıcak renk [ölçüldü].
7. Beton lekesini düşük çözünürlüklü gürültüyle (kısa kenar 128 piksel, "nearest" büyütme) düşük opaklıkta çarp; ışık kolunda bu adımı atla [yorum].
8. Kontur ekleme; panel derzini 1 piksel koyu çizgiyle ve seyrek koy [yorum].

## Blender'da 3B yapmak için
1. Küpleri gerçek ölçüyle kur: insan 1.8 m, blok en az 60 m; pahı (bevel) kapalı tut ya da 2 cm'yi geçme (denenmedi) [yorum].
2. Pencereyi `Array` ile çoğalttığın kutuları `Boolean` ile oyarak aç; oyuk yüksekliği kat aralığının %29'u olsun [ölçüldü].
3. Tek `Sun` ışığı koy, `Angle` 0.2° ile 0.5° arası; gölge kenarı böyle keskin kalır (denenmedi) [yorum].
4. `World` rengini çok kıs (Strength 0.05): ışık almayan yüz #2F2D30 dolayına insin (denenmedi) [yorum].
5. Beton için `Principled BSDF`: Roughness 0.95, Specular 0.1, renk #B3C1B8; dokuyu 256 piksel ve `Closest` ile bağla (denenmedi) [yorum].
6. Sisli kol için `Volume Scatter` ya da `Mist` geçişi kullan; uzak duvar #8F999A, gök #ACB6B8 olacak kadar aç [ölçüldü].
7. Işık kolu için duvarda dar bir yarık aç, arkasına `Emission` levha koy; yarığın kenarındaki yüz #FAFFFD olana kadar güçlendir (denenmedi) [yorum].
8. Kamerayı insan göz hizasına koy, 18-24 mm mercekle yukarı ya da boşluğa baktır; bloğun ucunu kadraja alma (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. İnsanın karede küçücük kalması: mekânda yüksekliğin %5.4'i, makinenin yanında en az 6.2 kat fark [ölçüldü].
2. Kenarları kareden taşan, süssüz, tek parça beton kütle (`04-mekan.jpg`, `kit/kuyu.jpg`) [yorum].
3. Işık ile karanlığın aynı kenarda, ara ton olmadan buluşması: #FAFFFD ve #262022 [ölçüldü].

## Bozan 3 hata
1. Binaya süs, cam yansıması, tabela ve çok malzeme eklemek: sıradan şehir olur [yorum].
2. Bloğu bütünüyle kadraja sığdırmak: maket gibi görünür, ezici ölçek kaybolur [yorum].
3. Duvarı temiz beyaza çevirip tek ana renkle yol göstermek: 108'e kayar [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: arkadaki düz kenarlı dev gölgeye ve yüzdeki geçişin ondan daha yumuşak olmasına bak [yorum].
- `02-vucut.jpg`: iri, sarımsı başa, duvarın karesel lekelerine ve rengin yalnız giyside durmasına bak [yorum].
- `03-nesne.jpg`: kabin duvarındaki küçücük asılı figüre ve sisin içinde solan arka plana bak [yorum].
- `04-mekan.jpg`: soldaki pencere ızgarasına, köprünün ucundaki turuncu insana ve kat kat açılan griye bak [yorum].
- `kit/sert-isik.jpg`: aynı bloğun bir yüzünün beyaz, yanının siyah olmasına bak [yorum].
- `kit/isik-cercevesi.jpg`: tek formun tekrarla sonsuz koridora dönüşmesine bak [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: ön, yan ve arka görünüş.** Aynı karakterin üç görünüşü adaylarda yok.
- Boy boş: `02-vucut.jpg` çizmesinin tabanı karede yok, altyazı şeridi de bacağın üstüne biniyor. 4.4 alt sınırdır, ayara yazılmadı.
- Göz/yüz ölçüsünde sağ yüz kenarı kirpik ve saça çok yakın; birkaç piksellik kayma payı var.
- Makine ölçüsünde figür bacakları bükülü asılı duruyor ve kabinin altı görünmüyor; sayı alt sınırdır.
- `01-yuz.jpg` anime yüzlü bir karakterdir; yüz biçimi bu mimari tarzın şartı değildir. Motorslice araştırma notundaki örneklerde yoktur, adaylardan alındı.
- Listedeki Lorn's Lure örneklenmedi: elde görsel yok.
- `kit/sert-isik.jpg`, `kit/isik-cercevesi.jpg` ve `kit/kuyu.jpg` altındaki oyun imzası kesildi.
- Işığın güneş mi yapay mı olduğu NaissanceE karelerinde anlaşılmıyor; keskin güneş yalnız `01-yuz.jpg` içinde açık.
