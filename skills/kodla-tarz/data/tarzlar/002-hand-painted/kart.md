# 002 - Hand-Painted (El Boyaması 3D)
- Aile: Stilize 3B Oyun ve Karakter Estetiği [yorum]
- Tek cümlede tarz: Işık, gölge, aşınma ve malzeme ayrımının gerçek zamanlı gölgelendirici yerine doğrudan 2B renk dokusuna (diffuse/albedo) fırçayla boyandığı düşük-orta poligonlu 3B oyun tarzı [yorum].
- En yakın benzeri ve ondan farkı: 3 (Stylized PBR) ile abartılı 3B silüetleri paylaşır; ancak Stylized PBR pürüzlülük (roughness), metaliklik (metallic) ve normal haritasıyla (normal map) motor ışığına yaslanırken, Hand-Painted tüm hacmi ve kenar parlamasını doğrudan diffuse haritasına boyar ve çoğunlukla ışıksız (unlit) ya da tek yönlü yumuşak ışıkla çalışır [yorum].

## Oran
- Kafa/boy oranı `02-vucut.png` (Elementalist Lux, baştan ayağa ayakta) üzerinde **6.6 baş** ölçüldü: taç hariç saç tepesi `y205`, çene `y482` (baş 277 px), ön ayak ucu `y2040` (tam boy 1835 px; `1835 / 277 = 6.6`) [ölçüldü]. *World of Warcraft* ağır savaşçı arketiplerinde (örn. `gorunus/on.jpg` Skovald) gövde daha kısa ve kalın kurulur, ancak miğfer saç tepesini kapattığı için sayısal boy ölçülmedi [yorum].
- Göz genişliği yüz genişliğine oranı `02-vucut.png` (Lux, `y380` hizasında yüz eni 135 px) üzerinde kirpik çizgisi dahil sol gözde **0.27** (`37 / 135`), sağ gözde **0.36** (`49 / 135`), iki göz ortalaması **0.32** ölçüldü [ölçüldü].
- El/yüz oranı bu setteki figürlerden doğrudan ölçülemedi (`02-vucut.png` Lux'un eli asayı yumrukla kavrıyor, `gorunus/on.jpg` Skovald'ın yüzü miğferle kısmen kapalı); `AYARLAR.csv` içinde boş bırakıldı. Stilize el boyaması oyunlarda eller uzaktan okunabilirlik için genellikle normalin üzerinde tutulur [yorum].
- Omuzlar, omuzluklar, çizmeler ve silah uçları silüeti büyütmek için gerçek anatominin dışına taşırılarak abartılır (`02-vucut.png`, `gorunus/on.jpg`) [yorum].

## Form
- Köşelilik dengeli karışıktır (0.45): yumuşak eğrisel ten ve kumaş kütleleri, geniş pahlı (beveled) metal, taş ve ahşap kenarlarla birleşir [yorum].
- Silüet büyük, kesintisiz kütlelerle kurulur; omuzluklar, çizmeler, saç tutamları ve silah bıçakları kalın bloklar hâlinde okunur (`02-vucut.png`, `03-nesne.jpg`, `gorunus/on.jpg`) [yorum].
- Büyük-orta-küçük form dengesi yaklaşık %60 ana kütle, %30 orta parça (kemer tokası, çatı kiremiti, ahşap kiriş), %10 küçük ayrıntı (çentik, perçin, deri sarımı) şeklindedir (`03-nesne.jpg`, `04-mekan.jpg`) [yorum].
- Yüksek frekanslı gözenek, mikro kumaş örgüsü ya da ince tel gürültüsü bulunmaz; küçük ayrıntılar geometri yerine fırçayla boyanır (`03-nesne.jpg`, `04-mekan.jpg`) [yorum].

## Gölge ve ışık
- Gölge basamağı yoktur (0, kesintisiz geçiş); hacim yumuşak fırça geçişleriyle (yumuşaklık ~0.75) doğrudan 2B doku üzerine boyanır [yorum].
- Nötr ışıkta boyanmış ten gölgesi `02-vucut.png` (Lux uyluk gölgesi, `x715 y1220`) üzerinde sıcak kahve-şeftali tonu **`#D2A388`** (etek altı daha derin ten gölgesi `x780 y1215` **`#BD8F73`**, aydınlık ten `x815 y1320` **`#E2B697`**) ölçüldü [ölçüldü]. `01-yuz.jpg` karesinde mor ortam ışığı teni boyadığı için Alleria çene gölgesi **`#784B77`** değerine kayar [ölçüldü].
- Üstten alta doğru sabit değer gradyanı (top-down gradient) bulunur: baş, omuzlar ve üst kiremitler aydınlık; ayaklar, alt etek ve su hizası koyudur (`02-vucut.png`, `04-mekan.jpg`, `gorunus/on.jpg`) [yorum].
- Metal ve taş kenarlarına 2–4 piksel genişliğinde açık renkli fırça parlaması (painted edge highlight) çekilir (`03-nesne.jpg`, `gorunus/on.jpg`); ortam perdelemesi (ambient occlusion) eklem ve deri kıvrımlarına koyu tonda fırçayla gömülür [yorum].

