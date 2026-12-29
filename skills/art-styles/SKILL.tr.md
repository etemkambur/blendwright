# Kodla tarz

> Bu dosya [SKILL.md](SKILL.md) ile aynı içeriktir; konuşma Türkçeyse yalnız bunu ve `references/tr/` klasörünü oku. Kullanıcı hangi dilde yazıyorsa o dilde cevap ver.

128 tarzlık arşivle çalış. Kural: **tarz bir filtre değil, yapım yoludur.** Yağlı boyada tek tek vuruş, gravürde formu saran çizgi, vokselde gerçek küp, vitrayda kurşunla ayrılmış cam kurulur. Hazır resmin rengini değiştirip üstüne doku atmak kabul edilmez.

Tarzı hafızandan yapma; önce sayfasını oku. `[ölçüldü]` gerçek görselden ölçüldü, `[kaynaktan]` bir kaynakta yazıyor, `[yorum]` ise arşivi hazırlayanın yorumu: değiştirilebilir.

## Araç

`S` = bu skill'in `scripts/tarz.py` dosyası, `python -B S ...` ile çalışır (Windows'ta `python` yoksa `py -3`):

| İş | Komut |
|---|---|
| Tarz bul (ad, tarif ya da oyun adıyla) | `bul sulu boya` · `bul Disco Elysium` · `aile` · `aile 6` |
| Aday önerirken kısa bilgi | `ozet 122 --kisa` |
| Yapmadan önce oku | `ozet 122 --2b` ya da `ozet 122 --3b` |
| Adayları karşılaştır | `kiyas 3 114 115` |
| Sonucu arşivle yan yana gör | `yan sonuc.png 122` (`--kit`: ek görsellerle) |
| Doygunluk, parlaklık, kontrast, ana renk | `olc sonuc.png 122` |

Komutlara `--en` eklenirse çıktı İngilizce olur. `bul` İngilizce kelimeyi (`watercolor`, `stained glass`) `--en` olmadan da bulur.

Arşiv: `<skill>/data` (`tarzlar/NNN-ad/kart.md` ve `kaynaklar.csv`).

- **Arşivin referans görselleri telif yüzünden dağıtılmaz.** `kaynaklar.csv` görebileceğin kaynak bağlantılarını verir. Kartlardaki ölçüler o görsellerden alındı; kartlardaki dosya adları (`01-yuz.jpg`...) onları gösterir.
- Kullanıcı görselleri `tarzlar/NNN-ad/gorseller/` (ek görseller `kit/`) klasörüne kendisi koyarsa `yan` ve `ozet` onları kullanır.
- Tam kartlar (`kart.md`) yalnız Türkçedir.
- **Salt okunur.** Sayfada hata görürsen düzeltme, kullanıcıya söyle.

## Sıra

Kullanıcı yalnız soruyorsa (hangisi uyar, tarif ver, kaç piksel) 1. ve 2. adımla cevapla, dosya üretme.

