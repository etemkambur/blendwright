# 55 - HD-2D (HD-2D, Pixel Sprites in Lit 3D Diorama)
- Aile: Piksel Voxel ve Düşük Çözünürlüklü Retro [yorum]
- Tek cümlede tarz: düz piksel karakter kartlarının gerçek ışık, su yansıması ve alan derinliği olan 3B bir diyorama içine dikilmesi [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 109 (Modern Hi-Bit) bütünüyle 2B çizilir, ışığı elle boyanır ve her yeri nettir. 55'te mekân 3B modeldir: ön ve arka plan mercekle bulanır, gölge zeminde yatar, figürün pikseli çevrenin pikselinden ayrı bir ızgaradadır (`04-mekan.jpg`) [yorum].

Tarzın iki katmanı vardır ve ayrı ölçüldü: **sprite** (figür, sert piksel) ve **sahne** (3B model, mercek ve ışık) [yorum].

## Oran
- Karakter ekranındaki figür **2.6 baş**: saç tepesi y58, çene y213, taban y465; 407/155 (`kit/ot0-tam.png`) [ölçüldü].
- Mavi atkılı figür **2.6 baş**: saç tepesi y94, çene y193, taban y354; 260/99 (`02-vucut.png`) [ölçüldü].
- Ortalama **2.6 baş** [ölçüldü].
- Figürün boyu yalnız **34 sprite pikseli**dir: 407 px, bir piksel 12 px (`kit/ot0-tam.png`) [ölçüldü].
- Göz/yüz **0.33**: göz x227-x239, yüz x227-x263, y80; iki göz aynı en (`kit/castti.png` soldaki poz) [ölçüldü].
- Yüzün eni altı piksel olduğundan göz iki pikselle, biri ak biri iris, çözülür; ağız çizilmez (`kit/castti.png`) [yorum].
- El yumruk gibi iki-üç piksellik kütledir, ayrıca eli yüze oranlamak anlamsızdır; `el_yuz` boş [yorum].
- Omuz baştan dar ya da başla aynı endedir, kol gövdeden açık durur (`02-vucut.png` iki figür) [yorum].

## Form
- Köşelilik 0.55: figürün kenarı merdivenli, binanın köşesi düzgün, bitki ve kumaş yumuşaktır (`04-mekan.jpg`) [yorum].
- Ayrıntı 0.70: sahne ayrıntıyla doludur (kiremit, tuğla, çiçek), figür ise birkaç lekeye iner (`04-mekan.jpg`) [yorum].
- Sprite kartı incedir ve hep kameraya bakar; hacmi yalnız içine boyanmış ışık verir (`01-yuz.png`) [yorum].
- Kamera yukarıdan yaklaşık 30-40 derece bakar, mekân masa üstü maket gibi görünür (`03-nesne.jpg`, `04-mekan.jpg`) [yorum].
- Yelken gibi büyük nesne gerçekten eğri modeldir, üstündeki dokuma şerit piksel dokudur (`03-nesne.jpg`) [yorum].

## Gölge ve ışık
- Sprite'ta iki gölge basamağı vardır, kenar sert (yumuşaklık 0.00): ten **#F8D5A1**, parlak piksel **#F8F8E0**, gölge **#955B31** (`01-yuz.png`) [ölçüldü].
- Saç üç tondur: ışık **#B6B4BB**, orta **#605F66**, dışta kontur rengi (`01-yuz.png`) [ölçüldü].
- Sahne ışığı sprite'ı da boyar: ateşin yanındaki yüz neredeyse beyaza patlar, **#FFFDFA** (`02-vucut.png` x235 y185) [ölçüldü].
- Işık kaynağı görünür ve taşar: alev **#F5E289** (`02-vucut.png` x50 y130) [ölçüldü].
- Gölge zeminde yumuşak ve koyudur: ışıklı zemin **#B0944C**, iskele altı **#222603** (`02-vucut.png`) [ölçüldü].
- Köşeler karartılır (vignette): dört köşenin parlaklığı ortanın **%19**'idir (`04-mekan.jpg`) [ölçüldü].
- Alan derinliği nettir: orta bandın keskinliği (y480-y720) ön planın (y840-y1080) **5.8 katı**dır (`04-mekan.jpg`) [ölçüldü].
- Merdivenin üstünde ışık sisle görünür olur: **#7E7B68** (`04-mekan.jpg` x660 y330) [ölçüldü].
- Kenar ışığı 0.25: denizin parıltısı ve yelken kenarı parlar, figürde ayrı bir kenar ışığı çizgisi yoktur (`03-nesne.jpg`) [yorum].

## Çizgi
- Sprite'ın çevresinde tek piksellik koyu çizgi vardır: figür boyunun **%2.9**'i (`kit/ot0-tam.png`) [ölçüldü].
- Rengi saf siyah değildir: **#181817** (`kit/ot0-tam.png` sol bacak) [ölçüldü].
- Kalınlık değişmez, çizgi yalnız piksel ızgarasında yürür (`01-yuz.png`) [yorum].
- Sahnenin konturu yoktur; bina ve gemi çizgisiz ayrılır (`03-nesne.jpg`, `04-mekan.jpg`) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **46.0/100**, parlaklık **51.9/100**, kontrast (V p95 eksi p5) **74.5/100** [ölçüldü].
- Kodla ayrılan ana renkler: #1F1106 (%18.4), #D1C1AC (%17.3), #C1AF9B (%13.8), #4D6C9D (%12.7), #372F2B (%10.2), #645E58 (%8.4) [ölçüldü].
- `01-yuz.png`'nin zemini parşömen menüdür (**#CFB9A1**), oyun sahnesi değildir [ölçüldü].
- Kasaba sıcak ve kısıktır: ön ağaç **#677444**, köşe **#240603** (`04-mekan.jpg`) [ölçüldü].
- Liman soğuktur: deniz **#466EA2**, mavi yelken **#5572BB**, yeşil yelken **#879989** (`03-nesne.jpg`) [ölçüldü].
- Soğuk sahnede gölge mora kayar: taşın ışığı **#A7AFBF**, su üstündeki gölge **#2A2344** (`kit/liman.jpg`) [ölçüldü].
- Çim **#6E6B0C** (`02-vucut.png` x100 y440) [ölçüldü].

## Yüzey
- Doku 0.65: duvar, çim ve tahta 3B modele sarılmış piksel dokudur; yakında blok, uzakta yumuşak görünür (`02-vucut.png` çim ve direkler) [yorum].
- Deniz tek tek parlayan beyaz noktalarla kaplıdır, dalga köpüğü geminin altında yoğunlaşır (`03-nesne.jpg`) [yorum].
- Sprite'ın pikseli çevre dokusununkinden iri durur; bu fark figürü öne çıkarır (`02-vucut.png`) [yorum].
- Mercek arkasındaki dallar ve kiremit krem gibi erir (`04-mekan.jpg` alt kenar) [yorum].

## 2B'de kodla yapmak için
1. Figürü 34 piksel boyunda, 2.6 baş çiz; yüz 6 piksel, göz 2 piksel [ölçüldü].
2. Teni #F8D5A1, gölgeyi #955B31, dış çizgiyi #181817 yap; çizgi tek piksel kalsın [ölçüldü].
3. Sprite'ı en yakın komşuyla 6-12 kat büyüt; yumuşatma uygulama [yorum].
4. Sahneyi ayrı çözünürlükte ve üç derinlik katmanında boya: ön, orta, arka [yorum].
5. Orta katmanı keskin bırak; ön katmana görsel yüksekliğinin %1'i, arkaya %0.5'i kadar Gauss bulanıklığı ver [yorum].
6. Figürün ayağından ışığın tersine yatık, bulanık bir gölge düşür [yorum].
7. Parlak alanları (V 90 üstü) ayır, bulanıklaştırıp `screen` ile geri ekle; bloom böyle çıkar [yorum].
8. Köşeleri ortanın %19'ine kadar karart [ölçüldü].

## Blender'da 3B yapmak için
1. Mekânı basit modellerle kur, dokuları 64-128 px çiz ve `Closest` ile sar [yorum].
2. Sprite'ı tek düzleme koy: `Image Texture` `Closest`, `Alpha` 0.5 kesim (clip), `Principled` + aynı dokuyla 0.3 `Emission` (denenmedi) [yorum].
3. Düzlemi kameraya `Damped Track` ile döndür ama Z ekseninde dik tut [yorum].
4. Tek `Sun` ve ateşin yerine sıcak `Point` ışık kur; sprite düzlemi gölge düşürsün [yorum].
5. Kamerayı 35 derece aşağı eğ, odak uzaklığını 50-85 mm yap (denenmedi) [yorum].
6. `Depth of Field` aç: odak figürde, `F-Stop` 0.5-1.5 arasında, ön plan net biçimde bulansın (denenmedi) [yorum].
7. `Volume Scatter` yoğunluğunu 0.01-0.02 tut, ışık huzmesi görünsün (denenmedi) [yorum].
8. Birleştiricide (compositor) `Glare` bloom ve köşe karartması ekle; kontrastı burada ver [yorum].

## Olmazsa olmaz 3 özellik
1. Sert kenarlı, 34 piksel boyunda, tek piksel konturlu sprite [ölçüldü].
2. Aynı karede net orta bant ile bulanık ön plan (5.8 kat fark) [ölçüldü].
3. Gerçek ışık, yere düşen gölge ve su yansıması [kaynakta yazıyor].

## Bozan 3 hata
1. Sprite'ı yumuşatarak büyütmek: piksel kaybolur, figür bulanık çıkartmaya döner [yorum].
2. Mekânı da düz 2B piksel çizmek: 109 (Modern Hi-Bit) olur [yorum].
3. Sprite'ı ışıksız bırakmak: figür sahnenin üstüne yapıştırılmış durur [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.png`: yüzün yalnız birkaç ten pikselinden kurulmasına ve saçın üç tonuna bak [yorum].
- `02-vucut.png`: ateşe yakın figürün beyaza patlamasına, direklerin piksel dokusuna bak [yorum].
- `03-nesne.jpg`: eğri yelken ile güvertedeki sert pikselli figürlerin yan yana duruşuna bak [yorum].
- `04-mekan.jpg`: net meydan ile alttaki bulanık ağaç ve çatıya, kararan köşelere bak [yorum].

## Eksik ya da emin olunmayan
- Büyük yüz yok: `01-yuz.png` sprite başının yakın kesitidir ve menü ekranından alındı. Oyunların boyama portreleri bilerek kullanılmadı, çünkü sprite tarzını göstermiyor.
- `01-yuz.png` ile `kit/ot0-tam.png` aynı görselin iki kesitidir.
- Octopath Traveler 0'ın geliştiricisi kaynaklarda çelişiyor (Dokidoki Groove Works, Acquire); çoğunluk ilkini yazıyor.
- `kit/castti.png` (1024x271) ve `kit/dq3-kahraman.png` (160x160) küçüktür; sprite'ın gerçek boyu budur. Dragon Quest III'te saç dik durduğu için boy ölçüsüne katılmadı.
- Ön görünüş `kit/castti.png` ve `kit/dq3-kahraman.png`'de var ama 500 pikselin altında; yan ve arka görünüş yok.
- Su yansıması dört karede açıkça görünmüyor, yalnız deniz parıltısı var.
- Ön plan ve köşe ölçüleri tek kareden (`04-mekan.jpg`) alındı, serinin ortalaması değildir.
