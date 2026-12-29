# 33 - Tek Çizgi İplik ve Yama Kumaş (Yarn & Patchwork)
- Aile: Fiziksel Malzeme El İşi Maket ve Kukla [yorum]
- Tek cümlede tarz: karakterin içi boştur, yalnız kıvrılan bir iplik hattından oluşur; çevre ise fermuar, düğme ve yama dikişiyle kurulur [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 32 (Keçe, Yün ve Dikişli Kumaş) figürü dolu bir hacim yapar; 33'te figürün içinden arkadaki kumaş görünür, hacim yalnız ipin kendi yuvarlağıdır [yorum].

İki katman ayrı kurulur: **iplik figür** (`01-yuz.png`, `02-vucut.jpg`, `kit/kirbyon.png`) ve **kumaş dünya** (`03-nesne.jpg`, `04-mekan.png`, `kit/fountain.png`) [yorum].

## Oran
- `kafa_boy` boş: Kirby ile Fluff'ta kafa ve gövde aynı halkadır, Dedede'nin saç tepesi şapkanın altındadır; ayrı kafa boyu çıkmaz [yorum].
- `goz_yuz` boş: Fluff ile Kirby yarım dönüktür ve kol ipi yüz halkasına karışır, yüzün iki kenarı aynı satırda okunmaz [yorum].
- Bunun yerine göz boyu ölçüldü: Kirby'nin gözü gövde halkasının **%27** kadarıdır (`kit/kirbyon.png` y437-y725) [ölçüldü].
- Göz dik ve uzun bir ovaldir, eni boyunun yarısından azdır; Fluff'ta bunun arkasına ayrıca geniş bir göz akı konur (`01-yuz.png`) [yorum].
- İp kalınlığı figür boyuna bağlıdır: Kirby'de **%8.2** (`kit/kirbyon.png`), Yoshi'de **%6** (`04-mekan.png`), Dedede'nin elinde **%3.5** (`02-vucut.jpg`) [ölçüldü].
- Buradan çıkan kural: figür karmaşıklaştıkça ip incelir. Kirby birkaç halkadır, Dedede'de şapka, gaga, kaftan ve davul gibi gövde sığmak zorundadır [yorum].
- El ve ayak parmaksız kapalı halkadır; el/yüz bu yüzden ölçülmedi (`02-vucut.jpg`) [yorum].

## Form
- Köşelilik 0.10: ip sert köşe yapmaz, en dar dönüşte bile küçük bir yay kalır (`kit/kirbyon.png` kol ile gövdenin birleştiği yer) [yorum].
- Ayrıntı 0.55: figürde az, kumaşta çoktur; Kirby birkaç hatla biter, arkadaki kanvasın her ilmeği görünür (`kit/kirbyon.png`) [yorum].
- Kol ayrı parça değildir: gövde ipi dışa bombe yapıp geri döner. Öteki kol ve ayaklar gövdenin arkasından geçen ikinci halkalardır (`01-yuz.png`) [yorum].
- Derinlik üst üste binmeyle anlatılır: öndeki ip arkadakini keser, kesişmede birkaç ince lif öndekinin üstüne taşar (`01-yuz.png` sol kol) [yorum].
- Yüz ayrı malzemedir: göz düz ve parlak parça, kaş kesilmiş keçe, ağız ince kahverengi ip (`01-yuz.png`) [yorum].
- Şekil değiştirme aynı ipi yeniden bükmektir; tankta gövde, namlu ve paletler yine yalnız hattır (`kit/tankbot.png`) [yorum].
- Kumaş dünyada her nesne düz bir kesimdir: tabela tek kat kalın keçedir ve onu toplu iğne tutar (`03-nesne.jpg`) [yorum].

## Gölge ve ışık
- Basamak yok, golge_ton 0; ipin altındaki gölge yumuşak kenarla dağılır, yumuşaklık 0.80 [yorum].
- Gölge gri değildir, ipin rengini taşır: kanvas **#ECE2CE** iken pembe ipin dibinde **#E07D95** olur (`kit/kirbyon.png` x1000 y335) [ölçüldü].
- Aynı şey turuncu ayakta da görülür: halkanın içindeki kanvas turuncuya kayar (`01-yuz.png` sağ alt) [yorum].
- Kot üstünde gölge koyulaşır: **#315B8E** iken gaganın altında **#284154** (`02-vucut.jpg`). Kumaş koyu ve doygun olduğu için ipin rengi üstüne geçmez [ölçüldü].
- İpin yuvarlaklığını burgu taşır: açık tel **#FFA7C3**, koyu tel **#F6739A** (`kit/kirbyon.png`); mavide **#41B9F0** ve **#2A8BD0** (`01-yuz.png`) [ölçüldü].
- Sahnede figür kumaştan biraz öndedir: Yoshi'nin gölgesi gövdesinden ayrılıp sola kayar ve aynı hattı tekrar eder (`04-mekan.png` x640-x670) [yorum].
- Kenar ışığı 0.10: ayrı bir arka ışık yok, yalnız ipin kenarındaki tüyler açık renktir (`01-yuz.png`) [yorum].

## Çizgi
- Kontur 1, çünkü bu tarzda figürün konturu ipin kendisidir; ayrıca mürekkep çizgisi çekilmez [yorum].
- Kalınlık figür boyunun **%8.2** kadarı, yani **96 px** (`kit/kirbyon.png` x900); renk **#F6739A** [ölçüldü].
- Fluff'ta ip gövde halkasının **%9** kadarıdır; ölçü ayaksız halkaya göredir (`01-yuz.png` x610) [ölçüldü].
- Kalınlık değişkenliği 0: ip baştan sona aynı endedir, ucu sivrilmez (`02-vucut.jpg` gaga ucu küt biter) [yorum].
- Burgu adımı ip kalınlığının **1.4** katıdır (`kit/kirbyon.png` y1250) [ölçüldü].
- İkinci çizgi türü dikiştir: keçede bir dikiş **51 px**, baştan başa aralık **62 px**, kenardan **46 px** içeride (`03-nesne.jpg`) [ölçüldü].
- Dikişin beşte dördü ip, beşte biri boşluktur; boylar birbirini tutmaz, elde dikilmiş gibi oynar (`03-nesne.jpg`) [yorum].
- Kumaşın kesik kenarı zikzak makasla kesilir: diş aralığı **22 px**; üstündeki yeşil ipin burgusu **8 px** arayladır (`04-mekan.png`) [ölçüldü].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **36.3/100**, parlaklık **82.7/100**, kontrast (V p95 eksi p5) **58.4/100** [ölçüldü].
- Kodla ayrılan ana renkler: #FFFFFF (%28.6), #93C2E2 (%13.9), #E2D2B6 (%10.2), #4F93BB (%10.0), #D50922 (%9.3), #353E56 (%8.9) [ölçüldü].
- Beyaz pay yanıltır: `02-vucut.jpg` ile `03-nesne.jpg` beyaz zeminli JPG'dir. Zemin sayılmasa doygunluk yükselir, parlaklık düşerdi [yorum].
- Karakter ipi doygun, zemin soluktur: mavi **#41B9F0**, kırmızı ayak **#E33A32**, kanvas **#ECE2CE** [ölçüldü].
- Yüz parçaları nötr kalır: keçe kaş **#3A3939**, göz akı **#F6F7F7**; taç ise sarı **#FCE133** (`01-yuz.png`) [ölçüldü].
- Dedede'de her parça ayrı ip rengidir: el **#DF6C25**, gaga **#DCC06F**, kaftan şeridi **#C3101E** (`02-vucut.jpg`) [ölçüldü].
- Mekânda gök **#89B8D9**, kot tepe **#759DBE**, zemin **#F9DC7C**, kapitone toprak **#8D5825**, fistolu çalı **#F0B2AC**, bulut **#EBE5E7** (`04-mekan.png`) [ölçüldü].
- Yeşil Yoshi **#9DCA6E** gökten renk açısıyla ayrılır, parlaklıkları birbirine yakındır; ince ipin kaybolmaması buna bağlıdır (`04-mekan.png`) [yorum].
- Keçe tabela kırmızısı **#D50820**, ışıkta **#E00722**, iğne başı **#FD0115** (`03-nesne.jpg`) [ölçüldü].

## Yüzey
- Doku 0.90: hem ip hem zemin liflidir; pürüzsüz kalan yalnız göz ve iğnedir [yorum].
- İpte lif burguyla birlikte çapraz akar, kenarda tek tek ince teller kaçar (`01-yuz.png`) [yorum].
- Zemin üç ayrı kumaştır ve karışmaz: gevşek örgü kanvas (`01-yuz.png`), çapraz dokuma kot (`02-vucut.jpg`), dokumasız keçe (`03-nesne.jpg`) [yorum].
- Kanvasta ilmek araları koyu benek olur; ipin açık rengini bu benekler öne iter (`kit/kirbyon.png`) [yorum].
- Keçede kesik kenar tüylenir, dokuma kumaşta kenar dikişle kapatılır (`03-nesne.jpg`, `02-vucut.jpg` pembe zikzak dikiş) [yorum].
- Parlayan tek şeyler sert gereçlerdir: iğne başı, çelik gövde, fermuar dişi, düğme (`03-nesne.jpg`, `04-mekan.png` sağdaki kapı) [yorum].

## 2B'de kodla yapmak için
1. Figürü kapalı eğrilerle çiz: gövde bir halka, kol onun bombesi, ayaklar arkada iki halka; içini boş bırak [yorum].
2. Eğriye sabit kalınlık ver: basit figürde boyun %8.2, çok parçalı figürde %3.5 kadarı [ölçüldü].
3. Eğri boyunca ip kalınlığının 1.4 katı arayla çapraz bant diz; bantları #FFA7C3 ile #F6739A arasında yumuşakça değiştir [ölçüldü].
4. Banda paralel ince lif çizgileri ekle, kenardan dışarı seyrek ve açık renkli tel kaçır [yorum].
5. Gölge için aynı eğriyi biraz kaydırıp bulanıklaştır; rengi griden değil ipten türet: #ECE2CE → #E07D95 [ölçüldü].
6. Zemini tek kumaşla döşe; kanvasta #ECE2CE üstüne düzenli ilmek ve koyu benek koy [ölçüldü].
7. Kumaş parçanın kenarından içeri kesik dikiş geçir; dikiş boyu aralığın beşte dördü olsun, her birini birkaç derece oynat [yorum].
8. Yüzü en son ve ayrı malzemeyle koy: düz parlak göz, #3A3939 keçe kaş, ince ip ağız [ölçüldü].

## Blender'da 3B yapmak için
1. Karakteri `Bezier Curve` ile çiz; `Bevel` yerine burgulu kesit kullan: üç küçük daireyi yan yana koyup `Bevel Object` yap (denenmedi) [yorum].
2. Eğri noktalarına `Tilt` ver; bir tam tur ip kalınlığının yaklaşık 4 katında tamamlansın, üç tel olduğu için görünen adım 1.4 kata yaklaşır (denenmedi) [yorum].
3. Kalınlığı ölçekle: 1 m boyundaki basit figürde ip çapı 8 cm, çok parçalı figürde 3,5 cm (denenmedi) [yorum].
4. İpe `Hair Curves` ile kısa tüy ekle: uzunluk ip çapının %5-10'u, seyrek ve ipe yatık (denenmedi) [yorum].
5. İp malzemesi `Principled BSDF`: `Roughness` 0.9, `Sheen Weight` 0.4, az `Subsurface Weight`; burgunun dibi koyulaşsın diye `Ambient Occlusion` düğümüyle rengi çarp (denenmedi) [yorum].
6. Zemin düzlemine `Solidify` ver: keçe 1-2 cm, kot 0,5 cm; dokumayı `Bump` ile, kesik kenarı kısa tüyle göster (denenmedi) [yorum].
7. İpi kumaşın 1-2 cm önünde tut; `Area` ışığı üstten ve geniş olsun. Renkli gölge için ipin altına ip renginde yumuşak bir leke boya, ışık tek başına bu kadar renk vermez (denenmedi) [yorum].
8. Dikişi gerçek nesne yap: kısa eğri parçasını `Geometry Nodes` ile kenar eğrisine diz, boy ve açıya az rastgelelik ver (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. İçi boş figür: gövdenin içinden arkadaki kumaş görünür [kaynakta yazıyor].
2. Sabit kalınlıkta, burgusu okunan ip: adım kalınlığın 1.4 katı [ölçüldü].
3. Dikişle, düğmeyle, fermuarla tutturulmuş kumaş dünya (`04-mekan.png`) [yorum].

## Bozan 3 hata
1. Halkanın içini renkle doldurmak: figür 32 (Keçe) ya da çıkartma gibi durur [yorum].
2. İpi incelip kalınlaşan fırça çizgisi gibi çizmek: malzeme kaybolur, mürekkebe döner [yorum].
3. Gölgeyi siyah ve sert vermek: ip kumaşa değmiyor, havada asılı metal tel gibi görünür [yorum].

## Görsellerde nereye bakmalı
- `01-yuz.png`: sol kolun gövdenin arkasından geçişine ve kesişmedeki taşan liflere bak [yorum].
- `02-vucut.jpg`: her parçanın ayrı ip olmasına ve yamanın kenarındaki pembe zikzak dikişe bak [yorum].
- `03-nesne.jpg`: dikiş boylarının eşit olmamasına ve iğnenin keçeye girip çıkmasına bak [yorum].
- `04-mekan.png`: kot tepelerin kenar dikişine, zikzak kesime ve fermuarlı kapıya bak [yorum].
- `gorunus/arka.png`: arkadan bakınca yüzün tamamen yok olmasına, yalnız halkanın kalmasına bak [yorum].
- `kit/hookguy.png`: ipin sarılarak dolu gövde yapıldığı karşı örneğe bak [yorum].

## Eksik ya da emin olunmayan
- **EKSİK: tam ön ve tam yan görünüş.** `kit/kirbyon.png` ile `01-yuz.png` yarım dönüktür; `gorunus` içinde yalnız arka var, o da merdivene tırmanırken.
- `02-vucut.jpg` tam ayakta duruş değildir: Dedede omzundan iplere asılıdır. Yüzdesi şapka bandının üstünden ayak altına kadardır, ponpon sayılmadı.
- `04-mekan.png` içindeki Yoshi küçüktür: ip 9 piksel, bir piksellik hata yüzdeyi 5-7 arasında oynatır.
- `04-mekan.png` oyunun erken bir görüntüsü olabilir: elde olan öbür Woolly World karesinde Yoshi dolu örgüdür, burada boş hattır. Kaynağı doğrulanmadı.
- Kot kumaşın renk noktaları dokuma yüzünden oynaktır; #315B8E ve #284154 yaklaşık değerdir.
- `golge_hex` ve kontur rengi pembe ipten alındı; başka renkte ipte ikisi de o ipin renginden yeniden türetilmeli.
- Resmî çizimler gerçek iplik fotoğrafı değil, iplik gibi işlenmiş dijital görsellerdir; sayfa adresleri sitelerin ana adresidir.
