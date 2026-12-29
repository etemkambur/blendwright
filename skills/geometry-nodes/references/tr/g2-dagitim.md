# G2 · Dağıtım

**Araç:** `dagit.py` → `dagit_agaci()`. **Denendi:** 441 örnek, çakışan çift 0, en dar boşluk 0,018 m, evin içinde 0, yolda 0.

Sıra: büyük → orta → küçük. Her katman öncekilerin yerini ve yarıçapını bilir. Aday noktalar Poisson ile atılır, sonra **noktada** silinir.

- Yarıçap, kaynağın yerdeki gerçek yarıçapıdır; aralık bundan çıkar. Yanlış yarıçap çakışma ya da boşluk demektir.
- Maskeyi yoğunluğa bağlama: köşelerde hesaplanıp aradeğerlenir, yolda tek tük bitki kalır. Kesin sınır için noktada Delete Geometry.
- Poisson'un sıkı dolması için yoğunluk = 5–10 / aralık² (betikte 6). Eski "0,7 / aralık²" kuralı yarım doldurur.
- Yakınlık düğümü içeriyi bilmez. Bina içi için yukarı ışın at (`Yasak` koleksiyonu bunu yapar).
- Boş bırakılan katman yer tutmaz. `Yol` tek eğri tanır; çit gibi başka engeli `Yasak` koleksiyonuna koy.
- Kaynak modellerin sahneye bağlı olması gerekmez; koleksiyonda dursun yeter.
- Kaynak modeller: gerçek boy, ölçek 1, orijin dipte. Koleksiyon ada göre sıralanır.
- Seyreltme öbek gürültüsüyle olur; düz rastgele dağılım yapay durur.
- Blender'ı dondurmamak için ağaç, alanı ölçüp aday sayısını ~60 binde keser. Çok büyük zemini parçalara böl.

**Oyuna:** aynı parçadan çok varsa gerçekleştirme. `disari.unity_yaz` yer/dönüş/ölçek listesi (JSON) yazar; modeller bir kez FBX olur. 445 noktada geri kurma hatası 0,00008.

**Denenmedi:** gezegen (küre) yüzeyi, 100 bin+ nokta, maske resmi.

**Unity'de denendi:** 445 örnek, Blender'daki yerine fark en çok 0,23 mm, ortalama 0,06 mm. Okuyan kod: `scripts/unity/DugumDene.cs` içinde `Dagit`.
