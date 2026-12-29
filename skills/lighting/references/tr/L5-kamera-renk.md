# L5 · Kamera ve renk

Denendi: kafa 24/50/85/135 mm, alan derinliği, 8 görünüm.

## Kamera
| İş | mm | az / el | Diyafram |
|---|---|---|---|
| Yüz | 85–135 | 20–35 / 0 | yok ya da 5,6 |
| Tam boy | 85 | 25 / 3 | yok |
| Güçlü duruş | 35 | 20 / −9 (alttan) | yok |
| Eşya | 85–100 | 30–60 / 12 | yok |
| Dış mekân | 24–35, göz 1,7 m | elle | yok |
| Oyun önizlemesi | oyundaki FOV; çıktı `Unity dikey FOV` yazar | | yok |

- `kadraj` gerçek köşe noktalarından hesaplar, kutudan değil; pay oranları tutuyor.
- **24 mm** kafayı 15 cm'den çekti: burun şişti, kulak kaçtı. Yüzde 85'in altına inme.
- **Alan derinliği ölçeğe bağlı.** 30 cm kafada f/5,6 hafif, f/1,8 omuzu eritir, göz net kalır. 18 cm tabancada f/5,6 namluyu bulandırdı; eşyada kapat.
- Odak merkeze değil **yakın göze**: `odak=` ile ver.
- Yazıya yer: `sol=.42` modeli sağa iter; kapak görseli için.

## Görünüm (aynı render, yalnız dönüşüm; `gorunum_kaydet`)
| Görünüm | Denemede görülen | Kullan |
|---|---|---|
| AgX + Medium High | dengeli, parlak uç yumuşak; sarı biraz sönük | genel |
| AgX Punchy, +0,5 | daha koyu ve sert | dramatik |
| Khronos PBR Neutral | kırmızı, sarı, mavi girdiye en yakın; ışıyan turuncu pembeye döndü | doku ve eşya katalogu |
| Standard | renk canlı ama ışıyan turuncu **sarıya** döndü, açık zemin patladı | toon, düz renk |
| ACES 2.0, +0,75 | AgX'e yakın, mavi daha koyu | denenebilir |
| Filmic | sarı yeşile kaydı | kullanma |
| False Color | gri/yeşil/sarı doğru, turuncu yalnız parlamada olmalı | pozlama denetimi |

- Önce `view_transform`, sonra `look`; yanlış sıra hata verir. `renk()` bunu yapar.
- Pozlamayı ışıkla değil `renk(ev=)` ile oynat; ışık oranı bozulmaz.
- Doku: renk sRGB, normal/pürüz/AO Non-Color.
- Unity tonemapping eşleşmesi **denenmedi**.
