# H3 özeti · rig ve hareket

Kaynak: 5 video + 5 makale. Videoda yalnız yürüme ve koşu var; tırıs, rahvan, eşkin makaleden. Kuş uçuşu ve balık kaynak notun önerisi, denenmedi.

## Ayak anları (döngü oranı, LH = 0)
| Yürüyüş | LH | LF | RH | RF | Yerde kalma (DF) | `yuruyus.py` |
|---|---|---|---|---|---|---|
| Yürüme | 0 | .16 | .50 | .66 | .62 | `yurume` |
| Tırıs (çapraz çift) | 0 | .50 | .50 | 0 | .40 | `tiris` |
| Rahvan (yan çift) | 0 | .04 | .50 | .54 | .34 | yok, elle ver |
| Eşkin (sol önder) | .32 | .59 | 0 | .32 | .35 | yok, elle ver |
| Dörtnal, döner (köpek, kedi, tilki) | 0 | .65 | .15 | .47 | .22-.25 | `dortnal` |
| Dörtnal, çapraz (at) | .20 | .66 | 0 | .37 | .28 | yok, elle ver |

## Süre (30 fps)
Köpek: yürüme 24 kare, tırıs 14, dörtnal 12. At: 27 / 17 / 12. Büyük hayvan yavaş (ayı 40+), küçük hızlı.

**Kayma denklemi:** hız = A / (DF · süre). A = yerde alınan yol: yürümede ≤ 0,9 H (0,55 iyi), dörtnalda ~0,85-1,05 H. Üçünden ikisini seç, üçüncüyü hesapla; Unity'de kök bu hızla gider.

## Yürüme pozu
| Yer | Hareket |
|---|---|
| Sağrı | döngüde iki kez iner çıkar, ±1,4 %H; arka ayak basarken en alçak |
| Baş | ±1 %H; **ön** ayak basarken en alçak |
| Leğen | basan arka ayağa doğru yaw ±5°, roll ±3°; ağırlık basan yana ~2 %H kayar |
| Göğüs | leğenin tersi ±4°, ön/arka gecikmesi kadar geç (.16) |
| Kürek | ±12-13°; bacak önden geriye giderken döner |
| Kuyruk | yan ±6° → ±12°, her kemik biraz geç |
| Pati | kalkarken topuk önce, havada geri sarkar, basmadan az önce düzelir; kaldırma ön .10-.12 H, arka .07-.09 H |

## Dörtnal pozu
Uzanma ~%42 (omurga açık), toplanma ~%93 (omurga kambur). Omurga toplam −20° … +35°, gövde eğimi ±10°, kulak geriye yatık.

## Kemik
Omurga Hips-Spine-Chest-Neck-Head; ön bacak **Shoulder** (kürek)-UpperArm-LowerArm-Hand-Fingers; arka UpperLeg-LowerLeg-Foot-Toes; kuyruk 4-6; kulak 2.

## Sonuç (30 fps; tilki H = 0,5 m, kedi H = 0,30 m)
| | Kare | A | Hız | Erişim | Kayma | Dikiş |
|---|---|---|---|---|---|---|
| Tilki yürüme | 26 | .50 H | 0,47 m/sn | .993 | en çok 0,13 mm/kare | 0 |
| Tilki dörtnal | 14 | .75 H | 3,21 m/sn | .992 | en çok 0,25 mm/kare | 0 |
| Kedi yürüme | 26 | .50 H | 0,28 m/sn | .993 | en çok 0,05 mm/kare | 0 |
| Kedi dörtnal | 14 | .75 H | 1,93 m/sn | .985 | en çok 0,12 mm/kare | 0 |

Kayma, pati tabanındaki gerçek ağ noktalarından ölçüldü; topuk kalkmaya başlayana kadar (yerde kalmanın ilk ~2/3'ü).

## Ne tuttu, ne tutmadı
- **Tuttu:** yürüme ayak anları, kayma denklemi, leğen ve göğsün ters dönmesi, kuyruğun sırayla gecikmesi, başın ön ayakla inmesi.
- **Tutmadı:** kaldırma yüksekliği. Notun .10-.12 H'si kısa bacaklı stilize hayvanda patiyi göğse yapıştırdı; ön .085, arka .07 iyi.
- **Tutmadı:** dörtnalda A = .85-1,05 H. A = .95 ile bacak yetişmedi (erişim 1,33). A .75, ön ayağın yolu −.05 H geriye, gövde .07 H alçak: erişim .992.
- **Eklendi:** hızlı yürüyüşte havadaki uç hızı 1,25 A ile sınırlandı; yoksa ayak havada bacağın yetişmediği yere savruluyor.
- **Kısaldı:** omurga bükülmesi. Not toplam −20°…+35° diyor; tombul gövdede ±17° civarı kullandım.
- **Tabloda var, denenmedi:** tırıs (`tiris`). Rahvan, eşkin, çapraz dörtnal, durma, dönüş, geçişler, kuş uçuşu, balık hiç denenmedi.
