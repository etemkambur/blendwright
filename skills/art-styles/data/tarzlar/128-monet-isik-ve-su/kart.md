# 128 - Monet Işık ve Su (Monet Light and Water)
- Aile: Resimsel Boya Tuval ve Masal İllüstrasyonu [yorum]
- Tek cümlede tarz: nesne değil aradaki hava boyanır. Yakın parlaklıktaki tonlar yan yana gelir, form siste erir, su ise araları açık yatay darbelerle kurulur [yorum].
- En yakın benzeri ve ondan farkı: 13 (Empresyonist 3D Fırça Akışı). Aynı ressam ailesindendir, 13'ün tanımı Monet'yi de anar ama örneği Van Gogh, Renoir ve bir oyundur. Ölçülen fark havadadır: otoportre dışındaki dört Monet'de doygunluk **24.4**, kontrast **42.4**, 13'te **41.8** ve **65.5** [ölçüldü].

Beş görselin hepsi **Claude Monet**: otoportre 1886 (`01-yuz.jpg`), Şemsiyeli Kadın 1875 (`02-vucut.jpg`), Buğday Yığınları, Yaz Sonu 1890-91 (`03-nesne.jpg`), İzlenim, Gün Doğumu 1872 (`04-mekan.jpg`), Nilüferler 1906 (`kit/niluferler.jpg`) [kaynakta yazıyor: kaynaklar.csv].

**Uyarı:** `01-yuz.jpg` bu tarzı zayıf temsil eder. Koyu giysi, açık ve düz zemin, siyaha yakın bere vardır. Renk ve ışık kuralları öteki dört resimden çıkarıldı, otoportre yalnız ten ve yüz darbesi için kullanılmalı [yorum].

## Oran
- Boy ölçülmedi. `02-vucut.jpg` içindeki kadının ayakları otun içindedir, oğlu da belden aşağı görünmez. Taban yeri tahmin edilmedi [yorum].
- Göz/yüz ölçülmedi: `01-yuz.jpg` yüzü yarım dönük, `02-vucut.jpg` yüzü hem dönük hem tülün altında [yorum].
- El/yüz ölçülmedi: açık duran bir el yok, şemsiyeyi tutan el birkaç lekedir (`02-vucut.jpg`) [yorum].
- Darbe karşılaştırması için baş birimi: şapka tepesinden çeneye **445 px** (`02-vucut.jpg`). Saç şapkanın altında kaldığı için şapka dahildir, boy oranı için kullanılmaz [ölçüldü].
- Güneş küçüktür: çapı resim eninin yüzde **3.1** kadarı (`04-mekan.jpg` x3498 y1371) [ölçüldü].
- Abartılmış uzuv yoktur, yetişkin gerçek insan oranındadır. Tarz oranda değil havadadır [yorum].

## Form
- Köşelilik 0.15: düz kenar yoktur, tekne bile uçları yuvarlak birkaç kalın darbedir (`04-mekan.jpg` x2750 y3250) [yorum].
- Ayrıntı 0.25: yüz tülün arkasında göz çukuru ve çene lekesi olarak kalır, liman vinçleri tek darbedir (`02-vucut.jpg` x2270 y1000, `04-mekan.jpg` x3850 y1750) [yorum].
- Uzaklaşan nesne suyla aynı parlaklığa iner. Yakın tekne yanındaki sudan **28** L* koyu, orta tekne **15**, uzak tekne **6** (`04-mekan.jpg`). Her adımda fark yaklaşık yarıya iner [ölçüldü].
- Sisteki vinç kolu ile arkasındaki sis arasında toplam renk farkı yalnız **5.9** Lab birimidir (`04-mekan.jpg` x3860 y1780) [ölçüldü].
- Kenar geçişi (rengin yüzde 10'dan 90'a varması, uzun kenarın yüzdesi): yakın tekne üstü **0.58**, sisteki vinç **0.80** (`04-mekan.jpg`), ceket arkası **0.26**, otun göğe karıştığı sınır **2.4** (`02-vucut.jpg`), yığının sağ kenarı **0.40** (`03-nesne.jpg`) [ölçüldü].
- Erimeyi bulanıklık yapmaz: 15 Monet kenarında geçiş medyanı **0.58**, 13'ün tablolarında **0.42**, fark küçük. Asıl fark kenarın iki yanındaki renk adımıdır: burada **13.6** Lab, 13'te **41.8**, yani **3.1** kat [ölçüldü].
- Nilüfer yaprağı basık bir elipstir: ön sırada yükseklik/en **0.38**, orta sırada **0.32** (`kit/niluferler.jpg` y1885-2212 ve y1587-1745) [ölçüldü].
- Yaprak uzaklaşırken daralmaktan çok basılır: ön sıradan orta sıraya en **0.79** katına, yükseklik **0.66** katına iner (`kit/niluferler.jpg`) [ölçüldü].
- Yapraklar çoğunlukla yan yana değer, birbirini örtmez. Açık tek bindirmede öndeki, arkadakinin eninin **0.51** kadarını kapatır (`kit/niluferler.jpg` x1590-1652 y1700) [ölçüldü].
- Uzak öbekte yaprak biçimi kalmaz: her biri ön yaprağın **0.22** katı eninde sarı-yeşil lekelere bölünür (`kit/niluferler.jpg` x1150-1950 y530) [ölçüldü].

