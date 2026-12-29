# L1 · Stüdyo ışığı

Denendi: gövde (1,6 m), tabanca (18 cm), kafa (30 cm).

## Dil
- `S` = modelin en uzun kenarı. Işık uzaklığı ve boyu S ile çarpılır; watt uzaklıktan çıkar.
- Azimut kameraya göre: 0 kamera yönü, + kameranın sağı, 180 arkası.
- Oran = yüzeye düşen ışık. 1 = gri kart tam 0,18.

| Işık | Güç |
|---|---|
| Area | `9,87 × d² × oran` W |
| Point, Spot | `39,5 × d² × oran` W |
| Sun | `3,14 × oran` (uzaklıktan bağımsız) |

**Denendi:** gri kürede Sun 0,180; Area ve Point 0,197–0,203 (küre 10 cm daha yakın olduğu için beklenen 0,205). EEVEE ve Cycles aynı. 18 cm ve 1,6 m model aynı düzende aynı pozlamayı aldı.

## Düzenler (`DUZEN`)
| Ad | Ana | Dolgu | Kenar | Fon | Ne verir |
|---|---|---|---|---|---|
| klasik | +45° / 40° | 0,2 | iki yanda 1,5 | koyu gri | form okunur, her modele uyar |
| dramatik | +55° / 45°, küçük | 0,06 | gölge yanında 2 | siyaha yakın | sert gölge, kas ve yüz |
| ters | +122° / 35°, büyük | 0,16 | ana ışık zaten arkada | orta koyu | önü gölgede, atmosfer |
| urun | tavan + iki yan | — | arkada 1 | açık gri | temiz katalog |
| kelebek | tam önde 50° | alttan 0,2 | arkada 1,5 | koyu gri | düz, temiz yüz |

Değiştirmek için: `degis={'ana': dict(az=60, oran=1.4)}`.

## Tutmayan öneriler
- **Kenar ışığı bağlanmazsa** arkadaki zeminde modelden parlak bir leke yapar. `bagla` ile yalnız modele verildi, düzeldi.
- **Ters ana ışık 140°'de** çok ince kaldı, model silüete döndü. 122° ve 0,16 dolgu iyi.
- **Şerit gücü 3** koyu metalde görünmedi. 8–20 gerekti; yeri ±62°.
- **Düz fon** koyu tarafı yuttu. Fonun arkasına ayrı yumuşak ışık (`fonisik`) eklendi.
- **Dramatikte kenar −125°'de** yüzün yarısını beyaza boğdu, ince çizgi kalmadı. −142° yapıldı.
- Dramatikte 4500–4800 K teni turuncuya boğdu; 5000 K.

## Malzemeye göre
- Koyu metal, polimer: `serit=12`, fon klasik ya da urun. Şeritsiz sürgü düz siyah çıkar.
- Açık renk model: fonu koyult (`fon=(.04,.04,.045)`).
- Cam ve sıvı: `cam(...)` + Cycles (`scripts/ornek_cam.py`). Gölge ışını saydam geçmezse cam simsiyah gölge atar ve içindeki mantar kararır. Koyu düzende `serit=12, fonisik=1.6`; açık zeminde `serit=8, fonisik=.8`. Sekmeyi 8'den 24'e çıkarmak gözle fark yaratmadı.

## Kontrol
`tek_tek(st, klasor)` her ışığı ayrı çeker. Ana tek başına formu anlatmalı, kenar ince çizgi kalmalı, dolguda ikinci gölge olmamalı.
