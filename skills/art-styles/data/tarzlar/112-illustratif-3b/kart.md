# 112 - İllüstratif 3B (Leyendecker Ekolü) (Illustrative 3D / Leyendecker School)
- Aile: Stilize 3B Oyun ve Karakter Estetiği [yorum]
- Tek cümlede tarz: 20. yüzyıl başı reklam resmi gibi 3B: gölge soğuğa kayar, gölge sınırı kızarır, kontur yerine kenar ışığı vardır, kıyafet kıvrımı siluete uyar [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 6 (Yarı Gerçekçi) aynı yumuşak ışığı kullanır ama yüzeyi ayrıntılıdır; 112 yüzeyi sadeleştirir ve silueti büyütür. 5 (Painterly) fırça izini gösterir, 112'de karakter yüzeyi temizdir [yorum].

## Oran
- Üç karakter ayakta ölçüldü (`02-vucut.png`): Medic **8.7 baş** (341/39), Spy **8.6 baş** (319/37), Heavy **8.0 baş** (345/43). Ortalama **8.5** [ölçüldü].
- Figürler bu görselde yaklaşık 340 piksel boyundadır; 1 piksellik okuma hatası oranı 0.2 kadar oynatır. Bacaklar açık durduğu için gerçek boy biraz daha uzundur [yorum].
- Baş küçük, gövde ve el büyüktür: Soldier'ın eli 91 piksel, miğfer tepesinden çeneye 104 piksel, oran **0.88** (`gorunus/on.png`) [ölçüldü].
- Göz/yüz eni `01-yuz.jpg` (Heavy): 26/198 = 0.13 ve 28/198 = 0.14, ortalama **0.14**; kulak yüz enine katılmadı [ölçüldü].
- El/yüz oranı AYARLAR'da boştur: Soldier'ın saç çizgisi miğferin altındadır [yorum].
- Dokuz karakter dokuz ayrı siluettir: Heavy geniş üçgen, Spy ince ve uzun, Engineer kısa ve tıknaz (`02-vucut.png`) [yorum].

## Form
- Köşelilik 0.45: beden iri ve yuvarlak kütledir, ama çene, burun, paça ve ceket ucu düz kesilir (`gorunus/on.png`) [yorum].
- Ayrıntı 0.45: ayrıntı göğüste toplanır, bacak sakin kalır; en yüksek kontrast silahın tutulduğu göğüs hizasındadır [kaynakta yazıyor: Valve GDC 2008 sunumu, s. 8].
- Karakter önce siluetle, sonra iç gölge şekilleriyle çözülür [kaynakta yazıyor: Valve GDC 2008 sunumu, s. 16-18].
- Kıvrım rastgele değildir: kıvrımlar siluetin şeklini tekrar eder [kaynakta yazıyor: Valve GDC 2008 sunumu, s. 10].
- Paçalar tek büyük kıvrımla biter, aralarda küçük kırışık yoktur (`gorunus/yan.png`) [yorum].

## Gölge ve ışık
- Sayılabilir basamak yoktur (golge_ton 0); geçiş yumuşaktır ama sınır okunur, yumuşaklık 0.60 (`01-yuz.jpg` alın) [yorum].
- Heavy'nin alnı: ışıkta **#F99A6C** (`01-yuz.jpg` x615 y95), ortada **#BE6A4F** (x670 y90), sınırda **#6B3721** (x725 y95), gölgede **#3E1A12** (x737 y95) [ölçüldü].
- Kızaran sınır sayıyla görülür: doygunluk alında 56-60 iken sınırda 69-70'e çıkar, renk açısı 19°'den 10°'ye iner [ölçüldü].
- Gölge soğuğa kayar, siyaha değil; sınırda doygunluk artar ve renk kızarır [kaynakta yazıyor: Valve GDC 2008 sunumu, s. 10].
- Bu soğuma örneklerde azdır: Soldier'ın ceketi ışıkta **#CC403F** (`gorunus/on.png` x240 y165), gölgede **#56191E** (x85 y250); renk açısı 0°'den 355°'ye kayar [ölçüldü].
- Heavy'de soğuk renk gölgenin içinde değil, kenar ışığındadır: **#7C8497** (`01-yuz.jpg` x756 y108) [ölçüldü].
- Kenar ışığı 0.70: ince ve parlaktır, omuz ve kafanın üst kenarında durur [yorum]. Işık yukarıdan gelir gibi ayarlanır [kaynakta yazıyor: Valve GDC 2008 sunumu, s. 57].
- Aynı karenin kenar ışıksız hali `kit/heavy-kenar-isiksiz.jpg` dosyasındadır; omuz karanlık zemine karışır [yorum].

## Çizgi
- Çizilmiş kontur yoktur; silueti koyu çizgi yerine kenar ışığı ayırır [kaynakta yazıyor: Valve GDC 2008 sunumu, s. 10].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **33.2/100**, parlaklık **32.6/100**, kontrast (V p95 eksi p5) **67.5/100** [ölçüldü].
- Kodla ayrılan ana renkler: #2E2724 (%24.7), #161616 (%22.7), #443C37 (%13.0), #5F5853 (%11.1), #752D21 (%9.5), #85817C (%6.7), #AA5B40 (%6.0) [ölçüldü].
- Renk azdır: tek takım rengi ve çevresinde kahve, gri, siyah. Ceket **#CC403F**, pantolon **#453830** (`gorunus/on.png` x150 y480) [ölçüldü].
- Karakter koyu ayaktan açık göğse doğru açılır [kaynakta yazıyor: Valve GDC 2008 sunumu, s. 8]. Soldier'da göğsün parlaklığı 80, pantolonun 27'dir [ölçüldü].
- Kırmızı üs sıcak renk, doğal malzeme ve açılı şekil; mavi üs soğuk renk, sanayi malzemesi ve dik şekil kullanır [kaynakta yazıyor: Valve GDC 2008 sunumu, s. 60].

## Yüzey
- Doku 0.35: karakterde kumaş dokusu neredeyse yoktur, sakal bile düz gri lekedir (`01-yuz.jpg`, `gorunus/on.png`) [yorum].
- Mekân dokusu izlenimci boyama gibidir [kaynakta yazıyor: Valve GDC 2008 sunumu, s. 59 ve 68].
- Beton ışıkta **#F5F3DB** (`04-mekan.jpg` x1160 y460), gölgede **#2D333E** (x450 y700); gölge maviye döner [ölçüldü].
- Metal koyu ve yarı mattır: taret lambası **#BF2220** (`03-nesne.png` x110 y60), ayağı **#363830** (x303 y755) [ölçüldü].

## 2B'de kodla yapmak için
1. Silueti siyah dolguyla kur; karakter yalnız gölgesinden tanınmalı [kaynakta yazıyor: Valve GDC 2008 sunumu, s. 16].
2. Boyu 8-8.7 baş, eli başa yakın büyüklükte tut [ölçüldü].
3. Işığı yarım Lambert ile yay: (0.5 × N·L + 0.5) ve karesi [kaynakta yazıyor: Valve GDC 2008 sunumu, s. 29].
4. Sonucu bir renk şeridinden geçir: #F99A6C, #BE6A4F, #6B3721, #3E1A12 [ölçüldü].
5. Şeridin sınır bölümünde doygunluğu 10 puan artır, rengi kırmızıya çek [ölçüldü].
6. Kenar ışığını (1 − N·V)^4 ile hesapla, yukarı bakan yüzeyle çarp, rengi #7C8497 [kaynakta yazıyor: Valve GDC 2008 sunumu, s. 46 ve 57].
7. Göğüste kontrastı yükselt, ayağa doğru karart [kaynakta yazıyor: Valve GDC 2008 sunumu, s. 8].

## Blender'da 3B yapmak için
1. Silueti kaba kütleyle bitir, ayrıntıya ondan sonra geç; önden, yandan ve 3/4'ten siyah render al [yorum].
2. Kıvrımı az ve büyük yont; yönü siluet çizgisine paralel olsun [yorum].
3. `Diffuse BSDF` + `Shader to RGB` + `ColorRamp` (Ease) kur; sınıra dar bir kırmızı durak koy, EEVEE kullan (denenmemiş) [yorum].
4. Gölge ucunu siyah yapma, sahnenin soğuk rengine yakın koyu bir ton seç [yorum].
5. Kenar ışığını `Fresnel` ya da `Layer Weight` ile üret, `Normal` Z değeriyle çarp (denenmemiş) [yorum].
6. Kenar ışığını ağız içi, koltuk altı gibi yerlerde maskeyle kapat; Valve bunun için ayrı maske dokusu kullanır [kaynakta yazıyor: Valve GDC 2008 sunumu, s. 49].
7. Karakter dokusunu düz renk ve yumuşak AO ile bırak, mekân dokusunu fırçayla boya [yorum].

## Olmazsa olmaz 3 özellik
1. Kızaran gölge sınırı (doygunluk 58'den 70'e) [ölçüldü].
2. Kontur yerine ince ve soğuk kenar ışığı (#7C8497) [ölçüldü].
3. Tek bakışta ayrılan siluet ve ona uyan az sayıda kıvrım [kaynakta yazıyor: Valve GDC 2008 sunumu, s. 8 ve 10].

## Bozan 3 hata
1. Gölgeyi siyaha indirmek ve sınırı renksiz bırakmak: sıradan 3B'ye döner [yorum].
2. Kontur çizmek: 4 ya da 98 numaraya kayar [yorum].
3. Yüzeye gözenek, kumaş dokusu ve küçük kırışık eklemek: 6 numaraya kayar [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: alnın sağındaki dar kızıl geçişe ve kafanın kenarındaki soğuk ışığa bak [yorum].
- `02-vucut.png`: gözünü kısıp dokuz siluetin nasıl ayrıldığına bak [yorum].
- `03-nesne.png`: tek kırmızı ile koyu gri dengesine, büyük ve sade parçalara bak [yorum].
- `04-mekan.jpg`: ışıklı krem beton ile mavi gölgenin karşıtlığına bak [yorum].

## Eksik ya da emin olunmayan
- Görünüş 3/3 tamamdır, ama arka görünüş (`gorunus/arka.jpg`) oyun modeli değil, Soldier heykelinin fotoğrafıdır; mor ve mavi stüdyo ışığı rengi değiştirir, renk oradan alınmadı.
- Ön ve yan aynı oyun modelidir (Valve sunumu, s. 22); sunumun kendi çözünürlüğü düşüktür, figür yaklaşık 700 pikseldir.
- `01-yuz.jpg` turuncu ışıklı bir sahnedir, nötr değildir; gölgesi soğuk değil sıcak koyudur. Yukarıdaki kural ile bu kare tam örtüşmez [yorum].
- Karakterler Team Fortress 2'dendir; ikinci bir oyun örneklenmedi. `kit/leyendecker-arrow.jpg` tarzın çıktığı resimdir, ölçüye katılmadı.
- `04-mekan.jpg` oyunun sonraki yıllarında eklenen bir haritadır, 2007'deki ilk haritalardan farklı olabilir [yorum].
