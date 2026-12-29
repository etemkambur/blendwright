# Halka sayıları ve ağ akışı

**[D]** onaylı gövdede denendi · **[V]** videodaki bitmiş ağdan sayıldı · **[Ö]** öneri, denenmedi. Sayılar yakın sürüm içindir (bölünmüş); kafeste yarısını kur.

## Gövde ve uzuv

| Parça | Çevre | Halka | |
|---|---|---|---|
| Gövde | 32 | kasıktan omuza 12 | [D] |
| Boyun | 32 | 4 | [D]; düşürmek mümkün |
| Kol, bacak | 20 | dirsek ve dizde 3'er, arada 5–6 | [D] |
| Parmak | 8 | boğum başına 2, uç tek yüz (bölününce 4) | [D] |
| Başparmak | 8 | avuç yanındaki delikten çıkar | [D] |
| Ayak parmağı | 8 | 3 | [D] |

Omuz: koltuk altından omuz başına eğik giden kapalı halka; kol halkaları bundan başlar. Kasık: bacak kökü halkasının iç ucu orta çizgideki tek noktada birleşir.

## Yüz (kodla kurulmadı)

| Parça | Çevre | Sıra | |
|---|---|---|---|
| Göz açıklığı | 16 (en az 10) | 3–4 | 16 ve 10 [V]; sıra [Ö] |
| Ağız | 16–22 | dudak başına 3 + dışta 2–3 | 16 [V], gerisi göz kararı |
| Burun deliği | 10 | içeri 2–3 | [V] |
| Kulak ağzı | 16 | 2 | [V] |

- Önce göz ve ağız halkaları, birbirine bağlanmadan. Sonra burun köprüsü–gülme çizgisi–çene şeridi. Kalan boşluklar en son.
- Üst ve alt kapakta, üst ve alt dudakta kenar sayısı eşit.
- 5 kenarlı kutup yerleri [V]: kaş başı, göz pınarının altı, elmacık, şakak, ağız köşesinin dış üstü ve dış altı. Çene açısında 3 kenarlı.
- Kutbu kıvrımın üstüne koyma; düz ve az oynayan yere kaydır. 6 kenarlı kutup kurma. (Onaylı gövdede parmak dipleri, kasık ve tabanda 30 tane var; sorun çıkarmadı ama bükülmeden kesin değil.)
- Dudak kenarını ve göz kapağını `kilit` ile tut; gevşetme oraları bozar.
- Göz, diş, dil ayrı nesne; form onlardan ayrılmış olmalı.

## Yoğunluk düşürme (3 kenardan 1'e) [Ö]

Alt kenar `b0 b1 b2 b3`, üst kenar `t0 t1`, içte `i1 i2`:
`(b0,b1,i1,t0) (b1,b2,i2,i1) (b2,b3,t1,i2) (i1,i2,t1,t0)`

24'ten 16'ya: 4 yerde 3→1, 12 kenar bire bir. Yeri bükülmeyen bölge: ön kol ortası, baldır, kafa arkası. 2→1 tek başına dörtgenle kapanmaz; dörtgenle dolacak boşluğun çevresi çift olmalı.

## Eşya ve hazır yollar

- Sert kenarlı eşya: `blendwright:hard-surface` ağı zaten temiz kurar; burada yalnız UV ve bake gerekir.
- Boru, kayış: boydan tek dikiş. Vida, perçin: birini aç, UV'yi kopyala.
- Quad Remesher bu yöntemle karşılaştırılmadı. Hızlı denemede kullanılabilir, eklem halkasını garanti etmez.
