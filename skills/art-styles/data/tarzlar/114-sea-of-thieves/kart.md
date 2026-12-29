# 114 - Sea of Thieves Tarzı Boyanmış Macera 3B (Sea of Thieves-Style Painted Adventure 3D)
- Aile: Stilize 3B Oyun ve Karakter Estetiği [yorum]
- Tek cümlede tarz: eğri ve abartılı siluet, kalın sade form, elle boyanmış hissi veren geniş renk geçişi, az yüzey gürültüsü, stilize su ve bulut [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 2, 113, 114 ve 116 el boyaması tekniğini paylaşır; oran ve poligon bütçesiyle ayrılır [kaynakta yazıyor: AILELER.md]. 2 (Hand-Painted) ışığı dokuya boyar; 114'te doku sadedir, ışığın çoğu sahneden gelir [yorum].

## Oran
- Beyaz gömlekli iri karakter **6.5 baş**: saç tepesi y63, çene y158, taban y678; 615/95 (`kit/npc-dizisi.jpg`) [ölçüldü].
- Sarı yelekli ince karakter **6.8 baş**: saç tepesi y86 (topuz hariç), çene y177, taban y703; 617/91 (`kit/npc-dizisi.jpg`) [ölçüldü].
- İkisinin ortalaması **6.6** [ölçüldü].
- Gri beden heykeli **7.9 baş**: tepe y30, çene y133, ayak ucu y844; 814/103 (`gorunus/on.jpg`). Bu temel modeldir; oyundaki giyimli karakterlerin başı daha iridir [ölçüldü].
- Göz/yüz eni: gri başta 56/288 = 0.19 (`kit/bas-dort-yon.jpg` y378), bantlı kadında 27/106 = 0.25 (`01-yuz.jpg` y93); ortalama **0.22** [ölçüldü].
- El: bilekten parmak ucuna 93 piksel, baş 103; el/baş **0.90** (`gorunus/on.jpg`). Heykelde saç çizgisi olmadığı için el/yüz yazılmadı [ölçüldü].
- Beden tipleri birbirinden çok ayrıdır: geniş ve kalın, ince ve uzun, kambur (`kit/npc-dizisi.jpg`) [yorum].

## Form
- Köşelilik 0.50: yüz geniş düz yüzeylerle kesilir, köşeler yumuşatılır (`kit/bas-dort-yon.jpg`) [yorum].
- Ayrıntı 0.45: büyük form önce gelir; toka, taş ve dikiş az sayıda ve iridir (`02-vucut.jpg`) [yorum].
- Burun, çene ve kulak abartılır; her yüzde başka bir parça büyüktür (`01-yuz.jpg`) [yorum].
- Saç ve sakal kalın, uçları sivri kütlelerdir; tel yoktur (`01-yuz.jpg` turuncu sakal) [yorum].
- Düz çizgi azdır: direk, tahta ve tekne gövdesi hafif eğridir (`04-mekan.jpg`) [yorum].
- Taş ve kemik geniş kırık yüzlerle, kenarı aşınmış gibi biter (`03-nesne.jpg`) [yorum].

## Gölge ve ışık
- Gölge basamaksızdır (golge_ton 0), geçişi geniştir; yumuşaklık 0.70 [yorum].
- Işıktaki ten **#FCB98C** (`02-vucut.jpg` x350 y230), çene altındaki gölge **#360F05** (x400 y320) [ölçüldü].
- Gölge kırmızıya kayar ve doyar: renk açısı 24°'den 12°'ye, doygunluk 44'ten 91'e, parlaklık 99'dan 21'e gider [ölçüldü].
- Mor ceket ışıkta **#77527A** (`02-vucut.jpg` x330 y880), gölgede **#312038** (x480 y640) [ölçüldü].
- Kenar ışığı 0.55: omuzda ve saçta soğuk beyaz şerit vardır (`01-yuz.jpg` sağ kenardaki kol, `kit/npc-dizisi.jpg` beyaz gömlekli) [yorum].
- Işık sahnenin rengini taşır: kum saati sahnesinde gri taş bile turkuaza döner (`03-nesne.jpg`) [yorum].

## Çizgi
- Kontur yoktur; formu ışık, renk farkı ve kenar ışığı ayırır [yorum].
- Kenarlarda ince açık bir pah parlaması çizgi yerini tutar (`02-vucut.jpg` altın kenarlar, `03-nesne.jpg` tahta) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **48.7/100**, parlaklık **53.0/100**, kontrast (V p95 eksi p5) **66.3/100** [ölçüldü].
- Kodla ayrılan ana renkler: #306C91 (%21.0), #194761 (%19.7), #55474A (%10.7), #5C9AB3 (%10.6), #806769 (%10.2), #1D242D (%9.1) [ölçüldü].
- Mavinin payını zemin artırır: `02-vucut.jpg` tanıtım zeminidir, `03-nesne.jpg` ve `04-mekan.jpg` mavi ve turkuaz sahnedir [yorum].
- Deniz ışıkta **#025263** (`04-mekan.jpg` x1560 y830), gölgede **#042D46** (x300 y1030): yeşile çalan maviden laciverte gider [ölçüldü].
- Sıcak konu soğuk zemine konur: altın **#EBCD87** (`02-vucut.jpg` x250 y430), arkadaki mavi **#74B2ED** (x700 y830) [ölçüldü].

## Yüzey
- Doku 0.35: ince pürüz yoktur; geniş ve yumuşak boya lekesi vardır (`01-yuz.jpg` ten, `02-vucut.jpg` ceket) [yorum].
- Ahşapta damar az sayıda uzun çizgiyle verilir (`04-mekan.jpg` tekne gövdesi) [yorum].
- Metal geniş ve yumuşak parlar, ayna gibi yansıtmaz (`02-vucut.jpg` altın zırh) [yorum].
- Su gövdesi koyu ve düzdür; köpük geniş, açık lekedir (`04-mekan.jpg`) [yorum].

## 2B'de kodla yapmak için
1. Figürü 6.6 baş kur; bedeni karaktere göre çok geniş ya da çok ince yap [ölçüldü].
2. Silueti eğri çiz: düz direk, düz tahta ve düz omuz bırakma [yorum].
3. Gölgeyi geniş geçişle boya; tende #FCB98C'den #360F05'e git [ölçüldü].
4. Gölgeyi karartırken rengi kırmızıya kaydır ve doygunluğu artır [ölçüldü].
5. Üstüne iri ve yumuşak fırça lekesi koy; ince gürültü ekleme [yorum].
6. Omuz, saç ve kol kenarına ince soğuk ışık ver [yorum].
7. Suyu iki koyu mavi (#025263 ve #042D46) ve geniş köpük lekesiyle kur [ölçüldü].
8. Sıcak konuyu soğuk zemine yerleştir [yorum].

## Blender'da 3B yapmak için
1. Yüzü geniş düz yüzeylerle yont, sonra köşeleri hafifçe yumuşat (`kit/bas-dort-yon.jpg`) [yorum].
2. Saç ve sakalı birkaç kalın kütle olarak modelle; saç kartı kullanma [yorum].
3. Kenarlara iri pah ver ve pahı dokuda bir ton aç [yorum].
4. `Principled BSDF` kullan: pürüzlülük 0.6-0.8, metalde 0.4-0.5 (denenmedi) [yorum].
5. Renk dokusuna büyük ölçekli yumuşak leke koy; normal haritasında ince pürüz bırakma [yorum].
6. Bir sıcak ana ışık, bir soğuk kenar ışığı kur [yorum].
7. Direk ve tahtayı hafif `Simple Deform` (Bend) ile eğ [yorum].
8. Suda iki rengi dalga yüksekliğiyle karıştır, tepeye geniş köpük maskesi koy (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Eğri ve abartılı siluet, kalın sade form [kaynakta yazıyor].
2. Geniş geçişli, kırmızıya kayan sıcak gölge (#FCB98C'den #360F05'e) [ölçüldü].
3. Gürültüsüz boyalı yüzey ve kenarda soğuk ışık [yorum].

## Bozan 3 hata
1. İnce pürüz ve gerçekçi deri dokusu eklemek: 3 numaraya (Stylized PBR) ya da gerçekçiliğe kayar [yorum].
2. Her karaktere aynı bedeni vermek [yorum].
3. Direği, tahtayı ve omzu cetvelle çizilmiş gibi düz bırakmak [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: her yüzde hangi parçanın büyütüldüğüne ve sakalın kalın kütlesine bak [yorum].
- `02-vucut.jpg`: altındaki geniş parlamaya, ceketteki yumuşak boya lekesine bak [yorum].
- `03-nesne.jpg`: taşın kırık yüzlerine ve kenar parlamasına bak [yorum].
- `04-mekan.jpg`: eğri direklere, suyun koyu gövdesine ve geniş köpüğe bak [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: yan görünüş.** `gorunus/yarim-yan.jpg` tam 90 derece değildir. Tam yan yalnız baş için var (`kit/bas-dort-yon.jpg`).
- Ön ve arka görünüş gri beden heykelidir: kıyafet, renk ve yüzey göstermez; oranı da oyundakinden uzundur.
- Giyimli boy ölçümü loş bir diziden alındı; ayaklar karanlıkta, değer kabadır.
- `02-vucut.jpg` tanıtım görselidir ve ayakları kesiktir; ışığı oyundakinden daha özenlidir.
- `01-yuz.jpg` ekip sunumundan kesittir; yüzlerin bir kısmı üst üste gelir.
- Stilize bulut iyi örneklenmedi: `04-mekan.jpg` içinde yalnız sağda tek büyük bulut var.