## Gölge ve ışık
- Gölge basamaksızdır (golge_ton 0), yumuşaklık 0.80. Koyulaştırma değil renk değiştirme işidir: gölge mavi, mor ya da yeşile döner (`02-vucut.jpg` etek, `03-nesne.jpg` yer) [yorum].
- Beyaz elbisenin gölgesi mavi-gridir: ışıklı mavi **#6F8EAB**, kıvrım gölgesi **#5C6F84**, aradaki fark **12** L* (`02-vucut.jpg` x2089 y2207 ve x2301 y2775) [ölçüldü].
- Otun gölgesi mavi-yeşildir: ışıkta **#5C672F**, gölgede **#303D39**, fark **17** L* (`02-vucut.jpg` x2155 y4091 ve x1615 y4153) [ölçüldü].
- Yığının yere düşen gölgesi açık mavidir: tarla **#C89C8C**, gölge **#8798B1**, fark yalnız **6** L* (`03-nesne.jpg` x1283 y1107 ve x2037 y1395). Gölgeyi parlaklık değil renk söyler [ölçüldü].
- Siyah: dört resimde en koyu yüzde 1'lik dilimin V değeri **15** (`02-vucut.jpg`), **28** (`03-nesne.jpg`), **29** (`04-mekan.jpg`) ve **27** (`kit/niluferler.jpg`), siyah yoktur. Otoportrede vardır: bere **#1B0917** (`01-yuz.jpg` x1700 y1080) [ölçüldü].
- Güneş ile gök aynı parlaklıktadır: L* **54.3** ve **54.8**, luminans oranı **0.98** (`04-mekan.jpg`). İddia bu ölçüde doğrudur [ölçüldü].
- HSV V ile bakılırsa iddia tutmaz: güneş **79.6**, çevresi **52.5** (`04-mekan.jpg`). V doygun turuncuyu parlak sayar, bu yüzden eşitleme L* ile yapılmalı [ölçüldü].
- Işık komşu yüzeye renk olarak sıçrar: ceketin gölgesi **#7A8789**, çimenden sarı alan yeri **#948F76** (`02-vucut.jpg` x2300 y1430 ve x2250 y1750) [ölçüldü].
- Kenar ışığı 0.30: arkadan güneş alan yığında turuncu kısa darbelerden bir şerit (`03-nesne.jpg` sağ kenar), etekte beyaz kıvrım (`02-vucut.jpg` x2790 y2100) [yorum].
- Şeridin rengi **#C8794D**, yığının gölgedeki yüzü **#957974** (`03-nesne.jpg` x2794 y1254 ve x2295 y1049) [ölçüldü].

