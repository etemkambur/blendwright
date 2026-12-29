# 63 - Termal Spektrum ve Röntgen (Thermal Spectrum & X-Ray)
- Aile: Veri Sensör Teknik Arayüz ve Bilimsel Görselleştirme [yorum]
- Tek cümlede tarz: gerçek yüzey rengi tamamen kalkar; dünya yalnız ısı haritası geçişiyle (mor, turuncu, sarı), kızılötesi taramayla ya da yarı saydam iskelet kesitiyle görünür [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 62 (LiDAR) de sensör görüntüsüdür ama dünyayı ayrık noktayla kurar ve rengi uzaklığı söyler; 63'te yüzey kesintisizdir, renk sıcaklığı ya da malzemenin yoğunluğunu söyler [yorum].
- 49'dan (Synthwave Neon) farkı: orada renk ışıktan gelir ve nesneden nesneye değişir; burada bütün kare tek renk tablosundan geçer, tabloda olmayan renk yoktur [yorum].

Dört kol var, birini seç: **demir paleti** (`01-ornek.jpg`), **gökkuşağı paleti** (`02-ornek.jpg`), **bavul röntgeni** (`03-ornek.jpg`), **gri FLIR** (`04-ornek.jpg`) [yorum].

## Oran
- Uygulanmaz: efekt tarzı [yorum].
- Gövde gerçek ölçüdedir; tarz oranı değiştirmez, yalnız rengi değiştirir (`01-ornek.jpg`) [yorum].

## Form
- Uygulanmaz: efekt tarzı [yorum].
- Köşelilik 0.30: form nesneninkidir, sensör köşeleri biraz yuvarlar (`01-ornek.jpg` parmaklar) [yorum].
- Ayrıntı 0.40: desen, yazı ve renk farkı silinir; yalnız sıcaklığı değiştiren kıvrım, saç ve kemer kalır (`01-ornek.jpg`) [yorum].
- Form sıcaklık farkından okunur: yüz çıplak ten olduğu için patlar, gözlük camı kararır (`01-ornek.jpg` y310) [yorum].
- Röntgende form üst üste binen saydam şekillerdir; arkadaki nesne kaybolmaz, öndekiyle toplanır (`03-ornek.jpg`) [yorum].
- Kenar netliği kolu belirler: demir palette geçiş **6.5 px**, gökkuşağında **3 px**, FLIR bulutunda **81 px** (`01-ornek.jpg`, `02-ornek.jpg`, `04-ornek.jpg`) [ölçüldü].

## Gölge ve ışık
- Işık ve gölge yok (golge_ton 0): koyu yer gölge değil soğuk yerdir [yorum].
- Yumuşaklık 0.90: gövdenin içinde geçiş kesintisizdir, yalnız dış kenar serttir (`01-ornek.jpg`) [yorum].
- Sıcaklık sırası: alın **#FFFFFD**, yanak **#F5EDA2**, gövde ortası **#EECC72**, kol **#E28A4B**, pantolon **#D46240**, pantolonun soğuk yanı **#A4352E** (`01-ornek.jpg`) [ölçüldü].
- Cam ısıyı geçirmez, yüzün ortasında koyu durur: gözlük **#A4352E** (`01-ornek.jpg`) [ölçüldü].
- Siyah torba ısıyı geçirir: içindeki el **#DF7D48** görünür, torbanın kendisi **#551219** kalır (`01-ornek.jpg`, `kit/termal-torba.jpg`) [ölçüldü].
- Kenar ışığı 0.00: silueti ışık değil, zeminle sıcaklık farkı ayırır [yorum].

## Çizgi
- Kontur yok; `01-ornek.jpg`, `02-ornek.jpg` ve `04-ornek.jpg` içinde nesnenin çevresinde çizgi çizilmez [yorum].
- Röntgende nesnenin kenarı içinden bir ton koyudur, çünkü ışın orada daha kalın malzeme geçer (`03-ornek.jpg` bavul kabuğu ve gözlük) [yorum].
- Arayüz çizgisi ayrıdır: ince beyaz nişangâh ve cetvel görüntünün üstüne biner, bulanıklaşmaz (`04-ornek.jpg` x960 y540) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **39.7/100**, parlaklık **45.6/100**, kontrast (V p95 eksi p5) **92.2/100** [ölçüldü].
- Kodla ayrılan ana renkler: #030303 (%31.3), #47393B (%12.2), #0000A0 (%11.5), #B5BCC6 (%11.0), #8A9084 (%9.2), #B03F34 (%8.5) [ölçüldü].
- Demir paleti, ışık değeriyle birlikte: %3 **#160305**, %15 **#551219**, %33 **#A4352E**, %50 **#D46240**, %62 **#E28A4B**, %80 **#EECC72**, %91 **#F5EDA2**, %100 **#FFFFFD** (`01-ornek.jpg`) [ölçüldü].
- Zemin **#000000**; karenin **%51** kadarı V 10 altındadır (`01-ornek.jpg`) [ölçüldü].
- Gökkuşağı paleti: soğuk duvar **#0000A8** ve **#0000EC**, ılık varil **#02C3F8**, insan **#E4FE3A**, en yakın figür **#EE0210** (`02-ornek.jpg`) [ölçüldü].
- Bu karenin **%79** kadarı mavidir; sıcak renk azınlıktır ve hedefi gösterir (`02-ornek.jpg`) [ölçüldü].
- Uzak asker sıcak olduğu hâlde **#02C1EA** kalır: uzaklık okunan sıcaklığı düşürür (`02-ornek.jpg` x480 y265) [ölçüldü].
- Röntgende renk malzemedir: organik turuncu **#8D7142**, plastik yeşil **#2F8C38**, metal mavi **#43475F**, boş ekran **#B5BEC7** (`03-ornek.jpg`) [ölçüldü].
- Turuncu üst üste bindikçe koyulaşır: **#8E8E6C** → **#8D7142** → **#88592B**; mavi kanal boş ekranın %54, %33, %22 kadarına iner, kırmızı kanal %77 dolayında kalır (`03-ornek.jpg`) [ölçüldü].
- FLIR kolunda renk hiç yoktur: **#060606**, **#3A3A3A**, **#818181**, **#A2A2A2**, **#FAFAFA** (`04-ornek.jpg`) [ölçüldü].

## Yüzey
- Doku 0.20: malzeme dokusu yoktur; kumaş, saç ve ten aynı düz geçişle görünür [yorum].
- Sensör greni zayıftır: FLIR'da ortalama **%1.7** sapma (`04-ornek.jpg` düz bulut) [ölçüldü].
- Gökkuşağı kolunda figürün üstünde ince gren ve yatay tarama izi vardır (`kit/termal-figur.jpg`) [yorum].
- Küçük sıcak noktalar kare kare durur: 5-10 px'lik yumuşak kareciklerdir (`04-ornek.jpg` x830 y190) [yorum].

## 2B'de kodla yapmak için
1. Önce gri bir sıcaklık haritası çiz: zemin 0, giysi 30-60, açık ten 80-100, cam ve soğuk metal 20-35 [yorum].
2. Giysiyi tenden soğuk tut; kıvrımı ışık yönüne göre değil, kumaşın tene değdiği yere göre açık yap [yorum].
3. Haritayı bulanıklaştır: demir palette dış kenar geçişi 6.5 px, FLIR'da 81 px olsun [ölçüldü].
4. Son adımda tek renk tablosundan geçir: #160305, #551219, #A4352E, #D46240, #E28A4B, #EECC72, #F5EDA2, #FFFFFD. Tablodan sonra renk ekleme [ölçüldü].
5. Gökkuşağı kolunda zemini #0000A8 ile #0000EC arasında tut, insanı #E4FE3A yap; sıcak alan karenin beşte birini geçmesin [ölçüldü].
6. Röntgen kolunda açık zemin (#B5BEC7) koy ve her nesneyi çarpma (multiply) ile bas; malzemeyi #8E8E6C, #2F8C38, #43475F ile ayır [ölçüldü].
7. FLIR kolunda %1.7 gren ekle, sonra keskin beyaz nişangâhı en üste çiz [ölçüldü].

## Blender'da 3B yapmak için
1. Her nesneye 0-1 arası `sicaklik` özelliği (attribute) ver; insan 0.9, giysi 0.5, duvar 0.1 (denenmedi) [yorum].
2. Malzemede `Attribute` → `Color Ramp` → `Emission` kur; lamba ve `Principled BSDF` kullanma. Rampa durakları #160305, #A4352E, #E28A4B, #F5EDA2 [ölçüldü].
3. Kenarı biraz soğut: `Layer Weight > Facing` değerini sıcaklıktan 0.1-0.2 çıkar (denenmedi) [yorum].
4. Isının geçtiği torbayı `Transparent BSDF` ile karıştır, gözlük camını ise düz soğuk `Emission` yap [yorum].
5. Röntgen için yalnız `Transparent BSDF` kullan ve renklerini #8E8E6C, #2F8C38, #43475F yap; üst üste binince kendiliğinden çarpılır. Cycles'ta `Transparent` sıçrama sayısını 32'ye çıkar (denenmedi) [yorum].
6. Röntgende `World` rengi #B5BEC7 olsun; `Shadow` ışını kapalı kalsın [ölçüldü].
7. FLIR için renderi gri al, `Compositor`da bulanıklaştır, gren ve nişangâhı ayrı katman olarak ekle (denenmedi) [yorum].
8. `View Transform` `Standard` olsun; `AgX` renk tablosunu kaydırır (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Gerçek yüzey rengi hiçbir yerde kalmaz [kaynakta yazıyor].
2. Bütün kare tek renk tablosundan geçer; demir paletinde ışık değeri %3 ile %100 arasında hiç geri dönmeden artar [ölçüldü].
3. Renk bir fiziksel şey söyler: sıcaklık (#E4FE3A insan, #0000A8 duvar) ya da malzeme (#2F8C38 plastik, #43475F metal) [ölçüldü].

## Bozan 3 hata
1. Normal ışıklandırılmış renderi gradyanla boyamak: gölge soğuk yer gibi okunur, yüzün yarısı donmuş görünür [yorum].
2. Nesnenin kendi rengini ya da desenini bırakmak: tek tablo kuralı bozulur [yorum].
3. Röntgende şekilleri örtücü üst üste koymak: arkadaki nesne kaybolur, tarama değil kesme kâğıt görünür [yorum].

## Görsellerde nereye bakmalı
- `01-ornek.jpg`: yüzün beyaza patlamasına, gözlüğün kararmasına ve torbanın içindeki ele bak [yorum].
- `02-ornek.jpg`: mavi odada yalnız insanların ve varilin renk almasına bak; soldaki kırmızı figür en yakında duran oyuncudur [yorum].
- `03-ornek.jpg`: turuncu kumaşların üst üste gelince koyulaşmasına ve makasın iki malzemesine, mavi ağız ile yeşil sapa bak [yorum].
- `04-ornek.jpg`: bulanık sıcak bulutlarla keskin beyaz yazının karşıtlığına bak [yorum].

## Eksik ya da emin olunmayan
- Efekt tarzıdır; yüz, vücut, ön, yan ve arka görünüş aranmadı.
- **EKSİK: iskelet röntgeni.** Sniper Elite X-Ray ve Metroid Prime vizör örneği elde yok; tanımdaki yarı saydam iskelet kesiti bu yüzden görselsiz kaldı, yalnız bavul röntgeni var.
- `03-ornek.jpg` ekranın fotoğrafı gibidir; monitör çerçevesi ve mavi oyun arayüzü ortalama renge karışıyor.
- `01-ornek.jpg` gerçek kızılötesi fotoğraftır; renkleri kamera değil, sonradan uygulanan palet verir. Kullanılırsa NASA/JPL-Caltech atfı ister. Sayfası olarak sitenin ana adresi yazıldı.
- `04-ornek.jpg` oyununun yapımcısı bulunamadı; 2026 yılı mağaza sayfasındaki planlanan çıkış tarihidir.
- `kit/termal-torba.jpg` ve `kit/termal-figur.jpg` ana görsellerin kesitidir.
- Airport XRay Simulator için aramada yalnız yayıncı (Rainbow Lab) görüldü; yapımcı ayrı olabilir.
