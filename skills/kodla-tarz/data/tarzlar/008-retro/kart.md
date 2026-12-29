# 8 - Retro / PS1–N64 Estetiği (Retro PS1-N64 Aesthetic)
- Aile: Piksel Voxel ve Düşük Çözünürlüklü Retro [yorum]
- Tek cümlede tarz: köşeli az poligon, titreyen köşe noktası, eğrilen kaplama ve filtresiz pikselli doku ile 1990'lar konsol sınırının bilerek taklidi [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 1 (Low-Poly) aynı az poligonu temiz, dokusuz ve tam çözünürlükte gösterir; 8'de poligonun üstünde iri doku pikseli vardır ve bütün kare küçük çözünürlükten büyütülmüştür, siluet basamak basamak kırılır [yorum].

Üç kol var: **PS1 fantezi** (`01-yuz.jpg`, `kit/*.jpg`; sık doku, nokta serpme), **PS1 sabit kamera** (`03-nesne.jpg`, `04-mekan.jpg`; en iri piksel, sert ışık havuzu) ve **N64** (`02-vucut.jpg`; yumuşak iri doku, düz gölgeli gövde, tarama satırı) [yorum].

## Oran
- Boy kaç baş ölçülmedi: `01-yuz.jpg` figürü diz altından kesik, `02-vucut.jpg` figürünün başında boynuz ve saç birleşik, saç tepesi seçilmiyor [yorum].
- `02-vucut.jpg` figürü boynuz ucundan tabana **119 tarama satırı** tutar (y284-y641, satır 3.0 px). Karakter bu kadar az satırla okunmak zorundadır [ölçüldü].
- `01-yuz.jpg` kafası tepeden yakaya **106 blok** yüksektir (y59-y270, blok 2 px) [ölçüldü].
- `02-vucut.jpg`: baş gövdeden geniştir, bacak iki kalın boru, ayak yuvarlatılmış takozdur [yorum].
- `01-yuz.jpg`: omuz başın iki katından geniş, el düz ve büyük; parmaklar ayrı modellenmez, dokuya çizilir [yorum].
- Göz oranı ölçülmedi: yüz dörtte üç dönük ve göz kapalı bir çizgidir (`01-yuz.jpg` x245 y145) [yorum].

## Form
- Köşelilik 0.75: kafatası altı yedi düz kenarla döner, dirsek tek köşeyle kırılır (`01-yuz.jpg` x515 y520) [yorum].
- Ayrıntı 0.35: burun, kaş, göz ve kas modellenmez, dokuya boyanır; yalnız bıyık ayrı parçadır (`01-yuz.jpg` x225 y200) [yorum].
- Büyük form birkaç kutu ve silindirdir; atari kasası yaklaşık on yüzle biter, direksiyon ve kol ayrı küçük parçalardır (`03-nesne.jpg`) [yorum].
- Orta form azdır, küçük form tümüyle dokudadır: kiriş, taş ve kiremit düz duvara basılmıştır (`kit/sokak-doku.jpg`) [yorum].
- Kitabın sayfaları tek kavisli yüzeydir, yazı dokudadır; kenarı dişlidir (`kit/kitap-kilic.jpg`) [yorum].

## Gölge ve ışık
- Basamaklı gölge yoktur (golge_ton 0): ışık köşe noktasında hesaplanıp yüz boyunca akar; yumuşaklık 0.60 [yorum].
- Tende ışık **#F9C7B2** (`01-yuz.jpg` x255 y180), gölge **#C3766A** (x240 y240); gölgenin bir kısmı dokuya boyalıdır [ölçüldü].
- Kolda geçiş küçüktür: omuz **#F7B8B2** (`01-yuz.jpg` x430 y370), ön kol **#D89485** (x462 y550) [ölçüldü].
- Kutu nesnede her yüz ayrı ton alır: kırmızı kasanın önü **#A61F35**, yanı **#6E0106** (`03-nesne.jpg` x240 y630 ve x90 y400) [ölçüldü].
- Gölge renk de değiştirebilir: yeşil kasanın önü **#41CF7B**, yanı lacivert **#0D1853** (`03-nesne.jpg` x1210 y600 ve x1290 y630) [ölçüldü].
- Karanlık tam siyaha kapanır: **#000000** (`04-mekan.jpg` x1700 y300); ışık yalnız şömine çevresinde bir havuzdur [ölçüldü].
- Kenar ışığı 0.05: yoktur; nesne zeminden renk ve parlaklık farkıyla ayrılır (`03-nesne.jpg`) [yorum].

