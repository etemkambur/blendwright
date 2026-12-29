# 003 - Stylized PBR (Stylized PBR)
- Aile: Stilize 3B Oyun ve Karakter Estetiği [yorum]
- Tek cümlede tarz: Abartılı ve sadeleştirilmiş formların, gerçekçi ışığa malzemesine göre ayrı tepki veren (metal parlar, kumaş mat kalır) kontursuz 3B yüzeylerle birleşmesi [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 2 (Hand-Painted) ile sade formu paylaşır; 2'de parlama ve gölge dokuya elle boyanır, 3'te bunları sahne ışığı ile roughness ve metallic değerleri üretir. 6 (Yarı Gerçekçi) ile malzemeyi paylaşır; 3'te form ve yüz daha abartılı, küçük ayrıntı daha azdır [yorum].

## Oran
- Boy iki ayakta figürden ölçüldü: Tracer **6.2 baş** (`gorunus/on.jpg`, en uzun saç dikeni y27, çene y204, ayak y1129; 1102/177), Soldier: 76 **8.1 baş** (`02-vucut.png`, saç y27, maske altı y147, ayak y1004; 977/120). İkisinin ortalaması **7.2** [ölçüldü].
- Tracer'ın saç dikenleri sayılmazsa (saç kütlesi üstü yaklaşık y55) boyu 7.2 baş çıkar (1074/149). Soldier'ın çenesi maskeli olduğu için onun değeri yaklaşıktır [ölçüldü].
- Tek bir "doğru boy" yoktur: aynı oyunda çevik kız 6.2, asker 8.1 baştır. Oran, karakterin rolüne göre seçilir [yorum].
- Göz/yüz eni `01-yuz.jpg` (Brigitte, yüz 11° düzeltildikten sonra): sol göz 55/190 = 0.29, sağ göz 58/190 = 0.31, ortalama **0.30**; göz eni siyah göz çizgisi dahildir [ölçüldü].
- Bacak boyu (kasıktan ayağa) tam boyun Soldier'da %50'si (487/977), Tracer'da %53'üdür (580/1102) [ölçüldü].
- Soldier'ın ceketli omuz genişliği baş eninin **3.4** katıdır (309/90) [ölçüldü].
- El/yüz oranı ölçülmedi: eller kıvrık ve eldivenli, yüzlerin saç çizgisi ya da çenesi kapalı [yorum].

## Form
- Köşelilik 0.45: ten ve kumaş yumuşak eğridir, zırh, taş ve makine geniş pahlı düz yüzeylerdir. İkisi aynı figürde yan yana durur (`02-vucut.png` kol kumaşı ve kaval zırhı) [yorum].
- Ayrıntı 0.5: önce büyük kütle, sonra birkaç orta parça (kayış, cep, plaka), en sonda az sayıda çizik gelir. Boş bırakılan geniş alanlar gözü dinlendirir (`02-vucut.png` göğüs) [yorum].
- Kenarlar bıçak gibi değil, kalın pahlıdır; paha düşen ışık ince parlak bir şerit yapar (`03-nesne.jpg` tekerlek dişleri, `02-vucut.png` kaval plakası) [yorum].
- Saç tek tek tel değil, 10-20 kalın tutamdır; tutamın içinde ince bant gibi ton değişimi vardır (`01-yuz.jpg`) [yorum].
- Mimaride eğri ve şişkin hatlar kullanılır; taşlar az sayıda ve iri çizilir (`03-nesne.jpg` duvar ve kuleler) [yorum].

## Gölge ve ışık
- Sayılabilir gölge basamağı yoktur, geçiş kesintisizdir (golge_ton 0): `03-nesne.jpg` çelik gövdesinde aynı sütunda (x560-575) RGB y730'da 143,147,166'dan y840'ta 35,30,26'ya aralıksız iner [ölçüldü].
- Ten gölgesi **#D0825E** (`gorunus/on.jpg` x340 y212, Tracer çene altı), aydınlık ten **#FEC99E** (x338 y238) [ölçüldü].
- Tende gölge yalnız koyulaşmaz: renk açısı 27°'den 19°'ye (kırmızıya) kayar, doygunluk 38'den 55'e çıkar, parlaklık 100'den 82'ye iner [ölçüldü].
- Zeminde güneş gölgesi maviye kayar: aydınlık yol **#B5B0AD** (`03-nesne.jpg` x1000 y1060), gölgesi **#525874** (x850 y1060). Gölge siyah değildir, parlaklığı 45'tir [ölçüldü].
- Geçiş yumuşaklığı 0.7: ten ve kumaşta geniş, güneşin yere düşürdüğü gölgede dardır [yorum].
- Kenar ışığı 0.45: `01-yuz.jpg` yüzün sol kenarında ince mavi-mor bir şerit görülür; sunum figürlerinde zayıftır [yorum].

## Çizgi
- Dış çizgi (kontur) yoktur. Formu renk farkı, gölge ve parlak pah ayırır (`02-vucut.png`, `03-nesne.jpg`) [yorum].
- Birleşme yerlerindeki koyu hatlar çizgi değil, dar aralıklarda biriken gölgedir (ambient occlusion) (`02-vucut.png` fermuar ve cep kenarları) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **28.1/100**, parlaklık **47.7/100**, kontrast (V p95 eksi p5) **79.6/100**; saydam zemin sayılmadı [ölçüldü].
- Kodla ayrılan ana renkler: #3E3838 (%23.3), #282524 (%14.3), #524E51 (%13.2), #BBAFA2 (%11.5), #74747D (%10.8), #7D5337 (%9.6), #C48C51 (%6.8) [ölçüldü].
- Ortalama doygunluk düşüktür, çünkü alanın çoğu nötr gri, siyah ve kemik rengidir. Karakteri tanıtan renk az yerde ama doygundur: Soldier'da mavi deri **#4A5194** ve kırmızı **#AF3036**, nötr göğüs **#CCBFB5** ve pantolon **#433E38** yanında durur [ölçüldü].
- Blizzard'ın yazdığı malzeme renkleri (Soldier): mavi deri #525D9B, kırmızı deri #D53231, metal #494149, pantolon #584E47, ten #FACDB2, vizör #F94C18 [kaynakta yazıyor: https://d1u1mce87gyfbn.cloudfront.net/media/reference/soldier76_reference.pdf].
- Işık altında görünen renk yazılan renkten koyudur: mavi deri #525D9B yerine #4A5194, kırmızı #D53231 yerine #AF3036 ölçüldü. Malzemeye yazılan renkle ekranda görünen rengi karıştırma [ölçüldü].

## Yüzey
- Malzemeyi renk değil, parlaklık aralığı ayırır: Soldier'da mat pantolonun parlaklığı (0-255) 41-88 arasında, koyu metal kavalınki 57-148 arasında değişir. Aralık 47'ye karşı 91'dir, metalde yaklaşık iki kat [ölçüldü].
- Doku 0.4: gözenek ve lif gibi çok küçük ayrıntı neredeyse yoktur; geniş lekeler, seçilmiş çizikler ve kenar aşınması vardır (`03-nesne.jpg` kahverengi kasa, `02-vucut.png` ceket) [yorum].
- Metal gökyüzünü yansıtır: çelik gövdenin üstü mavi-gri **#8A9ABE**, altı **#2A2623** ölçüldü (`03-nesne.jpg` x625 y715 ve y820) [ölçüldü].
- Ten yumuşak ve sıcaktır, çil gibi birkaç büyük işaret taşır; gözenek görünmez (`01-yuz.jpg`) [yorum].

## 2B'de kodla yapmak için
1. Silüeti kur: role göre boyu 6.2 ile 8.1 baş arasında seç, bacağı boyun yaklaşık yarısı yap [ölçüldü].
2. Her parçaya bir malzeme adı ver (ten, kumaş, deri, koyu metal, açık metal) ve taban rengini düz doldur; kontur çizme [yorum].
3. Yumuşak ve kesintisiz ışık geçişi ver: tende gölgeyi #D0825E yönünde sıcak ve doygun, dış zeminde #525874 yönünde mavi yap [ölçüldü].
4. Parlaklık aralığını malzemeye göre değiştir: matta dar, metalde yaklaşık iki kat geniş [ölçüldü].
5. Metalde üstte gökyüzü rengi, altta koyu kahve-siyah, arada dar parlak bant çiz; kumaşta bu bandı kullanma [yorum].
6. Sert parçaların ışığa bakan kenarına ince açık pah şeridi, birleşme yerlerine yumuşak koyu gölge ekle [yorum].
7. Son olarak yalnız birkaç çizik ve aşınma koy; geniş alanları boş bırak [yorum].

## Blender'da 3B yapmak için
1. Büyük kütleleri abartarak kur; sert parçalara gözle görülür kalın `Bevel` ver, sonra `Weighted Normal` ekle [yorum].
2. Her malzemeyi `Principled BSDF` ile yap. Denenmemiş başlangıç değerleri: kumaş Metallic 0 ve Roughness 0.8, deri 0 ve 0.5, koyu metal 1 ve 0.4, çelik 1 ve 0.25 [yorum].
3. Tende `Subsurface Weight` 0.1-0.2 ile başla; hedef gölge #FEC99E'den #D0825E'ye kaymalıdır, değeri buna bakarak ayarla [yorum].
4. Roughness'a büyük lekeli bir `Noise Texture` ile küçük oynama ver; ince gürültü ve gözenek ekleme [yorum].
5. Kenar aşınmasını `Bevel` düğümü ya da bake edilmiş kenar haritasıyla yalnız çıkıntılı yerlere koy; oyuna girecekse sonucu dokulara bake et [yorum].
6. Işık: bir güneş, mavi gök dolgusu (HDRI ya da World) ve zayıf bir arka ışık. Metalin yansıtacağı bir ortam olmazsa metal siyah görünür [yorum].
7. `Freestyle` ve ters çevrilmiş kabuk konturu kullanma [yorum].

## Olmazsa olmaz 3 özellik
1. Malzemeler ışığa ayrı ayrı tepki verir; metalin parlaklık aralığı matın yaklaşık iki katıdır (91'e karşı 47) [ölçüldü].
2. Form sade ve abartılıdır; sert parçaların kenarı kalın pahlıdır [yorum].
3. Kontur yoktur; gölge kesintisizdir ve tende sıcak, dış zeminde mavi renge kayar [ölçüldü].

## Bozan 3 hata
1. Bütün parçalara aynı parlaklığı vermek: her şey plastik görünür ve 11 numaraya (Oyuncak) kayar [yorum].
2. Gözenek, ince lif ve her yere eşit çizik eklemek: 6 numaraya (Yarı Gerçekçi) kayar [yorum].
3. Gölgeyi siyah ya da taban rengin koyusu yapmak: ten kirli, zemin cansız görünür [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: göz/yüz oranına (0.30), burnun altındaki kırmızıya dönen gölgeye ve kalın saç tutamlarına bak. Işık hafif sıcaktır, ten rengi için `gorunus/on.jpg` daha doğrudur [yorum].
- `02-vucut.png`: aynı koyulukta duran pantolon ile kaval metalinin farklı parlamasına, omzun baştan 3.4 kat geniş olmasına bak [ölçüldü].
- `03-nesne.jpg`: araçtaki çeliğin üstten alta mavi-griden siyaha inişine, pahlı tekerlek dişlerine ve yerdeki mavi gölgeye bak [ölçüldü].
- `04-mekan.jpg`: doygun renklerin nötr binaların içine küçük parçalar hâlinde dağılmasına bak [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: yan görünüş.** Tracer'ın resmî sayfasındaki (`gorunus/sayfa.jpg`) ortadaki duruş yarım dönüktür; `yarim-yan.jpg` adıyla saklandı, tam profil yok.
- Üç görsel Overwatch, biri High on Life'tır; kart Overwatch'a ağırlık verir. Fortnite, Pixar ve Disney örneklenmedi [yorum].
- `03-nesne.jpg` tek nesne değil, içinde araç olan bir sahnedir; renk ortalamasına gökyüzü ve bina da girer [yorum].
- `01-yuz.jpg` ve `02-vucut.png` özgün büyük görselden kesildi, büyütülmedi. `02-vucut.png` dosyasının açık sunum zemini tarafımızdan saydam yapıldı; özgünler `kit` klasöründedir.
- `02-vucut.png` çevresinde zemin silinirken kalan ince açık bir hat var; bu hat tarzın kenar ışığı ya da konturu değildir.
- Roughness, metallic ve subsurface değerleri kaynaklarda sayı olarak bulunmadı; hepsi başlangıç önerisidir, denenmedi [yorum].
