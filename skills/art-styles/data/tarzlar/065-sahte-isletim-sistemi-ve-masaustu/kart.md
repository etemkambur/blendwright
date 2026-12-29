# 65 - Sahte İşletim Sistemi ve Masaüstü (OS / Desktop Sim)
- Aile: Veri Sensör Teknik Arayüz ve Bilimsel Görselleştirme [yorum]
- Tek cümlede tarz: oyunun bütün görüntüsü bir bilgisayar masaüstü ya da telefon ekranıdır; hikâye pencere, sohbet kutusu, klasör ve simgeyle anlatılır [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 105 (90'lar erken web) bir sayfanın içidir, karo zemin ve bozuk hizalı yazı kullanır; 65 sayfanın dışındaki kabuktur, başlık şeridi, kapat düğmesi, görev çubuğu ve üst üste binen pencere görünür (`02-ornek.jpg`) [yorum].

Üç kol var: **2000'ler masaüstü** (`01-ornek.jpg`, `02-ornek.jpg`), **uydurma piksel sistemi** (`04-ornek.jpg`) ve **telefon ekranı** (`03-ornek.jpg`) [yorum].

## Oran
- Uygulanmaz: efekt tarzı. Figür yoktur; oranlar ekran boyuna göre verildi [yorum].
- Başlık şeridi okunabilirliğe göre değişir: tek pencereli oyunda **%8.3** (`01-ornek.jpg` y0-y90), gerçek masaüstü taklidinde **%2.3** (`02-ornek.jpg` y474-y499), çift şeritli piksel sistemde **%7.8** (`04-ornek.jpg` y80-y164) [ölçüldü].
- Tek pencere ekran eninin **%75**'ini kaplar, kalan yanlarda duvar kâğıdı görünür (`01-ornek.jpg` x240-x1680) [ölçüldü].
- Masaüstü simgeleri solda tek sütundur, aralık ekran boyunun **%13.4**'ü (`02-ornek.jpg`, 6 aralık) [ölçüldü].
- Telefon ekranının eni boyunun **0.60** katıdır; iki yanı boş bırakılır (`03-ornek.jpg` x636-x1283) [ölçüldü].
- Telefonda simge dokunulacak kadar büyüktür: köşegeni ekran boyunun **%16.1**'i (`03-ornek.jpg` Music) [ölçüldü].

## Form
- Uygulanmaz: efekt tarzı. Aşağıdakiler arayüz parçalarının biçimidir [yorum].
- Köşelilik 0.90: her parça eksene hizalı dikdörtgendir, köşe yuvarlaması yok ya da 1-2 pikseldir (`kit/kabartma-kenar.jpg`) [yorum].
- Telefon kolu bunu bozar: simgeler 45 derece dönmüş karedir, köşesi hafif yuvarlaktır (`03-ornek.jpg`) [yorum].
- Ayrıntı 0.55: pencere gövdesi boş ve düzdür, ayrıntı simgede ve başlıkta toplanır (`02-ornek.jpg`) [yorum].
- Derinlik yalnız üst üste binmeyle anlatılır: e-posta penceresi tarayıcının sağ altını örter (`02-ornek.jpg` x907 y471) [yorum].
- Pencere kuralına uymayan tek şey karakterdir: yardımcı ve konuşma balonu doğrudan masaüstünde durur (`kit/masaustu-yardimci.jpg` sağda) [yorum].

## Gölge ve ışık
- Sahne ışığı yoktur. Hacim, kutunun iki kenarını açık, iki kenarını koyu yapan kabartmayla (bevel) verilir; bu tek basamaktır (golge_ton 1), yumuşaklık 0.05 [yorum].
- Bej gövde **#ECEAD5**, metin kutusunun koyu iç kenarı **#AAA6A1** (`01-ornek.jpg`) [ölçüldü].
- Bu iç kenar ekran boyunun **%1.4**'ü kadardır (`01-ornek.jpg` x450-x465) [ölçüldü].
- Yön kuralı: çukur kutuda sol ve üst kenar koyu, sağ ve alt kenar açıktır (`kit/kabartma-kenar.jpg` Inbox kutusu); düğmede ters döner [yorum].
- Kenar ışığı 0.15: yalnız pencerenin sol üstündeki 1-2 piksellik açık çizgi (`kit/kabartma-kenar.jpg`) [yorum].
- Yumuşak gölge az yerde vardır: duvar saati ve internet yazısının altı (`02-ornek.jpg`) [yorum].

## Çizgi
- Figür konturu yoktur (kontur 0); onun yerine pencere çerçevesi vardır [yorum].
- Çerçeve kalınlığı ekran boyunun **%1.4**'ü, rengi **#0136DA** (`01-ornek.jpg` x240-x255) [ölçüldü].
- Bej sistemde çerçeve bir koyu, bir açık ince çizgiye iner (`02-ornek.jpg` e-posta penceresinin solu) [yorum].
- Çizgiler tam piksele oturur, kalınlığı değişmez, eğik çizgi kullanılmaz (`04-ornek.jpg` pencere kenarı) [yorum].
- Pencere içindeki resim ayrı bir dünyadır: orada elle çizilmiş kalın kontur olabilir (`04-ornek.jpg` bina) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **32.6/100**, parlaklık **65.9/100**, kontrast (V p95 eksi p5) **85.9/100** [ölçüldü].
- Kodla ayrılan ana renkler: #F2EDFB (%29.9), #241012 (%23.6), #A49D9E (%12.9), #744D43 (%8.4), #A0C2F4 (%6.1), #D2D8C0 (%5.8) [ölçüldü].
- Pencere soluk, arkası doygundur: gövde **#ECEAD5** ve **#ECE9D8**; duvar kâğıdında gök **#73B8FB**, çimen **#99CB17** (`01-ornek.jpg`, `02-ornek.jpg`) [ölçüldü].
- Başlık şeridi sistemin kimliğidir: mavi **#004BE5** (`01-ornek.jpg`), zeytin **#969370** (`02-ornek.jpg`), leylak **#8890F5** ile mor **#884AD3** (`04-ornek.jpg`) [ölçüldü].
- Turuncuya çalan kırmızı kapatma işine ayrılır: **#E04903** (`01-ornek.jpg` x1635 y33) ve **#EE7959** (`02-ornek.jpg` x58 y930) [ölçüldü].
- Oyuncunun yazısı kutudan ayrılır: siyah **#000000** üstünde yeşil **#05FB04** (`01-ornek.jpg`) [ölçüldü].
- Etkin sekme görev çubuğunda daha açık mavidir: **#3FA0FF** (`01-ornek.jpg` x455 y1050) [ölçüldü].
- Telefonda boşluk siyah değil, duvar kâğıdının koyusudur: boşluk **#241012**, şerit **#361F2F**, kaya **#B44A50**, e-posta simgesi **#DE6CB1** (`03-ornek.jpg`) [ölçüldü].
- Uydurma sistemde çerçeve **#9BC7F4**, simge kutusu **#312354** (`04-ornek.jpg`) [ölçüldü].

## Yüzey
- Doku 0.25: pencere düz boyalıdır, doku duvar kâğıdında ve ekran etkisindedir [yorum].
- Büyük piksel açıkça görünür: `01-ornek.jpg`'de bir çizim pikseli **7.65**, `04-ornek.jpg`'de **4.0** ekran pikselidir [ölçüldü].
- `04-ornek.jpg` bu yüzden 480x270 çizilip dört kat büyütülmüş gibi durur; gökte seyrek nokta serpme (dither) vardır (`kit/piksel-baslik.jpg`) [yorum].
- Tüplü ekran izi yatay çizgidir: koyu satır her **8.6** pikselde bir gelir (`02-ornek.jpg` gök, 33 satır) [ölçüldü].
- Duvar kâğıdı fotoğraftır ve arkada kalması için bulanıklaştırılır (`01-ornek.jpg`) [yorum].

## 2B'de kodla yapmak için
1. Tuvali küçük aç (480x270), her şeyi tam piksele çiz, en son en yakın komşu (nearest) ile 4.0 kat büyüt [ölçüldü].
2. Arkaya fotoğraf benzeri doygun duvar kâğıdı koy: gök #73B8FB, tepe #99CB17; tek pencere varsa bulanıklaştır [ölçüldü].
3. Pencereyi #ECEAD5 dikdörtgenle kur; başlık şeridi %8.3 (büyük yazılı oyun) ya da %2.3 (gerçekçi masaüstü) olsun [ölçüldü].
4. Kabartmayı dört ayrı çizgiyle ver: çukurda sol ve üst #AAA6A1, sağ ve alt beyaza yakın; düğmede tersini yap [yorum].
5. Sağ üste küçült ve kapat düğmesi koy; kırmızı #E04903 yalnız orada geçsin [ölçüldü].
6. İkinci pencereyi birincinin köşesini örtecek biçimde kaydır, solda %13.4 aralıkla simge diz [ölçüldü].
7. Yazıyı kenar yumuşatmasız piksel yazı tipiyle bas; konuşanları renkle ayır (mavi, kırmızı, yeşil) [yorum].
8. En sona 8.6 piksellik yatay tarama çizgisi ekle, koyuluğu %3-5'i geçmesin (denenmedi) [yorum].

## Blender'da 3B yapmak için
1. Arayüzü 2B'de çiz; Blender'da yalnız ekranı ve odayı kur, pencereleri tek tek modelleme [yorum].
2. Doku düğümünde (`Image Texture`) `Closest` seç; `Linear` piksel kenarını bulandırır [yorum].
3. Ekran yüzeyini `Emission` ile ver, gücü 1.0; `Principled` kullanırsan oda ışığı bej gövdeyi boyar (denenmedi) [yorum].
4. Pencereler hareket edecekse her birini ayrı düzlem yap, aralarına 0.001 m koy, `Orthographic` kamerayla bak (denenmedi) [yorum].
5. Kabartmayı modelde pahla değil dokuda çizgiyle ver; ışık döndükçe yön kuralı bozulmasın [yorum].
6. Masaüstünde gezen karakter 3B olacaksa 100-150 piksel boyda render al ve büyütmeden yapıştır (denenmedi) [yorum].
7. Tüplü ekran için dış cama hafif bombe ver, tarama çizgisini `Wave Texture` ile yatay ekle (denenmedi) [yorum].
8. `View Transform`'u `Standard` yap; `AgX` başlık mavisini #004BE5 soldurur (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Görüntünün tamamı bir arayüzdür; dışarıdan bakan bir sahne kamerası yoktur [kaynakta yazıyor].
2. Pencere kabuğu: başlık şeridi, kapat düğmesi ve açık-koyu kabartma kenar (#ECEAD5 ile #AAA6A1) [ölçüldü].
3. Dönemi belli eden ekran izi: büyük piksel (4.0 ve 7.65 kat) ya da tarama çizgisi [ölçüldü].

## Bozan 3 hata
1. Yuvarlak köşe, cam bulanıklığı ve geniş boşluk: bugünün arayüzüne döner, dönem kaybolur [yorum].
2. Pencere içini karo zemin ve yanıp sönen görselle doldurmak: 105'e (erken web) kayar [yorum].
3. Yazıyı ekrana göre küçük bırakmak: hikâyeyi yazı taşıdığı için oyun okunmaz [yorum].

## Görsellerde nereye bakmalı
- `01-ornek.jpg`: kutuların sol üst koyu kenarına ve bulanık duvar kâğıdının önünde pencerenin net durmasına bak [yorum].
- `02-ornek.jpg`: iki pencerenin örtüşmesine, soldaki simge sütununa ve gökteki yatay çizgilere bak [yorum].
- `03-ornek.jpg`: üst durum şeridine, alt gezinme şeridine ve her simgenin altındaki koyu yazı bandına bak [yorum].
- `04-ornek.jpg`: çift başlık şeridine, dış karo zemine ve pencere içindeki resmin ayrı diline bak [yorum].

## Eksik ya da emin olunmayan
- Listedeki Her Story kullanılmadı: elde yalnız videodan kareler var, masaüstü görünmüyor (46 numarayla aynı kareler).
- SIMULACRA adayı kullanılmadı: kare neredeyse bütünüyle çıplak omuzlu gerçek bir kişinin portresi. Telefon kolu tek oyuna dayanıyor.
- Hypnospace Outlaw 105'in de örneğidir; buradaki kare ayrı bir ekran görüntüsüdür ve pencere kabuğu için seçildi.
- Ön, yan ve arka görünüş bu grupta aranmadı.
- `01-ornek.jpg` ekranın üst kenarından başlıyor; başlık şeridi yukarıda biraz kesik olabilir, %8.3 en küçük değerdir.
- `02-ornek.jpg` ve `kit/masaustu-yardimci.jpg` tepeli duvar kâğıdı ünlü bir gerçek masaüstünün benzeridir; aynısını kullanma, kendi tepeni çiz.
- Kabartmanın 1-2 piksellik çizgilerinin rengi 7x7 örnekleme için ince kaldı, ölçülmedi.
- `kit/kabartma-kenar.jpg` ve `kit/piksel-baslik.jpg` ana görsellerin yakın kesitidir.
