# 62 - LiDAR / Nokta Bulutu ve Sonar (LiDAR Point Cloud & Sonar)
- Aile: Veri Sensör Teknik Arayüz ve Bilimsel Görselleştirme [yorum]
- Tek cümlede tarz: dünya yüzey ya da poligon olarak değil, yalnız renkli lazer tarayıcı noktalarıyla ya da duvardan seken ses dalgalarıyla görünür olur [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 61 (Vektör Tel Kafes) formun kenarını çizgiyle verir; 62'de kenar çizgisi yoktur, form yüzeye saçılmış noktanın sıklığından çıkar ve taranmayan yer siyah kalır [yorum].
- 22'den (Noktalama ve Gravür) farkı: orada koyu nokta açık kâğıtta gölge yapar; burada nokta ışıktır, sıklığı gölgeyi değil taramanın yoğunluğunu, rengi de uzaklığı söyler (`02-ornek.jpg`) [yorum].

İki kol var: **nokta bulutu** (`01-ornek.jpg`, `02-ornek.jpg`, `03-ornek.jpg`) ve **ses yankısı** (`04-ornek.jpg`, `kit/sonar-yankisi.jpg`; nokta yok, seken düz ışın var). Bir karede ikisini karıştırma [yorum].

## Oran
- Uygulanmaz: efekt tarzı [yorum].
- Gerçek ölçü bozulmaz: ağaç, sandal ve kemer gerçekçi orandadır, tarz yalnız yüzeyi siler (`01-ornek.jpg`) [yorum].
- İnsan da ölçüsünü korur; yüzde göz ve ağız kaybolur, çene ile yaka çizgisi nokta sıklaştığı için kalır (`kit/nokta-bulutu-kisi.png`) [yorum].

## Form
- Uygulanmaz: efekt tarzı [yorum].
- Köşelilik 0.35: formun kendisi değişmez, kenarı nokta saçıldığı için tüylü biter (`03-ornek.jpg`) [yorum].
- Ayrıntı 0.65: ince parça ancak sık tarandığında görünür; iskelenin korkuluğu okunur, kaya düz bulut kalır (`03-ornek.jpg` x950 y460) [yorum].
- Kenar iki durumda belirir: yüzey bakışa yan döndüğünde noktalar üst üste biner (`01-ornek.jpg` kemerin sağ kenarı x1630) ya da yüzey kırıldığında (`02-ornek.jpg` tünel halkaları) [yorum].
- Öndeki nesne arkasındaki noktayı keser ve düz kenarlı siyah bir gölge bırakır (`02-ornek.jpg` x200-x820 arası eğik sınır) [yorum].
- Yankı kolunda form hiç çizilmez: koridorun duvarı, ışınların kırıldığı köşelerin dizilmesinden anlaşılır (`04-ornek.jpg` y190 ve y860) [yorum].

## Gölge ve ışık
- Gölge yok (golge_ton 0): yüzey ışık almaz, nokta kendisi yanar. Yumuşaklık 0.00, kenar ışığı 0.00 [yorum].
- Derinliği renk verir. Tünelin merkezinden dışa renk açısı **226°, 104°, 73°, 51°, 8°** (`02-ornek.jpg`; yarıçap 100, 175, 250, 325, 400 px'ten başlayan halkalar) [ölçüldü].
- Yani uzak mavi, orta yeşil, yakın kırmızıdır; aradaki sarı ve turuncu dar bir bantta geçer [yorum].
- LiDAR Exploration Program'da renk uzaklığı değil malzemeyi söyler: su turkuaz **#01FEFD**, yakın çimen sarı **#FEFE00** (`01-ornek.jpg`) [ölçüldü].
- Orada uzaklığı parlaklık verir: öndeki ağaç parlak, arkadaki orman aynı renk ailesinde soluktur (`01-ornek.jpg`) [yorum].
- Haritada tek renk vardır: sık nokta **#78F6FE**, seyrek nokta **#2972A7** (`03-ornek.jpg`) [ölçüldü].
- Yankı kolunda zaman parlaklıktır: ayak izleri yeniden eskiye **#DCDCDC**, **#A6A6A6**, **#838383**, **#5E5E5E** (`04-ornek.jpg`) [ölçüldü].

## Çizgi
- Nokta bulutunda kontur yok [yorum].
- Yankı kolunda çizgi vardır ama kontur değildir: ses ışınıdır. Eni **5.75 px** (`04-ornek.jpg`) ve **3.75 px** (`kit/sonar-yankisi.jpg`) [ölçüldü].
- Bir ses **80** eşit aralıklı ışın yayar, yarıçapı **271 px** (`kit/sonar-yankisi.jpg`); yürürken çıkan ses **20** ışındır (`04-ornek.jpg`) [ölçüldü].
- Yeni ışının parlaklığı **%62**, duvardan sekmiş ışınınki **%39** (`04-ornek.jpg`) [ölçüldü].
- Işın düzdür, eğilmez; duvarda ayna gibi kırılır ve ucu küt biter (`04-ornek.jpg`) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **39.9/100**, parlaklık **14.0/100**, kontrast (V p95 eksi p5) **71.0/100** [ölçüldü].
- Kodla ayrılan ana renkler: #000000 (%68.2), #271902 (%11.7), #093A42 (%5.4), #587303 (%3.9), #8B0801 (%3.8), #167180 (%2.9) [ölçüldü].
- Karenin büyük bölümü siyahtır: V 10 altı pikseller **%56**, **%40**, **%85**, **%93** (`01-ornek.jpg` ... `04-ornek.jpg` sırasıyla); boş gök **#000000** [ölçüldü].
- Derinlik renkleri tek tek: **#193FC9** (tünel içi), **#18D37F**, **#1DED34**, **#86B80C** (`02-ornek.jpg`), en yakın kaya **#F44803** (`kit/scanner-figur.jpg`) [ölçüldü].
- Tünelin dibi mavinin de altına iner: **#000031** (`02-ornek.jpg`) [ölçüldü].
- Tehlike kırmızısı yankı kolunda tek renktir: **#88010D**, sönerken **#330106** (`04-ornek.jpg`) [ölçüldü].
- Üst üste binen nokta beyaza patlar: sandalın burnu **#FFFEFF** (`01-ornek.jpg`) [ölçüldü].
- Arayüz tek sarıdır: seçili düğme **#FFFF00** (`03-ornek.jpg`) [ölçüldü].

## Yüzey
- Doku 0.95: yüzey noktanın kendisidir, noktanın arası boştur [yorum].
- Nokta yakında büyüktür: zemin **13 px**, su **5 px**, ağaç tepesi **3 px** (`01-ornek.jpg`) [ölçüldü].
- Tünelde yakın duvar noktası **16 px**, tavan **10 px**; en yakın iki nokta arası **13.5 px**'ten tünel içinde **7.0 px**'e iner (`02-ornek.jpg`) [ölçüldü].
- Yakın nokta yumuşak kenarlı bir ışık topudur, uzak nokta tek pikseldir (`02-ornek.jpg` sağ üst köşe ile tünel içi) [yorum].
- Diziliş iki türlüdür: oyunlarda rastgele saçılır (`02-ornek.jpg`), gerçek tarayıcıda satır ve sütun hâlinde dizilir (`kit/nokta-bulutu-kisi.png`, nokta **2 px**) [ölçüldü].
- Izgaralı dizilişte form, sıraların eğilmesinden okunur (`kit/lazer-nokta-bust.jpg` alın ve yanak) [yorum].
- Elde tutulan alet tek dolu yüzeydir: düz siyah ya da kırmızı lambayla **#FD0000** aydınlanır (`02-ornek.jpg`) [ölçüldü].

## 2B'de kodla yapmak için
1. Zemini #000000 yap. Sahneyi göstermeden derinlik haritası olarak hesapla [ölçüldü].
2. Yüzeye rastgele nokta at; aralık yakında 13.5 px, uzakta 7.0 px olsun. Bazı bölgeleri taranmamış bırak [ölçüldü].
3. Nokta çapını derinliğe bağla: yakın 16 px, orta 5 px, uzak 3 px; yakındakine yumuşak kenar ver [ölçüldü].
4. Rengi derinlikten seç: renk açısı uzakta 226°, sonra 104°, 73°, 51°, en yakında 8° [ölçüldü].
5. Noktaları toplayarak (additive) bas; kenarda biriken noktalar kendiliğinden parlasın, ayrıca kontur çizme [yorum].
6. Yankı kolunda: kaynaktan 20 ışın çıkar, duvarda yansıt, her sekmede parlaklığı %62 değerinden %39 değerine düşür [ölçüldü].
7. Tehdidi aynı ışın demetiyle ama #88010D renginde çiz [ölçüldü].

## Blender'da 3B yapmak için
1. Sahneyi düz modellerle kur, doku ve UV gerekmez; model yalnız nokta taşıyıcısıdır [yorum].
2. `Geometry Nodes`: `Distribute Points on Faces` (`Poisson Disk`), ardından `Set Point Radius` ve noktaya malzeme için `Set Material` (denenmedi) [yorum].
3. Taramayı gerçek yap: kameradan `Raycast` ile ışın at, yalnız ışının ilk çarptığı yere nokta koy; arkada kalan yüzey kendiliğinden siyah kalır (denenmedi) [yorum].
4. Noktaya `Emission` ver; `Camera Data > View Z Depth` değerini `Color Ramp`e bağla: #F44803, #86B80C, #1DED34, #18D37F, #193FC9 [ölçüldü].
5. `World` rengini tam siyah yap, hiç lamba koyma [yorum].
6. Nokta yarıçapını dünyada sabit tut; yakında büyümesini kamera perspektifi versin (denenmedi) [yorum].
7. `View Transform` `Standard` olsun; `Glare` çok zayıf kalsın, güçlü parlama noktaları birbirine yapıştırır (denenmedi) [yorum].
8. Sönmeyi animasyonla ver: noktanın yaşını sakla, yaşla `Emission Strength` değerini düşür (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Yüzey yok, yalnız nokta ya da ses ışını var [kaynakta yazıyor].
2. Taranmayan yer tam siyah kalır: karenin %40 ile %93 arası boştur [ölçüldü].
3. Rengin ya da parlaklığın bir bilgi taşıması: uzaklık (226° mavi → 8° kırmızı), malzeme ya da zaman [ölçüldü].

## Bozan 3 hata
1. Noktaların altına hafif aydınlık yüzey koymak: tarama hissi biter, sıradan karanlık sahne olur [yorum].
2. Her yeri eşit sıklıkta doldurmak: boşluk kalmaz, nokta doku kaplamasına döner [yorum].
3. Rengi rastgele dağıtmak: tünelde derinlik okunmaz, kare konfeti gibi görünür [yorum].

## Görsellerde nereye bakmalı
- `01-ornek.jpg`: aynı karede üç nokta boyuna, yani çimene, suya ve ağaca bak [yorum].
- `02-ornek.jpg`: kırmızıdan maviye geçen halkalara ve aletin kestiği eğik siyah sınıra bak [yorum].
- `03-ornek.jpg`: kubbenin içinden iskelenin görünmesine bak; dışarıdan bakınca nokta bulutu saydamdır [yorum].
- `04-ornek.jpg`: ışının duvarda kırılmasına, ayak izlerinin eskidikçe sönmesine ve kırmızı tehdide bak [yorum].

## Eksik ya da emin olunmayan
- Efekt tarzıdır; yüz, vücut, ön, yan ve arka görünüş aranmadı.
- Tarz listesindeki Perception (yankıyla görünen 3B ev) örneklenmedi; elde görseli yok.
- Nokta eni yarım parlaklıktan ölçüldü; birbirine değen noktalarda değer büyür, `01-ornek.jpg` zemini ve `02-ornek.jpg` yakın duvarı bu yüzden kabadır.
- `kit/lazer-nokta-bust.jpg` ekran görüntüsü değil, büste düşürülen lazer noktalarının fotoğrafıdır; yalnız diziliş için kullan.
- İki Commons görselinin çekeni ve yılı bilinmiyor; sayfa adresi dosya adından yazıldı, sayfa açılmadı.
- `02-ornek.jpg` halka ölçümünde merkez gözle seçildi; renk açısı sırası kesin, yarıçaplar kabadır.
