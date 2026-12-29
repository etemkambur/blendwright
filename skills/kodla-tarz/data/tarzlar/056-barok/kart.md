# 56 - Barok / Gotik Pixel Art (Baroque / Gothic Pixel Art)
- Aile: Piksel Voxel ve Düşük Çözünürlüklü Retro [yorum]
- Tek cümlede tarz: ince piksel ızgarasında İspanyol Barok resmi gibi karanlıktan çıkan figür, dikenli taç ve gotik mimari [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 109 (Modern Hi-Bit) da ince piksel ızgarası kullanır ama paleti geniş, ışığı yumuşak ve kareye yayılmıştır. 56'da mekân karesinin **%87**'si neredeyse siyahtır (V 20 altı), ışık yalnız mum, pencere ve metalde kalır, figür gerçek insan oranındadır (`04-mekan.jpg`) [ölçüldü].

## Oran
- AYARLAR'da `kafa_boy` boş: piksel figürlerin hepsi saldırı duruşunda (`03-nesne.jpg`, `04-mekan.jpg`), `02-vucut.jpg`'de ise baş tepesi külahın içinde [yorum].
- Yol gösterici sayı heykelden: Alucard **8.0 baş**; saç tepesi y72, çene y218, öndeki ayağın tabanı y1245; 1173/146 (`gorunus/on.jpg`) [ölçüldü].
- Külah boyun üçte birine yakındır: dikenli taçtan tepeye **%30** (303/1024, `02-vucut.jpg`) [ölçüldü].
- Göz/yüz **0.26**: göz çukurları 99 ve 89 px, yüz levhası x299-x658, y365 (`01-yuz.jpg`). Bu bir miğferin yüzüdür, göz yalnız karanlık yarıktır [ölçüldü].
- Omuz zırhla genişler, bel kuşakla toplanır, bacak uzundur; ayak ince ve sivri biter (`02-vucut.jpg`) [yorum].
- El gerçek boydadır ama eldivenli ya da kapalı durur, ölçülmedi (`02-vucut.jpg`) [yorum].

## Form
- Köşelilik 0.50: koni, kemer ve sütun düz çizgidir, kumaş ve erimiş mum akar (`03-nesne.jpg`, `04-mekan.jpg`) [yorum].
- Ayrıntı 0.80: tuğla, dokuma, diken ve damla tek tek işlenir, ama yalnız ışığın değdiği yerde; gerisi silüettir (`04-mekan.jpg`) [yorum].
- Silüeti tek bir dikey simge taşır: külah, mum kümesi, buhurdanlı topuz (`02-vucut.jpg`, `03-nesne.jpg`) [yorum].
- Diken her ölçekte tekrar eder: taçta, kabzada, kılıf üstünde (`01-yuz.jpg`, `02-vucut.jpg`) [yorum].
- Mimari simetriktir: ortada kemerli pencere, iki yanda aynı sütun ve aplik (`04-mekan.jpg`) [yorum].
- Figür karede küçüktür, oda onu ezer (`04-mekan.jpg` x360 y700) [yorum].

## Gölge ve ışık
- Bir yüzeyde ışık, taban ve üç gölge basamağı sayılır; kenarları serttir (yumuşaklık 0.00) (`01-yuz.jpg`) [yorum].
- Miğfer rampası: ışık **#769B94**, taban **#4B615F**, gölge **#394E4F**, **#204244**, **#173336** (`01-yuz.jpg`) [ölçüldü].
- Rampa karardıkça griden petrol mavisine kayar, siyaha değil (`01-yuz.jpg` çene altı) [ölçüldü].
- Tonlar yumuşak geçmez; her ton büyük, eğri kenarlı bir ada olarak oturur, dama tahtası noktalama (dithering) görülmez (`01-yuz.jpg` yanak) [yorum].
- Kumaşın gölgesi mora döner: **#6F2B40** → **#481E44** (`01-yuz.jpg`) [ölçüldü].
- Mekânda V 78 üstü parlak alan karenin yalnız **%0.6**'sıdır: namlu alevi ve mermi izleri (`04-mekan.jpg`) [ölçüldü].
- Kenar ışığı 0.35: sütunların bir kenarında ince açık şerit vardır, figürü çepeçevre sarmaz (`kit/salon.jpg` x1690) [yorum].

## Çizgi
- Kontur yok (0). Figür fondan tonla ayrılır: açık metal siyaha, koyu etek kahverengi taşa oturur (`01-yuz.jpg`, `03-nesne.jpg`) [yorum].
- Karanlık derz ve kıvrım çizgileri var ama bunlar rampanın en koyu tonudur, ayrı siyah çizgi değildir (`01-yuz.jpg` taç) [yorum].
- `02-vucut.jpg` ve `kit/pozlar.jpg` çizgilidir çünkü tasarım eskizidir; oyuna çizgi geçmez [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **23.0/100**, parlaklık **37.5/100**, kontrast (V p95 eksi p5) **83.9/100** [ölçüldü].
- Bu parlaklık yanıltıcıdır: `02-vucut.jpg` açık kâğıttır (**#E0E1DB**). Yalnız üç piksel görselin parlaklık ortalaması **21.8/100** [ölçüldü].
- Kodla ayrılan ana renkler: #181119 (%31.5), #E0E1DB (%20.9), #242522 (%19.2), #394344 (%7.7), #5D253E (%7.1), #605E5D (%5.7) [ölçüldü].
- Siyah saf değildir, sahneye göre renk alır: ara sahnede **#0A0A0A**, salonda mora çalan **#17101A** (`03-nesne.jpg`), yeşile çalan **#1D1F1B** (`04-mekan.jpg`) [ölçüldü].
- Tek doygun renk kandır: **#AD1534** (`01-yuz.jpg`), kılıç izi **#FA383C** (`03-nesne.jpg`) [ölçüldü].
- İkinci vurgu mum ve pirinçtir: alev **#CC5227**, topuzun ucu **#C19D3A** (`03-nesne.jpg`) [ölçüldü].
- Taş **#61584B**, döşeme **#23211F**, pencere camı **#464741**, palto **#4E302E** [ölçüldü].
- Metalin üstünde küçük yabancı lekeler durur: yosun yeşili **#3D5437** (`01-yuz.jpg` x550 y480) [ölçüldü].

## Yüzey
- Oyunun yerel eni **640 piksel**dir: 1920'lik karede her piksel 3x3 bloktur (`kit/salon.jpg`) [ölçüldü].
- Doku 0.50: taş çatlağı, erimiş mum ve paçavra perde piksel kümeleriyle işlenir (`03-nesne.jpg`, `04-mekan.jpg`) [yorum].
- Ara sahnede piksel aynı kalır ama lekeler büyür; yağlı boyanın palet bıçağı darbesine benzer (`01-yuz.jpg`) [yorum].
- Fon duvarı orta plandan birkaç ton koyu ve düşük karşıtlıkla çizilir, desen ancak dikkatle seçilir (`kit/salon.jpg`) [yorum].

## 2B'de kodla yapmak için
1. 640x360 tuval aç, sonunda en yakın komşuyla 3 kat büyüt [ölçüldü].
2. Tuvali #17101A ile doldur; fon mimarisini bundan en çok 5-8 birim açık tonla çiz [yorum].
3. Simetrik iskelet koy: orta kemer, iki sütun, yatay korniş [yorum].
4. Figürü yaklaşık 8.0 baş kur; başa külah, taç ya da boynuz gibi uzun bir dikey simge ekle [ölçüldü].
5. Her malzemeye beş tonluk rampa ver; metal için #769B94, #4B615F, #394E4F, #204244, #173336 [ölçüldü].
6. Tonları noktalama yapmadan, eğri kenarlı büyük adalar hâlinde yerleştir; tek başına duran pikseli sil [yorum].
7. Işığı bir mum ya da pencereye bağla; ışıktan uzak ayrıntıyı en koyu iki tona indir [yorum].
8. En son #AD1534 ve #CC5227 ekle; ikisinin toplamı karenin %3'ünü geçmesin [yorum].

## Blender'da 3B yapmak için
1. Figürü gerçek oranla (8.0 baş) modelle, zırhı ve dikeni ayrı parça yap [ölçüldü].
2. `Shader to RGB` + beş duraklı `Constant` rampa kullan, durakları metal rampasından al [ölçüldü].
3. Tek sıcak `Point` ışık (mum) ve arkadan zayıf soğuk `Area` ışık kur; dünya ışığını 0 yap [yorum].
4. Kamerayı `Orthographic` ve tam yandan koy [yorum].
5. Render'ı 640x360 al, `Filter Size` 0.01 yap ki kenar yumuşamasın (denenmedi) [yorum].
6. Çıktıyı 32-48 renklik palete indir; `Posterize` yerine sabit palet eşlemesi kullan (denenmedi) [yorum].
7. Yüzü, eli ve kan izini elle pikselle; otomatik indirgeme burada leke bırakır [yorum].
8. `View Transform` `Standard` olsun, koyu tonlar yükselmesin (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Karenin büyük bölümü karanlık (mekânda %87), ışık birkaç noktada [ölçüldü].
2. Dini ve gotik simge: diken tacı, külah, mum, kemer [kaynakta yazıyor].
3. Sert kenarlı çok basamaklı rampa ile tek doygun kan kırmızısı (#AD1534) [ölçüldü].

## Bozan 3 hata
1. Fonu aydınlatmak: dram kaybolur, 109'a (Modern Hi-Bit) kayar [yorum].
2. Büyük baş ve iri göz: Barok ağırlık gider, 58'e ya da 55'in figürüne benzer [yorum].
3. Her nesneye ayrı doygun renk vermek: kırmızı ve altın vurgu işlevini yitirir [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: yanaktaki ton adalarının kenarına ve açık şeritlerin yalnız burun, dudak ve konide durmasına bak [yorum].
- `02-vucut.jpg`: külahın boya oranına, kuşak ve püskülün bedeni ikiye bölmesine bak [yorum].
- `03-nesne.jpg`: erimiş mumun taşa akmasına, topuzdaki buhurdan biçimine bak [yorum].
- `04-mekan.jpg`: pencerenin solgun ışığına ve iki aplik çevresindeki basamaklı ışık halkasına bak [yorum].

## Eksik ya da emin olunmayan
- `02-vucut.jpg` piksel değil, oyunun sanat kitabındaki konsept çizimidir. Ayakta duran, baştan ayağa ve büyük bir piksel figür adaylarda yok.
- `gorunus/` üç fotoğrafı Castlevania: Symphony of the Night'tan Alucard'ın 3B heykelidir; oran ve kostüm içindir, piksel bilgisi vermez. `gorunus/on.jpg` hafif dönüktür, `gorunus/yan.jpg`'de baş yan, pelerin yarım arkadır. Heykelin yılı bulunamadı.
- Adaylardaki Mea Culpa kılıcı (`bakilic`) kullanılmadı: kabzasında çıplak bir heykelcik var. Expósito boss karesi de çıplak bebek gösterdiği için alınmadı.
- Symphony of the Night'ın kendi oyun karesi yok.
- The Last Faith karesinin yerel çözünürlüğü ölçülemedi; 640 değeri yalnız Blasphemous 2 içindir.
- Karanlık ve parlak alan yüzdeleri tek kareden alındı.
