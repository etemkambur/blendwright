# 098 - 2.5D Sınırlı Kare Anime (ArcSys Ekolü) (2.5D Limited-Frame Anime / ArcSys School)
- Aile: Anime Görsel Ekolleri [yorum]
- Tek cümlede tarz: 3B model, elle ayarlanmış ışık yönü, değişen kalınlıkta kontur ve bilerek düşürülmüş kare hızıyla elle çizilmiş anime gibi görünür [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 4 (Cel-Shaded) aynı basamaklı gölgeyi ve konturu kullanır; 98 gölgenin şeklini özel normallerle elle düzeltir ve hareketi az kareyle oynatır [kaynakta yazıyor: AILELER.md]. 91 (Ghibli) gerçek çizimdir, gölgesi soluk ve çizgisi incedir; 98'de gölge koyu ve grafiktir [yorum].

## Oran
- Sin ayakta **6.6 baş** (`kit/xrd-tam-ekran.jpg`, saç kütlesi tepesi y341, çene y441, taban y998; 657/100) [ölçüldü].
- Dizzy ayakta **6.3 baş** (`kit/xrd-tam-ekran.jpg`, saç tepesi y373, çene y473, ayak ucu y1007; 634/100). Fiyonklar sayılmadı; ayak ucu yere uzandığı için değer biraz yüksektir [ölçüldü].
- İkisinin ortalaması **6.5** [ölçüldü].
- Göz/yüz eni `01-yuz.jpg` (Axl): 72/234 = **0.31**. Göz x519-x591 (y115), yüz x363-x597 (y200). Göz hizasında yüz kenarını saç kapattığı için yüz eni aşağıdan alındı; değer kabadır [ölçüldü].
- El/yüz oranı ölçülmedi: iki karakterde de el nesne tutuyor ya da belde kapanıyor [yorum].
- Beden yetişkin oranındadır; abartı kıyafettedir: geniş yaka, uzun etek ucu, iri toka (`02-vucut.jpg`) [yorum].

## Form
- Köşelilik 0.65: çene, burun ve saç ucu keskin köşeyle biter; kol ve bacak yumuşak kalır (`01-yuz.jpg`, `02-vucut.jpg`) [yorum].
- Ayrıntı 0.70: toka, dikiş, halka ve kemer çoktur, ama her biri düz renkli tek parçadır (`02-vucut.jpg`) [yorum].
- Saç, sivri uçlu birkaç kalın tutamdır; tel yoktur (`01-yuz.jpg`) [yorum].
- Silahta büyük düz levhalar öndedir, küçük perçin ve yazı kenarda kalır (`03-nesne.png`) [yorum].

## Gölge ve ışık
- Gölge tek basamaktır (golge_ton 1), sınırı keskindir; yumuşaklık 0.05 (`01-yuz.jpg` burun ve boyun) [yorum].
- Işıktaki ten **#FEDFCA** (`01-yuz.jpg` x530 y180), gölgedeki ten **#88534F** (x470 y350) [ölçüldü].
- Tende gölge kırmızıya kayar: renk açısı 24°'den 4°'ye, doygunluk 20'den 42'ye, parlaklık 99'dan 53'e gider [ölçüldü].
- Gölge her malzemede ayrı renktir: Sin'in saçı ışıkta **#F3DBA2** (`02-vucut.jpg` x984 y91), gölgede **#BB8772** (x1015 y105); pantolonu ışıkta **#F8F0D1** (x911 y395), gölgede **#9A836C** (x943 y409) [ölçüldü].
- Gölge şekli gerçek ışığın lekesi değil, seçilmiş bir şekildir: burnun gölgesi tek kanca, boynun gölgesi tek blok hâlindedir (`01-yuz.jpg`) [yorum].
- Parlama da düz lekedir: silah levhası **#2D363D** (`03-nesne.png` x683 y300), üstündeki parlama **#666F76** (x713 y295) [ölçüldü].
- Kenar ışığı 0.30: oyun karesinde azdır (`02-vucut.jpg`), resmî Ky çiziminde mavi şerit olarak belirgindir (`kit/ky-kiske.png`) [yorum].

## Çizgi
- Kontur vardır. Sin'in dirsek ve bacak kenarında yaklaşık 2.5 piksel, figür boyu 657: **%0.38** [ölçüldü].
- Kontur rengi saf siyah değildir, yanındaki rengin koyusudur: bacakta **#342F19** (`kit/xrd-tam-ekran.jpg` x1281 y915), sarı fiyonkta **#81643C** (x488 y330) [ölçüldü].
- Kalınlık değişir: Axl'in çene altında 1.5-1.8 piksele iner, şapka kenarında ve boyun gölgesinde kalınlaşır (`01-yuz.jpg`) [yorum].
- İç çizgi az ve seçilmiştir: burun ucu, alt dudak, saç ayrımı, birkaç kısa tarama (`01-yuz.jpg`) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **30.8/100**, parlaklık **50.6/100**, kontrast (V p95 eksi p5) **87.5/100** [ölçüldü].
- Kodla ayrılan ana renkler: #212628 (%23.7), #686C61 (%13.8), #3A443D (%13.0), #FBE9CA (%12.5), #36515A (%10.4), #AED4C7 (%8.5) [ölçüldü].
- Koyu renklerin payını `03-nesne.png` artırır: silah neredeyse siyahtır [yorum].
- Dizzy'nin saçı ışıkta **#3C7FAA** (`02-vucut.jpg` x262 y105), gölgede **#1B3652** (x240 y110); renk açısı 203°'den 210°'ye az oynar [ölçüldü].
- Karakter açık ve düz, arka plan boyalı ve karışıktır; figür böyle öne çıkar (`02-vucut.jpg`) [yorum].

## Yüzey
- Doku 0.25: karakterde fırça izi yoktur, düz renk alanıdır [yorum].
- Arka plan karakterden ayrı davranır: taş, çim ve gök boyama gibi dokuludur (`02-vucut.jpg`, `04-mekan.jpg`) [yorum].
- Metal yansıma yapmaz; açık ve koyu iki düz lekeyle anlatılır (`03-nesne.png`) [yorum].

## 2B'de kodla yapmak için
1. Figürü 6.5 baş kur; baş ve bedeni normal, yaka, toka ve etek ucunu iri tut [ölçüldü].
2. Her malzemeye iki düz renk ver: ışık ve gölge. Ten için #FEDFCA ve #88534F [ölçüldü].
3. Gölge sınırını keskin kes; geçiş en çok 1-2 piksel olsun [yorum].
4. Gölgeyi hesapla, sonra sadeleştir: küçük adaları sil, burun ve boyunda tek büyük şekil bırak [yorum].
5. Konturu figür boyunun %0.38'i yap ve yanındaki rengin koyusuyla boya [ölçüldü].
6. Çizgiyi yüzde incelt, dış siluette ve gölge tarafında kalınlaştır [yorum].
7. Parlamayı düz ve sivri uçlu tek leke olarak koy [yorum].
8. Arka planı boyalı ve dokulu yap, figürün arkasını sakin bırak [yorum].

## Blender'da 3B yapmak için
1. Gölgeyi `Diffuse BSDF` + `Shader to RGB` + `ColorRamp` (Constant) ile iki basamağa indir; bu yol EEVEE'de çalışır (denenmemiş) [yorum].
2. Işık ve gölge rengini malzeme başına ayrı doku yap; gölge dokusunu ışık dokusunu karartarak değil, rengini seçerek üret [yorum].
3. Yüz normallerini basit bir küreden `Data Transfer` (Custom Normals) ile aktar; gölge böyle temiz tek şekil olur (denenmemiş) [yorum].
4. Köşe rengiyle gölge eğilimi ver: çene altı ve koltuk altı hep gölgede kalsın [yorum].
5. Konturu `Solidify` + ters normal + `Backface Culling` ile yap; kalınlığı köşe grubuyla değiştir [yorum].
6. Kontur malzemesini siyah değil, bölgenin koyu rengi yap [yorum].
7. Işığı karaktere bağla, sahne ışığından ayır; karakter dönünce gölge bozulmasın [yorum].
8. Animasyonda anahtarları `Constant` yap ve pozu 2-4 karede bir değiştir; ara kareyi yumuşatma (süre önerisidir, ölçülmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Keskin sınırlı tek gölge ve malzemeye göre seçilmiş gölge rengi (tende #FEDFCA ve #88534F) [ölçüldü].
2. Kalınlığı değişen, saf siyah olmayan kontur (yaklaşık %0.38) [ölçüldü].
3. Özel normalle temizlenmiş gölge ve bilerek düşürülmüş kare hızı [kaynakta yazıyor].

## Bozan 3 hata
1. Hesaplanan gölgeyi olduğu gibi bırakmak: yüzde kırık adalar çıkar, 3B olduğu anlaşılır [yorum].
2. Her yerde aynı kalınlıkta siyah kontur: 4 numaraya kayar [yorum].
3. Akıcı ve ara kareli animasyon: durağan karesi doğru olsa da hareketi 3B görünür [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: burnun ve boynun tek parça gölgesine, çenede incelen çizgiye bak [yorum].
- `02-vucut.jpg`: pantolondaki keskin gölge sınırına, kontur renginin parçadan parçaya değişmesine bak [yorum].
- `03-nesne.png`: levhaların üstündeki düz parlama lekelerine bak [yorum].
- `04-mekan.jpg`: arka planın karakterin aksine boyalı ve dokulu olmasına bak [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: yan görünüş.** `gorunus/yarim-yan.jpg` başka bir karakterdir (Baiken), öne eğik pozdadır ve biraz arkaya dönüktür.
- Ön, arka ve yarım yan oyun modeli değil, satılan figürlerdir (Bridget ve Baiken). Siluete ve kıyafete bakılır; gölgesi, çizgisi ve oranı 98'i temsil etmez.
- `kit/ky-kiske.png` ve `kit/sol-badguy.png` resmî çizimdir, oyun modeli değildir; ölçüye katılmadı.
- Düşük kare hızı bu durağan görsellerden görülemez ve ölçülmedi.
- `02-vucut.jpg` oyun karesinden kesittir: sağ altta küçük bir arayüz parçası, Sin'in önünde çiçek vardır. Tam kare `kit/xrd-tam-ekran.jpg` dosyasındadır.
- Dragon Ball FighterZ örneklenmedi. Yüz Strive'dan, beden, nesne ve mekân Xrd'den gelir; iki oyunun çizgisi birebir aynı değildir [yorum].
