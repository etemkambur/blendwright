# 52 - Glitch Art ve Datamoshing (Glitch Art & Datamoshing)
- Aile: Dönem Medyası Analog Bozulma ve Retro-Fütürizm [yorum]
- Tek cümlede tarz: dijital sıkıştırma kırılması, birbirine akan pikseller ve kırmızı, yeşil, mavi kanal kayması bilerek sanat diline çevrilir [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 45 (VHS) bandın analog hatasıdır; renk yumuşak yayılır ve sınırı seçilmez. 52'de hata sayısaldır: kanal tam **4 px** kayar ve kopyanın kenarı keskin kalır (`01-ornek.jpg`), kopan parça **20x14 px**'lik köşeli bloktur (`04-ornek.jpg`) [ölçüldü].

Üç ayrı bozulma var: **kanal kayması** (`01-ornek.jpg`, `03-ornek.jpg`), **piksel akması** (`02-ornek.jpg`), **blok ve ağ kırılması** (`04-ornek.jpg`, `kit/kirik-bas.jpg`). Her karede birini baskın tut [yorum].

## Oran
- Uygulanmaz: efekt tarzı. Bozulma her oranda figürün ya da ekranın üstüne biner [yorum].

## Form
- Uygulanmaz: efekt tarzı. Alttaki form ne olursa olsun önce tanınır, sonra bozulur [yorum].
- Köşelilik 0.80: kopan parça kare, yırtık kenar basamaklı, delik üçgendir; yalnız akan bölgeler yuvarlaktır (`04-ornek.jpg`, `02-ornek.jpg`) [yorum].
- Ayrıntı 0.75: bozuk bölgede kum gibi küçük parça, yanında boş ve düz alan bulunur (`04-ornek.jpg`) [yorum].
- Harfler **5.6 px**'lik karelerden kuruludur; bu ızgara bozulmanın da ölçüsüdür (`01-ornek.jpg` y310-y349, 7 satır) [ölçüldü].
- Model kırıldığında yüzey kabuk gibi parçalanır, içi boş ve siyah görünür (`kit/kirik-bas.jpg`) [yorum].

## Gölge ve ışık
- Basamak sayısı yoktur (golge_ton 0), yumuşaklık 0.50: kaynak görüntünün gölgesi neyse o kalır, sonra parçalanır [yorum].
- Işık alttaki sahneden gelir; bozulma ışığı izlemez, üstünden geçer (`02-ornek.jpg`) [yorum].
- Işık almayan blok yüzü **#323232** (`02-ornek.jpg` x1600 y600), parlama merkezi **#E8E8E8** (x900 y790), boşluk **#000000** (x420 y1000) [ölçüldü].
- Kanal kayan yüzde gölge siyaha değil zemin rengine düşer: göz çukuru **#C30503** (`03-ornek.jpg` x900 y430), zemin **#FE0000** (x200 y500) [ölçüldü].
- Kenar ışığı 0.00: kenardaki renkli şerit ışık değil, kaymış kanaldır [yorum].

## Çizgi
- Çizilmiş kontur yoktur; kenarı kanal kayması belirginleştirir [yorum].
- Beyaz yazının solunda kırmızı, sağında camgöbeği kopya durur; aralık gövde yazısında **4 px**, vurgulu satırda **7 px**'dir (`01-ornek.jpg` x372-x376 ve x985-x992) [ölçüldü].
- Yüzde kayma görüntü eninin **%1.1**'i kadardır (`03-ornek.jpg` sağ kulak, y150, x1420-x1441) [ölçüldü].
- Ekranı kesen koyu yatay şerit yüksekliğin **%4.7**'sidir ve üst kenarında kesik beyaz çizgi bırakır (`01-ornek.jpg` y807-y858) [ölçüldü].
- Kırık ağın kenarında kesik kesik beyaz noktalar dizilir (`04-ornek.jpg` sağ üçgenler) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **25.5/100**, parlaklık **41.3/100**, kontrast (V p95 eksi p5) **97.6/100** [ölçüldü].
- Kodla ayrılan ana renkler: #252525 (%26.6), #0B0C0B (%22.3), #FE0000 (%16.8), #4A4A48 (%10.7), #7B7B7A (%8.9), #A1A7A9 (%6.4) [ölçüldü].
- Taban renksizdir: ekran **#232323** (`01-ornek.jpg` x1120 y250), akan zemin **#7E7E7E** (`02-ornek.jpg` x900 y560), kırık doku **#898989** (`04-ornek.jpg` x720 y300) [ölçüldü].
- Renk yalnız hatadan doğar ve saf kanala yakındır: camgöbeği **#17CBC0** (`01-ornek.jpg` x1227 y930), **#03F0FD** (`03-ornek.jpg` x1405 y150), yeşil **#03FA05** (x1406 y123), sarı **#DDCD00** (x1385 y60) [ölçüldü].
- Tek bir işaret rengi seçilir: ok **#14FF1C** (`01-ornek.jpg` x1000 y500), simge **#FFFFFF** (x915 y912) [ölçüldü].
- Bozulmayan çerçeve sıcak ve sakindir: **#D3AA68** (`01-ornek.jpg` x60 y1040); bozulma onun içinde kalır [ölçüldü].
- Kırık modelde açık yüzey **#AFB8C9** (`kit/kirik-bas.jpg` x760 y520), hata rengi mor **#A04DAD** (x930 y1030) [ölçüldü].

## Yüzey
- Doku 0.85: yüzey malzemeyi değil dosya hatasını gösterir [yorum].
- Kopmuş blok **20x14 px**, tek tona yakın **#313131**; komşusuyla arasında geçiş yoktur (`04-ornek.jpg` x291 y433) [ölçüldü].
- Akan bölgede pikseller aşağı doğru iz bırakır; tek iz görüntü yüksekliğinin **%11**'i kadardır (`02-ornek.jpg` x860-x880, y345-y460) [ölçüldü].
- Üçgen deliğin içi **#191919**'dir ve ince yatay dikey çizik taşır (`04-ornek.jpg` x1100 y900) [ölçüldü].
- Keskin geometri ile erimiş alan yan yana durur; akma bir yerde biter ve köşeler geri gelir (`02-ornek.jpg` sağ blok) [yorum].

## 2B'de kodla yapmak için
1. Önce temiz bir kare çiz ve ayrı katmanda sakla; bozulmamış hâli olmadan hata okunmaz [yorum].
2. Tabanı renksiz tut: koyu #232323, orta #7E7E7E [ölçüldü].
3. Kırmızı kanalı sola, mavi ile yeşili sağa kaydır; toplam aralık yazıda 4 px, vurguda 7 px olsun. Kopyayı bulanıklaştırma [ölçüldü].
4. Büyük figürde aralığı görüntü eninin %1.1'i yap ve arkaya #FE0000 gibi tek düz renk koy [ölçüldü].
5. Rastgele yatay dilimleri yana it; bir tanesini %4.7 yükseklikte koyu şerit olarak yazının üstüne bindir [ölçüldü].
6. Görüntüyü 20x14 px'lik kutulara böl, kümeler hâlinde bazılarının yerini değiştir ya da ortalama rengine düşür [ölçüldü].
7. Akma için: seçilen kutuların pikselini önceki karenin hareket yönünde %11 kadar sürükle, zemini yenileme [ölçüldü].
8. Karenin en az üçte birini temiz bırak ki göz neyin bozulduğunu anlasın [yorum].

## Blender'da 3B yapmak için
1. Modeli ve sahneyi temiz kur; bozulmayı ayrı bir son adım yap [yorum].
2. Kanal kayması: compositor'da `Separate Color`, kırmızı kanala `Translate` ile yatay kayma, sonra `Combine Color`; kayma kare eninin %1.1'i [ölçüldü].
3. Ağ kırılması: geometry nodes'da `Split Edges` uygula, yüzleri gürültüye bağlı `Set Position` ile dışarı it, bir kısmını `Delete Geometry` ile sil (denenmedi) [yorum].
4. Kırık kenara kesik nokta: silinen sınırın kenarını eğriye çevir, üstüne küçük beyaz küpler diz (denenmedi) [yorum].
5. Blok hatası: doku koordinatını `Snap` ile kareye yuvarla, gürültü eşiğinin üstünde başka koordinata atla (denenmedi) [yorum].
6. Gerçek datamosh Blender'da değil videoda olur: render'ı sıkıştırılmış videoya çevir, ara tam kareleri sil, hareket bilgisi eski resmi sürüklesin (denenmedi) [yorum].
7. Dokuyu `Closest` ile oku ve kenar yumuşatmayı kapat; yumuşayan blok VHS'e kayar [yorum].
8. Bozulmayı zamana bağla: çoğu karede temiz, birkaç karede kırık (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Keskin kenarlı kanal kayması: bir yanda kırmızı, öbür yanda #17CBC0 [ölçüldü].
2. Kareye oturan kopma: köşeli blok, yatay dilim ya da üçgen delik (`04-ornek.jpg`) [yorum].
3. Altta tanınan bir şey: yazı, yüz ya da oda (`01-ornek.jpg`, `03-ornek.jpg`) [yorum].

## Bozan 3 hata
1. Kaymayı yumuşatmak, tarama çizgisi ve gren eklemek: 45'e (VHS) döner [yorum].
2. Bütün kareyi aynı güçte bozmak: hata değil desen gibi görünür [yorum].
3. Her yere rastgele neon renk serpmek: burada renk kanalların ayrılmasından gelir, süs değildir [yorum].

## Görsellerde nereye bakmalı
- `01-ornek.jpg`: yalnız harf kenarlarındaki kırmızı ve camgöbeğine, alttaki satırda kaymanın büyümesine ve yazıyı kesen koyu şeride bak [yorum].
- `02-ornek.jpg`: ortadaki zeminin aşağı akmasına, sağdaki blokta köşelerin yeniden keskinleşmesine bak [yorum].
- `03-ornek.jpg`: sağ kulakta sarı, yeşil ve camgöbeği şeritlerin üst üste sıralanışına bak [yorum].
- `04-ornek.jpg`: soldaki kopmuş kare kümesine ve sağdaki üçgen deliklerin noktalı kenarına bak [yorum].

## Eksik ya da emin olunmayan
- Adaylar zayıf: hiçbir görsel gerçek bir datamosh video karesi değil. `02-ornek.jpg` yalnız ona benziyor; akmanın sıkıştırmadan geldiği doğrulanmadı.
- `03-ornek.jpg` gerçek bir bozulma değil, 3B başa bilerek verilmiş kanal kayması; oyundan ya da filmden gelmiyor. Kırmızı zemini renk ortalamasını yükseltiyor.
- `kit/kirik-bas.jpg` ağ kırılmasını gösterir, piksel bozulmasını göstermez.
- `02-ornek.jpg` ve `04-ornek.jpg` aynı oyundan ve neredeyse renksiz; renkli blok bozulmasına örnek yok.
- Listedeki Axiom Verge ve Sludge Life için aday yoktu. İki Sketchfab modelinin yapanı ve yılı bulunamadı.
- Datamosh harekette ortaya çıkar; durağan karede yalnız izi görülür. Akma izi ölçüsü tek izden alındı.