1. **Seç.** Kullanıcı tarzı söylediyse onu kullan. Söylemediyse 2-4 aday öner: her birine neden uyar, neyi zor, bir cümle. Oyun için önce `references/tr/oyun.md`. Seçimi kullanıcı yapar.
2. **Oku.** `ozet` çıktısının tamamını oku. Görsel klasörde varsa sonunda yazanları Read ile aç; ek görsellerden konuna en yakın bir ikisini de aç (tek nesne çiziyorsan nesne olanı). Yoksa `kaynaklar.csv` bağlantılarını kullanıcıya ver ve kartın yazdığıyla çalış. Görsel yalnız üslup içindir; parçasını alma, kopyalama.
3. **Niyetini yaz.** Betiğin başına üç satır: hangi işaret (vuruş, çizgi, piksel, lif), hangi palet, ışık ve zemin.
4. **Kur.** 2B için blendwright:drawing, Blender için ilgili blendwright skill'i formu verir; bu skill tarzı verir. İkisi çelişirse yüzeyde, çizgide ve renkte tarz sayfası kazanır. Kontursuz, düz renkli tarzda (afiş, vektör, kâğıt, siluet) blendwright:drawing'in çizgi ve yumuşak boya adımını atla: `scripts/ornek_duz.py` 3B formu düz mürekkebe böler, onu kopyala. Parça ya da hücreyle kurulan tarzda (vitray, mozaik, piksel, ASCII, geometrik desen) blendwright:drawing'e hiç gitme; şekli doğrudan parça haritası olarak kur.
5. **Bak.** Her turda `yan` çıktısını Read ile aç; arşiv görseli yoksa kendi resmini aç ve kartın üç özelliğiyle karşılaştır. 3 tur bekle, daha az sınır verildiyse ona uy; kusurun çoğu ilk turda görünmez. Bir turda odağı (yüz, birleşim yeri) büyüt.
6. **Sına.** Aşağıdaki üç soru.
7. **Göster.** Kullanıcıya görüntüyü, dayandığın tarz numarasını ve kalan kusuru ver.

## Bitirmeden üç soru

- Yazıyı ve rengi silsem hangi tarz olduğu anlaşılır mı? **Hayır** ise işaret eksik, yeniden kur.
- Yalnız filtre ya da renk değişimi gibi mi duruyor? **Evet** ise yeniden kur.
- Olmazsa olmaz üç özelliğin üçü de resimde gösterilebiliyor mu? Her biri için resimde bir yer göster; gösteremediğin eksiktir.

`olc` farkı 15'i geçerse sebebine bak. Arşivin sayısı dört ayrı sahnenin ortalamasıdır; boş zemin resmi soluk, gece sahnesi koyu gösterir; vitray gibi gri fonda ya da müzede çekilmiş örneklerde arşivin kendisi soluktur. Sayfadaki renk kodları bu ortalamadan önce gelir. Son sözü göz söyler.

Bir de tesadüfi benzerliğe bak: soyut bir kesik ya da yansıma markaya, harfe ya da başka bir nesneye benziyorsa değiştir.

## Ölçüyü kendi kadrajına çevir

