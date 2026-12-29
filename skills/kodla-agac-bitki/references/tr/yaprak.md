# Yaprak, taç, küçük bitki, normal

**[D]** burada denendi, **[N]** yalnız notta.

## Taç dört katmandır [D]

| Katman | Ne | Neden |
|---|---|---|
| Kümeler | Dal uçlarında 4–7 basık küre, biri belirgin büyük (`kume_yeri`) | Silueti ve ışık kütlesini bunlar kurar |
| İç hacim | Küme yarıçapının 0,76'sında opak top, atlastaki koyu yaprak şeridiyle kaplı (`ic_hacim`) | Taç delik görünmez; gölgeyi yalnız bu düşürür |
| Yatık kartlar | Yüzeye yapışık, koyu, tek dörtgen (`ort`) | İç hacmin düz topu görünmesin |
| Kabarık kartlar | Dibi gömülü, ucu 18–62° dışarı, kendi ekseninde ±42° dönük | Siluette kart kenarı değil yaprak ucu görünür |

- Kart sayısı alandan hesaplanır (`sik`), kart boyu ağacın 0,17'si. Komşu kümenin içinde kalan kart hiç üretilmez.
- 6 kümeli ağaç: ~345 kart, ~900 kart üçgeni.

## Normal [D]

- Köşe normali = %70 kendi kümesinin elipsoidi + %30 bütün taç. `custom_normal` özniteliğine **en son** yazılır (nedeni `oyun.md`, FBX).
- Işık tacı küme küme yuvarlak sarar; dokusuz bile okunur. Kart normaliyle kâğıt yığını olur.
- Çam: normal dışa + 0,62 yukarı. Çimen: yukarı + 0,45 dışa. Çiçek: başın yönü + dışa.
- Kümelerin birleştiği yer karartılır (A kanalı). Bu olmadan taç tek yeşil leke olur.
- **Arka yüz:** Blender özel normali arka yüzde ters çevirir (EEVEE ve Cycles'ta ölçüldü: +1 → −1). Malzeme `Backfacing` ile geri çevirir. Unity gölgelendiricisi hiç çevirmez.
- Data Transfer ve Normal Edit denenmedi [N]; hacimler formülle belli olduğu için gerekmedi.

## Doku [D]

- `doku.py` yaprakları numpy ile boyar: iki yarı ayrı ton, açık damar, alttakine düşen gölge, arkadaki koyu öndeki açık.
- Kart başına 15–20 iri yaprak. Dal kartın alt ortasından çıkar; kart ucu dışa bakınca doğal durur.
- Boş alanın RGB'si komşu yaprak rengiyle dolar (`tasir`). Alfa kesmede ve mip'te kara kenar çıkmaz.
- Doluluk 0,33–0,42: nottaki 0,6 hedefi **tutmadı**. Artırınca yapraklar birleşip kart kenarı düz çizgi oluyor. Bedeli üst üste çizim; telefonda kartı siluete kırp [N].
- Renk paleti atlasın içindedir: çimen, sap, çiçek de aynı malzemeyi kullanır.

## Sarkan taç (salkım söğüt) [D]

`scripts/sarkan.py`, örnek `scripts/ornek_sogut.py`. `iskelet.py` içinde sarkan tür yok; gövde, dal uçları aşağı bükülmüş `kahraman`.

| Parça | Nasıl |
|---|---|
| Tel yolu | Dışa kavislenir, sonra düşer (`tel_yolu`); kökler dallarda ve bir kubbede |
| Loblar | Alt yükseklikleri eşit olmayan 9 lob (`lob`), teller en yakın loba yaslanır |
| Yakın doku | Dar yapraklı tek tel, `cam1` yuvası (`tel_karti`); UV boyu tel boyunu izler, yaprak boyu sabit kalır |
| Uzak doku | Üç tel, `cam0` yuvası (`uclu_karti`) |
| Rüzgâr ağırlığı | Bağlı uçta Color.R = (yükseklik / boy)², uca doğru artı 0,35 × t^1.5; G = 0; B = 0,8 × t (`ruzgar_rengi`) |

- Dürüst kusurlar: teller fazla düzenli; loblar zor okunuyor; LOD0 üçgen bütçesini aşıyor; rüzgâr Unity'de denenmedi.
- Kendi kartın: `doku.atlas(D, ozel={'yuva': kart})` 8 yuvadan birindeki hazır kartın yerine geçer (`palet` hariç); `tuval`, `yaprak_ciz`, `cizgi`, `kucult` ile çiz. Monkeypatch gerekmez.
- Ağda daraltılan kart daraltılmış çizilmeli: `oran` = (yuva eni başına dünya eni) / (yuva boyu başına dünya boyu). Yanlış değer yaprağı çizgiye çevirir.

## Küçük bitkiler [D]

| Tür | Nasıl | Tuzak |
|---|---|---|
| Çimen | 44–64 bıçak, bıçak başına 5 üçgen, alfasız | 34 bıçak seyrek kaldı; dip rengi zeminden kopuk olmasın |
| Çalı | 1 büyük + 3–4 küçük küme, altı da kartlı | Alt %20'yi boş bırakmak (notta) koyu topu açığa çıkardı; şimdi alt kartlar 23–41 cm toprağa giriyor (boşa çizim) |
| Eğrelti | Ortadan katlı kart şerit, 13 dal | Doku V'si yol boyundan alınır, yoksa uçtaki yaprakçık uzar |
| Geniş yaprak | Gerçek ağ, 17 yaprak, atlasta kendi resmi | Düz renkle plastik gibi durdu |
| Çiçek | Sap + taç yaprağı + göbek, 4–5 saplık öbek | Papatyada en/boy 0,38 tek disk oldu; 0,27 |
| Başak | Üst üste 10 küçük çiçek, her kat 36° dönük | Dönmezse tabak yığını olur |

- Tek katlı ağ (`ince=True`) kendi gölgesine düşer ve lekeli görünür. Önizlemede gölgeyi 3,5 cm geriye kaydırılmış görünmez kopya düşürür.

## Kontrol

- Önden: 3+ küme okunuyor, biri büyük; kenarda yaprak ucu var, kart kenarı yok.
- Dört yandan: aydınlık bölge tek parça geziyor; iç top görünmüyor.
- Yakından: koyu düz yama yok; dal kümeye giriyor, havada küme yok.
