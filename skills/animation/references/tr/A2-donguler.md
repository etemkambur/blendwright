# A2 · Bekleme, yürüyüş, koşu, zıplama

Sayılar 1,7 m'lik gövdede, 30 fps'te denendi. Tam tablo: `scripts/klipler.py`.

## Yürüyüş (30 kare, 1,3 m/sn)

| Kare | An | Kalça | Basan ayak | Uçan ayak |
|---|---|---|---|---|
| 0 | topuk teması | -3,7 cm | burun +18° | topuk kalkık, arkada |
| 3 | ayak düz | | 0° | |
| 3,5 | **en alçak** | -4,7 cm | 0° | yerden kesiliyor |
| 8,5 | **en yüksek** (geçiş) | -1,8 cm | 0° | burun aşağı, diz ~68° |
| 14 | topuk kalkık | | -23° | öne uzanıyor |
| 17 | kopuş | | -50° | |

Kalça dönüşü 8°, göğüs 7° **ters** ve ~2,5 kare geç. Yatma 4°. Yana kayma 2,2 cm. Kol +18/-22°, temastan 3 kare sonra uçta. Dirsek 13-33°.

## Koşu (20 kare, 3,6 m/sn)

Temas 0 · en alçak 2,5 · kopuş 5,3 · en yüksek 8 · karşı temas 10. Dirsek 75-100°, kol +38/-48°, gövde 11-15° öne, uçan diz 126°. İki ayak havada: turda 8 kare. Gövde temasta en öne yatık değildir, kopuşta öyledir.

## Bekleme (120 kare = bir nefes)

Ağırlık bir bacakta (kalça 4 cm yana, 4,5° yatık), öteki ayak 6 cm önde ve 14° dışa. İki yan aynı pozda durmasın. Kol nefesten 6-9, bilek 12-15 kare geç.

## Çömelerek yürüyüş (32 kare, 0,9 m/sn): `comel(R)`

Topuk 0 · en alçak 4 (-28 cm) · en yüksek 10,5 (-24,5 cm) · kopuş 20. Basma uzun: çift basma turda 2 × 4 kare. Gövde 26-29° öne, baş doğrulur (8°). Topuk yere burun +9° ile basar. Dizler 7°, burunlar 9° dışa; yoksa diz göğse girer. Eller göğüs önünde, uzayı göğüs; adımla yalnız 6 cm ileri geri gider.

## Zıplama

Tek parça 54 kare: dip 9 · kopuş 14 · tepe ~22 · iniş 31 · dip 36 · duruş 54. Oyun için üçe bölünür: `Jump_Start`, `Jump_Air_Loop`, `Jump_Land`; ek yerinde poz farkı 0,000 mm. Yüksekliği oyun kodu verir. Havadaki süre yükseklikten hesaplanır (0,40 m → 17 kare); elle seçme, ay yürüyüşüne döner. İkinci ayak 1 kare geç basar, sağ kol %8 küçük.

## Hız kuralı

`v = hiz / fps`; basan ayağın `ay` kanalı `LIN`, kopuş değeri `başlangıç - v * kopuş karesi`. Hızı değiştirince adımı da değiştir, yoksa ayak kayar. Oyunda oynatma hızı = oyun hızı / klip hızı (`.json` içindeki `hiz`).

## Notta yazıp bu gövdede tutmayan

- **"En yüksek nokta geçişten 3 kare sonra, kalça -%0,8 boy":** bacak %102 uzadı, diz kilitlendi. En yüksek nokta geçişe alındı, kalça indirildi, topuk erken kaldırıldı.
- Yürüyüş 1,65 m/sn ve koşu 5 m/sn: aynı adım boyuyla diz kilitledi. 1,3 ve 3,6 ile çalıştı. Daha hızlısı ayrı klip ister.
- Koşuda uçan bileğin 0,34 boy yüksekliği: topuk kalçaya giriyordu, 29 cm'ye indi.
- Notun kendi açıları sahneye aynen yazılmaz; ayak ve kalça hedefini ver, dizi IK bulsun.

**Denenmedi:** yan ve geri yürüyüş, dönüş, eğik yürüyüş, durma-kalkma geçişi, merdiven, yokuş.