## Çizgi
- Kontur yoktur (kontur 0); kalınlık ve renk bu yüzden boştur [yorum].
- Çizgi gibi görünen şey basamaklı siluettir: kenar yumuşatma (anti-aliasing) yapılmaz (`03-nesne.jpg` x525 y505) [yorum].
- `02-vucut.jpg` figürünün yüzündeki siyah hat dokuya çizilmiş ağız çizgisidir, kontur değildir [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **66.1/100**, parlaklık **45.1/100**, kontrast (V p95 eksi p5) **96.1/100** [ölçüldü].
- Kodla ayrılan ana renkler: #0E0001 (%28.9), #36243C (%13.3), #6F1905 (%13.3), #DE073D (%11.2), #5D5F64 (%11.2), #D67D63 (%9.7) [ölçüldü].
- Kırmızı gök **#F30032** (`02-vucut.jpg` x300 y100) ile mavi yol **#6B77B6** (x600 y660) arasında figür saf beyazdır: **#FFFFFF** (x455 y620) [ölçüldü].
- Her oda tek bir renge batırılır: şömine **#E3B700**, ateş **#CB3E00**, halı **#5C1500** (`04-mekan.jpg`); üçünde de mavi kanal 00'dır [ölçüldü].
- PS1 fantezi kolunda zemin gri kahve, kıyafet doygundur: kese **#C85F35** (`01-yuz.jpg` x390 y650) [ölçüldü].

## Yüzey
- Doku 0.80: her yüzeyde iri, filtresiz doku pikseli görünür (`kit/sokak-doku.jpg` kaldırım, `kit/kitap-kilic.jpg` çimen) [yorum].
- Kare küçük çizilip büyütülmüştür. Bir görüntü pikseli 1080 satırda **4.62 px** (`03-nesne.jpg`, 234 satır) ve **2 px** (`01-yuz.jpg`, 540 satır) eder [ölçüldü].
- `02-vucut.jpg` tarama satırı aralığı **3.0 px**, yani 718 pikselde 239 satır [ölçüldü].
- Ara tonlar damalı nokta serpmeyle (dithering) kurulur (`01-yuz.jpg` alın ve yelek) [yorum].
- Doku pikseli ile ekran pikseli aynı boyda değildir: yakın taş iri, uzak kiremit ince karelidir (`01-yuz.jpg` sağ alt ve sol) [yorum].
- Kaplama, iri üçgenlerde eğrilir (affine warping); durağan karede en iyi zemin taşlarında aranır (`kit/sokak-doku.jpg`) [yorum].

## 2B'de kodla yapmak için
1. Tuvali 416x234 aç; bütün çizimi bu boyda yap, en sonda en yakın komşu (nearest) ile büyüt [ölçüldü].
2. Figürü düz kenarlı 6-8 köşeli çokgenlerle kur; kenar yumuşatmayı kapat [yorum].
3. Her çokgene kendi ışık tonunu ver: kutunun önü #A61F35, yanı #6E0106 [ölçüldü].
4. Köşe renklerini çokgenin içinde doğrusal geçir; tende #F9C7B2 ile #C3766A arasında kal [ölçüldü].
5. Göz, burun ve kaşı 64x64 bir dokuya çiz, filtresiz yapıştır; ayrı çizgi çekme [yorum].
6. Renkleri kanal başına 32 basamağa indir ve 4x4 Bayer deseniyle serp [yorum].
7. Işık dışını #000000 yap; odayı tek renk süzgecinden geçir (mavi kanalı kıs) [ölçüldü].
8. N64 kolu için her üçüncü satırı biraz karart ve dokuyu bulanık bırak [yorum].

## Blender'da 3B yapmak için
1. Karakteri 300-800 üçgenle kur; kutudan başla, parmakları tek takoz yap, `Shade Flat` yerine köşe rengi kullan (denenmedi) [yorum].
2. Dokuyu 64x64 ya da 128x128 yap; `Image Texture` düğümünde `Interpolation` ayarını `Closest` seç, N64 kolu için `Linear` bırak [yorum].
3. Işığı köşeye pişir: `Bake > Diffuse`, hedef `Active Color Attribute`; malzemede `Color Attribute` x `Image Texture` çarpımını `Emission`'a bağla (denenmedi) [yorum].
4. Titremeyi Geometry Nodes ile ver: `Set Position` öncesi `Vector Math > Snap`, adım nesne boyunun 1/120'si; hareket sırasında nesne değil kamera uzayında yuvarla (denenmedi) [yorum].
5. Eğrilen kaplama için büyük duvarı bölmeden bırak, köşede UV'yi kamera derinliğiyle çarpıp sakla (Geometry Nodes), gölgelendiricide yine derinliğe böl; kaplama perspektifsiz akar (denenmedi) [yorum].
6. Render boyunu 416x234 yap, `Filter Size` 0.01 olsun; sonucu en yakın komşu ile büyüt [yorum].
7. Işık: tek sıcak `Point` ışık havuzu, dünya rengi #000000; ikinci ışık karşı renkte ve zayıf olsun [yorum].
8. `Compositor`'da `Posterize` 32 adım kullan, öncesine 4x4 Bayer desenini düşük güçte ekle; `View Transform` `Standard` olsun (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Küçük çözünürlükten büyütülmüş, kenarı basamaklı görüntü (piksel 2-4.62 px) [ölçüldü].
2. Filtresiz, iri pikselli doku; ayrıntı modelde değil dokuda [kaynakta yazıyor].
3. Köşeli az poligon ve hareket ederken titreyen köşe noktası [kaynakta yazıyor].

## Bozan 3 hata
1. Tam çözünürlükte, kenarı yumuşatılmış render almak: 1'e (Low-Poly) kayar [yorum].
2. Pürüz ve normal haritası eklemek: ışık köşeden değil pikselden hesaplanır, dönem hissi gider [yorum].
3. Bütün dokuları aynı piksel boyuna oturtmak: 7'ye (Voxel ve Pixel-3D) benzer [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: başın düz kenarlarla dönmesine, kaşın ve burnun yalnız boya olmasına bak [yorum].
- `02-vucut.jpg`: yatay tarama satırlarına, boru bacaklara ve yakındaki bulanık bulut dokusuna bak [yorum].
- `03-nesne.jpg`: kasanın her yüzünün tek ton almasına ve kenardaki basamaklara bak [yorum].
- `04-mekan.jpg`: ışık havuzunun dışının tam siyaha kapanmasına bak [yorum].

## Eksik ya da emin olunmayan
- Ön, yan ve arka görünüş yok: eldeki adaylarda aynı karakterin üç açısı bulunmuyor.
- `kafa_boy`, `goz_yuz` ve `el_yuz` boş; uygun figür ve öne bakan yüz yok.
- `01-yuz.jpg` kafası karenin küçük bir bölümünü kaplar: kaynakta kafa 211 px, daha dar kesim 800 pikselin altına düşerdi.
- Köşe titremesi ve kaplama eğrilmesi hareketle görünür; durağan karede ölçülmedi.
- Bunlar 1990'ların kendisi değil, o görünümü taklit eden yeni oyunlar. `01-yuz.jpg` 540 satırla gerçek PS1'den keskindir.
- `03-nesne.jpg` ve `04-mekan.jpg` aynı oyundandır. Blok boyu kaynak görselin tamamında kenar tekrarından ölçüldü.
