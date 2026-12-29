# 88 - Çöp Adam ve Web-Karikatür Minimalizmi (Stick-Figure)
- Aile: Cel-Shading ve Batı 2B Animasyonu [yorum]
- Tek cümlede tarz: ayrıntısı sıfıra indirilmiş, gövdesi tek çizgi olan figürün bütün anlatımı duruşuna ve jestine yüklediği komik web çizimi [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 89 (Kareli Okul Defteri) aynı sadelikte çizer ama kâğıt ve tebeşir dokusunu gösterir; 88'de yüzey temizdir, çizginin rengi düz **#000000**'tır (`03-nesne.jpg`) [ölçüldü].

Üç kol var: **ince mürekkep figür** (`kit/kovboy.jpg`, `04-mekan.jpg`), **kalın tek renk siluet** (`02-vucut.png`) ve **büyük kafalı web karikatürü** (`01-yuz.jpg`). Ayar sayıları ilk kola göredir; boy oranı ikinci koldan alındı [yorum].

## Oran
- Kalın siluet kolunda boy **4.8 baş**: baş üstü y63, çene y464, taban y2005; 1942/401 (`02-vucut.png`) [ölçüldü].
- Kovboy yaklaşık **3.7 baş**: çene y262, taban y523, baş eni 97 px. Başın üstü şapkanın altında kaldığı için baş daire sayıldı (`kit/kovboy.jpg`) [ölçüldü].
- Göz/yüz eni **0.11**: her göz 10 px'lik bir nokta, yüz 95 px (`kit/kovboy.jpg` y213) [ölçüldü].
- Baş tam bir dairedir: eni 402, boyu 401 px (`02-vucut.png`) [ölçüldü].
- Boyun ve omuz yoktur; iki kol, gövde çizgisinin başa çok yakın tek bir noktasından çıkar (`kit/kovboy.jpg` y290, `02-vucut.png` y450) [yorum].
- Bacak gövdeden uzundur: kovboyda gövde y262'den y388'e 126 px, bacak y388'den y523'e 135 px iner (`kit/kovboy.jpg`) [ölçüldü].
- El/yüz oranı boş: kovboyun ve mavi figürün eli yok, Henry'ninki üç küçük beyaz damladır (`04-mekan.jpg` x1475 y767) [yorum].

## Form
- Köşelilik 0.15: baş yuvarlak, eklemler yumuşak yaydır; dirsek ve diz ancak hareket için kırılır (`02-vucut.png` sağ dirsek) [yorum].
- Ayrıntı 0.05: figürde kıvrım, kas ve giysi yoktur. Kimliği tek aksesuar verir: şapka, bıyık, gözlük (`04-mekan.jpg`, `03-nesne.jpg`) [yorum].
- Yüz iki nokta ve bir kısa çizgidir; burun ve kulak yoktur (`kit/kovboy.jpg`) [yorum].
- Henry'nin gözü yuvarlak değil dikey iki çubuktur (`04-mekan.jpg` x1484 ve x1501 y708) [yorum].
- Kol ve bacağın iki ucu aynı kalınlıktadır, uç yuvarlaktır; ayak aynı çizginin yana kıvrılmasıdır (`02-vucut.png` x450 y1940) [yorum].
- Nesne figürden kat kat ayrıntılıdır: lokomotifte perçin, boru, jant ve kaburga sayılır (`03-nesne.jpg`) [yorum].

## Gölge ve ışık
- Figürün gövdesinde gölge yoktur, çünkü gövde zaten çizgidir (`kit/kovboy.jpg`) [yorum].
- Henry kolunda sahne tek sert basamakla gölgelenir (golge_ton 1), yumuşaklık 0.00 [yorum].
- Sütunun ışığı **#6B757F**, gölgesi **#5B636E** (`04-mekan.jpg` x1560 ve x1587, y200) [ölçüldü].
- Gölge her yerde aynı griyle örtülmez: mavi zemin **#4D7CAA** → **#395B98**, tahta **#C8A27B** → **#BA8565** (`04-mekan.jpg`) [ölçüldü].
- West of Loathing kolunda gölge basamağı hiç yoktur; koyuluğu siyah dolgu ve nokta serpme verir (`03-nesne.jpg` bacanın sol yanı) [yorum].
- Kenar ışığı 0.00 [yorum].

## Çizgi
- Çizgi hem kontur hem gövdedir: ortalama kalınlık boyun **%1.8**'i; 6.2, 5.8, 6.2, 6.5, 6.0, 7.8, 6.5 px / 358 (`kit/kovboy.jpg`) [ölçüldü].
- Kalın kolda uzuv boyun **%5.4**'i kadardır: 105-106 px / 1942, kol gövde bacak aynı kalınlıkta (`02-vucut.png`) [ölçüldü].
- Henry kolunda figür çizgisi **4.9 px**, çevre çizgisi **4.2 px**; görsel 1080 px yüksekliğinde (`04-mekan.jpg`) [ölçüldü].
- Lokomotifin çizgisi **4.1 px**, küçük figürün başıyla aynı kalınlıkta: kovboy 4.0 px (`03-nesne.jpg`) [ölçüldü].
- Figür çizgisi tam siyahtır: **#000000**. Henry sahnesinin çevre çizgisi ise siyah değil, koyu gridir (`04-mekan.jpg` x1350 y580) [ölçüldü].
- Kalınlık bilerek değiştirilmez, ama elin titremesi bırakılır: ufuk çizgisi hafif dalgalıdır (`kit/kovboy.jpg` y421) [yorum].
- Pelüşte ağız çizgisi dümdüzdür, iki ucunda kısa dik çentik vardır (`01-yuz.jpg` x485 ve x785) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **33.2/100**, parlaklık **82.9/100**, kontrast (V p95 eksi p5) **78.4/100** [ölçüldü].
- Kodla ayrılan ana renkler: #FFFFFF (%26.5), #32CCFE (%25.0), #E3C8A7 (%14.5), #7593B8 (%11.5), #AAA58D (%6.4), #4D7CAA (%6.3) [ölçüldü].
- West of Loathing yalnız siyah, beyaz ve gridir: **#000000**, **#FFFFFF**, uzak dağ **#A9A9A9**, yakın tepe **#545454** (`03-nesne.jpg`) [ölçüldü].
- Kapak görselinde aynı düzen daha açık iki griyle kurulur: **#D9D9D9** ve **#B3B3B3** (`kit/kovboy.jpg`) [ölçüldü].
- Kalın siluette kimliği tek renk taşır: **#32CCFE** (`02-vucut.png`) [ölçüldü].
- Henry sahnesi: gök **#6193B8**, bulut **#A9C3D2**, duvar **#82909D**, koltuk **#607CBB**, şapka **#3B3833** (`04-mekan.jpg`) [ölçüldü].
- Figür siyah ve beyaz kalır, renk sahneye verilir; bu yüzden küçük figür kalabalıkta kaybolmaz (`04-mekan.jpg` sağdaki şapkalı) [yorum].
- Web karikatürü: ten **#DEBE8D**, tişört **#0CA768**, göz **#16181F**, fon **#FFFFFF** (`01-yuz.jpg`; kumaş ve stüdyo ışığı rengi değiştirir) [ölçüldü].

## Yüzey
- Doku 0.05: figürde hiç yok, zeminde yalnız seyrek kısa nokta ve çizik (`03-nesne.jpg` alt kısım) [yorum].
- Tahta, boyuna atılmış birkaç kesik çizgiyle anlatılır; damar boyanmaz (`04-mekan.jpg` x1450 y650) [yorum].
- Metal, perçin noktası ve siyah bantla anlatılır; parlama lekesi yoktur (`03-nesne.jpg`) [yorum].
- Uzak plan çizgisini kaybeder: dağ ve kaktüs yalnız düz gri lekedir (`03-nesne.jpg` x260 y450) [yorum].
- Pelüşün ve örgünün tüyü tarza ait değildir, ürünün kumaşıdır (`01-yuz.jpg`, `kit/orgu-pozlar.jpg`) [yorum].

## 2B'de kodla yapmak için
1. İskeleti 11 noktayla kur: baş merkezi, kol çıkışı, kalça, iki dirsek, iki el, iki diz, iki ayak [yorum].
2. Boyu 4.8 başa göre ölçekle; ince mürekkep kolu istiyorsan 3.7 başa in [ölçüldü].
3. Uzuvları tek yolla çiz: `stroke-linecap: round`, `stroke-linejoin: round`, kalınlık boyun %1.8'i (kalın kolda %5.4) [ölçüldü].
4. Başı beyaz dolgulu daire olarak en son koy, çizgi rengi #000000 [ölçüldü].
5. Yüze iki nokta ve bir çizgi ekle; nokta çapı yüz eninin 0.11 katı [ölçüldü].
6. Duruşu abart: gövde çizgisini eğ, bir dirseği ve bir dizi keskin kır. Siluet tek başına okunmuyorsa pozu değiştir [yorum].
7. Tek aksesuar ekle (şapka, bıyık); ikinciyi ekleme [yorum].
8. Sahneyi figürden ayrıntılı çiz: aynı kalınlıkta çizgi, düz renk, tek sert gölge (#6B757F → #5B636E), uzak plan çizgisiz gri [ölçüldü].

## Blender'da 3B yapmak için
1. Gövdeyi eğri (`Curve`) olarak kur; `Bevel Depth` boyun %5.4'inin yarısı olsun, uçlar yarım küre [ölçüldü].
2. Başı düz bir küre yap, boyun ekleme; toplam boy 4.8 baş [ölçüldü].
3. Malzeme yalnız `Emission`: #32CCFE gibi tek renk, ışık ve gölge almasın [ölçüldü].
4. İnce mürekkep kolu için `Grease Pencil` ile çiz, çizgi yarıçapını sabit tut (denenmedi) [yorum].
5. Eğriyi kemiklere bağla; dirsek ve dizde yumuşak yay için `Bendy Bones` 6-8 bölüm (denenmedi) [yorum].
6. Göz ve ağzı ayrı düz şekil olarak başın önünde kameraya döndür [yorum].
7. Sahneye `Line Art` kontur ver, figürden biraz ince: Henry'de 4.9 px'e karşı 4.2 px [ölçüldü].
8. Render'da `View Transform` değerini `Standard` yap; AgX düz rengi soldurur (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Gövdenin tek ve eşit kalınlıkta çizgi olması: boyun %1.8'i ya da %5.4'i [ölçüldü].
2. Daire baş, iki noktalık yüz: göz yüz eninin 0.11 katı [ölçüldü].
3. Abartılı ve bir bakışta okunan jest [kaynakta yazıyor].

## Bozan 3 hata
1. Gövdeye hacim, kas ya da giysi eklemek: 110'a (Geometrik TV Çizgi Filmi) kayar [yorum].
2. Figürü dimdik ve bakışımlı durdurmak: geriye yalnız tuvalet tabelası kalır [yorum].
3. Çizgiye fırça gibi incelen uç ya da kâğıt dokusu vermek: 89'a ya da mürekkep çizimine döner [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.jpg`: yüzün iki nokta ve bir çizgiyle bitmesine, yüzün başın alt yarısında toplanmasına bak [yorum].
- `02-vucut.png`: kol, gövde ve bacağın aynı kalınlıkta oluşuna, belin üstünde kapanan boşluğa bak [yorum].
- `03-nesne.jpg`: ayrıntının figüre değil makineye verilmesine, uzak planın çizgisiz kalmasına bak [yorum].
- `04-mekan.jpg`: siyah beyaz figürün renkli sahnede hemen seçilmesine, zemindeki tek sert gölgeye bak [yorum].
- `kit/orgu-pozlar.jpg`: beş ayrı duruşun yüz olmadan da ayırt edilmesine bak [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: yan ve arka görünüş.** Figür düz çizgi olduğu için çoğu eserde ayrıca çizilmez; adaylarda örneği yok.
- **EKSİK: çizilmiş yakın yüz.** `01-yuz.jpg` bir pelüş oyuncağın ürün fotoğrafıdır ve yüz hafif sağa dönüktür; göz/yüz ondan ölçülmedi. Çizilmiş yüz için `kit/kovboy.jpg` kullanıldı.
- `02-vucut.png` saydam zeminlidir; zemin rengi eserin değildir.
- Kovboyun boyu yaklaşık değerdir: başın üstü şapkanın altındadır.
- Henry figürleri `04-mekan.jpg`'de dizini kırmış ya da yerde yattığı için boyları ölçülmedi.
- Pelüş, örgü ve mavi figürün yılı bilinmiyor; sayfa olarak sitelerin ana adresi yazıldı.
- `kit/minik-figur.jpg` içindeki figür çok küçük olduğu için ondan ölçü alınmadı.
