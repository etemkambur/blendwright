# H4 — Kuş: ağ, kanat, hareket

Dosyalar: `ornek/kus.py` (yoğun form), `kus_tur.py` (ölçü, renk, tüy tablosu), `kus_poz.py` (poz işlevleri), `kabuk.py` (ayrı parça). Yeni kuşta bu tabloları yeniden yaz. Geçiş ölçütü: `log.txt` içinde `KUSPISIR`, `KUSRIG`, `KUSHAREKET` satırlarının üçünde de `SORUN YOK` ve `kus.mp4` izlendi.

## Ağ ve kanat

- **Yakından köşeli kenar:** sıraları çoğaltmadan önce uçlara sıklaştır (`Kabuk(uc=…)`): tüy 0,75, gaga 0,55, tepe 0,4. Kanat yaprağında 0,12'yi geçme; 0,35'te kapalı kanat gövdeye 0,4 mm battı.
- Göz kapağının dokusu iki yarım kare: üst kapak baş rengi (`KAP`), alt kapak yüz rengi (`KAP2`).
- **Kanat ayrı kapalı parça:** bir yaprak ve 7 tüy, kökü gövdeye 6 mm gömülü. Açılırken yalnız döner, gövde derisi gerilmez, koltuk yırtılmaz. Kapalıyken pay ölçülür.
- Kapalı kanat gövdeye yatık bir kılavuz yüzeyde modellenir (`kilavuz`); arkada gövde daraldığı için kılavuz da daralır (`ICE`, `KIS`). Açılırken `kanat()` bileği, dirseği ve tüyleri düzleştirir, yoksa uçlar sarkar.
- Kanat 12°'den fazla kalkınca omuz dışa kayar (`kanat()` kendisi yapar); kaymazsa yaprak yanağa 10 mm giriyor.
- Kafa ve gövde ağı **yelpaze halka**: ön ve arka profil noktalarını birleştirir; boyun ağırlığı halka sırasından verilir.
- Pişirmeden önce parçalar birbirinden uzağa dağıtılır (`kabuk.dagit`), sonra geri alınır. Yoksa kanat altı ve tüy altı lekelenir.
- Göz yuvası kapağın altında katlanır: `yuva_duz` gergin zar yapar, `is_kuspisir` içini koyuya boyar. Boyanmazsa göz köşesinde turuncu görünür.

## Hareket (30 fps)

- Çırpma 12 kare: 0-4 aşağı (açık, hızlı), 4-12 yukarı (dirsek ve bilek kırık, tüyler toplu). Gövde ters fazda inip çıkar, baş sabit durur.
- Bekleme 90 kare: baş 2-3 karede döner, sonra uzun durur; kırpma dönüşe denk gelir. Yavaş baş dönüşü kuşu memeliye çevirir.
- **Yürüme** 20 kare, iki adım, yerinde. Adımın %60'ında ayak yerdedir ve sabit hızla geri gider; Unity'de kod kuşu tam bu hızla ilerletir (betik yazar, bu kuşta 0,076 m/sn), yoksa ayak kayar. Baş 3 karede öne atılır, sonra dünyada durur.
- **Kalkış** 33 kare: çömel, kanat kalkarken bekle, ilk aşağı vuruşla aynı karede fırla. Son kare `Cirp`'in ilk karesidir. **Konma** 42 kare: `Cirp`'in ilk karesinden başlar, gövde dikleşir, ayak öne uzanır, 24. karede değer, çömelip kanadı toplar.
- Kalkış ve konmada yer değiştirme `Root` kemiğindedir; Unity'de root motion aç. Uçuş ve yürümede hareketi kod verir.
- Yeni hareketi `KP.uygula(arm, sözlük)` ile yaz: `KP.karis(a, b, w)` iki hareketi birbirine geçirir, bağlantı dikişsiz olur. `kushareket` birleşmeyi, ayak kaymasını ve yere girmeyi ölçer; `log.txt` içinde `KUSHAREKET SORUN YOK` satırını gör.
- Sekme 24 kare, yerinde. Unity'de ileri iten koddur; ayak yalnız 7-13. kareler arasında havada.
