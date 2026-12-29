# Gövde, dal, kök

Kısaltma: H ağaç boyu, D gövdenin en ince yerindeki çap. **[D]** burada denendi, **[N]** yalnız notta.

## Oranlar

| Tür (`iskelet.TUR`) | D / H | İlk çatal | Eğim | Kök açıklığı / D | Durum |
|---|---|---|---|---|---|
| `kahraman` | 0,080 | 0,33–0,52 kademeli | 14° | 4,0 | [D] ana ağaç |
| `kuru` | 0,095 | 0,30–0,54 | 13° | 3,2 | [D] yaşlı, eğri ağaç |
| `cam` | 0,060 | dal yok, kart var | 2° | 2,4 | [D] |
| `narin`, `bogumlu`, `tombul` | 0,055 / 0,165 / 0,115 | 0,42 / 0,45 / 0,33 | 4–6° | 4,1 / 2,0 / 2,3 | iskelet hazır, görsele bakılmadı |
| Meşe, palmiye | 0,10–0,13 / 0,05 | 0,25–0,35 / dal yok | 0–25° | – | [N] öneri |

## İşe yarayan kurallar [D]

- Gövde boru değil: dip 2 kat, bel 1, çatal 1,35 kat (`taban`, `cat`).
- Dallar 137,5° dönerek dağılır, alttaki yatık, üstteki dik. Yandan da dolu görünür.
- Oluk ve burgu geometride: 5 oluk, derinlik yarıçapın 0,12–0,15'i, gövde boyunca 220–260°. Işıkta ve siluette okunur.
- Ana dal gövdenin yarısı kadar kalın (`oran` 0,50–0,56). 0,48 dolu taç altında cılız kaldı.
- Kök gövdeden 1,45 D yukarıda başlar, ucu toprağa iner. Yatay başlayan kök boynuz gibi durdu.
- Kökün ucu gömülü, sırtı çıkık; boyları eşit değil, eğimin karşı yanındaki uzun.
- İnce kabuk ayrıntısı ağa girmez, döşenen dokudan gelir.

## Notta yazıp tutmayan [D]

| Notta | Olan | Yapılan |
|---|---|---|
| Kahramanda dip açılması 1,3 + kök 2,6 | Dip eteği kökü yuttu, kök görünmedi | `taban` 0,85, `kokR` 4,0 |
| Dal kademesi 3 | Yan dal uçları iğne gibi kaldı, tacın içinde görünmüyor | Yapraklı ağaçta `kad=2`; kuruda 3 iyi |
| Düşük ağ: iç içe borular | Çatalda kesişim çizgisi | Borular voxel ile kaynar, çatal yumuşar, Decimate iner |
| Çam dalı gerçek ağ (22 dal) | Kartların altında kalır, üçgen boşa gider | Dal yok, kart katları |

## `Govde` ne yapıyor

1. Her yol yuvarlak uçlu sık boru olur (`boru`).
2. Voxel D/26 ile tek parça; yumuşatma çatalda güçlü (36 tur), düz yerde zayıf; kök dibine 54 tur daha, yoksa kökler basamaklı çıkar.
3. `dusuk(üçgen)`: Decimate, sonra normal **yoğun formdan** alınır. 1500 üçgen yoğun form gibi gölgelenir, ayrıca bake gerekmez.
4. UV yüz yüz en yakın boruya göre: U çevre, V boy. Doku parçanın eksenini izler; dal birleşiminde desen kesilir, karartma örter.
5. Karartma ışınla ölçülür, köşe renginin A kanalına yazılır.

## Kahraman ağaç daha ileri gidecekse [N]

Yakından bakılan tek ağaçta gövdeyi `blendwright:sculpt` ile yont (`sim=False` şart, yoksa aynalanır), `blendwright:retopology` ile pişir. Bu birleşim denenmedi.
