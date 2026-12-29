# 1 - Low-Poly, Düz Gölgeli Az Yüzey (Low-Poly / Flat Shaded)
- Aile: Stilize 3B Oyun ve Karakter Estetiği [yorum]
- Tek cümlede tarz: az sayıda büyük yüzey açıkta bırakılır, her yüzey tek düz renktir ve biçimi doku yerine yüzeylerin ışığa göre ton farkı anlatır [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 8 (Retro / PS1–N64) de az yüzey kullanır ama üstüne pikselli doku gerer, yüzey sınırı dokunun altında kaybolur; 1'de doku yoktur ve sınırın kendisi görünür. 113 (Köşeli El Boyaması) aynı köşeli kalıbın üstüne fırça izi ve boyalı gölge koyar [yorum].

İki kol var: **ışığı boyanmış** (`01-yuz.jpg`; gölge yüzeye renk olarak verilmiş) ve **ışığı sahneden gelen** (`02-vucut.jpg`, `03-nesne.jpg`, `04-mekan.jpg`; tek renk malzeme, gerçek ışık). İkincisi oyuna daha kolay taşınır [yorum].

## Oran
- Sürücü **5.5 baş**: kafa tepesi y235, çene y453, basan ayağın tabanı y1438; 1203/218 (`02-vucut.jpg`). Kafa tepesi, iki saç tutamının arasındaki çukurdan alındı; tutamlar sayılmadı [ölçüldü].
- En uzun tutamın ucu sayılırsa aynı figür 4.4 başa iner: 1276/291 (`02-vucut.jpg` y162) [ölçüldü].
- Kalça, belin **2.1** katı: 278/134 (`02-vucut.jpg` y855 ve y670). Az yüzeyde beden, böyle büyük en farklarıyla okunur [ölçüldü].
- Kasıktan tabana bacak boyun %47'si (`02-vucut.jpg` y872-y1438) [ölçüldü].
- Ayak önden boyun yalnız %3.3'ü enindedir: 40 piksel (`02-vucut.jpg` y1425). Bilekten sonra küt bir kama gibi biter [ölçüldü].
- Göz/yüz eni ölçülmedi: `01-yuz.jpg` yarım dönük, `02-vucut.jpg` figürünün gözü yok [yorum].
- El/yüz oranı ölçülmedi: sürücünün bir eli kıvrık, öbürü kaskın arkasında (`02-vucut.jpg`) [yorum].

## Form
- Köşelilik 0.90: kıvrım yoktur, her eğri birkaç düz kesimle döner (`03-nesne.jpg` ön kaporta, `02-vucut.jpg` kask) [yorum].
- Ayrıntı 0.25: göz, dikiş, cıvata gibi küçük parça ancak kendi yüzeyi varsa yapılır; sürücünün yüzü boştur (`02-vucut.jpg`) [yorum].
- Yüzey boyu eşit değildir: gövdede büyük, eklemde ve yüzde küçüktür. `01-yuz.jpg`'de yanak tek parça, göz çevresi 8-10 küçük kenarlıdır [yorum].
- Kaval önden üç şerit gösterir, yani altı kenarlı bir borudur (`02-vucut.jpg` x560 y1200) [yorum].
- Tekerin dış halkası yaklaşık 24 kenarlıdır: dönmesi gereken parça, gövdeden daha çok kenar alır (`03-nesne.jpg` ön teker; kenar gözle sayıldı) [yorum].
- Kaya, köşeleri kesilmiş bloktur: her blokta 3-6 büyük görünür yüzey, aralarında dar ve koyu yarık vardır (`kit/kaya-yakin.jpg`) [yorum].
- Saç, birkaç sivri piramittir; siluetin en keskin yeri burasıdır (`02-vucut.jpg`, `01-yuz.jpg`) [yorum].

## Gölge ve ışık
- `01-yuz.jpg`'de tabanın üstüne üç gölge basamağı konmuştur (golge_ton 3): ışık **#FFBB8A** (x390 y560), birinci **#EDB18D** (x320 y665), ikinci **#E3A187** (x320 y575), çene altı **#7E495D** (x360 y755) [ölçüldü].
- İlk iki basamak ışığa çok yakındır, üçüncü birden koyulaşır: parlaklık 100, 93, 89, sonra 49; renk açısı 25°'den 337°'ye, yani turuncudan mora kayar [ölçüldü].
- Işığı sahneden gelen kolda basamak sayısı sabit değildir: her yüzey kendi açısının tonunu alır (`03-nesne.jpg`) [yorum].
- Beyaz kavalda yan yana iki yüzey: **#C9C4C0** ve **#938E9C** (`02-vucut.jpg` x562 ve x580, y1310); gölge maviye kayar [ölçüldü].
- Yüz ortadan ikiye bölünür: **#B1947D** ve **#7D4F3B** (`02-vucut.jpg` x512 ve x565, y350) [ölçüldü].
- Kayada güneşli yüz **#E89B55**, aynı kayanın gölge yüzü **#7E4328**, blok arası yarık **#532718** (`kit/kaya-yakin.jpg`) [ölçüldü].
- Gölge yumuşaklığı 0.10: yüzeyler arası geçiş tek pikselde olur; yere düşen gölge de keskindir, uzadıkça az yumuşar (`03-nesne.jpg`) [yorum].
- Kenar ışığı 0.40: sürücünün solunda kırmızı, sağında mavi-mor ışık vardır ve bütün bir yüzeyi boyar, ince çizgi olmaz; çene yanı **#84638A** (`02-vucut.jpg` x588 y390) [ölçüldü].
- Parlama, yalnız ışık veren şeritte ve az miktardadır (`03-nesne.jpg` far ve jant) [yorum].

## Çizgi
- Kontur yok; ayrımı komşu yüzeylerin ton farkı yapar (`04-mekan.jpg`) [yorum].
- Gözün çevresindeki siyah, çizgi değil kendi köşeli yüzeyidir (`01-yuz.jpg` x410 y415) [yorum].
- Panel arasında ince koyu aralık vardır: gerçek boşluktur, çizilmemiştir (`03-nesne.jpg` x330 y390) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **31.5/100**, parlaklık **46.7/100**, kontrast (V p95 eksi p5) **83.5/100** [ölçüldü].
- Kodla ayrılan ana renkler: #0F1A1D (%27.9), #4C4C4C (%18.1), #DC8944 (%13.6), #6B6A6A (%13.2), #EDB88A (%9.6), #864728 (%7.2) [ölçüldü].
- Sahne tek renk ailesidir: kum **#EBA358** (`04-mekan.jpg` x1200 y680), uzak duvar **#EBC49D** (x440 y360). Uzak daha açık ve daha soluktur [ölçüldü].
- Oyuncu karşı renktedir: kaskın üstü **#5EACEE**, arkası **#2F3689** (`04-mekan.jpg` x600 y446 ve x580 y453); turuncu dünyada mavi tek kişi odur [ölçüldü].
- Bitki koyu yeşil küçük noktadır: **#253C29** (`04-mekan.jpg` x1722 y262) [ölçüldü].
- Yüzde burun ayrı renktir: **#FD8972**; iris **#71FEDF** (`01-yuz.jpg` x505 y580 ve x407 y452) [ölçüldü].
- Işık veren renkler: far **#F5FFFF**, jant **#FFF898**; gövde bunların yanında renksizdir: **#C4C1BA**, **#656462** (`03-nesne.jpg`) [ölçüldü].

## Yüzey
- Doku 0.10: yüzeyin içinde desen yoktur; yalnız çok ince kum gibi bir gren vardır (`01-yuz.jpg` gölge yüzeyleri, `04-mekan.jpg` ön kaya) [yorum].
- Malzeme mattır; beyaz kaporta ile siyah lastik yalnız renkle ayrılır: **#3B3632** (`03-nesne.jpg` x135 y540) [ölçüldü].
- `04-mekan.jpg`'de önde ve arkada alan derinliği bulanıklığı vardır; sahne maket gibi görünür [yorum].

## 2B'de kodla yapmak için
1. Figürü 5.5 baş kur, kalçayı belin 2.1 katı yap; hiçbir yerde eğri (bezier) kullanma, yalnız çokgen (polygon) çiz [ölçüldü].
2. Her uzvu önden 2-3 dikey şeride böl; şerit sınırını eklemde kır, uzvun ortasında düz bırak [yorum].
3. Komşu çokgenlerin köşelerini birebir aynı noktada tut ve her çokgene kendi renginde 0.5 piksel kenar ver; yoksa arada saç teli gibi boşluk çıkar [yorum].
4. Her çokgenin rengini elle seçme: çokgene bir yön ver, `max(0, yön · ışık)` ile #E89B55 ve #7E4328 arasında karıştır; çokgen içinde geçiş yapma [ölçüldü].
5. Yüzde boyalı kolu kullan: #FFBB8A, #EDB18D, #E3A187; en koyu #7E495D yalnız çene altı, burun altı ve ağız çizgisine [ölçüldü].
6. Yan yana iki çokgen aynı renge düşerse birini parlaklıkta 4-6 puan oynat; sınır kaybolmasın [yorum].
7. Zemini tek renk tut, uzağı #EBC49D yönünde aç; oyuncuya #5EACEE gibi karşı renk ver [ölçüldü].

## Blender'da 3B yapmak için
1. Yüzey bütçesi: küçük kaya 15-25, büyük kaya kümesi 60-150, silah ya da alet 150-500, karakter 800-2000 üçgen (kaya denendi, ötekiler denenmedi). Boru kesiti: parmak 4, kol ve bacak 6, gövde 8, teker 24 kenar [yorum].
2. Kayayı yontma: `bmesh.ops.convex_hull` ile 14 rastgele noktayı kabuğa çevir, `dissolve_limit` 15° ile yakın yüzeyleri birleştir. Blender 5.3.1'de 14 nokta 16 yüz (24 üçgen), 11 nokta 13 yüz verdi. Kümede blokları birbirine sok, aralarında koyu yarık bırak [ölçüldü].
3. Karakterde silindiri 6 kenarla başlat; yalnız eklemde kesit ekle: dirsek ve dizde 2-3 kesit, uzvun ortasında hiç. `Subdivision Surface` kullanma. Köşe kırma (`Bevel`) normalde 0; yalnız elde tutulan nesnede `Segments` 1, en kısa kenarın %5-10'u ve `Harden Normals` kapalı (denenmedi) [yorum].
4. Bütün ağa `mesh.shade_flat()` uygula. Dörtgen yüzey çarpıksa üçgene böl ve köşegeni kendin seç; yoksa motor (Unity) başka köşegen seçer ve ton kayar [yorum].
5. Malzeme tek `Principled BSDF`: `Roughness` 1.0, `Specular IOR Level` 0, `Metallic` 0. Rengi doku yerine `Color Attribute`'tan al (`FLOAT_COLOR`, `CORNER`) ve her yüze ±%4 parlaklık oynaması ver, zeminde ±%2 (denendi: yüzler ayrılıyor, yama gibi durmuyor) [yorum].
6. Işık: tek `Sun`, güç 3.14, açı 1°, tepeden 42° eğik. Dünya rengi doğrusal (0.26, 0.17, 0.23), güç 1. Bu üçlü #E89B55 / #7E4328 oranından hesaplandı; taban rengi, istenen ışıklı rengin doğrusal değeri / (1 + dünya) yap. Deneme render'ında zemindeki gölge #7E4328 rengine kanal başına en çok 12 birim uzak çıktı [ölçüldü].
7. Gösteri karesinde kenar ışığı için arkaya iki `Area` ışık koy, solda kırmızı, sağda mavi, ikisi de figürün arkasında kalsın (`kit/isik-duzeni.jpg`; denenmedi). Işıklı şeridi ayrı yüzey yap: `Emission` #FFF898, güç 1.5; yayılan parlaklık için compositor'da `Glare` ekle (Glare denenmedi) [ölçüldü].
8. `View Transform`'u `Standard` yap; hesaplanan renk ancak böyle korunur. Kontur ekleme [yorum].

## Olmazsa olmaz 3 özellik
1. Her yüzeyin tek düz renk olması ve sınırının görünmesi [kaynakta yazıyor].
2. Uzaktan okunan sade siluet; ayrıntı yüzey sayısıyla değil büyük en ve boy farkıyla (2.1 kat kalça/bel) [ölçüldü].
3. Gölgede rengin de kayması: #FFBB8A → #7E495D [ölçüldü].

## Bozan 3 hata
1. `Shade Smooth` ya da `Smooth by Angle` açık kalmak: yüzeyler erir, model bitmemiş bir taslak gibi görünür [yorum].
2. Yüksek ayrıntılı modeli `Decimate` ile düşürmek: üçgenler rastgele dağılır, şerit ve eklem düzeni bozulur [yorum].
3. Gölgeyi siyaha çekmek ya da dünya ışığını sıfırlamak: gölgedeki yüzeyler birleşir, biçim kaybolur [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: çene altındaki tek mor yüzeye ve yanaktaki uzun üçgen gölgeye bak; burun yalnız bir üçgen ve altındaki koyu şerittir [yorum].
- `02-vucut.jpg`: yüzün ortadan ikiye bölünmesine, kavaldaki üç şeride ve kaskın yüzeylerine bak [yorum].
- `03-nesne.jpg`: gövdenin büyük ve az, tekerin küçük ve çok kenarlı olmasına, paneller arasındaki gerçek boşluğa bak [yorum].
- `04-mekan.jpg`: güneş gören üst yüzlerin tek renge yakın, yan yüzlerin koyu kalmasına ve mavi sürücünün ayrılmasına bak [yorum].
- `kit/kaya-yakin.jpg`: her kayada kaç yüzey olduğunu say; çoğu altıyı geçmez [yorum].
- `kit/isik-duzeni.jpg`: yere düşen kırmızı ve mavi ışığın geliş yönüne bak [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: ön, yan ve arka görünüş.** `02-vucut.jpg` önden yürüyüştür; bu grupta zorunlu değildir.
- Elde yalnız dört görsel vardı. İki `kit` görseli yeni kaynak değildir: biri `04-mekan.jpg`'nin kesiti, öteki `02-vucut.jpg`'nin tam karesidir.
- `01-yuz.jpg` eserinin yapımcısı ve yılı bilinmiyor; Sketchfab adresi görsel adresindeki model numarasından kuruldu, sayfa açılıp doğrulanmadı.
- iltaen'in iki işinin yılı bilinmiyor; adres sanatçının Dribbble sayfasıdır.
- Boy tek figürden ölçüldü. Figür yürüyor ve kafa tepesi saçın altında kaldığı için 5.5 değeri ±0.3 oynayabilir.
- Araştırma listesindeki Astroneer, Grow Home, Project Winter ve Monument Valley örneklenmedi.
- Blender denemesi küçük bir sahnedir (üç kaya, zemin, kaval, teker); karakter modeli denenmedi.
