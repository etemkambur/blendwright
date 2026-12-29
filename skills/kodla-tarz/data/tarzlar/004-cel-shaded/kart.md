# 004 - Cel-Shaded / Toon (Cel-Shaded / Toon)
- Aile: Cel-Shading ve Batı 2B Animasyonu [yorum]
- Tek cümlede tarz: yumuşak gölge geçişi yerine keskin ışık-gölge basamakları ve belirgin dış kontur kullanılır [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 98 (ArcSys) aynı basamaklı gölgeyi ve konturu kullanır, üstüne özel normal ve düşük kare hızı ekler; 101 sokak spreyi ve aşırı perspektif ekler [kaynakta yazıyor: AILELER.md]. 18 (Ligne Claire) çizgiyi her yerde ince tutar ve gölgeyi azaltır; 4'te gölge basamağı işin yarısıdır [yorum].

Bu kartta iki ayrı kol var: **Ni no Kuni II** (temiz, ince ve renkli çizgi) ve **Hi-Fi Rush** (kalın siyah çizgi, gölgede tarama ve nokta) [yorum].

## Oran
- Boy ölçülemedi: baştan ayağa görünen tek figür (`02-vucut.jpg`) bacaklarını açmış, öne eğilmiş ve çenesi atkının arkasında [yorum].
- Göz/yüz eni `01-yuz.jpg` (siyah saçlı erkek): sol göz 44/182 = **0.24**, sağ göz 41/182 = **0.23**, ortalama **0.23**. Yüz x431-x613 (y210); kenarları saç kapattığı için yüz eni biraz dardır [ölçüldü].
- Aynı karede pembe saçlı kızın gözü yüzüne göre daha iridir (`01-yuz.jpg`) [yorum].
- El/yüz oranı ölçülmedi: açık ve düz duran bir el yok [yorum].
- Hi-Fi Rush figüründe el, ayakkabı ve mekanik kol iri, bel ve bilek incedir (`02-vucut.jpg`) [yorum].

## Form
- Köşelilik 0.45: Ni no Kuni II yüzü yuvarlaktır (`01-yuz.jpg`); Hi-Fi Rush'ta çene, saç ve kaya düz kesilir (`kit/hifi-yuzler-ve-sirt.jpg`, `03-nesne.jpg`) [yorum].
- Ayrıntı 0.50: yüzde az çizgi vardır; ayrıntı kıyafet dikişinde ve mekândaki makinelerdedir (`02-vucut.jpg`, `04-mekan.jpg`) [yorum].
- Burun tek kısa çizgi, ağız tek ince çizgidir (`01-yuz.jpg` x540 y279) [yorum].
- Saç tel tel değil, birkaç büyük parçadır (`01-yuz.jpg`) [yorum].

## Gölge ve ışık
- Gölge tek basamaktır (golge_ton 1), sınırı keskindir; yumuşaklık 0.05 (`01-yuz.jpg` kulak ve çene altı) [yorum].
- Işıktaki ten **#FFBE7E** (`01-yuz.jpg` x540 y250), kulaktaki gölge **#C78152** (x428 y262), çene altı **#CB8254** (x570 y331) [ölçüldü].
- Gölge griye değil kırmızıya kayar: renk açısı 30°'den 24°'ye, doygunluk 51'den 59'a, parlaklık 100'den 78'e gider [ölçüldü].
- Gölge az yer kaplar: yüzün önü tek renktir, gölge kulakta, çene altında ve saç dibinde durur (`01-yuz.jpg`) [yorum].
- Hi-Fi Rush gölgeyi düz bırakmaz: yerdeki gölgenin içinde yatay çizgiler, kayada tarama ve nokta vardır (`02-vucut.jpg` x330 y472, `03-nesne.jpg`) [yorum].
- Yerdeki gölge çok koyudur: zemin **#B08D7A** (`02-vucut.jpg` x420 y360), gölge **#3F0E07** (x330 y472) [ölçüldü].
- Parlama düz lekedir: kristalde kırmızı **#B61010** (`03-nesne.jpg` x110 y450), üstündeki parlak yüz **#E35E5F** (x115 y260) [ölçüldü].
- Kenar ışığı 0.10: figürlerde belirgin bir kenar ışığı yoktur [yorum].

## Çizgi
- Hi-Fi Rush konturu 2.9-3.7 piksel, ortalama 3.3; figürün görünen boyu 500: **%0.66**. Bacaklar açık durduğu için gerçek yüzde biraz daha düşüktür [ölçüldü].
- Hi-Fi Rush konturu neredeyse siyahtır: **#050100** (`02-vucut.jpg` x488 y420) [ölçüldü].
- Kalınlık değişir: çorap kenarında 1.7, kolda 3.5 piksel (`02-vucut.jpg`) [ölçüldü].
- Ni no Kuni II'de çizgi rengin koyusudur: çene **#A46844** (`01-yuz.jpg` x530 y337), kızın çenesi **#B88663** (x135 y638) [ölçüldü].
- Uzaktaki binalarda çizgi incelir ve rengi açılır; öndeki çatılarda siyah kalır (`04-mekan.jpg`) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **57.1/100**, parlaklık **62.7/100**, kontrast (V p95 eksi p5) **73.3/100** [ölçüldü].
- Kodla ayrılan ana renkler: #5D2B17 (%27.0), #9D7B6A (%15.3), #395466 (%12.8), #B92C14 (%12.1), #C8F5EC (%7.8), #0079EB (%7.7) [ölçüldü].
- Kahverengi ve kırmızının payını lav sahnesi artırır: `02-vucut.jpg` ve `03-nesne.jpg` aynı kareden kesildi [yorum].
- Karakter üç dört doygun renkle ayrılır: mont **#F7B83D** (`02-vucut.jpg` x360 y205), atkı **#E32929** (x230 y100), pantolon **#3C5864** (x430 y300) [ölçüldü].
- Gök geçişlidir: üstte **#0144DD** (`04-mekan.jpg` x1000 y30), ufka yakın **#0E9AF1** (x1000 y400) [ölçüldü].

## Yüzey
- Doku 0.25: karakterde düz renk vardır, malzeme fotoğrafı yoktur [yorum].
- Hi-Fi Rush'ta doku mürekkeptir: nokta, kısa tarama ve leke (`03-nesne.jpg`) [yorum].
- Metal yansıma yapmaz; gri düz alan ve siyah çizgiyle anlatılır (`02-vucut.jpg` mekanik kol) [yorum].

## 2B'de kodla yapmak için
1. Her malzemeye iki düz renk ver: ışık ve gölge. Ten için #FFBE7E ve #C78152 [ölçüldü].
2. Gölgeyi siyahla karıştırma; rengi kırmızıya 6-7 derece kaydır, doygunluğu artır, parlaklığı beşte bir düşür [ölçüldü].
3. Sınırı keskin kes; geçiş en çok 1-2 piksel olsun [yorum].
4. Gölgeyi az yere koy: çene altı, kulak, saç dibi, koltuk altı [yorum].
5. Kol seç: Hi-Fi Rush için figür boyunun yaklaşık %0.66'sı kalınlıkta #050100 kontur; Ni no Kuni II için daha ince ve ten renginin koyusu (#A46844) [ölçüldü].
6. Kalınlığı değiştir: dışta kalın, dikiş ve kırışıkta ince [yorum].
7. Hi-Fi Rush kolunda gölgenin içine yatay çizgi ya da nokta koy; ışıklı yüze koyma [yorum].
8. Uzaktaki çizgiyi incelt ve rengini göğe yaklaştır [yorum].

## Blender'da 3B yapmak için
1. Gölgeyi `Diffuse BSDF` + `Shader to RGB` + `ColorRamp` (Constant) ile iki basamağa indir [kaynakta yazıyor: AILELER.md].
2. Bu yol EEVEE'de çalışır, Cycles'ta çalışmaz; denenmedi [yorum].
3. ColorRamp'in iki rengini malzeme başına elle seç; tek gri rampayı dokuyla çarpma [yorum].
4. Konturu `Solidify` + ters normal + `Backface Culling` ile yap; kalınlığı köşe grubuyla değiştir [yorum].
5. Yüzü az yüzlü ve yumuşak tut; gölge kırılıyorsa normalleri basit bir küreden aktar [yorum].
6. Hi-Fi Rush kolunda gölge maskesini ekran koordinatlı çizgi ya da nokta desenle çarp (denenmedi) [yorum].
7. `View Transform`'u `Standard` yap; `AgX` düz renkleri soldurur [yorum].
8. Tek yönlü ana ışık kullan; ikinci ışık fazladan basamak doğurur [yorum].

## Olmazsa olmaz 3 özellik
1. Keskin ışık-gölge basamağı ve belirgin dış kontur [kaynakta yazıyor].
2. Doygun ve renkli gölge: tende #FFBE7E'den #C78152'ye [ölçüldü].
3. Düz renk alanı: ayrıntı dokuyla değil, çizgi ve renk parçasıyla verilir [yorum].

## Bozan 3 hata
1. Gölge sınırını yumuşatmak: sıradan stilize 3B'ye döner [yorum].
2. Gölgeyi siyahla karartmak: ten kirli ve gri görünür [yorum].
3. Düz renkli modelin üstüne gerçekçi doku ya da parlak metal koymak [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: kulaktaki ve çene altındaki tek parça gölgeye, çizginin siyah değil kahverengi olmasına bak [yorum].
- `02-vucut.jpg`: siyah çizginin dışta kalın, dikişte ince olmasına ve yerdeki çizgili gölgeye bak [yorum].
- `03-nesne.jpg`: kristalin düz parlak yüzlerine, kayadaki tarama ve noktaya bak [yorum].
- `04-mekan.jpg`: önde siyah ve kalın, uzakta açık ve ince çizgiye bak [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: ön görünüş.** Açık kaynakta tam boy, düz duran bir örnek bulunamadı.
- **EKSİK: yan görünüş.**
- **EKSİK: arka görünüş.** `02-vucut.jpg` arkadan ama hareket hâlinde; görünüş sayılmadı.
- Baş oranı yok: AYARLAR.csv'de boş bırakıldı.
- Ni no Kuni II araştırma notundaki örnekler arasında yok; Wind Waker, Breath of the Wild ve Genshin Impact ise burada örneklenmedi.
- `02-vucut.jpg` ve `03-nesne.jpg` aynı oyun karesinin kesitleridir; tam kare `kit/hifi-tam-kare.jpg`. Nesne tek başına değil, sahnenin içindedir.
- `kit/hifi-yuzler-ve-sirt.jpg` içindeki yüzler oyun içi ekranda, yatay çizgilerin altındadır; renkleri ölçüye katılmadı.
- `04-mekan.jpg` içinde küçük bir karakter ve "Whoa..." yazısı var.