## Çizgi
- Kontur 0: çevreleyen çizgi yoktur, biçimi yan yana iki renk ayırır (`04-mekan.jpg` tekneler, `03-nesne.jpg` yığın) [yorum].
- Çizgi gibi görünen şeyler tek darbedir: direk ve vinç kolu geniş fırçanın tek çekişi (`04-mekan.jpg` x3850 y1750), tülün çizgileri kuru fırça izi (`02-vucut.jpg` x2400 y1000) [yorum].
- Yaprağın altındaki koyu yeşil hilal kontur değil gölgedir, yalnız altta durur ve yaprak yüksekliğinin **0.45** katı kalınlıktadır (`kit/niluferler.jpg` x1108 y2081) [ölçüldü].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **21.1/100**, parlaklık **57.9/100**, kontrast (V p95 eksi p5) **73.7/100** [ölçüldü].
- Bu kontrast otoportrenin siyahı yüzünden şişkindir (tek başına **84.7**). Otoportresiz dört resim: doygunluk **24.4**, parlaklık **57.8**, kontrast **42.4**. Uygularken bu satırı kullan [ölçüldü].
- Kodla ayrılan ana renkler: #6F7C78 (%17.2), #918674 (%16.8), #879596 (%14.9), #B1ADA8 (%11.2), #E8E0E3 (%10.0), #66644D (%7.9) [ölçüldü].
- Yukarıdaki en açık renk otoportrenin düz zeminidir (**#E1D6D3**, `01-yuz.jpg` x700 y1500), manzara paletine katılmaz [ölçüldü].
- Sis paleti (`04-mekan.jpg`): gök **#7D8482** ve turuncu **#BC8C69**, su **#80887C**, güneş **#CB664A**, tekneler yakından uzağa **#22413B**, **#3B5848**, **#427571** [ölçüldü].
- Açık hava paleti (`02-vucut.jpg`): gök **#688BA7**, bulut **#E0D6BB**, şemsiyenin içi **#505C40**, sarı çiçek **#A49909**, gölgedeki yüz **#756860** [ölçüldü].
- Gün batımı paleti (`03-nesne.jpg`): gök **#B4C0B4**, ufuk **#DACEA2**, uzak tepe mor **#726D89** [ölçüldü].
- Havuz paleti (`kit/niluferler.jpg`): açık su **#558CB4**, göğün yansıması **#7494AA**, mor leke **#5D618E**, ön kenar **#34627B**, ağaç yansıması **#546963**, yaprak **#6C9687**, yaprak altı **#2B654A** [ölçüldü].
- Ten (`01-yuz.jpg`): ışık **#CEB3B4** (x2305 y1369), gölge kiremit **#82473E** (x1750 y1850), yaka mavisi **#A4A0C1** [ölçüldü].
- Doygunluk resimden resme değişir: Gün Doğumu **17.0**, Yığın **17.5**, Şemsiyeli Kadın **25.1**, Nilüferler **38.0** (`04-mekan.jpg`, `03-nesne.jpg`, `02-vucut.jpg`, `kit/niluferler.jpg`) [ölçüldü].
- Renk gücü Lab kromasında da düşüktür: otoportresiz dört Monet'de medyanların ortalaması **13.0**, 13'te **20.3** (`04-mekan.jpg` ile `kit/niluferler.jpg` dahil) [ölçüldü].
- 13 ile fark her resimde büyük değildir: Şemsiyeli Kadın'ın kontrastı **48.6**, 13'teki Renoir'ınki **50.2** (`02-vucut.jpg`). Ayrımı asıl Gün Doğumu taşır, kontrastı **21.6** (`04-mekan.jpg`) [ölçüldü].

## Yüzey
- Doku 0.80: darbe izi her yerde görünür, ama siste boya incedir ve tuval dokusu altından çıkar (`04-mekan.jpg` x1000 y2700) [yorum].
- **Su darbesi**, 14 tane (`kit/su-darbe.jpg`): boy güneş çapının **0.91** katı, en **0.19** katı, en/boy **0.21**. Tabloda yaklaşık 1.8 x 0.38 cm [ölçüldü].
- Su darbesinin eğimi medyan **-3.5** derece, yani yataya çok yakın. Alt alta iki darbenin ortalama aralığı güneş çapının **1.5** katıdır, arada düz su kalır (`kit/su-darbe.jpg` x1000-2400) [ölçüldü].
- **Güneşin yansıması 70 darbedir** (gözle sayım, 5 kadar oynayabilir), sütunun boyu güneş çapının **9.8** katı (`kit/gunes-yansima.jpg` y120-1870) [ölçüldü].
- Yansıma ufukta sık, önde seyrektir: üst yarıda ortalama **18 px** arayla 50 darbe, alt yarıda **44 px** arayla 20 darbe (`kit/gunes-yansima.jpg`) [ölçüldü].
- Yansıma darbesi, 15 tane: boy güneş çapının **0.71** katı, en **0.11** katı, en/boy **0.16**, eğim iki yöne medyan **7** derece, boy yaklaşık 1.4 cm (`kit/gunes-yansima.jpg`) [ölçüldü].
- Yansımada iki renk sıra değiştirir: kırmızı **#A65C40** ve kahve **#7B5813** (`04-mekan.jpg` x3475 y3540 ve x3420 y3745) [ölçüldü].
- **Gök darbesi**, 9 tane (`kit/gok-darbe.jpg`): boy başın **0.30** katı, en/boy **0.26**, yaklaşık 2.8 cm [ölçüldü].
- Bulut kalın boyayla ve yataya yakın, mavi daha ince sürülmüştür (`kit/gok-darbe.jpg`) [yorum].
- **Etek darbesi**, 9 tane (`02-vucut.jpg` x1590-2455 y2010-3060): boy başın **0.44** katı, en/boy **0.14**, yaklaşık 4.1 cm. Bu resimde ölçülen üç yüzeyin en uzun darbeleridir [ölçüldü].
- Etekte yön kumaşı izler: belde **23** derece, ortada **43**, alt uçta **86** derece, yani neredeyse dik (`02-vucut.jpg`) [ölçüldü].
- **Ot darbesi**, 10 tane (`kit/ot-darbe.jpg`): boy başın **0.15** katı, en/boy **0.28**, yaklaşık 1.4 cm. Yön **112** derece: dik, tepesi sola yatık [ölçüldü].
- **Yığın darbesi**, sağ kenarda 5 tane: boy yığın yüksekliğinin **0.05** katı, en/boy **0.25**. Yön yüzeyi sarar: sol yüzde **41** derece, sağ yüzde **128** (`03-nesne.jpg`) [ölçüldü].
- **Tarla darbesi**, 8 tane: boy yığın yüksekliğinin **0.09** katı, en/boy **0.16**, yön **0** derece yatay (`03-nesne.jpg` x1010-1620 y1080-1285) [ölçüldü].
- Gün Doğumu'nun göğünde yön değişir: solda **45** derece yükselir, sağda **12** dereceye yatar (`04-mekan.jpg`) [ölçüldü].
- Astar açıkta kalır: tuvalin sağ kenarında **#AFA999** (`02-vucut.jpg` x3740 y2300) [ölçüldü].

## 2B'de kodla yapmak için
1. Zemini kâğıt beyazı bırakma: sıcak gri-bej astar **#AFA999** sür ve en sonda yüzde 5-10'u açıkta kalsın (`02-vucut.jpg` sağ kenar) [yorum].
2. Göğü ve suyu aynı griden başlat: **#7D8482** ile **#80887C**. Üstüne geniş, yarı saydam turuncu **#BC8C69** geçişleri sür, yönü soldan sağa 45 dereceden 12 dereceye yatır (`04-mekan.jpg`) [yorum].
3. Her nesneye uzaklık değeri d ver (0 yakın, 1 orta, 2 uzak). Nesne ile arkasının L* farkını 28 x 0.5^d yap, tonu da **#22413B** renginden **#427571** rengine kaydır (`04-mekan.jpg` üç tekne) [yorum].
4. Güneşi düz daire olarak bas: **#CB664A**, L* değerini arkasındaki göğe eşitle (fark en çok 1). Parıltı, hale ya da beyaz merkez koyma (`04-mekan.jpg` x3498 y1371) [yorum].
5. Suya kısa yatay kapsül darbeler saç: boy 0.91, kalınlık 0.19 güneş çapı, eğim -18 ile +8 derece arası, düşey aralık 1.5 güneş çapı. Uzakta **#667F70**, tekneye yakın **#3A594A** (`kit/su-darbe.jpg`) [yorum].
6. Güneşin tam altına 70 yansıma darbesi diz: ilk yarıya 50, ikinci yarıya 20. Her birini yatayda rastgele kaydır, 0.71 x 0.11 güneş çapı, **#A65C40** ve **#7B5813** sırayla (`kit/gunes-yansima.jpg`) [yorum].
7. Nilüferi üç katla çiz: altta koyu hilal **#2B654A**, üstünde elips **#6C9687**, en üstte yalnız bir yanda pembe-beyaz kenar. Önde yükseklik/en 0.38, ortada 0.32, en uzakta yalnız leke. Su darbeleri yatay, ağaç yansıması dikey olsun (`kit/niluferler.jpg`) [yorum].
8. Gölgeyi siyahla çarpma (multiply) ile yapma. Işık rengini Lab uzayında maviye kaydır, L* değerini 6-17 düşür. Son denetim: otoportre dışı hedef kontrast 42, doygunluk 24 dolayı, V 15 altında piksel yok denecek kadar az (`02-vucut.jpg`, `03-nesne.jpg`) [yorum].

## Blender'da 3B yapmak için
1. Biçimleri sade kur: tekne tek kütle, yığın koni ve silindir, ağaç yuvarlak kütle. Kenarları geniş pahla (Bevel) yuvarla, küçük parça ekleme (`04-mekan.jpg`, `03-nesne.jpg`) [yorum].
2. View Transform'u Standard yap. Ton eşleme güneş ile göğün eşit parlaklığını bozabilir (`04-mekan.jpg`) (denenmedi) [yorum].
3. Uzaklığı malzemede kur: Camera Data > View Z Depth > Map Range > Mix Color ile nesne rengini **#7D8482** sisine karıştır. Orta tekne uzaklığında karışım 0.5, uzak teknede 0.8 (`04-mekan.jpg`) (denenmedi) [yorum].
4. Darbeyi Geometry Nodes ile saç: Distribute Points on Faces (Poisson) > Instance on Points, uçları yuvarlak düz kart. Kart en/boy oranı suda 0.21, etekte 0.14, otta 0.28 (denenmedi) [yorum].
5. Yönü yüzeye göre ver: suda dünya X ekseni, otta dikeyden 22 derece sola yatık, etekte belden etek ucuna 23 dereceden 86 dereceye dönen bir özellik (attribute), yığında yüzey teğeti (`02-vucut.jpg`, `03-nesne.jpg`) (denenmedi) [yorum].
6. Suyu yansıtıcı yapma: Roughness 1 düz yüzey üstüne ışıksız (Emission) darbe kartları koy. Güneş yansımasını ayrı bir nokta dizisiyle, ufka doğru sıklaşan 70 kartla kur (`kit/gunes-yansima.jpg`) (denenmedi) [yorum].
7. Gölge rengini Diffuse BSDF > Shader to RGB > Color Ramp ile ver: koyu uç siyah değil **#5C6F84** ya da **#8798B1**, geçiş Ease. Dünya ışığını mavi yap ki gölge dolsun (`02-vucut.jpg`, `03-nesne.jpg`) (denenmedi) [yorum].
8. Kenar ışığını nesnenin arkasındaki güneşten al ve silüet boyunca kısa turuncu kartlarla göster, boyları nesne yüksekliğinin 0.05 katı. Freestyle çizgisi kapalı kalsın (`03-nesne.jpg` sağ kenar) (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Yakın tonlar: güneş gökle aynı L* değerindedir, onu yalnız rengi ayırır. Resim griye çevrilince güneş kaybolmalıdır (`04-mekan.jpg`) [yorum].
2. Uzaklık havayla erir: aynı tür nesnenin zeminle farkı her adımda yarıya iner, sınırı çizgi değil renk söyler (`04-mekan.jpg` üç tekne) [yorum].
3. Su araları açık, yatay, tek çekişlik darbelerdir. Yansıma da ufukta sık, önde seyrek ayrı darbelere bölünür (`kit/gunes-yansima.jpg`, `kit/niluferler.jpg`) [yorum].

## Bozan 3 hata
1. Güneşi parlatmak, hale eklemek ya da gölgeyi siyaha indirmek. Hava kaybolur, kontrast 13'ün düzeyine çıkar (`04-mekan.jpg`, `03-nesne.jpg`) [yorum].
2. Darbeyi her yerde aynı yöne ya da girdaba çevirmek. Burada su yatay, ot dik, etek kıvrımla döner. Girdap 124'ün (Van Gogh Yıldızlı Gece), eşit nokta 127'nin (Seurat Noktacılık) işidir (`02-vucut.jpg`, `kit/su-darbe.jpg`) [yorum].
3. Bütün resmi bulanıklaştırıp sis sanmak. Darbe uçları seçilir kalır, eriyen şey renk farkıdır (`04-mekan.jpg` yakın tekne ve vinçler) [yorum].

## Görsellerde nereye bakmalı
- `04-mekan.jpg`: soldan ortaya üç tekneye sırayla bak (x1000 y2550, x1700 y2820, x2700 y3260), koyuluğun nasıl çekildiği tek bakışta görülür [yorum].
- `kit/gunes-yansima.jpg`: üstte birbirine değen, altta tek tek duran darbeler ve kenarlarındaki açık boya sırtı [yorum].
- `kit/su-darbe.jpg`: yeşil darbelerin arasındaki boş su. Aralık darbenin kendisi kadar önemlidir [yorum].
- `kit/niluferler.jpg`: x1108 y2060'ta yaprağın üç katı, x1780 y1750'de çiçek ve altına kırmızı, yeşil, mor inen yansıması [yorum].
- Çiçeğin yansıması çiçeğin kendisinden **1.5** kat uzundur, çiçek **#C89D91**, yansımanın ucu **#734181** (`kit/niluferler.jpg` x1793 y1706 ve x1770 y1784) [ölçüldü].
- `02-vucut.jpg`: etekte belden aşağı dönen darbeler ve ceketteki sarı çimen yansıması [yorum].
- `03-nesne.jpg`: yığının sağ kenarındaki turuncu darbeler ve yerdeki mavi gölge [yorum].
- `01-yuz.jpg`: yalnız alın ve yanak darbeleri için. Paleti ve zemini örnek alınmaz [yorum].

## Eksik ya da emin olunmayan
- EKSİK: ön, yan, arka görünüş yok. Bu grupta zorunlu değil.
- Karda gölge ölçülmedi, sette kar resmi yok. Boy, göz/yüz ve el/yüz alanları yukarıdaki nedenlerle boş.
- Darbeler elle seçildi: belirgin ve ayrı duranlar alındı, karışıp kaybolanlar sayıma girmedi. Gerçek dağılım daha geniştir.
- `03-nesne.jpg` darbe enleri en az güvenilir ölçüdür: boya sırtı ile darbe sınırı karışıyor. Bu tablonun boyutunu doğrulayamadığım için santimetre vermedim.
- Darbenin başa oranı 13'ten ayırır ama 12'den (Ekspresyonist Yağlı Boya) ayırmaz: etek darbesi 12'nin kartındaki 0.448 değeriyle aynı düzeydedir. 12'den ayıran, düşük kontrast ve yakın tonlardır.
- Kenar karşılaştırmasında 13 için yalnız sekiz kenar ölçüldü, geçiş medyanı onun tablolarındaki beşinden alındı. İki tarafta da kenarlar elle seçildi, 3.1 kat farkı kesin sayı değil eğilim say.
- Santimetreler tablo boyutundan çevrildi: Şemsiyeli Kadın 100 x 81 cm (National Gallery of Art), Gün Doğumu 48 x 63 cm (Smarthistory). Kesim ve fotoğraf payı yüzünden yüzde 1-2 oynar.
- Eski boya sararmış ya da solmuş olabilir. Renkler müze fotoğraflarındaki bugünkü hâldir, iki görselin renk profili sRGB'ye çevrildi.
- Blender adımlarının hiçbiri denenmedi.
