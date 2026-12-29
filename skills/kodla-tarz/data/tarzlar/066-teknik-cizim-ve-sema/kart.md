# 66 - Teknik Çizim ve Şema (Technical Drawing & Blueprint)
- Aile: Veri Sensör Teknik Arayüz ve Bilimsel Görselleştirme [yorum]
- Tek cümlede tarz: dünya mimari çizim ya da şema gibi kurulur; tek renk zeminin üstünde ince çizgi, ölçü oku ve simge vardır, dolgu ve ışık yoktur [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 104 (Harita ve Kartografya) da kâğıt üstünde çizgidir, ama orada kıyı ve dağ eğri simgelerle uydurulur; 66'da aynı nesne aynı ölçekte önden, yandan ve üstten yan yana durur ve boyu ok ile rakamla yazılır (`02-ornek.jpg`) [yorum].

Üç zemin kolu var: **mavi kopya** (blueprint; `01-ornek.jpg`, `kit/tekrar-ve-tarama.jpg`), aynı kopyanın **solmuş hâli** (`03-ornek.jpg`) ve **kâğıda koyu mürekkep** (`02-ornek.jpg`, `04-ornek.png`) [yorum].

## Oran
- Uygulanmaz: efekt tarzı. Figür çizilmez, oranı ölçeğin kendisi verir [yorum].
- Ölçek her görünüşte aynıdır: üstten görünüşte 40'3" yazan ok 1175 piksel, yani **29.2** piksel/ayak; önden görünüşte 9'8" yazan ok 281 piksel, yani **29.1** piksel/ayak (`02-ornek.jpg`) [ölçüldü].
- Yüz çizilecekse kutuya alınır ve yatay çizgilerle bölünür. Aynı kutuda burun bandı (l-m arası) birinci başta yüksekliğin **0.32** katı, ikincide **0.19** katıdır (`kit/olculu-profil.jpg`) [ölçüldü].
- Alt antet şeridi (title block) sayfa boyunun **%8.6**'sını tutar (`03-ornek.jpg` y2488-y2731) [ölçüldü].

## Form
- Uygulanmaz: efekt tarzı. Aşağıdakiler çizimin düzenini anlatır [yorum].
- Köşelilik 0.70: iskelet yatay, dikey ve 45 dereceye yakın düz çizgidir; eğri yalnız nesnede varsa çizilir (`03-ornek.jpg` çatı süsü, `02-ornek.jpg` gövde) [yorum].
- Ayrıntı 0.75 ama dağılımı eşit değildir: çatı süsü ve pencere sık, çevresi bomboştur (`01-ornek.jpg` sağ üst yarı) [yorum].
- Perspektif yoktur; derinlik ikinci bir görünüşle anlatılır: cephenin sağında aynı yüksekliklerde yan görünüş durur (`01-ornek.jpg` x4000-x4250) [yorum].
- Kesilen duvar eğik kesik çizgiyle taranır, dalgalı çizgi parçanın devam ettiğini söyler (`kit/tekrar-ve-tarama.jpg` alt şerit) [yorum].
- Simetrik nesnenin ortasından tek dikey eksen geçer ve tepeden taşar (`03-ornek.jpg` x1754) [yorum].

## Gölge ve ışık
- Gölge basamağı 0 ve gölge rengi yoktur: hiçbir görselde ışık yönü, parlama ya da düşen gölge bulunmaz [yorum].
- Koyuluk çizgi sıklığıyla verilir: tuğla duvar yan yana kısa yatay çizgidir (`01-ornek.jpg` x1100-x1700, y2600-y2750) [yorum].
- Mavi kopyada sık çizgilerin arası kendiliğinden açılır: boş zemin **#022A67**, duvar parçasındaki yarım ton **#036098**, birleşen çizgiler **#99BEC6** (`01-ornek.jpg`) [ölçüldü].
- Kenar ışığı 0.00 [yorum].

## Çizgi
- Çizgi tarzın tamamıdır (kontur 1). Kontur yüzdesi boş: baştan ayağa figür yok; kalınlıklar sayfa boyuna göre ölçüldü [yorum].
- Solmuş kopyada dört kalınlık var: çerçeve **%0.22**, yer çizgisi **%0.18**, duvar köşesi **%0.11**, simetri ekseni **%0.09** (`03-ornek.jpg`, sayfa boyu 2810) [ölçüldü].
- En kalın çizgi en incenin **2.5** katıdır; fark bundan çok olmaz (`03-ornek.jpg`) [ölçüldü].
- Mavi kopyada çatı çizgisi **%0.10**, ölçüyü dışarı taşıyan çizgi **%0.06** (`01-ornek.jpg`, kesit boyu 4980). Taşıma çizgisi hem ince hem soluk mavidir [ölçüldü].
- Kâğıt kolunda kanat kenarı **%0.15**, ölçü çizgisi **%0.11** (`02-ornek.jpg`): fark kalınlıktan çok çizgi türündedir [ölçüldü].
- Çizgi türü anlam taşır: düz çizgi görünen kenar, kesik çizgi arkada kalan parça, uzun-kısa çizgi eksen (`02-ornek.jpg` kanat altındaki motor) [yorum].
- Bir çizginin kalınlığı boyunca değişmez (kontur_degisken 0), ama köşede öbür çizgiyi biraz geçer (`01-ornek.jpg` pencere köşeleri) [yorum].
- Çizgi rengi beyaz değildir: mavi kopyada **#B3C1BC**, yeşile çalan açık gri (`kit/antet.jpg` x2036 y760) [ölçüldü].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **31.6/100**, parlaklık **70.6/100**, kontrast (V p95 eksi p5) **59.6/100** [ölçüldü].
- Kodla ayrılan ana renkler: #FADAB6 (%26.1), #F0F0F0 (%21.8), #7E817D (%16.8), #022D66 (%11.1), #03326B (%10.7), #696F6B (%5.4) [ölçüldü].
- Her sayfa tek zemin rengidir, dört ayrı sayfanın ortalaması hiçbirini anlatmaz; kodlarken bir kol seç [yorum].
- Koyu mavi kopya: **#022A67** üstte, **#032D61** altta (`01-ornek.jpg`); orta mavi **#3F6488** (`kit/tekrar-ve-tarama.jpg` x1500 y2820) [ölçüldü].
- Solmuş kopya griye döner: **#7C827E** (`03-ornek.jpg` x420 y700) [ölçüldü].
- Kâğıt kolu: gri beyaz **#EBEBEB** (`02-ornek.jpg`), sarı **#FDDEB9** ve kenarda **#F7D6B0** (`04-ornek.png`) [ölçüldü].
- İkinci çizgi rengi yalnız görev ayırır: kırmızı yatak ve dolap, mavi kazan ve makine, siyah gövde (`04-ornek.png` x200-x900) [yorum].
- Çizginin sayfada kapladığı yer azdır: **%5.6** (`02-ornek.jpg`, yazı ve leke dahil) [ölçüldü].

## Yüzey
- Doku 0.45: zeminde ince kâğıt lifi vardır, çizgi temizdir (`03-ornek.jpg`, `kit/antet.jpg`) [yorum].
- Yaş izi kat yerindedir: yatay ve dikey kat, soyulup kâğıt rengini gösterir (`03-ornek.jpg` y1450, x2170) [yorum].
- Daktilo ya da eğik elle yazı kullanılır; başlığın altı iki üç kez çizilir (`02-ornek.jpg`, `kit/antet.jpg`) [yorum].
- Dijital kolda doku ve ölçü yazısı yoktur, geriye yalnız eşit ince siyah çizgi kalır (`kit/temiz-cizgi.jpg`) [yorum].

## 2B'de kodla yapmak için
1. Zemini tek renkle doldur: #022A67; üstüne ±2 basamaklık ince gürültü ekle (gürültü denenmedi) [yorum].
2. Ölçek sabiti seç (örnek 29 piksel = 1 ayak) ve bütün görünüşleri ondan üret; elle büyütme [ölçüldü].
3. Önden görünüşü çiz; sonra köşelerinden yatay kılavuz uzatıp yan görünüşü aynı hizada kur [yorum].
4. Dört kalınlık tanımla: çerçeve %0.22, ana kenar %0.11, eksen ve taşıma %0.09, yer çizgisi %0.18 (sayfa boyuna göre) [ölçüldü].
5. Çizgiyi #B3C1BC ile çek; taşıma çizgisini aynı renkte ama %40 saydamlıkla koy (denenmedi) [yorum].
6. Ölçü ekle: iki taşıma çizgisi, arada oklu çizgi, ortası boş ve içinde rakam (`02-ornek.jpg` 40'3") [yorum].
7. Kesilen yüzeyi 45 derece kesik taramayla doldur, tuğlayı yatay çizgi ve şaşırtmalı dikeyle geç [yorum].
8. Çevreye çerçeve, alta sayfa boyunun %8.6'sı kadar antet şeridi, ölçek ve imza kutusu koy [ölçüldü].

## Blender'da 3B yapmak için
1. Modeli gerçek ölçüde ve keskin kenarla kur; pah (bevel) kenarı iki çizgiye böler, kullanma [yorum].
2. Kamerayı `Orthographic` yap; ön, yan ve üst için üç kamera kur, üçünde `Orthographic Scale` aynı olsun [yorum].
3. Bütün yüzeylere tek `Emission` malzeme ver, rengi zeminle aynı: #022A67; ışık koyma [ölçüldü].
4. `Freestyle` ya da `Line Art` ile çizgi çıkar: görünen kenar düz, `Hidden` kenar kesik çizgi, ayrı iki katman (denenmedi) [yorum].
5. Çizgi kalınlığını piksel olarak ver: 1080 piksel yükseklikte ana kenar 1.2, çerçeve 2.4 piksel (denenmedi) [yorum].
6. Kesit için `Boolean` ile modeli ikiye böl, kesilen yüze eğik çizgi dokusu ver (denenmedi) [yorum].
7. Ölçü oku, rakam ve anteti `Text` ve eğri nesneleriyle modelin önünde ayrı düzleme koy [yorum].
8. `View Transform`'u `Standard` yap; kâğıt lifini ve kat izini birleştiricide (compositor) en son ekle (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Tek renk zemin üstünde ince çizgi; dolgu ve ışık yok [kaynakta yazıyor].
2. Ölçü okları ve rakamlar; aynı ölçekte en az iki görünüş (29.2 ve 29.1 piksel/ayak) [ölçüldü].
3. Çizgi türünün anlamı: düz, kesik, eksen (`02-ornek.jpg`) [yorum].

## Bozan 3 hata
1. Çizgiyi parlatmak ve zemini siyaha çekmek: 64'e (radar ve komuta ekranı) kayar [yorum].
2. Perspektif ya da gölge eklemek: çizim ölçülebilir olmaktan çıkar, resme döner [yorum].
3. Saf beyaz çizgi ve her yerde tek kalınlık: ölçü çizgisi nesnenin kenarıyla karışır [yorum].

## Görsellerde nereye bakmalı
- `01-ornek.jpg`: sık çizgilerin arasının açık maviye dönmesine ve sağdaki yan görünüşün aynı yükseklikleri izlemesine bak [yorum].
- `02-ornek.jpg`: aynı uçağın üç görünüşüne, kesik çizgili gizli parçalara ve üç ayrı ölçü okuna bak [yorum].
- `03-ornek.jpg`: ortadaki eksen çizgisine, iki yandaki silik kılavuzlara ve alttaki antet şeridine bak [yorum].
- `04-ornek.png`: üç görünüşün alt alta aynı boyda durmasına ve kırmızı, mavi, siyah çizginin iş bölümüne bak [yorum].

## Eksik ya da emin olunmayan
- Listedeki Opus Magnum kullanılmadı: eldeki karesinde dolu, ışıklı, kabartmalı parçalar var; ince çizgi ve tek renk zemin yok. Simya şeması kolu bu yüzden örneksiz.
- Dört ana görsel de tarihî belge; bu dilde yapılmış bir oyun karesi yok.
- Ön, yan ve arka görünüş bu grupta aranmadı; karakter yok.
- `03-ornek.jpg` duvardaki sayfanın fotoğrafıdır: raptiye, köşe karanlığı ve sıcak ışık ölçüye girer. Zeminin griliği kısmen bundandır. Kesimde gömülü renk profili düştü; renk gerçekte biraz daha doygun olabilir.
- `03-ornek.jpg` için yazılan adlar binanın mimarlarıdır; bu sayfayı çizenin kim olduğu ve kesin yılı bilinmiyor.
- `04-ornek.png` başlığındaki yıl 1900 gibi okunuyor, son iki rakam silik. Görsel küçük (1449 piksel) olduğu için kırmızı ve mavi çizginin rengi ve kalınlığı ölçülmedi.
- `02-ornek.jpg` taramasının üst ve alt kenarı kesik; leke ve kopya gürültüsü mürekkep payını biraz büyütür.
- `kit/olculu-profil.jpg` Dürer'in ağaç baskısıdır, mavi kopya değildir; yalnız ölçü kutusu için kondu. Baskının yılı yazılmadı.
- Beyaz ve gri kâğıt eserin kendi zeminidir, renk ortalamasına katıldı.