- **Tek nesne:** sayfaların çoğu figür ve manzara anlatır. Nesneyi kadrajın yarısından büyük yap, arkasına ondan belirgin açık ya da koyu düz bir alan getir.
- **"4-6 renk" sınırı** ayrı mürekkepleri sayar; aynı mürekkebin kademesi sayılmaz, ama nesnede üç tondan fazlası modern vektör gibi durur.
- **Çizgi kalınlığı** tam figür boyuna göre yazılı. Büstte: `piksel = yüzde / 100 × baş yüksekliği (px) × boy (kaç baş; boşsa 7)`. Yüzde ile boy oranı başka figürlerden gelmiş olabilir (18'de öyle: formül 8 px derken aynı figürün kendi oranı 11 px veriyor); `ozet`in Çizgi bölümünden dayandığı figüre bak, sonucu başlangıç say ve gözle ayarla. Tek nesnede nesnenin uzun kenarını boy say. Sonuç 2 pikselin altındaysa 2 yap.
- **Vitray, mozaik:** tek kurşun kalınlığı küçük parçayı yutar. Dışta kalın, içte yarısı kadar ince çizgi kullan; çizginin iki katından dar parçayı komşusuna kat.
- **Piksel, ASCII, ızgara:** hücreyi odağa göre seç. ASCII'de 16×29 hücre yüze yetmedi, 12×22 yetti.
- `ÖLÇÜLMEDİ` yazan değeri sayfadanmış gibi söyleme; kendin seç ve seçtiğini belirt.
- Fırça izinin boyu, cam ve ışık saçan nesne sayfaların çoğunda anlatılmıyor. Bunları görsellere bakarak çöz.

## Karıştırma

**Bir tarz ana olur, diğerleri tek bir iş yapar.** Eşit karışımda hiçbiri belli olmaz.

1. Ana tarzı seç: form, yüzey ve çizgi ondan gelir.
2. Her ek tarza tek görev yaz: gök, su, palet, kenar ışığı, yayılma gibi. İki ek yeter.
3. `kiyas` ile çelişkiyi bul: kontur var/yok, gölge basamağı/kesintisiz, köşeli/yuvarlak, ışığın yönü ve sertliği. Bütün resimde ana tarz kazanır; ek tarz yalnız kendi bölgesinde kendi kuralını korur (keçe baykuşun vitray gözünde kurşun çizgi kalır, gövdeye yayılmaz).
4. Karar vermeden önce aynı sahnede çiz: aynı kamera, aynı ışık. Ayarlı parçada (doku, doygunluk) üç doz çizip ortadan başla.

Denemede iyi duran örnek: 3 ana, 91'den gök ve bulut, 114'ten sade form ve su. Oyunda bir hâlden ötekine geçiş (ölü dünya 28, canlanan dünya 29) karışım değil iki ayrı tarzdır: farkı net gösterdi ama iki tarzın işini ister. `olc` ve `yan` için ana tarzın numarasını ver.

Kullanıcı karışımı sevip "fazla gerçekçi" derse: küçük ayrıntıyı seyrekleştir, tutamı irileştir, bulanıklığı ve çiyi kaldır; rengi elleme.

## Sık bozulan yerler (128 portre denemesinden)

| Belirti | Düzeltme |
|---|---|
| Figür temiz illüstrasyon, yalnız fon tarzda | Figürü de aynı vuruş, nokta ya da hücreyle kur; fonla aynı araçtan çıksın |
| Yüz sıradan çizgi filme döndü | Sayfadaki göz, burun ve çene kuralını tek tek uygula; hazır çizgi film yüzü kullanma |
| Tarz yarım kaldı | İşareti yüzeyin her yerine yay; kıyafetin içinde boş düz alan bırakma (boşluk tarzın gereği değilse) |
| Leke ya da parlama yüzü parçalıyor | Göz, burun ve ağız çevresinde işareti küçült, kontrastı düşür |
| Saç eş boyda diken dizisi | Koyu tek kütle, az sayıda ve farklı boyda açık tutam |
| Yüzün alt yarısı kapkara | Dolgu ışığı ekle; gölgeyi yalnız yan yanak, burun ve çene altında tut |
| Renkler fotoğraftan parlak | Ana renkleri `ozet` paletine bağla, sonra `olc` |
| Eş desen kalıp baskı gibi (tüy, yaprak, tuğla) | Boyu, yönü ve lekeyi parça parça değiştir; birkaçını boş bırak |
| Fırça izi hasır gibi | İz boyunu ve yönünü forma göre değiştir, aralarından alt renk görünsün |

Her tarzın kendi zayıf yanı `ozet` sonunda "Portre denemesi" altında (`references/deneme.csv`); aynı kusuru tekrarlama. Dikkat isteyenler: 87 (zayıf); 81, 100, 111, 114, 128 (yarım kaldı).

## Sınırlar

- **Denendi:** 128 tarzın hepsi 2B, tek konu (göğüsten portre). Bir fener 12, 18 ve 116'da; oyun sahneleri 14 tarzda. Bu skill'le sıfırdan: 122'de çaydanlık, 77'de baykuş.
- **Denenmedi:** Blender adımlarının çoğu ve bütün Unity zorlukları. Bunları kullanıcıya "denenmedi" diye söyle.
- Gerçek kişinin fotoğrafından çalışırken fotoğrafta olmayan takı, yara, silah ekleme; yüzü yırtıp bozma. Tarzı çizgi, ışık, palet ve zemin taşısın.
- Resme imza, marka, logo ya da bilinen karakter koyma.
- Kullanıcının projesi için seçtiği tarzı sormadan yeniden tartışma; oyun projesinde değişiklik ayrıca onay ister.
