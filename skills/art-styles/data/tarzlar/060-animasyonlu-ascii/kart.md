# 60 - Animasyonlu ASCII / ANSI Terminal Sanatı (Animated ASCII / ANSI Terminal Art)
- Aile: Piksel Voxel ve Düşük Çözünürlüklü Retro [yorum]
- Tek cümlede tarz: piksel çizimi ve 3B model kullanmadan, yalnız klavye karakteri, harf ve sembolle hareket ve hava kurmak [kaynakta yazıyor].
- En yakın benzeri ve ondan farkı: 61 (Vektör Tel Kafes) da siyah boşlukta parlak çizgidir ama çizgisi kesintisizdir ve her açıya döner; 60'ta çizgi hücre hücre kopar ve yalnız `/ \ | _ -` gibi hazır eğimleri kullanır [yorum].
- 57 (1-Bit) ve 58'den (Mikro-Piksel) farkı: orada en küçük birim kare pikseldir, burada okunabilen bir harftir; `01-ornek.jpg` içinde bir birim **16x29 px** tutar [ölçüldü].

Üç kol var: **siyah beyaz çizgi** (`01-ornek.jpg`, `kit/stone-ay.jpg`), **renkli blok ve çizgi** (`03-ornek.jpg`, `kit/cogmind-galeri.png`), **parlayan harf yığını** (`02-ornek.jpg`, `04-ornek.jpg`). Bir işte tek kol seç [yorum].

## Oran
- Uygulanmaz: efekt tarzı [yorum].
- Figür varsa birimi baş değil satırdır: oyuncu 3 satır, 3-5 sütundur; baş tek bir `o` harfidir (`01-ornek.jpg` x375 y388) [yorum].
- Düşman ya da ağaç figürün 8-15 katı satır kaplar; büyüklük farkı ayrıntıdan önce okunur (`02-ornek.jpg` ejder, `01-ornek.jpg` ağaç) [yorum].

## Form
- Uygulanmaz: efekt tarzı [yorum].
- Izgara: `01-ornek.jpg` **80 sütun x 25 satır**, hücre 16x29 px [ölçüldü].
- `02-ornek.jpg` hücresi **20x36 px**; iki oyunda da hücre eninden yaklaşık 1.8 kat uzundur [ölçüldü].
- Cogmind silahları kare hücreyle çizilir: **12x12 px** (`03-ornek.jpg`); bu yüzden yatay çizgiler birleşir ve silah dolu görünür [ölçüldü].
- Köşelilik 0.80: eğri yoktur, yuvarlak `( ) , . '` dizisiyle kandırılır (`kit/stone-ay.jpg` ay) [yorum].
- Ayrıntı 0.55: tek nesnede az harf, bütün karede çok harf vardır [yorum].
- Harf iki işten birini yapar: kenar çizer (`/ \ | _`) ya da alan doldurur (`# * = %`, `02-ornek.jpg` alev) [yorum].
- Ejderin boynu `C` harfinin yan yana dizilmesiyle pul gibi okunur; harfin biçimi doku olur (`02-ornek.jpg` x1400 y480) [yorum].
- Hücre kuralı `02-ornek.jpg` ve `04-ornek.jpg` içinde esner: arka plan ızgarada durur, ejder ve gezegen harfleri 3B noktalara oturduğu için satırdan kayar [yorum].

## Gölge ve ışık
- Gölge renkle değil parlaklık katıyla verilir: Stone Story'de tam dört kat var, V **18**, **51**, **66** ve **100** (`01-ornek.jpg`) [ölçüldü].
- Katların işi: 100 oyuncu, kapı ve öndeki yaprak; 66 yakın ağaç; 51 evin duvarı; 18 uzak orman ve yer (`01-ornek.jpg`) [ölçüldü].
- golge_ton 3: en parlak kat taban sayıldı, altında üç koyu kat kaldı. Yumuşaklık 0.00, ara ton yok [yorum].
- Cogmind aynı rengi katlar: parlak **#0080FF**, orta **#003366**, dip **#01203F** (`03-ornek.jpg` mavi silah) [ölçüldü].
- Görülen duvar **#C4C4C4**, hatırlanan duvar **#414141**: karartma burada bilgi taşır (`kit/cogmind-harita.png`) [ölçüldü].
- Parlayan kolda hale harften 3 px ötede hâlâ **%45**, 12 px ötede **%20** güçtedir (`02-ornek.jpg` turuncu figür) [ölçüldü].
- Kenar ışığı 0.00: ışık yönü yoktur, her harf kendi rengiyle yanar [yorum].