## Çizgi
- 2B mürekkep konturu (outline) yoktur (0) [ölçüldü].
- Parçalar arası ayrım dış kontur yerine boyanmış iç yarık gölgeleri (crevice shadow) ve kenar parlamalarıyla (edge highlight) sağlanır (`03-nesne.jpg` metal çentikleri, `04-mekan.jpg` ahşap kiriş birleşimleri) [yorum].

## Renk
- 4 ana görselden eşit ağırlıkla ve `02-vucut.png` saydam zemini hariç tutularak kodla ölçülen 7 ana renk (HEX): `#7F7F82` (%8.2 nötr taş/çelik ve `03-nesne.jpg` stüdyo grisi), `#56267B` (%8.0 mor ortam ışığı — `01-yuz.jpg`), `#39303E` (%7.4 koyu gölge mor-grisi), `#CFD3C9` (%6.5 açık taş/kumaş), `#CC9A67` (%4.3 sıcak ahşap/altın/ten), `#394F52` (%4.2 kanal suyu yeşili), `#586A8E` (%4.2 gökyüzü/kiremit mavisi) [ölçüldü].
- 4 görselin eşit ağırlıklı HSV ortalamaları (`02-vucut.png` saydam zemini hariç): doygunluk **34.0/100**, parlaklık **55.4/100**, kontrast (V p95 eksi V p5) **78.0/100** [ölçüldü].
- Renk dağılımı düşük-orta doygunluklu yapı malzemeleri (taş, demir, ahşap) üzerinde sınırlı odak vurgularına (mavi mücevher, yeşil rün, mavi kiremit) dayanır (`03-nesne.jpg`, `04-mekan.jpg`, `gorunus/on.jpg`) [yorum].

## Yüzey
- Yüzeyde belirgin ama kontrollü fırça izi (doku 0.65) görülür; boyama geçişleri mat ve yarı-opak akrilik/yağlı boya hissi verir (`03-nesne.jpg`, `04-mekan.jpg`) [yorum].
- Metaller pürüzsüz ayna yansıması vermez; koyu gri gövde üzerine çapraz açık gri fırça darbeleri ve kenar çentikleri boyanır (`03-nesne.jpg`) [yorum].
- Ahşap ve taş yüzeylerde her plaka veya taş bloğu ayrı renk değeriyle tonlanır, derz aralarına koyu kahve/gri gölge çizilir (`04-mekan.jpg`) [yorum].

## 2B'de kodla yapmak için
1. Çizimi dış kontursuz (`stroke=0`) kapalı poligon/Bezier kütleleriyle kur; omuz, kafa, göz (~0.32 yüz eni) ve silah uçlarını referans oranlara göre iri tut [ölçüldü].
2. Tüm figür veya nesne üzerine dikey üstten-alta (top-to-bottom) çarpım (multiply) gradyanı uygula; alt %25'i parlaklıkta %20–30 düşür [yorum].
3. Her malzeme bloğuna taban rengini (base fill) doldur, ardından ışığa bakan üst düzlemlere sıcak/açık (`#E2B697`), alt düzlemlere sıcak-koyu ya da ortam tonuna kaymış (`#D2A388` / `#BD8F73`) yumuşak gradyan katmanları bindir [ölçüldü].
4. Parça birleşim yerlerine (kemer altı, zırh arası, kiriş köşesi) düşük opaklıklı (%35–55) koyu renkli iç gölge (ambient occlusion) şeritleri çiz [yorum].
5. Sert malzeme (metal, taş, ahşap) dış kenarlarına 2–4 px genişliğinde, taban renginden %25–35 daha parlak kenar parlaması (edge highlight) ve üçgen çentik lekeleri ekle [yorum].
6. Yüzeyin tamamına düşük kontrastlı (%5–10 opaklık) yönlü fırça darbesi katmanı (directional brush stroke overlay) uygula; yüksek frekanslı piksel gürültüsü ekleme [yorum].

