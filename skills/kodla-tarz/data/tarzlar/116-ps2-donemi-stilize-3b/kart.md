# 116 - PS2 Dönemi Stilize 3B (PS2-Era Stylized 3D)
- Aile: Stilize 3B Oyun ve Karakter Estetiği [yorum]
- Tek cümlede tarz: Az poligonlu ve çarpık oranlı model, elle boyanmış düşük çözünürlüklü doku ve uzaktan tanınan güçlü siluet [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 2 (Hand-Painted) aynı boyama mantığını daha çok poligon ve net dokuyla yapar; 116'da poligon köşesi siluette görünür, doku yakında bulanıktır. 1 (Low-Poly) düz renkli yüz kullanır, 116 her yüzü dokuyla kaplar [yorum].

## Oran
- Raz ayakta yaklaşık **2.9 baş** (`kit/psychonauts-raz-kare.jpg`, başlık tepesi y865, çene y1223, ayak y1897; 1032/358). Saç tepesi başlığın altında olduğu için değer kabadır [ölçüldü].
- Jak 3 heykeli **4.4 baş** (`gorunus/yarim-yan.jpg`, saç tepesi y94, çene y336, ayak y1153; 1059/242). Bu bir heykeldir, oyun modeli değildir [ölçüldü].
- İkisinin ortalaması **3.6**; tek bir doğru yoktur, 3-4.5 arasında karaktere göre seçilir [ölçüldü].
- Raz'ın başı omzundan **2.0** kat geniştir (436/220, `kit/psychonauts-raz-kare.jpg` baş y930, omuz y1240) [ölçüldü].
- Göz/yüz eni `01-yuz.jpg` (Raz): 123/348 = 0.35 ve 79/348 = 0.23, ortalama **0.29**; baş yarım dönük olduğu için uzak göz küçük çıkar [ölçüldü].
- Abartı tek yöne değildir, karışıktır: Jak'ta kulak baş kadar uzun, el ve ayak iri, bel incedir (`02-vucut.jpg`); Raz'da kol ve bacak çubuk gibidir (`kit/psychonauts-raz-kare.jpg`) [yorum].
- Jak'ın oyun içi boyu ölçülmedi: `02-vucut.jpg` içinde dizleri kırık ve öne eğiktir [yorum].

## Form
- Köşelilik 0.60: iç yüzey yumuşak gölgelenir ama siluet kırık düz çizgilerden oluşur (`02-vucut.jpg` pantolon paçası, `03-nesne.jpg` kova ağzı) [yorum].
- Ayrıntı 0.45: geometri yalnız büyük parçayı kurar; perçin, tahta arası, dikiş ve kiremit dokuya çizilidir (`03-nesne.jpg`, `04-mekan.jpg`) [yorum].
- Saç tek kütledir, uçları birkaç üçgenle biter; tel çizgisi dokudadır (`02-vucut.jpg`) [yorum].
- Yaprak ve ot, saydam dokulu düz levhadır; kenarı tırtıklı görünür (`02-vucut.jpg` arka plan, `04-mekan.jpg`) [yorum].
- Binalar da çarpıktır: çatı mantar gibi geniş, gövde bodur, direk eğridir (`04-mekan.jpg`) [yorum].

## Gölge ve ışık
- Sayılabilir basamak yoktur, köşeden köşeye yumuşak geçer (golge_ton 0); yumuşaklık 0.75 (`02-vucut.jpg` kol) [yorum].
- Işıktaki ten **#9C5A36** (`02-vucut.jpg` x960 y810), gölgedeki ten **#2B1710** (x430 y850) [ölçüldü].
- Tende gölge yalnız kararır: renk açısı 21°'den 16°'ya az oynar, doygunluk 65 ve 63'te kalır, parlaklık 61'den 17'ye iner [ölçüldü].
- Mekânda gölge mora kayar: aydınlık kaya **#94583C** (`04-mekan.jpg` x2450 y880), gölgedeki kaya **#3B222F** (x2300 y1000) [ölçüldü].
- Kumaşta geçiş serttir: pantolon ışıkta **#AB9677** (`02-vucut.jpg` x420 y1290), kasıkta **#2E2D30** (x640 y1130) [ölçüldü].
- Kenar ışığı 0.30: Jak'ın kol kenarında dar ve sıcak bir ışık vardır, yüzünde yoktur (`02-vucut.jpg`) [yorum].

## Çizgi
- Çizilmiş dış kontur yoktur [yorum].
- Koyu çizgi dokunun içindedir: fıçı tahtalarının arası **#150D05** (`03-nesne.jpg` x185 y400) [ölçüldü].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **60.4/100**, parlaklık **31.5/100**, kontrast (V p95 eksi p5) **98.8/100** [ölçüldü].
- Kodla ayrılan ana renkler: #2D2018 (%28.0), #100903 (%21.1), #4B4809 (%13.1), #011C22 (%10.3), #3F3841 (%9.4), #3F8EFF (%6.6), #956E32 (%5.2) [ölçüldü].
- Ortalama koyudur çünkü `01-yuz.jpg` gece, `03-nesne.jpg` loş iç mekândır. Gündüz sahnelerinde parlaklık 45-46'dır (`02-vucut.jpg` 45.9, `04-mekan.jpg` 45.4) [ölçüldü].
- Doygun gök ile toprak rengi karşılıklı durur: gök **#4391FE** (`02-vucut.jpg` x800 y200) ve **#888FF2** (`04-mekan.jpg` x2200 y250), çim **#476A04** (x3000 y2050), çatı **#5E1B1A** (x1700 y950) [ölçüldü].
- Karakter az ve ayrık renkle tanınır: Jak'ta sarı saç **#EAAF09** (`02-vucut.jpg` x470 y200), mavi giysi **#084383** (x700 y1080) [ölçüldü].

## Yüzey
- Doku 0.65: tahta damarı, kaya katmanı ve deri lekesi elle boyanmıştır; yakında bulanık, uzakta nettir (`03-nesne.jpg`) [yorum].
- Metal yansıma yapmaz, parlaklığı boyanır: fıçı çemberi üstte **#3D3C5E** (`03-nesne.jpg` x300 y240), altta **#292530** (x300 y640) [ölçüldü].
- Işık ve AO dokuya ya da köşe rengine (vertex color) işlenmiş görünür; perçinlerin parlak ve koyu yanı dokuya çizilidir [yorum].
- Zemin dokusu tekrar eder; tekrar, üstüne konan ot ve taşla saklanır (`04-mekan.jpg`) [yorum].

## 2B'de kodla yapmak için
1. Önce siluet: tek abartılı parça seç (kulak, baş, saç), 3-4.5 baş boyunda kur [yorum].
2. Dış hattı eğri değil kısa düz parçalarla çiz; yuvarlak ağızları 8-12 kenarla bitir [yorum].
3. Her yüzeye düşük çözünürlükte boyanmış doku koy ve yumuşatarak büyüt, yakında hafif bulanık kalsın [yorum].
4. Perçin, dikiş ve tahta arasını form olarak değil koyu ve açık boya olarak ekle; ara çizgi #150D05 [ölçüldü].
5. Ten gölgesinde rengi koru, parlaklığı indir: #9C5A36'dan #2B1710'a [ölçüldü].
6. Kaya ve bina gölgesini mora çek: #94583C'den #3B222F'ye [ölçüldü].
7. Doygun mavi gök önüne toprak renkli sahneyi koy [yorum].

## Blender'da 3B yapmak için
1. Karakteri 2000-4000 üçgen, eşyayı 100-300 üçgenle kur (dönem için genel bir başlangıç aralığı, ölçülmedi) [yorum].
2. Üçgeni siluete harca; silindirleri 8-12 kenarlı bırak, `Subdivision Surface` kullanma [yorum].
3. Yüzeyi `Shade Smooth` yap: iç yumuşak, siluet kırık kalır [yorum].
4. Dokuyu 128-256 piksel boya; ışığı, AO'yu ve perçini dokuya işle (denenmemiş) [yorum].
5. Doku filtresini `Linear` bırak; `Closest` pikselli PS1 görünümüne kayar [yorum].
6. `Principled BSDF` yerine doku x köşe rengi x basit `Diffuse`; Specular 0, normal haritası yok [yorum].
7. Yaprak ve otu saydam dokulu düz levha yap, kesme sınırını sert tut (`Alpha Clip` görünümü) [yorum].
8. Tek yönlü ışık ve sahne rengi ver, gölgeyi köşe rengiyle mora çek [yorum].

## Olmazsa olmaz 3 özellik
1. Çarpık oran ve uzaktan tanınan siluet (Raz'da baş omzun 2.0 katı) [ölçüldü].
2. Kırık siluet ile yumuşak iç gölge birlikte görünür [yorum].
3. Ayrıntı ve ışık geometride değil, düşük çözünürlüklü elle boyanmış dokudadır [yorum].

## Bozan 3 hata
1. Normal haritası ve parlak PBR metal eklemek: 3 numaraya kayar [yorum].
2. Pikselli, titreyen dokular kullanmak: PS1 dönemine kayar [yorum].
3. Silueti tamamen yuvarlatmak ya da yüzleri düz renkli bırakmak: birinde modern mobil oyuna, öbüründe 1 numaraya kayar [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: köşeli çene ve başlık hattına, kaşın ve göz kapağının az sayıda yüzle kurulmasına bak; gece ışığı teni sarı-kahveye boyar [yorum].
- `02-vucut.jpg`: kulak, el ve ayak abartısına, paça ve saç ucundaki düz kenarlara bak [yorum].
- `03-nesne.jpg`: fıçının köşeli ağzına, boyanmış tahta arasına ve boyanmış perçine bak; tarzın en öğretici karesidir [yorum].
- `04-mekan.jpg`: çarpık çatıya, levha yapraklara ve mor gölgeli kayalara bak [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: yan görünüş.** Heykelin iki yan fotoğrafı da tam 90 derece değildir: `gorunus/yarim-yan.jpg` arkaya (göz kararı 105 derece), `gorunus/yarim-yan-2.jpg` öne (göz kararı 65 derece) dönüktür.
- Ön ve arka görünüş oyun modeli değil, Gaming Heads'in Jak 3 heykelidir. Orana ve siluete bakılır; yüzeyi ve poligonu 116'yı temsil etmez. Ön görünüşte çene atkının altındadır.
- Görüntüler oyunların yeni sürümlerinden 3840x2160 alınmıştır (`01-yuz.jpg` hariç); PS2'nin gerçek çözünürlüğünde kenarlar daha tırtıklı, doku daha belirsizdir [yorum].
- `01-yuz.jpg` ışığı nötr değildir: gece sahnesidir, ten rengi buradan alınmadı.
- `03-nesne.jpg`, `kit/jak-samos-kare.jpg` ekranından kesittir; fıçılar sahne içindedir, arka planı temizlenmedi.
- Sly Cooper örneklenmedi. Heykelin yılı doğrulanmadı. Üçgen sayısı ve doku boyu başlangıç önerisidir, kaynaktan alınmadı [yorum].
