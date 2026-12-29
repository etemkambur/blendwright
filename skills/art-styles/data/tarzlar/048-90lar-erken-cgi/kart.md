# 48 - 90'lar Erken CGI / Pre-Rendered Estetiği (90s Early CGI Pre-Rendered Aesthetic)
- Aile: Dönem Medyası Analog Bozulma ve Retro-Fütürizm [yorum]
- Tek cümlede tarz: Silicon Graphics döneminin plastik parlaklığı, garip yansıması, tekinsiz boşluğu ve önceden işlenmiş sabit mekânı [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 11 (Oyuncak / Parlak Plastik) de parlaktır ama ışığı çevreyi yansıtır ve parçalarında ek yeri vardır. 48'de çevre yansıması yoktur: parlama yumuşak kenarlı bir lekedir, tende sarıya patlar, gölge siyaha kapanır [yorum].

İki kol var: **karakter render'ı** (`01-yuz.png`, `02-vucut.png`, `03-nesne.png`, `kit/mario-kosu.jpg`; boş fonda doygun plastik) ve **önceden işlenmiş mekân** (`04-mekan.jpg`, `kit/riven-ic.jpg`, `kit/orman-sandik.jpg`; insansız, simetrik, sabit kamera) [yorum].

## Oran
- Boy kaç baş ölçülmedi: `02-vucut.png` ve `gorunus/on.png` yumruğuna dayanıp çömelir, `kit/mario-kosu.jpg` koşar ve saç tepesi şapkanın altındadır [yorum].
- Göz/yüz oranı ayara yazılmadı, çünkü baş yana yatıktır. Kaba değer **0.23** (`01-yuz.png` y950; gözler x512-x772 ve x910-x1142, yüz x268-x1345) [ölçüldü].
- Ağız kütlesi figürün en geniş yerinin **0.41** katıdır (`gorunus/on.png` y330, x224-x514; figür x5-x718) [ölçüldü].
- El/yüz oranı ölçülmedi: eller yumruk ya da eldivenlidir [yorum].
- El ve ayak büyüktür: goril yumruğu ağız kütlesiyle yarışır, koşan figürün öndeki ayakkabısı neredeyse başı kadar geniştir (`02-vucut.png`, `kit/mario-kosu.jpg`) [yorum].
- Omuz bel ayrımı yoktur; gövde tek yumurta, kol ve bacak ona takılmış borudur (`kit/mario-kosu.jpg`) [yorum].

## Form
- Köşelilik 0.20: her şey küre, elips ve borudan kurulur; burun kusursuz bir elipstir (`01-yuz.png` x890 y1270) [yorum].
- Ayrıntı 0.45: büyük form temiz ve boştur; küçük form yalnız dokuda (tahta damarı, kürk) çıkar (`03-nesne.png`, `02-vucut.png`) [yorum].
- Parçalar birbirinin içine girer, kaynaşmaz: bıyık yüze, tırnak parmağa keskin sınırla oturur (`kit/mario-kosu.jpg`, `gorunus/arka.png`) [yorum].
- Kumaş kırışıksızdır; tulum paçası tek halka kıvrımla biter (`kit/mario-kosu.jpg` x900 y2380) [yorum].
- Kürk kabarmaz: renk ve kabartma dokusudur, yalnız siluette kısa diş verir (`gorunus/on.png` bilek dişleri) [yorum].
- Mekân simetriktir ve ortada tek bir nesneye gider: iskele, kubbe (`04-mekan.jpg`, `kit/riven-ic.jpg`) [yorum].

## Gölge ve ışık
- Gölge kesintisiz geçer (golge_ton 0), yumuşaklık 0.60: form gölgesi yumuşak, düşen gölge sert kenarlıdır [yorum].
- Tende ışık **#FEB661** (`kit/mario-kosu.jpg` x1150 y900), gölge **#6F3D20** (x1150 y1420) [ölçüldü].
- Şapkanın alna düşen gölgesi tek tondur ve kenarı keser: **#884C2B** (`kit/mario-kosu.jpg` x800 y700) [ölçüldü].
- Tendeki parlama beyaza değil sarıya patlar: burun **#FEFF73** (`kit/mario-kosu.jpg` x790 y1090), goril dudağı **#FAFD71** (`02-vucut.png` x1060 y740) [ölçüldü].
- Mavi kumaşta parlama da mavidir: **#0122C9** → **#0142FE** (`kit/mario-kosu.jpg` x1100 y1780 ve x1450 y1720); doygunluk iki yerde de 99'dur [ölçüldü].
- Dolgu ışığı çok azdır, gölge siyaha kapanır: çene altı **#020002** (`02-vucut.png` x700 y860), kanat altı **#080A0C** (`03-nesne.png` x360 y520), tulum altı **#010738** [ölçüldü].
- Işık bazen kareyi yakar: pervane ucu **#F6F8F8** (`03-nesne.png` x690 y580), damar kaybolur [ölçüldü].
- Kenar ışığı 0.15: çoğu görselde yoktur; `gorunus/on.png`'de çene altı mor dolgu ışığı alır [yorum].

## Çizgi
- Kontur yoktur (kontur 0); kalınlık ve renk boştur [yorum].
- Saydam zeminli görsellerde siluet kenarı keskindir, çünkü figür zeminden kesilmiştir; bu çizgi değildir (`02-vucut.png`) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **54.9/100**, parlaklık **57.9/100**, kontrast (V p95 eksi p5) **86.7/100**. Üç görsel saydam zeminli ölçüldü [ölçüldü].
- Kodla ayrılan ana renkler: #B14431 (%18.8), #251917 (%18.8), #62301E (%15.4), #E3934E (%12.5), #F0D36C (%9.3), #42575B (%8.9) [ölçüldü].
- Karakterde ana renkler saf tona yakındır: kravat **#F64E39** (`02-vucut.png` x650 y1370), halka **#E12C28** (`03-nesne.png` x290 y390), tulum **#0122C9** [ölçüldü].
- Ten turuncuya kayar: **#EF794D** (`02-vucut.png` x700 y640); kürk **#6C2816** (x250 y600) [ölçüldü].
- Göz beyazı **#F3EEEA** ile bıyık **#1C1B1E** yüzün iki ucudur (`01-yuz.png` x600 y900 ve x1240 y1100) [ölçüldü].
- Mekânda kaya **#251B17** çok koyu, su **#3DD1D3** ve yosun **#BAEB9C** parlaktır, gök **#2164B6** düz mavidir (`04-mekan.jpg`) [ölçüldü].
- Ormanda yaprak **#177319** ve kırmızı **#FE7850** neredeyse siyah **#0C1606** önünde durur (`kit/orman-sandik.jpg`) [ölçüldü].

## Yüzey
- Doku 0.35: karakter teni ve kumaşı pürüzsüzdür; ahşap, taş ve kürkte tekrar eden döşeme doku vardır [yorum].
- Tahta damarı tek resim gibi yüzeye yapışıktır; kanadın kenarında kalınlık ve pah yoktur (`03-nesne.png` kanat) [yorum].
- Su düz ayna gibidir: kayanın yansıması net bir üçgendir, dalga onu kırmaz (`04-mekan.jpg` x1500 y650) [yorum].
- Mekân küçük işlenmiştir: 1080 satırda bir piksel **2.76 px** eder, yani kare 608x392'dir (`04-mekan.jpg`; `kit/riven-ic.jpg` aynı) [ölçüldü].
- Az renkli palet yüzünden gökte ve bulutta nokta serpme (dithering) görünür (`04-mekan.jpg` x1400 y150) [yorum].
- `01-yuz.png` ve `03-nesne.png` üstündeki düzenli noktalar dergi baskısının tramıdır, tarzın parçası değildir, taklit etme [yorum].

## 2B'de kodla yapmak için
1. Figürü elips ve borulardan kur; kenarı temiz tut, kontur çekme [yorum].
2. Her parçaya küre gibi yumuşak geçiş ver: #FEB661 → #6F3D20, sonra siyaha yakın bitir [ölçüldü].
3. Parlamayı yumuşak kenarlı oval leke yap; tende #FEFF73, mavide #0142FE kullan, saf beyaz koyma [ölçüldü].
4. Düşen gölgeyi keskin kenarlı ve tek ton çiz (#884C2B) [ölçüldü].
5. Tahta ve taşta tek bir döşeme dokuyu ölçeğini değiştirmeden bütün yüzlere yapıştır [yorum].
6. Mekânı 608x392 çiz, ortaya tek nesne koy, insan koyma; en yakın komşu ile büyüt [ölçüldü].
7. Mekânda renkleri 256'ya indir ve nokta serpme uygula [yorum].
8. Karakter fonunu beyazdan griye düz geçiş yap (`kit/mario-kosu.jpg`) [yorum].

## Blender'da 3B yapmak için
1. `UV Sphere`, `Cylinder` ve `NURBS` benzeri `Subdivision Surface` ile kur; parçaları iç içe sok, `Boolean` ya da `Remesh` ile kaynaştırma [yorum].
2. Malzemeyi eski Phong gibi kur: `Diffuse BSDF` + `Glossy BSDF` (`Roughness` 0.35-0.45), `Add Shader` ile topla, `Fresnel` kullanma (denenmedi) [yorum].
3. `Glossy` rengini nesnenin kendi renginden seç: tende #FEFF73, tulumda #0142FE; parlama beyaza kaçmaz (denenmedi) [yorum].
4. Işık: önde üstte tek `Point` ya da `Sun`, `Radius`/`Angle` 0 (sert düşen gölge); yanda daha zayıf ikinci ışık (ayakkabıda iki ayrı parlama var: `kit/mario-kosu.jpg` x840 y2650 ve sağı), dünya rengi siyah (denenmedi) [yorum].
5. `EEVEE`'de `Raytracing` kapalı kalsın, `Cycles`'ta karakter için `Diffuse` ve `Glossy` sıçramayı 0 yap: dolaylı ışık olmasın (denenmedi) [yorum].
6. Dokuyu döşe: ahşap ve taşta tek küçük `Image Texture`, `Box` izdüşümü, aynı ölçek; kürkte ince `Noise` → `Bump` ve renk, saç parçacığı yok (denenmedi) [yorum].
7. Su için düz düzlem, `Glossy` `Roughness` 0 ve altına parlak mavi yeşil doku (#3DD1D3, #BAEB9C) karıştır; dalga ekleme. Yansıma için bu sahnede `Cycles` `Glossy` sıçramayı 1 yap, `EEVEE`'de suya `Light Probe` > `Plane` koy (denenmedi) [yorum].
8. `View Transform` `Standard` olsun ki parlama kesilip patlasın; mekânı 608x392 render al, `Filter Size` 0.5 px, sonra en yakın komşu ile büyüt (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Kusursuz elips formlar üstünde yumuşak kenarlı, renkli parlama (#FEFF73) [ölçüldü].
2. Dolgusuz ışık: gölgenin siyaha kapanması (#020002) ve sert düşen gölge [ölçüldü].
3. Önceden işlenmiş, insansız, sabit bakışlı mekân [kaynakta yazıyor].

## Bozan 3 hata
1. Çevre yansıması, temas gölgesi ve yumuşak dolaylı ışık eklemek: 11'e ya da bugünün stüdyo render'ına kayar [yorum].
2. Poligonu köşeli ve dokuyu pikselli yapmak: 8'e (PS1–N64) kayar; burada model yüksek ayrıntılıdır, küçük olan yalnız mekân karesidir [yorum].
3. Yüzeye kir, aşınma ve rastgelelik koymak: temiz ve boş his kaybolur [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.png`: burnun kusursuz elipsine ve şapka altındaki sert gölge sınırına bak; baskı noktasını sayma [yorum].
- `02-vucut.png`: dudaktaki sarı parlamaya ve çene altının tam siyah olmasına bak [yorum].
- `03-nesne.png`: tahta dokusunun tekrarına ve çemberdeki tek gri parlamaya bak [yorum].
- `04-mekan.jpg`: boş iskeleye, boyalı gibi duran suya ve piksel serpmesine bak [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: yan görünüş.** Donkey Kong'un tam yandan görseli yok; tam yan yalnız başka bir karakterde (Diddy Kong) bulundu, onun yerine konmadı.
- `gorunus/on.png` erken sürüm render'dır, ışığı mor dolguludur ve `gorunus/arka.png` ile boyu tam eşit değildir (yaklaşık 800 ve 890 px).
- `kafa_boy`, `goz_yuz` ve `el_yuz` boş: ayakta dik duran, elleri açık bir figür ve düz duran bir insan yüzü yok.
- Listedeki Grim Fandango, Oddworld, ENA ve Felvidek örneklenmedi; aday klasöründe görselleri yok. Arama notuna göre Grim Fandango siyah çerçeveli, Abe 640x480, Felvidek adresi yanlıştı. Kart dönemin başka işlerine dayanır.
- `01-yuz.png` ve `03-nesne.png` basılı sayfadan taranmıştır; tram noktaları renk ortalamasını etkiler. Bu yüzden ten renkleri temiz olan `kit/mario-kosu.jpg`'den alındı.
- `01-yuz.png` Super Mario 64 çizimleri arasında kayıtlıdır; hangi basılı yayından tarandığı bilinmiyor, 1996 oyunun yılıdır.
- `kit/orman-sandik.jpg` aslında iki parçalı bir baskının sağ yarısıdır.
- Donkey Kong görsellerinin dosya sayfası kayıtta yok, sitenin ana adresi yazıldı.