## Çizgi
- Çizgi var ve yazı tipinin kendi kalınlığıdır: **2.25 px**, rengi #FFFFFF (`01-ornek.jpg` kılıç ve kapı) [ölçüldü].
- Figürün boyunun **%3.0** kadarıdır (y381-y455) [ölçüldü].
- Eğik çizgi harfi satırın yalnız **%62** kadarını doldurur; kalan boşluk çizgiyi keser (`01-ornek.jpg` figürün kolu) [ölçüldü].
- Kalınlık değişmez; vurgu ancak parlaklık katı ya da dolu blok (`█ ▄`) ile gelir (`03-ornek.jpg`) [yorum].

## Renk
- Dört görselin eşit ağırlıklı ortalaması: doygunluk **32.7/100**, parlaklık **12.2/100**, kontrast (V p95 eksi p5) **69.4/100** [ölçüldü].
- Kodla ayrılan ana renkler: #000000 (%47.5), #0F0B07 (%31.0), #261E21 (%8.1), #651E05 (%4.8), #B43D0B (%3.1), #0E6166 (%1.9) [ölçüldü].
- Ana renk listesi zemine kayar, çünkü karenin çoğu boştur: V 10 altı pikseller **%98**, **%38**, **%97**, **%64** (`01-ornek.jpg` ... `04-ornek.jpg` sırasıyla) [ölçüldü].
- Zemin gerçek siyahtır: **#000000** (`01-ornek.jpg`), **#000000** (`03-ornek.jpg`); Effulgence'ta sıcak siyah **#0B0B06** (`04-ornek.jpg`) [ölçüldü].
- Harf rengi tam doygundur: **#06FDFD** ve **#02EA03** (`02-ornek.jpg`), **#FAF914** (`04-ornek.jpg`), pano yeşili **#00D900** (`kit/cogmind-harita.png`) [ölçüldü].
- Tek nesne tek renk ailesidir; silahların her biri ayrı renktedir ki uzaktan ayrılsın (`03-ornek.jpg`) [yorum].
- Ateş turuncu hücredir: **#F67B00** (`kit/cogmind-harita.png`); Effulgence'ta harf arası da **#491603** tonuna boyanır (`02-ornek.jpg`) [ölçüldü].
- Gezegenin ışıklı kenarı **#8728CA**, yüz dolgusu **#270E33** (`04-ornek.jpg`) [ölçüldü].

## Yüzey
- Doku 0.60: doku yalnız harf seçiminden gelir, harfin içi düz renktir [yorum].
- Effulgence'ta harflerin üstünde ince yatay tarama çizgisi vardır; yakında harf dilim dilim görünür (`02-ornek.jpg` sol alttaki figür) [yorum].
- Arka plan harfleri çok koyudur: **#051D37** (`02-ornek.jpg` x520 y724); okunmaz, yağmur gibi durur [ölçüldü].
- Boş yer de yüzeydir: gökyüzü ve su yalnız birkaç nokta ve `_` ile anlatılır (`kit/stone-ay.jpg`) [yorum].

## 2B'de kodla yapmak için
1. Eş aralıklı tek yazı tipi seç, 16x29 px hücreyle 80x25 ızgara kur; her şeyi bu diziye yaz, piksel çizme [ölçüldü].
2. Hücreye üç şey koy: harf, renk, parlaklık katı. Katlar V 18, 51, 66, 100 olsun [ölçüldü].
3. Kenarı eğime göre harfe çevir: 0-20° `_ -`, 20-70° `/ \`, 70-90° `|`, köşe `. , '` [yorum].
4. Alanı yoğunluğa göre doldur: boş, `.`, `:`, `=`, `*`, `#`, `%`, `@`; doldurduğun yere kenar harfi koyma [yorum].
5. Önce uzak katı en koyu tonda bas, üstüne yakını yaz; öndeki harf arkadaki harfi siler, saydam karıştırma yok [yorum].
6. Hareketi satır ve sütun atlayarak ver: figürü 2-4 hazır poz arasında değiştir, yarım hücre kaydırma [yorum].
7. Parlayan kol istiyorsan harf katmanını 3 px ve 12 px bulanıklaştırıp ekle; güç %45 ve %20 olsun [ölçüldü].

