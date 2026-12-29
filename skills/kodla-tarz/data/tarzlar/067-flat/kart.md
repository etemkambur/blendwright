# 67 - Flat / Vektör ve Bauhaus Minimalizmi (Flat Vector & Bauhaus Minimalism)
- Aile: Grafik Tasarım Afiş ve Mimari Minimalizm [yorum]
- Tek cümlede tarz: sıfır yüzey dokusu, temiz geometrik form, katmanlı düz renk ve yüzü sadeleştirilmiş figür [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 69 (Mid-Century Modern) da düz renk kesimi kullanır ama kenarı kâğıt gibi oynar, içinde baskı lekesi vardır; 67'de kenar matematikseldir (düz çizgi, daire yayı) ve alanın içinde leke yoktur [yorum].

Üç kol var: **çokgen** (Reigns: `01-yuz.jpg`, `kit/reigns-mat.jpg`), **yuvarlak uçlu vektör** (Duolingo: `02-vucut.png`, `kit/tisort.png`, `kit/dag.png`) ve **katmanlı manzara** (Alto's Odyssey ve Kentucky Route Zero: `03-nesne.png`, `04-mekan.png`, `kit/palmiye.png`, `kit/equus.jpg`) [yorum].

## Oran
- Kaç baş ölçülmedi: Vikram'ın saç tepesi sarığın, çenesi sakalın altındadır (`02-vucut.png`); motorcuda da bandana ve sakal aynı işi yapar (`kit/tisort.png`) [yorum].
- Başlık ve sakal dahil kafa kütlesi bütün boyun içine **2.4** kez sığar: y24, y373, y863 (`02-vucut.png`). Bu sayı "kaç baş" değildir, siluet oranıdır [ölçüldü].
- Göz/yüz eni Reigns'te **0.05**: göz 7-8 piksellik dik çubuk, yüz 152 piksel (`01-yuz.jpg` y280) [ölçüldü].
- Duolingo'da göz büyür: **0.33**, 55/165 (`02-vucut.png` y200) [ölçüldü].
- Tarzın ayarı için Reigns değeri seçildi; tanımdaki "yüz detaysız figür" odur [yorum].
- Jest'in kafası eninin **2.0** katı uzunluktadır: 362/183 (`01-yuz.jpg`) [ölçüldü].
- El parmaksız yuvarlak uçtur, bilek yoktur; el/yüz oranı bu yüzden ölçülmedi (`02-vucut.png` x40 y650) [yorum].
- Ayak bacağa değmez: paça ile pabuç arasında boyun **%2.4**'ü kadar boşluk vardır (`02-vucut.png` y805-y825) [ölçüldü].

## Form
- Köşelilik 0.45: Reigns tamamen köşeli, Duolingo tamamen yuvarlak uçludur; ortak yan, ikisinin aynı parçada karışmamasıdır [yorum].
- Ayrıntı 0.15: gövde 6-10 kapalı şekilden oluşur (`02-vucut.png`: sarık, yüz, sakal, kazak, bant, pantolon, pabuç) [yorum].
- Şekiller adı konabilen geometridir: altıgen kafa, yarım daire kalça, hap biçimli sakal ve pabuç (`01-yuz.jpg`, `02-vucut.png`) [yorum].
- Yüz iki çubuk ve bir bıyıktır; burun ve ağız çizilmez (`01-yuz.jpg`) [yorum].
- Simetri ekseni tam ortadadır ve hem formu hem ışığı böler (`01-yuz.jpg` x406) [yorum].
- Balon da kırık kenarlı bir çokgendir, şeritleri hafif yayla hacmi anlatır (`03-nesne.png` y75-y610) [yorum].
- Dönüşte parçalar kayar, yeni çizgi eklenmez: yandan bakışta sarık yana devrilen tek hap olur (`gorunus/yan.png`) [yorum].

## Gölge ve ışık
- Tek basamak vardır (golge_ton 1), kenarı serttir, yumuşaklık 0.00 [yorum].
- Işıktaki ten **#F6A9A9** (`01-yuz.jpg` x450 y330), gölge **#F89995** (x360 y380) [ölçüldü].
- İkisinin parlaklığı neredeyse aynıdır (93 ve 94), gölge yalnız daha doygundur: 29'dan 37'ye [ölçüldü].
- Beyaz saçta gölge nötr gridir: **#FFFFFF** ve **#C4C4C4** (`01-yuz.jpg` x530 ve x280, y280) [ölçüldü].
- Yaka ışığı ters kurar: solda açık **#B99889**, sağda koyu **#6E5E5E**; koyu ceketin üstüne açık, açık ceketin üstüne koyu yaka gelir (`01-yuz.jpg`) [ölçüldü].
- Duolingo figüründe düşen gölge hiç yoktur; derinliği yalnız koyu çizgi ve bant verir (`02-vucut.png`) [yorum].
- Manzarada hacim gölgesi yerine kat rengi vardır: uzak **#88A8B8**, orta **#738893**, yakın **#39282E**, ön **#1D2C26** (`04-mekan.png`) [ölçüldü].
- Geçiş yalnız gökyüzünde ve ışık kaynağının çevresinde serbesttir (`04-mekan.png` güneş, `03-nesne.png` alev) [yorum].
- Kenar ışığı 0.00: kumun üst kenarındaki açık şerit ayrı bir zemin katıdır, ışık çizgisi değildir (`04-mekan.png` harabe üstü) [yorum].

## Çizgi
- Kontur yoktur; şekli komşu renk ayırır (`01-yuz.jpg`, `02-vucut.png`, `04-mekan.png`) [yorum].
- İç çizgi kalın, eşit ve aynı rengin koyusudur: pantolon **#0084C2**, dikiş **#0163AB** (`02-vucut.png` x193 y739) [ölçüldü].
- İç çizginin ucu yuvarlaktır, incelmez (`02-vucut.png` kazak zikzağı, `kit/tisort.png` kedi bıyığı) [yorum].
- İnce çizgi yalnız gerçekten ince nesnede kalır: tel, halat, tabela (`kit/equus.jpg`, `03-nesne.png`) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **41.6/100**, parlaklık **56.9/100**, kontrast (V p95 eksi p5) **99.6/100** [ölçüldü].
- Kodla ayrılan ana renkler: #0F0B13 (%21.0), #394062 (%19.7), #FFFFFF (%15.7), #0061A6 (%14.0), #7496AD (%11.7), #C0A769 (%7.5) [ölçüldü].
- `02-vucut.png` düz beyaz zeminlidir ve araç bu beyazı ortalamaya katar; gerçek doygunluk yazandan yüksektir [yorum].
- Karakterde üç ana renk yeter: sarık **#0084C2**, kazak **#CC348D**, sakal **#3D3D3D**; bant **#00448E** mavinin koyusudur (`02-vucut.png`) [ölçüldü].
- Kartta yüz, tek renk zeminin önünde durur: **#0061A6**, çerçeve hardal **#C0A767** (`01-yuz.jpg`) [ölçüldü].
- Siyah bile tam siyah değildir: göz **#1C1816** (`01-yuz.jpg` x373 y290) [ölçüldü].
- Sahne tek renk ailesine kilitlenir: gök **#FFA13B**, dağ **#FA7D22**; karşıt mavi yalnız figürde vardır (`kit/dag.png`) [ölçüldü].
- Su sahnesinde sıcak kum **#D2A38A** soğuk su **#4B889E** ile dengelenir (`04-mekan.png`) [ölçüldü].
- Gece balonunda şeritler birbirine çok yakındır: **#0D0811** ve **#161A28**, gök **#3C456C**, tek sıcak yer alev **#703E2A** (`03-nesne.png`) [ölçüldü].

## Yüzey
- Doku 0.05: figürde hiç yoktur; yalnız kumda rengin birkaç ton açığıyla çizilmiş geniş şeritler görülür (`04-mekan.png` x1700 y1000) [yorum].
- Malzeme dokuyla değil şekille ayrılır: cam çapraz açık şerit, metal beyaz halka (`kit/tisort.png` gözlük ve çizme) [yorum].
- Kâğıt, fırça ve kumlanma yoktur; gökte görülen bantlaşma ışık geçişinin yan ürünüdür (`04-mekan.png`) [yorum].

## 2B'de kodla yapmak için
1. SVG kur; yalnız `rect`, `circle`, yay ve düz kenarlı `polygon` kullan, serbest eğri çizme [yorum].
2. Bir kol seç: köşeli (`stroke-linejoin: miter`) ya da yuvarlak (`rx` tam yarıçap); ikisini aynı figürde karıştırma [yorum].
3. Kafayı eninin 2.0 katı uzunlukta altıgen yap, ortadan dikey ikiye böl [ölçüldü].
4. Işık yarısını #F6A9A9, gölge yarısını #F89995 doldur; parlaklığı değil doygunluğu oynat [ölçüldü].
5. Gözü yüz eninin 0.05 katı dik çubuk yap, burun ve ağız koyma [ölçüldü].
6. İç ayrıntıyı aynı rengin koyusuyla, yuvarlak uçlu eşit kalın çizgiyle ver: #0084C2 üstüne #0163AB [ölçüldü].
7. Manzarayı 4 kat düz siluetle diz: #88A8B8, #738893, #39282E, #1D2C26; geçişi yalnız göğe koy [ölçüldü].
8. Kontur, gürültü ve gölge filtresi ekleme; en küçük şekil figür boyunun %2'sinden küçükse sil [yorum].

## Blender'da 3B yapmak için
1. Hazır biçimlerle kur: silindir, küre, altı kenarlı prizma; `Bevel` ya hiç olmasın ya tam yuvarlak olsun [yorum].
2. Kamerayı `Orthographic` yap, figürü tam ön ya da tam yandan çek [yorum].
3. Malzemede `Principled` yerine `Emission` kullan; her parçaya tek düz renk ver (#0084C2, #CC348D, #3D3D3D) [ölçüldü].
4. İki tonlu yüzü ışıkla değil malzemeyle böl: ağı eksenden ikiye kes, iki yarıya #F6A9A9 ve #F89995 ata [yorum].
5. İç çizgileri ayrı ince `Curve` nesnesi yap, `Bevel Depth` sabit, uçları yuvarlak (denenmedi) [yorum].
6. Manzara katlarını derinlikte ayrı düzlemlere koy; sis düğümü yerine her düzleme kendi kat rengini ver [yorum].
7. Gökyüzünü `World` içinde `Gradient Texture` ile kur, ışık çevresine tek yumuşak daire düzlemi ekle (denenmedi) [yorum].
8. `View Transform` `Standard`, gölge, AO ve `Freestyle` kapalı; Unity'de `Unlit` gölgelendirici kullan [yorum].

## Olmazsa olmaz 3 özellik
1. Dokusuz, tek renkle dolu geometrik alanlar [kaynakta yazıyor].
2. Kontursuz ayrım: şekli yalnız komşu renk gösterir (`02-vucut.png`) [yorum].
3. Yüzün iki çubuğa inmesi, göz/yüz 0.05 (`01-yuz.jpg`) [ölçüldü].

## Bozan 3 hata
1. Kumlanma, kâğıt ya da kaymış baskı eklemek: 69'a (Mid-Century Modern) kayar [yorum].
2. Her parçaya yumuşak geçiş ve parlama koymak: 72'ye (Frutiger Aero) kayar [yorum].
3. Siyah kontur çekmek: 110'a (Geometrik TV Çizgi Filmi) kayar [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: orta eksende ikiye bölünen yüze ve yakada açık ile koyunun yer değiştirmesine bak [yorum].
- `02-vucut.png`: kolun, sakalın ve pabucun aynı yuvarlak uçla bitmesine, ayağın bacaktan kopuk durmasına bak [yorum].
- `03-nesne.png`: şeritlerin balonu hacimli göstermesine ve tek ışık noktasına bak [yorum].
- `04-mekan.png`: dört katın uzaktan yakına koyulaşmasına bak [yorum].
- `gorunus/yan.png`: sarığın ve yüzün yandan hangi basit şekle dönüştüğüne bak [yorum].
- `kit/dag.png`: figürün karşıt renkle zeminden kopmasına bak [yorum].
- `kit/equus.jpg`: 3B bir yapının kat kat düz üçgenle anlatılmasına bak [yorum].
- `kit/reigns-mat.jpg`: iki kaşın eğimiyle üzgün ifadenin nasıl çıktığına bak [yorum].

## Eksik ya da emin olunmayan
- `kafa_boy` boş: saç tepesi ve çenesi açık, ayakta duran bir figür adaylarda yok.
- Göz oranı iki kolda çok ayrıdır (0.05 ve 0.33); ortalama alınmadı, ayar dosyasında Reigns değeri var.
- `02-vucut.png` ve görünüşler Duolingo çizimidir; listedeki örnek eserlerden değildir ve yüzü "detaysız" sayılmaz.
- Duolingo görsellerinin yılı dosya adresindeki yükleme tarihidir, çizimin yılı olmayabilir.
- `03-nesne.png` ve `04-mekan.png` tam düz değildir: gökte geçiş, kumda ton şeridi ve kenarda hafif kararma var.
- `01-yuz.jpg` içinde yüz karenin üçte birinden azını kaplar; daha dar kesilirse 800 piksel sınırının altına iner.
- Mini Metro örneklenmedi; saf Bauhaus (yalnız daire, kare, üçgen) örneği yok.
