# 59 - Fiziksel Piksel, Falling-Sand Estetiği (Falling Sand / Physical Pixel)
- Aile: Piksel Voxel ve Düşük Çözünürlüklü Retro [yorum]
- Tek cümlede tarz: piksel sabit resmin parçası değil, tek başına akan, yanan, eriyen, donan ya da patlayan bir parçacıktır [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 56 (Pixel Art) ressamın tek tek koyduğu, yeri değişmeyen piksellerdir; kenarı seçilmiş, rengi sınırlıdır. 59'da kenarı fizik belirler: yığın basamaklanır, sıvı düz yüzey bulur, alev tek tek hücre bırakır ve hücrelerin üstüne piksele oturmayan yumuşak ışık biner (`01-ornek.jpg`, `kit/sunak-isigi.jpg`) [yorum].

Işığı iki ayrı dünya var: **karanlık mağara** (`01-ornek.jpg`, `03-ornek.jpg`) ve **açık çöl** (`04-ornek.jpg`). `02-ornek.jpg` ise ışıksız simülasyon tahtasıdır, renk doğrudan maddeden gelir [yorum].

## Oran
- Uygulanmaz: efekt tarzı. Karakter birkaç hücrelik lekedir, asıl konu maddedir [yorum].
- Ölçü birimi hücredir: `01-ornek.jpg`'de bir hücre **4.5 px**, yani kare **427x240** hücredir [ölçüldü].

## Form
- Uygulanmaz: efekt tarzı. Form elle çizilmez, hücrelerin birikmesinden doğar [yorum].
- Köşelilik 0.80: her kenar kare basamaktır; yuvarlak görünen tek şey ışık ve dumandır [yorum].
- Ayrıntı 0.85: bilgi tek hücrededir; aynı maddenin hücreleri birbirinden az farklı tondadır (`01-ornek.jpg` toprak, `04-ornek.jpg` kum) [yorum].
- Madde davranışıyla tanınır: kum düz sırt ve tek tek dökülen tane bırakır, sıvı dikey ip gibi iner, alev duvara tırmanır (`04-ornek.jpg`, `03-ornek.jpg`, `kit/alev-yakin.jpg`) [yorum].
- Kum hücresi **4.0 px**'dir; sırttan yükselen küçük çıkıntı yalnız iki hücre enindedir (`04-ornek.jpg` x568-x577, y479) [ölçüldü].
- The Powder Toy'da hücre çok daha küçüktür, yaklaşık **1.8 px**; bu yüzden ateş bulut gibi okunur (`02-ornek.jpg`) [ölçüldü].

## Gölge ve ışık
- Basamaklı gölge yoktur (golge_ton 0), yumuşaklık 0.80: ışık yanan maddenin çevresine kesintisiz yayılır [yorum].
- Işık hücreye oturmaz: merkezden **53 hücre** uzakta parlaklık **%25**'e iner ve arada basamak görülmez (`kit/sunak-isigi.jpg` x920-x1160) [ölçüldü].
- Mağarada karanlık baskındır: `01-ornek.jpg`'nin **%82**'si, `03-ornek.jpg`'nin **%82**'si parlaklığı 20'nin altında kalan alandır; `01-ornek.jpg`'de 80'in üstü yalnız **%0.7** [ölçüldü].
- Alev arka duvarı **#49250F** (`01-ornek.jpg` x600 y900) ve ahşabı **#5D3D1C** (x925 y700) yapar; ışık almayan toprak **#171109** (x1250 y350), boşluk **#080707** (x1700 y400) kalır [ölçüldü].
- Çölde ışık her yeri kaplar, yalnız kazılmamış yer altı kapkaradır: karenin **%40**'ı (`04-ornek.jpg`) [ölçüldü].
- Kenar ışığı 0.00: kenar parlıyorsa orada yanan hücre vardır [yorum].

## Çizgi
- Kontur 0: `01-ornek.jpg`, `02-ornek.jpg` ve `03-ornek.jpg`'de madde kenarına çizgi çekilmez, komşu renk yeter [yorum].
- Ayrıksı örnek `04-ornek.jpg`: kum yığınının dışını ve havadaki tek taneyi ince koyu bir halka çevirir. Çizgi maddeyle birlikte yer değiştirir gibi durur [yorum].
- Tek hücrelik iz çizgi yerine geçer: sızan kan, kıvılcım ve sarmaşık (`03-ornek.jpg`, `01-ornek.jpg`) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **41.3/100**, parlaklık **29.8/100**, kontrast (V p95 eksi p5) **99.6/100** [ölçüldü].
- Kodla ayrılan ana renkler: #040304 (%42.3), #1B1411 (%21.3), #FAD28B (%10.0), #45301D (%9.0), #D1A663 (%6.2), #FFFFFF (%4.6) [ölçüldü].
- Renk maddenin adıdır. Alev içte **#FEC245** (`01-ornek.jpg` x720 y605), gövdede **#F17331** (x755 y876) [ölçüldü].
- Sıvılar tek bakışta ayrılır: pembe **#E85994** (`03-ornek.jpg` x1290 y730), kan **#90080D** (x1490 y552); parlayan mantar **#28A6C5** (x987 y449) [ölçüldü].
- Aynı karede sakin taş **#645346** (`03-ornek.jpg` x715 y450), pembe ışık alan toprak **#552923** (x1400 y790) [ölçüldü].
- Su yüzeyde **#56B5EB** (`04-ornek.jpg` x1000 y250), dipte **#182F78** (x1000 y325); derinlik renkle anlatılır [ölçüldü].
- Kum **#F2D55B** (`04-ornek.jpg` x480 y495), gökyüzü **#F9D189** (x200 y200), güneş **#FFFFFF** (x600 y160), ışın **#FC1705** (x1240 y660) [ölçüldü].
- Patlama beyazdan dışa doğru sıralanır: **#FFFFFF** (`02-ornek.jpg` x705 y560), **#FEFF28** (x925 y370), **#FE4101** (x186 y400), **#8000D7** (x272 y304). Duman **#6765AF** (x584 y159), boşluk **#000000** (x605 y250) [ölçüldü].

## Yüzey
- Doku 0.70: fırça ya da kumaş dokusu değil, hücreden hücreye küçük ton farkıdır [yorum].
- Bir maddenin içi düz renk değildir ama kontrastı düşüktür; ton farkı komşu maddeyle farktan hep küçük kalır (`04-ornek.jpg` kum) [yorum].
- Ahşap ve tuğla gibi katılarda desen vardır, akan maddede desen yoktur (`01-ornek.jpg` sütun, `04-ornek.jpg` piramit) [yorum].
- Yüzey kırılabilir görünür: kenarda eksik hücreler, altında dökülmüş taneler bulunur (`kit/alev-yakin.jpg`) [yorum].

## 2B'de kodla yapmak için
1. Izgara kur: 427x240 hücre; her hücre madde numarası, ton kayması ve ömür tutsun [ölçüldü].
2. Her adımda alttan üste tara. Kum: altı boşsa in, doluysa sol alt ya da sağ alta kay. Sıvı: buna ek olarak yana ak [yorum].
3. Alevi yanıcı komşuya olasılıkla sıçrat, ömrü bitince sil ya da dumana çevir; duman yukarı çıksın [yorum].
4. Hücre doğarken tonunu bir kez rastgele oynat ve hücreyle taşı; her karede yeniden seçme, yoksa titrer [yorum].
5. Maddeleri renkle ayır: kum #F2D55B, su #56B5EB, kan #90080D, alev #FEC245 ve #F17331 [ölçüldü].
6. Izgarayı kenar yumuşatmadan 4.5 kat büyüt [ölçüldü].
7. Işığı ayrı katmanda, büyük boyutta ve bulanık hesapla: yarıçap 53 hücrede %25'e insin; sonra hücrelerin üstüne çarp ve topla [ölçüldü].
8. Işık değmeyen yeri #171109 ile #080707 arasına indir; mağarada karenin %82'si koyu kalsın [ölçüldü].

## Blender'da 3B yapmak için
1. Simülasyonu Blender'da baştan kurma; ızgarayı Python'da hesapla, her kareyi görüntü dizisi olarak kaydet [yorum].
2. Diziyi düz bir levhaya `Image Texture` ile bağla, okumayı `Closest` yap [yorum].
3. Hacim istenirse her dolu hücreye geometry nodes ile küp yerleştir; küpü 7'ye (Voxel) kaydırmamak için tek sıra derinlikte tut (denenmedi) [yorum].
4. Alev ve parlayan sıvı hücrelerini `Emission` yap; rengi #F17331 ve #E85994 gibi maddeden al [ölçüldü].
5. Yumuşak ışığı compositor'da `Glare` düğümüyle ekle; hücre keskin, ışık bulanık kalsın (denenmedi) [yorum].
6. Kamerayı `Orthographic` kur ve hücreyi ekranda tam sayı piksele denk getir; 4 ya da 5 px iyi başlangıçtır (denenmedi) [yorum].
7. Küçük deneme için simulation zone içinde noktayı aşağı taşı, konumu her adımda ızgaraya yuvarla (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Tek boy hücre ızgarası: `01-ornek.jpg`'de her madde 4.5 px'e oturur [ölçüldü].
2. Maddenin davranışı görünür: dökülen tane, sızan ip, sıçrayan alev (`04-ornek.jpg`, `03-ornek.jpg`, `01-ornek.jpg`) [yorum].
3. Keskin hücrenin üstünde yumuşak ışık (`kit/sunak-isigi.jpg`) [yorum].

## Bozan 3 hata
1. Alevi ya da suyu hazır kare animasyonu olarak çizmek: 56'ya (Pixel Art) döner [yorum].
2. Işığı da hücreye bölmek ya da hiç koymamak: sahne düz bir tabloya benzer [yorum].
3. Bütün maddelere aynı ton gürültüsünü vermek: kum, taş ve toprak birbirine karışır [yorum].

## Görsellerde nereye bakmalı
- `01-ornek.jpg`: sütunun solunda tırmanan alevin hücre hücre kopmasına ve çevresindeki kahverengi ışığa bak [yorum].
- `02-ornek.jpg`: beyazdan sarıya, turuncuya ve mora geçen patlamaya, etrafa saçılan tek noktalara bak [yorum].
- `03-ornek.jpg`: pembe sıvının dikey ipler hâlinde inişine ve altındaki toprağı boyamasına bak [yorum].
- `04-ornek.jpg`: bandın üstündeki kum yığınının düz sırtına, sağ ucundan dökülen halkalı tanelere bak [yorum].

## Eksik ya da emin olunmayan
- Tarzın özü harekettir; durağan karede ancak izi görülür. Akma hızı ve kural sayısı ölçülmedi, 2B adımlarındaki kurallar yorumdur.
- Dört görselin ikisi Noita'dan; destek görselleri de öyle.
- `02-ornek.jpg` ekran görüntüsü yeniden boyutlandırılmış: hücre ölçüsü doğrudan görülmedi, örtüşme deseninden hesaplandı. Kenarındaki arayüz kesildi.
- `04-ornek.jpg`'de gökyüzü, tepeler ve makineler simülasyon değil sabit çizimdir; erken erişim oyunudur, görünümü değişebilir.
- Sandustry'nin koyu halkası yüzünden kontur kararı tartışmalı; dört örneğin üçüne bakılarak 0 yazıldı.
- Yüz ve vücut ölçülmedi; efekt grubunda gerekmez.
