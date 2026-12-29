# 109 - Modern Hi-Bit Pixel Art (Modern Hi-Bit Pixel Art)
- Aile: Piksel Voxel ve Düşük Çözünürlüklü Retro [yorum]
- Tek cümlede tarz: eski donanımın sınırına bağlı olmayan geniş paletli piksel çizim; yumuşak ışık, akıcı animasyon ve ayrıntılı çevre [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 55 (HD-2D) piksel karakteri 3B sahneye ve kamera bulanıklığına koyar; 109'da sahnenin kendisi de düz piksel çizimdir, derinlik katman ve renkle kurulur [yorum].

İki kol var. **Konturlu kol**: Eastward, Owlboy, NEURODIVER, VA-11 Hall-A; bir piksellik koyu dış çizgi ve elle yerleştirilmiş gölge. **Kontursuz kol**: Hyper Light Drifter (`kit/hld-tuneller.jpg`); düz renk lekesi, üstünde pürüzsüz ışık geçişi [yorum].

## Oran
- **Bir sanat pikseli ekranda** (kod, komşu sütun ve satır farkının tepesi): Eastward **3** px, Hyper Light Drifter **4** px, NEURODIVER **5** px (kareler 1920 geniş) [ölçüldü].
- Owlboy ve VA-11 Hall-A kareleri 1280 geniş; ikisinde de bir sanat pikseli **2** ve **2** px (`kit/owlboy-ada.jpg`, `kit/va11-yuz.jpg`) [ölçüldü].
- Buradan gerçek çizim boyu: Eastward, Owlboy ve VA-11 640x360; Hyper Light Drifter 480x270; NEURODIVER 384x216 [ölçüldü].
- Otus **3.0 baş**: tepe y373 (kulaklar sayılmadı), çene y397, taban y445; 72/24 (`kit/owlboy-ada.jpg`) [ölçüldü].
- Otus yalnız **36** sanat pikseli boyundadır; bir piksel oynatmak boyu 0.1-0.3 baş değiştirir [ölçüldü].
- Drifter **28** sanat pikseli: miğfer tepesi y392, taban y504 (`kit/hld-tuneller.jpg`). Çenesi atkıyla kapalı, baş sayısı verilmedi [ölçüldü].
- Konuşma portresinde yüz eni **40**, göz eni **12** sanat pikseli; göz/yüz **0.30** (`01-yuz.jpg` sağdaki, y245) [ölçüldü].
- Oyun figüründe göz tek sütundur: Otus'ta 1x2, bankta oturan kızda 1x3 sanat pikseli (`kit/owlboy-ada.jpg`, `04-mekan.jpg` x675 y617) [yorum].
- Küçük figürde baş boyun üçte biridir, büyük portrede oran gerçeğe yaklaşır [yorum].
- El/yüz oranı ölçülmedi: açık ve bütün duran el yok [yorum].

## Form
- Köşelilik 0.45: her eğri basamaktır ama basamak boyu düzenlidir (3-2-1-1-2-3 gibi), bu yüzden yuvarlak okunur (`01-yuz.jpg` saç tepesi) [yorum].
- Ayrıntı 0.85: çatıda her kiremit, taşta her çatlak ayrı çizilir (`04-mekan.jpg`, `03-nesne.jpg`) [yorum].
- Ayrıntı eşit dağılmaz: gök, yol ve su sade kalır, çatı ve yaprak doludur (`04-mekan.jpg`) [yorum].
- Büyük form önce okunur: taş baykuş uzaktan daire, iki kanat ve gaga; çatlaklar sonra gelir (`03-nesne.jpg`) [yorum].
- Tek başına duran, komşusuna bağlanmayan piksel yok denecek kadar azdır; ayrıntı 2-4 piksellik kümedir (`03-nesne.jpg`) [yorum].

## Gölge ve ışık
- Portre teninde taban artı 3 gölge basamağı vardır (golge_ton 3): **#FEDADA** → **#FEB6B7** → **#FF9393** → **#B66E6F** (`01-yuz.jpg` sağdaki yüz) [ölçüldü].
- Mor tende üç renk: **#DAB6FE**, **#B66EFE**, **#6E49B6** (`01-yuz.jpg` soldaki yüz) [ölçüldü].
- Basamak kenarı serttir, yumuşaklık 0.10: arada en çok bir piksellik ara ton durur [yorum].
- Gölge yalnız kararmaz: kızıl saç **#DB4924** → **#912322**, soluk yüz **#FECCB3** → **#AA6F8D** mora kayar (`01-yuz.jpg`, `kit/va11-yuz.jpg`) [ölçüldü].
- Taşta üç ana ton: **#ADAAA3**, **#7B7276**, **#655458**; araları damalı serpiştirme (dithering) ile bağlanır (`03-nesne.jpg`) [ölçüldü].
- Damalı serpiştirme kumaşta da görülür: ceket yakasındaki dama deseni (`kit/va11-yuz.jpg` x500 y335) [yorum].
- Gece sahnesinde ışık ayrı bir katmandır: karanlık yol **#3D3F4C**, mavi köşe **#2C4375**, fener altındaki hava **#6C6670**, fener **#E6D9A2** (`kit/eastward-gece.jpg`) [ölçüldü].
- O ışık halesi piksel ızgarasına uymadan pürüzsüz geçer; alttaki çizim basamaklı kalır (`kit/eastward-gece.jpg` x1390 y230) [yorum].
- Kenar ışığı 0.15: yalnız saç ve omuz üstünde bir piksellik açık şerit (`01-yuz.jpg`) [yorum].

## Çizgi
- Konturlu kolda dış çizgi tam **1 sanat pikselidir**, kalınlaşmaz, incelmez [yorum].
- Otus'ta bu **%2.8** eder: 2/72 (`kit/owlboy-ada.jpg`). Figür küçük olduğu için oran büyüktür; portrede aynı 1 piksel çok daha ince durur [ölçüldü].
- Rengi tam siyah değil: NEURODIVER **#232323** (`01-yuz.jpg` kirpik x1600 y239) [ölçüldü].
- Eastward'da çizgi koyu kahvedir **#412820** (`04-mekan.jpg` bankın altı) [ölçüldü].
- İçeride çizgi renklenir: kızın beyaz saçının çizgisi kiremit rengidir, dışı koyu kahve (`04-mekan.jpg` x685 y585) [yorum].
- Çapraz çizgi köşeden köşeye bağlanır, "L" biçiminde çift piksel bırakılmaz (`01-yuz.jpg` sağ yüzün çenesi) [yorum].
- Hyper Light Drifter'da kontur yoktur: pelerin zemine doğrudan biter, figürü renk zıtlığı ayırır (`kit/hld-tuneller.jpg` x890 y450) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **33.4/100**, parlaklık **52.0/100**, kontrast (V p95 eksi p5) **82.4/100** [ölçüldü].
- Kodla ayrılan ana renkler: #4C3F46 (%24.8), #6B666B (%21.6), #9E9A60 (%18.6), #75B1B5 (%9.7), #1E1D1C (%7.6), #98663A (%6.3) [ölçüldü].
- Ortalama üç görselden çıktı, vücut görseli eksik [yorum].
- **Tek parçada renk azdır, sahnede çoktur.** Bir portre **20**, yalnız yüzü **14**, portreli bütün sahne **33** renk (`01-yuz.jpg`) [ölçüldü].
- Owlboy taş baykuş karesi **44**, VA-11 bar karesi **45** renk (`03-nesne.jpg`, `kit/va11-yuz.jpg`) [ölçüldü].
- Işık katmanı girince sayı fırlar: Eastward gündüz **188**, gece **211**, Hyper Light Drifter **311** (`04-mekan.jpg`, `kit/eastward-gece.jpg`, `kit/hld-tuneller.jpg`) [ölçüldü].
- Sayım yöntemi: görsel sanat ızgarasına indirildi, birbirine 24 birimden yakın renkler tek sayıldı, piksellerin %99'u kapsandı. JPG bozulması yüzünden sayılar yaklaşıktır [yorum].
- NEURODIVER'ın renkleri kanal başına 8 basamağa oturur (0, 36, 73, 109, 146, 182, 219, 255): **#DB4924**, **#B66EFE**, **#B6DADA**, **#6EB6B5** hepsi bu ızgarada [ölçüldü].
- Gündüz: gök **#82A5F6**, çimen **#95B15C** ve gölgesi **#697645**, çatı **#AF963F**, kızıl ağaç **#BC5F36**, posta kutusu **#D88539** (`04-mekan.jpg`) [ölçüldü].
- Kontursuz kolda karşıt renkler çarpışır: pelerin **#D75C54** ve **#C73349**, zemin **#B2BC8A**, uzak **#003C58** (`kit/hld-tuneller.jpg`) [ölçüldü].
- Karanlıkta tek doygun nokta bırakılır: abajur **#D0ED47**, çevresindeki su **#19677B** (`kit/eastward-bataklik.jpg`) [ölçüldü].

## Yüzey
- Doku 0.60: fırça ya da kâğıt izi yoktur, dokuyu piksel kümesi kurar [yorum].
- Taş: açık üst kenar, orta ton, koyu çatlak, aralarda dama (`03-nesne.jpg`) [yorum].
- Yaprak: aynı 5-8 piksellik küme döndürülüp tekrarlanır; tepede açık, altta koyu (`04-mekan.jpg` kızıl ağaç) [yorum].
- Kumaş ve ten düz lekedir, içinde dama azdır (`01-yuz.jpg`) [yorum].
- Ekran parlaması ya da tarama çizgisi (CRT) yoktur; pikseller kare ve keskindir [yorum].

## 2B'de kodla yapmak için
1. Küçük tuval aç: geniş sahne 640x360, iri pikselli sahne 384x216 ya da 480x270. Sonunda yalnız tam sayı katıyla ve en yakın komşu (nearest) ile büyüt [ölçüldü].
2. Oyun figürünü 28-36 piksel boyunda ve 3 baş kur; gözü 1x2 piksel yap [ölçüldü].
3. Her malzemeye taban artı 2-3 gölge ver, gölgenin rengini de kaydır: #DB4924 → #912322, #FECCB3 → #AA6F8D [ölçüldü].
4. Dış çizgiyi 1 piksel çek, siyah yerine #232323 ya da #412820 kullan; açık renkli parçanın iç çizgisini o rengin koyusuyla değiştir [ölçüldü].
5. Kenar yumuşatmayı (anti-aliasing) kapat; eğrinin basamak boyunu düzenle, "L" köşeleri sil [yorum].
6. Taş ve toprakta iki ton arasına 1 piksellik dama koy; tende ve gökte koyma [yorum].
7. Parça başına yaklaşık 15-20, ışıksız sahnede 35-45 renkte kal; paleti baştan sabitle [yorum].
8. En sonda büyütülmüş görselin üstüne yumuşak ışık katmanı koy: lamba #E6D9A2, hale #6C6670, karanlık #2C4375 [ölçüldü].

## Blender'da 3B yapmak için
1. Az çokgenli model kur; ortografik kamera kullan, perspektif piksel basamağını bozar (denenmedi) [yorum].
2. `Shader to RGB` + `Constant` rampa ile dört durak ver: #FEDADA, #FEB6B7, #FF9393, #B66E6F [ölçüldü].
3. Çözünürlüğü 640x360 yap, render filtre genişliğini en küçüğe indir (Filter Size 0.01) ve örneklemeyi düşür ki kenar yumuşamasın (denenmedi) [yorum].
4. Dokuyu 32-64 piksel yap, `Image Texture` düğümünde `Closest` seç; bir doku pikseli bir ekran pikseline denk gelsin (denenmedi) [yorum].
5. Konturu Freestyle ya da Line Art ile tam 1 piksel ver, rengi #232323; kontursuz kol için kapat (denenmedi) [yorum].
6. Damayı ekran koordinatına bağlı 2x2 `Checker` ile yalnız rampa sınırında karıştır (denenmedi) [yorum].
7. Animasyonu her karede tam piksele yuvarla ve 8-12 poz/sn tut; yoksa kenar titrer (denenmedi) [yorum].
8. `Compositor`'da görüntüyü `Nearest` ile 3 kat büyüt, `Glare` ve ışık halesini büyütmeden SONRA ekle; `View Transform` `Standard` olsun (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Tek ve tam sayı piksel ızgarası: sahnedeki her çizim aynı boy pikselle yapılır (Eastward 3, Hyper Light Drifter 4, NEURODIVER 5) [ölçüldü].
2. Parça başına az, sahnede çok renk: portre 20, gece sahnesi 211 [ölçüldü].
3. Ayrıntılı çevre ve onun üstüne binen yumuşak ışık [kaynakta yazıyor].

## Bozan 3 hata
1. Farklı boyda pikselleri karıştırmak ya da figürü ara açıya döndürmek: ızgara kırılır [yorum].
2. Büyük bir çizimi küçültüp "piksel sanatı" demek: kenarda yarı saydam çamur ve yüzlerce gereksiz renk kalır [yorum].
3. Rengi 4-16'ya kısmak: 58'e (Mikro-Piksel ve Fantasy Console) kayar [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: sağdaki yüzde tenin dört tona bölünmesine, soldakinde saç parlamasının tek bant oluşuna bak [yorum].
- `03-nesne.jpg`: taşın üç tonuna, damalı geçişe ve öndeki figürlerin daha doygun ve koyu çizgili oluşuna bak [yorum].
- `04-mekan.jpg`: kiremit sırasına, uzak dağın çizgisiz ve soluk kalmasına bak [yorum].
- `kit/eastward-gece.jpg`: pürüzsüz ışık halesi ile basamaklı çizimin üst üste durmasına bak [yorum].
- `kit/hld-tuneller.jpg`: konturun hiç olmamasına, figürün kırmızıyla ayrılmasına bak [yorum].
- `kit/owlboy-ada.jpg`: Otus'un 36 piksellik boyuna ve dış çizgisine bak [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: 02-vucut.** Büyük ve tam boy bir piksel figür yok. Boy, oyun karesindeki 36 piksellik Otus'tan ölçüldü; Otus baykuş insandır, insan karakterde oran değişebilir.
- Elde Hyper Light Drifter'ın plastik figürü ve rozeti var; piksel çizim olmadıkları için kullanılmadı.
- **EKSİK: ön, yan ve arka görünüş.** Aynı karakterin büyük görünüşleri bulunmadı.
- `03-nesne.jpg` tek başına bir nesne sayfası değil, sahneden kesittir: taş baykuşun önünde Otus, taşıdığı arkadaşı ve bir düşman durur.
- `01-yuz.jpg` iki portre ve ortada üçüncü bir karakter içerir; yazı kutusu kesildi. Yüzler listedeki üç oyundan değil, aynı tarzdaki başka oyundandır.
- Eastward karelerinin Steam numarası (2305370) ana oyunun değil, bir ekinin sayfası olabilir; yıl bu yüzden `bilinmiyor`.
- Hyper Light Drifter'da piksel boyu kareden kareye değişiyor: iki karede 4, kamp ateşi karesinde 5 piksel. Kamera yakınlaştırması olabilir.
- Animasyon ölçülmedi: elde yalnız duran kareler var; "akıcı animasyon" bilgisi listeden alındı.