## Blender'da 3B yapmak için
1. Sahneyi düşük ayrıntılı, düz gri malzemeyle kur; bu yalnız parlaklık kaynağıdır, ekranda görünmeyecek [yorum].
2. Renderi 80x25 piksele indir, `Filter Size` 0.01 yap; her piksel bir harf hücresi olacak (denenmedi) [yorum].
3. 16 harflik bir atlas dokusu hazırla; `Emission` düzleminde UV'yi `Snap` ile hücreye böl, parlaklıktan harf sırasını seç (denenmedi) [yorum].
4. Kenarı parlaklıktan değil normal ve derinlik farkından bul, eğimine göre `/ \ | _` seç (denenmedi) [yorum].
5. 3B harf yığını için `Geometry Nodes` ile yüzeye nokta dağıt, `String to Curves` harflerini `Instance on Points` ile koy ve kameraya döndür (`04-ornek.jpg` gezegen) (denenmedi) [yorum].
6. Harfe tek renk `Emission` ver, ışık ve gölge kullanma; uzaklığa göre rengi #8728CA değerinden #270E33 değerine indir [ölçüldü].
7. `View Transform` `Standard` olsun; parlamayı yalnız parlayan kolda `Glare` ile ekle (denenmedi) [yorum].

## Olmazsa olmaz 3 özellik
1. Her biçim okunabilen klavye karakterlerinden kurulur [kaynakta yazıyor].
2. Sabit ızgara ve hücreler arasında görünen kopukluk: eğik harf satırın %62 kadarını doldurur [ölçüldü].
3. Siyah zemin ve az sayıda parlaklık katı (V 18, 51, 66, 100) [ölçüldü].

## Bozan 3 hata
1. Harfi küçültüp fotoğraf çevirmek: harf okunmaz olur, 57'nin noktalamasına döner [yorum].
2. Harfleri serbest döndürmek ve büyütmek: terminal hissi gider, 79'a (Kinetik Tipografi) kayar [yorum].
3. Bütün kareyi aynı parlaklıkta doldurmak: figür arka plan harflerinde kaybolur [yorum].

## Görsellerde nereye bakmalı
- `01-ornek.jpg`: oyuncunun 3 satırda bitmesine ve ormanın dört parlaklık katına bak [yorum].
- `02-ornek.jpg`: ejderin `C`, `#` ve `%` harfleriyle doku kazanmasına, küçük figürlerin halesine bak [yorum].
- `03-ornek.jpg`: aynı silahta çizgi harfi ile dolu bloğun nasıl karıştığına bak [yorum].
- `04-ornek.jpg`: gezegenin küre gibi görünmesini harf sıklığının ve kararmanın sağlamasına bak [yorum].

## Eksik ya da emin olunmayan
- Efekt tarzıdır; yüz, vücut, ön, yan ve arka görünüş aranmadı.
- Görseller duruyor, animasyonun hızı ve kare sayısı ölçülmedi.
- `02-ornek.jpg` ve `04-ornek.jpg` aynı oyundandır. Tarz listesindeki Caves of Qud örneklenmedi.
- `kit/cogmind-harita.png` haritası harf değil küçük simge karosu kullanıyor (hücre 24 px); yazı panoları ve ızgara için örnektir, harf seçimi için değil.
- `kit/stone-ay.jpg` küçüktür (889 px).
- Yılların Stone Story ve Cogmind için erken erişim yılı olduğu düşünülüyor; kontrol edilmedi. Effulgence'ın yapımcısı ve yılı aramada görüldü.
- Harf çizgisinin beyazı tek pikselden okundu; 7x7 örnek kutusu 2 px'lik çizgiye sığmıyor.