## Blender'da 3B yapmak için
1. Düşük-orta poligon bütçesiyle (karakter 5k–18k üçgen, nesne 1k–4k üçgen) kalın pahlı (`bevel width 0.02–0.05`) ve okunaklı silüetli ana geometriyi modelle; ince çıkıntıları tek kütlede birleştir [yorum].
2. UV açılımını (UV unwrap) yüz, silah ucu ve göğüs gibi odak alanlarına daha yüksek piksel yoğunluğu (texel density) verecek şekilde yerleştir [yorum].
3. High-poly heykelden veya geometriden `Ambient Occlusion`, `Curvature (Pointiness)` ve `Object Z (Position)` haritalarını 2048x2048 dokuya pişir (bake) [yorum].
4. Shader veya Texture Paint aşamasında taban rengi oluştur: `AO` haritasını `Multiply` (koyu sıcak kahve/mor tonla), `Object Z` gradyanını alttan koyulaştıracak şekilde, `Curvature` haritasını `Screen/Add` ile kenar parlaması olarak tek `Diffuse` haritasında birleştir [yorum].
5. Fırça izi, ahşap damarı, metal çizikleri ve ten gölgesi kaydırmasını (`#E2B697` -> `#D2A388` -> `#BD8F73`) doğrudan `Texture Paint` modunda elle boya; mikro normal/roughness gürültüsü kullanma [ölçüldü].
6. Materyali `Emission` (%60–85) ile mat `Principled BSDF` (`Roughness` 0.75–0.90, `Specular IOR Level` 0.15–0.25, `Metallic` 0.0) karışımı kur; böylece ışık ağırlıklı olarak boyanmış dokudan gelir [yorum].
7. Sahneye tek bir yumuşak sıcak ana güneş ışığı (`Sun`, açı 8°–15°) ve hafif ortam (World) ışığı ekle; kontur (`Line Art` / `Solidify`) EKLEME [yorum].

## Olmazsa olmaz 3 özellik
1. Işık, gölge, ortam perdelemesi (AO) ve malzeme aşınmasının motor shader'ı yerine doğrudan 2B renk dokusuna (diffuse) fırçayla boyanması [yorum].
2. Üstten alta doğru değer gradyanı ve ten/yüzey gölgelerinde saf siyah yerine sıcak veya ortam tonuna kayan renk geçişi (`#D2A388`, `#BD8F73`) kullanılması [ölçüldü].
3. Dış kontur olmadan kalın pahlı (beveled) silüetler ve boyanmış parlak kenar çizgileriyle (edge highlight) okunabilirlik sağlanması [yorum].

## Bozan 3 hata
1. Yüksek metalik/ayna parlaklık (`Metallic > 0.5`, `Roughness < 0.3`) ve keskin gerçek zamanlı PBR normal/gözenek haritası ekleyerek boyama hissini bozmak [yorum].
2. Gölgeleri yalnızca siyaha (`#000000`) indirgeyip renk kaydırmasını (hue shifting) ve üst-alt değer gradyanını ihmal etmek [yorum].
3. Siyah 2B çizgi konturu (outline) eklemek veya ince, dağınık, yüksek poligonlu gerçekçi ayrıntılarla ana silüeti parçalamak [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: Alleria'nın saç tutamlarındaki görünür fırça darbelerine ve gözeneksiz ten geçişine bak; ancak bu karede mor ortam ışığı ten rengini boyadığı için nötr ten referansı olarak `02-vucut.png` kullanılmalıdır [ölçüldü].
- `02-vucut.png`: Elementalist Lux'un saydam zemin üzerindeki kontursuz silüetine, 6.6 baş oranına, 0.27–0.36 göz/yüz oranına, uyluk üzerindeki sıcak ten gölgesine (`#D2A388`) ve üstten alta koyulaşan etek/çizme gradyanına bak [ölçüldü].
- `03-nesne.jpg`: Baltanın çelik yüzeyindeki gerçek yansıma yerine fırçayla boyanmış gri-beyaz kesik kenar parlamalarına, çentiklere ve deri sargı arasındaki koyu boyalı oyuklara bak [yorum].
- `04-mekan.jpg`: Stormwind kanallarındaki her taşın ve ahşap kalasın ayrı tonda boyanmasına, mavi kiremitlerdeki fırça dokusuna ve iskele direklerinin su hizasına doğru koyulaşmasına bak [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: yan görünüş.** Resmî Blizzard Skovald sunum sayfasındaki (`gorunus/sayfa.jpg`) yan açı, göğüs ve her iki boynuz göründüğü için gerçek 90° profil değil yarım dönük açıdır; dosya `gorunus/yarim-yan.jpg` adıyla saklandı ve gerçek yan görünüş eksik bırakıldı [ölçüldü].
- **`01-yuz.jpg` ışık ve kadraj notu:** Açık erişimli, kolaj/logo içermeyen nötr ışıklı yakın plan bir 3B el boyaması yüz bulunamadığı için Alleria karesi korundu; ancak mor ortam ışığı teni boyamakta ve yüz 16:9 karenin küçük bir bölümünü kaplamaktadır [yorum].
- `03-nesne.jpg` resmî Blizzard sunumu düz gri stüdyo zemininde (`#85827F`, dört köşe düz renk) yayınlanmıştır; bu zemin `002` renk ölçümündeki `#7F7F82` payını bir miktar artırmaktadır [ölçüldü].
- Listedeki *Torchlight II* örneklerinin Steam ekran görüntüleri yoğun arayüz (HUD) içerdiği için ana 4 görselde kullanılmamış, temiz *World of Warcraft* ve *League of Legends* görselleri seçilmiştir [yorum].
