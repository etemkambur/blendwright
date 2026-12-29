# 7 - Voxel ve Piksel 3D (Voxel & Pixel-3D)
- Aile: Piksel Voxel ve Düşük Çözünürlüklü Retro [yorum]
- Tek cümlede tarz: her şey aynı boydaki küplerden (voxel) kurulur ya da az pikselli doku filtresiz sarılır; biçimi küp basamağı, rengi küçük bir palet verir [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 1 (Low-Poly) da düz renkli yüzey kullanır ama yüzeyleri her yöne eğiktir; 7'de bir nesnenin yalnız altı yüz yönü vardır ve eğim basamakla anlatılır. 8 (Retro / PS1–N64) üçgen modele bulanık ya da titreyen doku gerer, küp kullanmaz [yorum].

Bu kart yalnız **voxel** kolunu gösterir: tek karakter (`02-vucut.png`), nesne (`03-nesne.png`) ve iki oyun (`01-yuz.jpg` The Touryst, `04-mekan.jpg` Teardown). Filtresiz piksel doku kolunun görseli yoktur [yorum].

## Oran
- Karakter **5.7 baş**: saç tepesi y71.5, çene y202.5, taban y823; 751.5/131 (`02-vucut.png`) [ölçüldü].
- Yandan 5.7, arkadan 5.8 baş (`gorunus/yan.png`, `gorunus/arka.jpg`) [ölçüldü].
- Bir küp **11.95 piksel**: yüz bloğu 8 küp, 95.6 piksel (`02-vucut.png` x258-x354) [ölçüldü].
- Küple sayınca boy **63 küp**, baş **11 küp**; ondalık yoktur, her ölçü tam sayıya oturur (`02-vucut.png`) [ölçüldü].
- Bacak bölümü boyun %52'si (y429-y823), ceket saçın 1.4 katı enindedir: 239/168 piksel, yani 20 ve 14 küp (`02-vucut.png`) [ölçüldü].
- İnce parça iki küptür: boyun 2, bacak 2; ayak bileği bloğu 4 küp (`02-vucut.png`) [yorum].
- Göz/yüz eni ölçülmedi: karakterin gözü saçın altında yok (`02-vucut.png`), Touryst'te gözlük takılı (`01-yuz.jpg`) [yorum].
- El/yüz oranı ölçülmedi: karakterin elleri cepte (`02-vucut.png`), kayıkçının eli kürekle kapalı (`01-yuz.jpg`) [yorum].

## Form
- Köşelilik 1.00: eğik yüzey ve kırık köşe yoktur; yuvarlak ceket bile basamakla döner (`02-vucut.png`) [yorum].
- Ayrıntı 0.45: karakterde az ve büyük küp, mekânda çok küçük küp vardır. `04-mekan.jpg`'de yaprak, korkuluk ve yıkıntı tek tek küple yapılmıştır [yorum].
- Yuvarlak basamak uçta sıklaşır: ceketin yanında önce 1'er, sonra 2-4 küplük adımlar görülür (`02-vucut.png` x187-x250) [yorum].
- Izgara dünyaya değil nesneye aittir: araç, uçak ve kalas kendi küpleriyle birlikte döner (`kit/jip.jpg`, `03-nesne.png`) [yorum].
- Aynı sahnede küp boyu değişebilir: kayıkçının saçı iri bloktur, gömlek deseni daha küçük karelidir (`01-yuz.jpg`) [yorum].
- İnce şey tek küp kalınlığındadır: pervane, portbagaj çubuğu (`03-nesne.png`, `kit/jip.jpg`) [yorum].
- Yüz iki üç renk bloğuyla anlatılır: çıkıntılı ağız bloğu ve üstündeki tek küp siyah, başka çizgi yok (`02-vucut.png` x305 y170) [yorum].

## Gölge ve ışık
- Biçim basit, ışık gerçekçidir: gölge kesintisiz geçişlidir (golge_ton 0), köşelerde kendiliğinden koyulaşır (`02-vucut.png`) [yorum].
- Yüz ışıkta **#D1CBC4** (x343 y175), ağız bloğunun gölgesinde **#856540** (x276 y172); gölge gri değil, fonun sarı kahvesine kayar (`02-vucut.png`) [ölçüldü].
- Saçta üç basamak okunur: ön yüz **#D15E57**, ışık almayan yüz **#822017**, içeri giren küp **#441908** (`02-vucut.png` x348 y105, x229 y112, x276 y137) [ölçüldü].
- Ceket **#A35B1B**, kolla gövde arasındaki oyuk **#270F05** (`02-vucut.png` x340 y340 ve x240 y347) [ölçüldü].
- Güneşli oyun sahnesinde fark daha serttir: gömleğin yan yüzü **#F87E52**, ön yüzü **#B22119**; saçın yanı **#CFA66E**, önü **#473020** (`01-yuz.jpg`) [ölçüldü].
- Kayığın yanı **#E9BF5D**, burnu **#12120A**: iki komşu yüz arasında neredeyse bütün parlaklık aralığı vardır (`01-yuz.jpg` x334 y320 ve x582 y381) [ölçüldü].
- Gölge yumuşaklığı 0.40: küpe değdiği yerde keskin, uzaklaştıkça yumuşaktır (`02-vucut.png` boyun) [yorum].
- Kenar ışığı 0.10: ayrı bir kenar ışığı yoktur; parlak kenar, güneşe dönük ince üst yüzdür (`01-yuz.jpg` saç tepesi) [yorum].
- Küçük lamba zemini aydınlatır: zemin **#7FAC8D**, ışık havuzu **#BDDFB6**, uçağın gölgesi **#4F7857** (`03-nesne.png`) [ölçüldü].

## Çizgi
- Kontur yok; küpler arasına ızgara çizgisi de çizilmez (`02-vucut.png` pantolon tek düz alandır) [yorum].
- Çizgi gibi görünen koyu iz, bir küplük basamağın gölgesidir (`02-vucut.png` saç ve ceket kenarı) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **40.0/100**, parlaklık **63.6/100**, kontrast (V p95 eksi p5) **66.3/100** [ölçüldü].
- Kodla ayrılan ana renkler: #C9A881 (%28.6), #81AD8F (%23.4), #CAD1C3 (%9.0), #0467AA (%8.8), #5F6E5C (%8.0), #443925 (%7.8) [ölçüldü].
- Karakterde her parça tek palet rengidir: saç #D15E57, ceket #A35B1B, pantolon **#9CC0D1** ve **#659BBA**, çorap **#655D90**, bilek **#A498BA**, ayakkabı **#A6231D**, fon **#C9A881** (`02-vucut.png`) [ölçüldü].
- Renk geçişi boyanmaz, iki düz renk küp sınırında kesilir: #9CC0D1 → #659BBA (`02-vucut.png` y497) [ölçüldü].
- Touryst doygundur: deniz **#0466AD**, denizdeki gölge **#000330**, gözlük camı **#319FD4** (`01-yuz.jpg`) [ölçüldü].
- Teardown soluk ve sıcaktır: duvar **#9F8167**, parke **#B09276**, vinç **#A46B27**, konteyner **#682C21**, gökyüzü **#BDC9BD** (`04-mekan.jpg`) [ölçüldü].
- Uçakta gövde **#567549** ve zemin birbirine yakındır; uçağı yanan kokpit **#4BD8EE** ile krem rozet **#A79E8A** ayırır (`03-nesne.png`) [ölçüldü].

## Yüzey
- Doku 0.15: küpün içinde desen yoktur, bir küp tek renktir (`02-vucut.png`, `03-nesne.png`) [yorum].
- Eskime de küple yapılır: kanatta dağınık 1-2 küplük koyu ve açık lekeler vardır (`03-nesne.png`) [yorum].
- Çimen ve parke, komşu küplerin iki üç yakın tona dağıtılmasıyla dokulu görünür (`04-mekan.jpg` sağ alt) [yorum].
- Yüzey mattır; cam ve su dışında yansıma aranmaz (`04-mekan.jpg` villa camı, `kit/ada.jpg` deniz) [yorum].
- Uzak plan bulanıktır; sahne masa üstü maketi gibi görünür (`kit/ada.jpg` kulübeler) [yorum].

## 2B'de kodla yapmak için
1. Önce küp boyunu tam sayı seç (12 piksel iyi bir başlangıç), figürü 63 küp boy, 11 küp baş olarak ızgaraya yerleştir [ölçüldü].
2. Her hücreye renk yanında bir derinlik sayısı da yaz (öne kaç küp çıkıyor); gölgeyi bu sayıdan üret [yorum].
3. Hücreyi kenar yumuşatma olmadan doldur (`shape-rendering="crispEdges"`, PIL'de `rectangle`); ızgara çizgisi çizme [yorum].
4. Işık sağ üstten: sağ ya da üst komşusu daha öndeyse hücrenin o köşesine üçgen gölge at, komşu 2 küp öndeyse hücreyi tümden koyult. Saç için #D15E57, #822017, #441908 [ölçüldü].
5. Açık renkte gölgeyi griye değil fonun rengine kaydır: #D1CBC4 → #856540 [ölçüldü].
6. Yuvarlak formu elips denklemiyle tara, dolu hücreleri al, sonra tek kalan sivri küpü elle sil [yorum].
7. İzometrik çizimde her küpe üç ton ver: üst en açık, güneşe bakan yan taban renk, öbür yan koyu. Örnek çift #F87E52 ve #B22119 [ölçüldü].
8. Paleti 8-12 renkte tut; bir parçaya ikinci tonu yalnız eskime ya da kumaş geçişi için ekle [yorum].

## Blender'da 3B yapmak için
1. Izgarayı metreyle sabitle: 1.8 m karakter 63 küp ise bir küp 0.0286 m olur. Nesnenin merkezini küp köşesine koy, ölçeği uygula (`Apply Scale`); aynı sahnede en çok iki küp boyu kullan [yorum].
2. Küpleri tek tek nesne yapma. Python'da `(x,y,z) → renk` sözlüğü kur, yalnız komşusu boş olan yüzleri `from_pydata` ile ekle. Denemede 3188 küplük karakter 19128 yerine 2608 yüz tuttu [ölçüldü].
3. Yuvarlak parçayı elips denklemiyle doldur, bacağı 2 küp, boynu 2 küp kalın bırak. Hazır modelden geçiyorsan `Remesh` değiştiricisinin `Blocks` kipi hızlı taslak verir, küpleri tam eşit olmaz (denenmedi) [yorum].
4. Oyuna çıkarken aynı düzlemdeki aynı renkli yüzleri birleştir: her renge ayrı malzeme ver, `bmesh.ops.dissolve_limit` açı 0.01, `delimit={'MATERIAL'}`. Denemede 5216 üçgen 1570'e indi [ölçüldü].
5. Köşe kırma (`Bevel`) 0, düz gölge `shade_flat()`. Yakın çekim ya da oyuncak görünümü istersen küp boyunun %4'ü, `Segments` 1; üçgen sayısını katlar, oyun modeline koyma (denenmedi) [yorum].
6. Malzeme tek `Principled BSDF`: `Roughness` 1.0, `Specular IOR Level` 0. Renk `Color Attribute`'tan ya da küçük palet dokusundan gelsin; dokuda `Interpolation` `Closest`, Unity'de `Filter Mode` `Point`, sıkıştırma kapalı (doku yolu denenmedi) [yorum].
7. Işık: tek `Sun`, açı 10° (yumuşak kenar bundan gelir), güç 4.2, sağ üst önden 55° eğik. Dünya rengi doğrusal (0.37, 0.22, 0.09), güç 1; bu renk #D1CBC4 / #856540 oranından hesaplandı. Cycles 64 örnekle denendi: ışıkta kalan ten, ceket ve pantolon hedef renge 3 birim içinde, tendeki gölge biraz koyu (kanal başına en çok 22) çıktı [ölçüldü].
8. `View Transform`'u `Standard` yap. Oyun motorunda köşe koyulaşması için ortam gölgesi (SSAO) aç ya da köşe rengine pişir; bu koyulaşma olmadan basamaklar okunmaz (motorda denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Tek ve sabit küp boyu; her ölçü küpün tam katı (`02-vucut.png`: 63 küp boy, 11 küp baş) [ölçüldü].
2. Küp başına tek düz renk, küçük palet, filtresiz sınır [kaynakta yazıyor].
3. Sade küpün üstünde gerçekçi, köşede koyulaşan ışık: #D15E57 → #441908 [ölçüldü].

## Bozan 3 hata
1. Küpleri parça parça farklı ölçeklemek: ızgara kırılır, model oyuncak blok yığınına döner [yorum].
2. Her küpün çevresine çizgi ya da belirgin köşe kırma koymak: göz biçimi değil ızgarayı görür [yorum].
3. Dokuyu bilineer filtreyle bırakmak ya da yüzeyi `Shade Smooth` yapmak: küp sınırı bulanır [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: başın yan yüzü açıkken ön yüzünün koyu kalmasına, saçın arkaya basamakla inmesine bak [yorum].
- `02-vucut.png`: saçtaki üçgen gölgelere, iki küp kalınlığındaki bacağa ve ceketin basamaklı yanına bak [yorum].
- `03-nesne.png`: üç açıdan aynı uçağın ızgarasının uçakla birlikte dönmesine, kanattaki tek küplük lekelere bak [yorum].
- `04-mekan.jpg`: sağ alttaki çimende ton dağılımına, duvardaki kırığın küp küp eksilmesine bak [yorum].
- `gorunus/yan.png`: kolun gövdeden kaç küp öne çıktığına, başın yandan da blok kaldığına bak [yorum].
- `kit/ada.jpg`: yakındaki kayığın net, kulübelerin bulanık olmasına bak [yorum].
- `kit/jip.jpg`: tekerin köşeli basamaklarına ve tek küp kalınlığındaki portbagaja bak [yorum].

## Eksik ya da emin olunmayan
- `01-yuz.jpg` zayıftır: baş, 800 piksellik kesitte yaklaşık 160 piksel kalır ve gözlüklüdür. Yakın plan bir voxel yüz bulunamadı.
- Filtresiz piksel doku kolu (A Short Hike) örneklenmedi; Crossy Road da yok. Karttaki doku adımları genel bilgidir.
- `gorunus/arka.jpg` tam arka değil, sola hafif dönüktür; ışığı ve fonu farklıdır, figür öteki iki görünüşten daha büyüktür (924 piksele karşı 752).
- `03-nesne.png` eserinin yapımcısı ve yılı bilinmiyor; itch.io'da maxparata'nın "Voxel Plane" paketi olabilir, doğrulanmadı. Bu yüzden adres sitenin ana sayfasıdır.
- `02-vucut.png` karakterini Prasoon Dhapola, Joe Sparrow'un 2B çiziminden voxel'e çevirmiştir; oranlar çizimden gelir, tarzın genel ölçüsü değildir. Crossy Road ve Touryst gibi oyunlarda baş boya göre daha büyüktür.
- Blender denemesi basit bir karakterdir; oyun motoruna aktarma ve ortam gölgesi denenmedi.
