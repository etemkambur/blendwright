# 47 - Rotoskop, Film Karesi Üzerinden Çizim (Rotoscope)
- Aile: Cel-Shading ve Batı 2B Animasyonu [yorum]
- Tek cümlede tarz: kameraya çekilmiş gerçek oyuncunun her karesi üstünden çizilen, ölçüsü ve hareketi gerçek, yüzeyi ise sade düz renk olan 2B figür [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 111 (Klasik Disney 2B) başı büyütür, bedeni esnetir; 47'de oran gerçek insandır (7.3 baş) ve abartı yoktur (`kit/superman-cizim.jpg`) [ölçüldü].

İki kol var: **sel animasyonu** (`01-yuz.jpg`, `02-vucut.jpg`; siyah mürekkep kontur, düz boya) ve **çokgen oyun** (`03-nesne.jpg`, `04-mekan.jpg`; konturu olmayan, köşeli düz parçalar). Hangi kolu yaptığını baştan seç, karıştırma [yorum].

## Oran
- Superman **7.4 baş**: saç y62, çene y381, taban y2422; 2360/319 (`kit/superman-cizim.jpg`). Bacaklar açık durduğu için gerçek boy biraz daha uzundur [ölçüldü].
- Lois **7.2 baş**: saç y40, çene y154, ayak ucu y857; 817/114 (`kit/lois-sayfa.png`, soldaki giyinik figür). Fiyonk sayılmadı [ölçüldü].
- İkisinin ortalaması **7.3** [ölçüldü].
- Oyun kolunda Lester da **7.4 baş** çıkar: 265/36 (`04-mekan.jpg`). Yürüdüğü ve başı 36 px olduğu için ortalamaya katılmadı [ölçüldü].
- Göz/yüz eni **0.30**: gözler 264 ve 239 px (kirpik kuyruğu dahil), yüz 840 px (`01-yuz.jpg` y860) [ölçüldü].
- İki göz aynı değildir, sağdaki daha kısa ve biraz aşağıdadır: gerçek yüzün bakışımsızlığı düzeltilmemiştir (`01-yuz.jpg`) [yorum].
- Omuz geniş, bel dar ama kemik yerleri gerçektir; el bileği, diz ve topuk doğru yerdedir (`kit/superman-cizim.jpg`) [yorum].
- El/yüz oranı boş: açık el ile yüz aynı figürde yok (`03-nesne.jpg` yalnız el gösterir) [yorum].

## Form
- Köşelilik 0.40: sel kolunda yumuşak yay, oyun kolunda düz kenarlı çokgen vardır (`02-vucut.jpg` kol, `04-mekan.jpg` Lester) [yorum].
- Ayrıntı 0.35: siluet ve duruş ayrıntılı, içi boştur; kas yalnız bir iki kısa çizgiyle anlatılır (`02-vucut.jpg` sırt ve kol) [yorum].
- Kumaş gerçek yerinden kırılır: pelerin omuzdan asılır ve uçta dürülür (`02-vucut.jpg` x2200 y950) [yorum].
- Lester'ın eli parmaksız beş altı köşeli bir çokgendir, yüzünde göz ve ağız yoktur; insan olduğu yalnız duruştan anlaşılır (`04-mekan.jpg` x1005 y865) [yorum].
- Flashback'in elinde başparmak ve dört parmak gerçek bir el fotoğrafı gibi kutuyu kavrar, boğumlar iki üç kısa çizgidir (`03-nesne.jpg`) [yorum].
- Burun iki küçük delik çizgisi ve bir kısa kemer çizgisidir (`01-yuz.jpg` x1450 y1105) [yorum].

## Gölge ve ışık
- Oyun kolunda tek gölge basamağı vardır (golge_ton 1), kenarı bıçak gibidir, yumuşaklık 0.00 [yorum].
- El ayasında ten **#FDD69F**, avuç kenarında **#F5986E**: gölge koyulaşmaktan çok turuncuya kayar (`03-nesne.jpg` x1000 y750 ve x1230 y730) [ölçüldü].
- Lester'ın saçı da iki parçadır: üstte **#B04F04**, arkada **#7E2D03** (`04-mekan.jpg`) [ölçüldü].
- Bacaklar gölgeyle değil renkle ayrılır: yakın bacak **#70605F**, uzak bacak daha pembe **#906F71** (`04-mekan.jpg` x975 y880 ve x950 y905) [ölçüldü].
- Sel kolunda tende gölge yoktur, yüz baştan sona tek renktir: **#A46E4A** (`01-yuz.jpg`) [ölçüldü].
- Selde kütle dönüşünü ayrı renk anlatır: pelerin dışı **#DA2127**, içi **#4A0E10** (`02-vucut.jpg`) [ölçüldü].
- Kenar ışığı 0.00: dört görselin hiçbirinde figür kenarında ışık şeridi yok [yorum].

## Çizgi
- Mürekkep konturu figür boyunun **%0.41**'i: 3.2, 3.5, 4.0, 4.0 ve 2.2 px / 817 (`kit/lois-sayfa.png`) [ölçüldü].
- Kurşun kalem aşaması daha incedir: **%0.22**; 5.0, 5.5, 5.2, 4.8 px / 2360 (`kit/superman-cizim.jpg`) [ölçüldü].
- Boyanmış selde çizgi ortalama **4.6 px**, görsel 2054 px yüksekliğindedir (`02-vucut.jpg`: kol, pelerin, çizme) [ölçüldü].
- Çizgi rengi siyahtır: **#000000** (`01-yuz.jpg` üst göz kapağı) [ölçüldü].
- Kalınlık değişir: üst göz kapağı 21.5 px, çene 8.0 px; göz çizgisi çenenin **2.7** katıdır (`01-yuz.jpg`) [ölçüldü].
- Çizginin iki ucu incelir ve şekli kapatmadan bitebilir: yanaktaki kısa çizgi, bacaktaki kopuk kontur (`01-yuz.jpg` x1090 y1200, `kit/lois-sayfa.png` x410 y650) [yorum].
- Oyun kolunda çizgi hiç yoktur; iki parça yalnız renk farkıyla ayrılır (`04-mekan.jpg` Lester) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **48.5/100**, parlaklık **54.8/100**, kontrast (V p95 eksi p5) **98.8/100** [ölçüldü].
- Kodla ayrılan ana renkler: #4B4F50 (%22.6), #080707 (%15.8), #0C78C7 (%13.9), #2A3450 (%12.7), #FAF1E5 (%10.7), #FAC898 (%9.4) [ölçüldü].
- Teegra: ten **#A46E4A**, saç **#000000**, dudak **#973616**, kolye **#A15508** (`01-yuz.jpg`) [ölçüldü].
- Superman: mavi **#038AAF**, pelerin **#DA2127**, şort ve çizme **#9C0A15**, ten **#FED7BC** (`02-vucut.jpg`) [ölçüldü].
- Karşısındaki makine griye çekilir: **#424E5A** ve **#284247** (`02-vucut.jpg`) [ölçüldü].
- Selin arkasındaki kâğıt eserin rengi değildir: **#FAF0E6** (`01-yuz.jpg`), **#F9C58E** (`02-vucut.jpg`) [ölçüldü].
- Flashback: koyu yeşil **#0E4F0F**, küp **#0D4E6E**, ışık huzmesi **#2DDC2D** (`03-nesne.jpg`) [ölçüldü].
- Another World maviyle kurulur: gök **#0D73C7**, kaya **#405071**, havuz **#2A3155**; tek sıcak nokta figürün teni **#D08F7E** ve saçıdır (`04-mekan.jpg`) [ölçüldü].

## Yüzey
- Doku 0.30: figür dokusuzdur; doku zeminde ve selin kendisindedir [yorum].
- Selde boya hafif beneklidir, küçük toz ve çatlak görülür (`02-vucut.jpg` alt sol gri, `01-yuz.jpg` saçtaki beyaz noktalar) [yorum].
- Film zemini yağlıboya gibi boyanır: fırça izi, sis ve ışık vardır, düz figürle bilerek zıttır (`kit/yagliboya-zemin.jpg`) [yorum].
- Oyun kolunda büyütülmüş piksel basamağı eğik kenarlarda kalır (`03-nesne.jpg` duvar çizgisi) [yorum].

## 2B'de kodla yapmak için
1. Figürü serbest çizme: gerçek bir fotoğrafın ya da video karesinin üstüne siluet yolunu koy, 7.3 baş oranını bozma [ölçüldü].
2. Kolu seç. Sel kolunda siluet noktalarını yumuşat (Catmull-Rom); oyun kolunda 6-12 noktalı çokgen bırak [yorum].
3. Sel kolunda düz doldur (ten #A46E4A, kumaş #038AAF), üstüne boyun %0.41'i kalınlıkta #000000 çizgi çek [ölçüldü].
4. Çizgi ucunu incelt; üst göz kapağını çenenin 2.7 katı kalın yap [ölçüldü].
5. Oyun kolunda çizgi çekme; her parçaya bir gölge çokgeni ekle: #FDD69F yanına #F5986E [ölçüldü].
6. Yüzü sadeleştir: göz, iki burun deliği, ağız. Küçük figürde hiç koyma [yorum].
7. Zemini ayrı dilde yap: selde boyalı ve sisli, oyunda #0D73C7 gibi tek renk ailesinde çokgen kaya [ölçüldü].
8. Hareket varsa saniyede 12 kareyi tek tek izle; ara kareyi matematikle üretme, ağırlık kaybolur [yorum].

## Blender'da 3B yapmak için
1. Gerçek yürüyüş ya da hareket yakalama verisini gerçek oranlı (7.3 baş) bir modele bağla [ölçüldü].
2. Oyun kolu için modeli `Decimate` ile yaklaşık 300-600 üçgene indir, `Shade Flat` kullan (denenmedi) [yorum].
3. Malzemeyi `Shader to RGB` + `Constant` rampa ile iki basamağa indir: #FDD69F ve #F5986E [ölçüldü].
4. Sel kolunda `Emission` düz renk ver, konturu `Grease Pencil Line Art` ile al; kalınlığı boyun %0.41'ine ayarla [ölçüldü].
5. `Line Art` kalınlığına gürültü ve uç inceltme değiştiricisi ekle; eşit kalın çizgi 3B olduğunu belli eder (denenmedi) [yorum].
6. Animasyonu `Stepped Interpolation` ile iki karede bir tut (denenmedi) [yorum].
7. Yüzdeki küçük şekilleri sil; burun ve ağzı ayrı düz şekil olarak ekle [yorum].
8. Zemini boyanmış resim düzlemi olarak arkaya koy, figüre onun ışığını yansıtma [yorum].

## Olmazsa olmaz 3 özellik
1. Gerçek insan oranı ve gerçek ağırlık aktarımı: 7.3 baş [ölçüldü].
2. Hareketin gerçek oyuncunun film karesinden izlenmesi [kaynakta yazıyor].
3. Sade iç yüzey: düz renk, en çok bir sert gölge (#F5986E) [ölçüldü].

## Bozan 3 hata
1. Başı ve gözü büyütmek: 111'e (Klasik Disney) ya da animeye kayar [yorum].
2. Fotoğrafın bütün kıvrımını ve gölgesini çizmek: filtre uygulanmış fotoğraf gibi görünür [yorum].
3. Hareketi yay ve esnetmeyle abartmak: izlenmiş hareket hissi kaybolur [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: tek renk tene, göz çizgisinin çene çizgisinden kalın oluşuna ve iki gözün eş olmayışına bak [yorum].
- `02-vucut.jpg`: sırtın gerçek duruşuna, pelerinin iç ve dış yüzünün ayrı renk oluşuna bak [yorum].
- `03-nesne.jpg`: elin kutuyu kavrayışına, avuç kenarındaki tek sert gölgeye bak [yorum].
- `04-mekan.jpg`: yüzü olmayan çokgen figürün yalnız duruşuyla insan gibi görünmesine bak [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: tam yan ve arka görünüş.** Lois sayfasında ön ve yarım dönük figürler var; tam arka figürlerin ayak ucu kesik.
- `02-vucut.jpg` arkadan ve hareket hâlindedir, boy ondan ölçülmedi; ölçü `kit/superman-cizim.jpg` ve `kit/lois-sayfa.png`'den alındı.
- Fleischer Superman'in ne kadarının izlenerek ne kadarının elden çizildiği karttaki görsellerden anlaşılmaz; her karesi rotoskop değildir.
- `02-vucut.jpg` selinin bölümü "The Mechanical Monsters" gibi görünüyor, emin değilim.
- `03-nesne.jpg` Steam'deki Flashback sürümünün ekran görüntüsüdür; üst ve alt siyah bant kesildi, kenar yumuşatması yeni sürümden gelebilir.
- `01-yuz.jpg` ve `kit/yagliboya-zemin.jpg` bir blogdan alındı; blog sayfasının tam adresi bilinmiyor, sitenin ana adresi yazıldı.
- Aday klasöründeki kırmızı araba karesinin (son41-cc7) hangi filmden olduğu bilinmediği için kullanılmadı.
- The Last Express ve Faith örneklenmedi.
