# LOD, rüzgâr, dağıtım, FBX

**[D]** burada denendi, **[N]** yalnız notta, **[U]** yazıldı ama Unity'de çalıştırılmadı.

## Üçgen bütçesi

| Varlık | Notta (öneri) | Çıkan [D] |
|---|---|---|
| Geniş yapraklı ağaç 6 m | 2500 / 1000 / 300 | 3133 / 1046 / 477 |
| Çam 8 m | aynı | 1981 / 1071 / 317 |
| Yaşlı ağaç 5 m | aynı | 1805 / 801 / 318 |
| Salkım söğüt 7 m | – | 5668 / 1748 / 719 |
| Çalı | 600 / 300 / 80 | 640–884 / 144–176 / 112–136 |
| Çimen öbeği | 200 / 100 / 40 | 320 / 105 / 17 |
| Çiçek öbeği | 300 / 150 / 40 | 264–568 / 72–180 / 24–72 |
| Eğrelti, geniş yaprak | – | 260 / 108 / 20 ve 340 / 132 / 56 |

- Geniş yapraklı ağaç bütçeyi aşar. Kısmak için önce `sik`, sonra `ucgen`; altına inince iç top görünür.
- LOD kademesi kartı siler, kalanı büyütür: taç incelmez.
- Zayıf uzak sürümler: çalı LOD2 iri yapraklı, papatya LOD2 tek saplı kalıyor; ikisini de ancak uzakta aç.
- Son kademe sonrası (iki çapraz kart ya da impostor) yapılmadı [N].

### Uzun sarkan teller [D]

"Kartı sil, kalanı büyüt" kuralı (`LOD_KART`) uzun telde işlemez: yakın kartı genişletmek yaprağı devleştirir. Bunun yerine her kademede:

1. Daha az tel (%100 / %36 / %17) ve tel boyunca daha az nokta (6 / 4 / 3) bırak.
2. Üç tel taşıyan uzak dokuya geç ve kartı genişlet (×2,3, ×3,4).
3. Yaprak boyunu koru: her dokuyu kendi `oran` değeriyle çiz (`references/tr/yaprak.md`).
4. Üç kademeyi aynı kameradan karşılaştır; uzak kademelerde tel tepeleri hâlâ küt.

## Köşe verisi

| Yer | Anlam |
|---|---|
| Color.R | Eğilme: (yükseklik / boy)², kökte 0 |
| Color.G | Kart ya da bıçak fazı |
| Color.B | Titreme: kart ucunda 1 |
| Color.A | Karartma (AO) |
| UV0 | Atlas ya da kabuk |
| UV1 | x: ton farkı, y: kartta yükseklik |

İki kaynak notun renk düzeni çakışıyordu; renk rüzgâr notundan alındı, kalan veri UV1'e kondu. Renk **doğrusal** yazılır (`colors_type='LINEAR'`), yoksa eğilme bozulur.

## Rüzgâr

Formül `bitki.ruzgar` (Blender'da ölçüm için) ve `KodlaBitki.shader` içinde aynıdır [D formül, U shader].

| Ölçüm, dört an [D] | Ağaç (genlik 0,35) | Çimen (genlik 0,12) |
|---|---|---|
| Dip kayması | ≤ 0,0001 m | 0 |
| En çok kayma | 0,12 m | 0,07 m |
| Kenar uzaması | ≤ %1,6 | ≤ %7 |

- **Notta yazıp tutmayan:** kaynak not her karta ayrı faz verir. Ağaçta kart fazı 0,5 olunca kart daldan 7 cm ayrılıyor; 0'da hiç ayrılmıyor. Ağaçta 0, çimende 0,8.
- Yer değişince boy korunur: köşe kökten aynı uzaklıkta kalır, ağaç uzamaz.

- Salkım söğüt (genlik 0,35, `ornek_sogut.py`) [D]: dip kayması 0,0003 m, en çok kayma 0,13 m, en çok kenar uzaması %4,6 (2 cm üstü kenarlar). Telin daldan ayrılıp ayrılmadığı ölçülmedi; Unity'de denenmedi.

## FBX [D dışa aktarma ve geri okuma, U Unity]

- Tek dosyada `<ad>_LOD0/1/2`; pivot kökte. Ağaçta kök uçları 6–9 cm, çalıda alt kartlar 23–41 cm toprağın altındadır; çim ve çiçekte taban z = 0.
- Eksen: `bake_space_transform=True`, `FBX_SCALE_UNITS`, −Z ileri, Y yukarı. Unity'de `bakeAxisConversion` **kapalı**.
- `fbx_denetle` **dosyadaki sayıları** okur: yer, normal, renk, iki UV.
- Sonuç: 16 tür, 48 ağ. Yer farkı 0, normal farkı en çok 0,02°, renk farkı 0, iki UV her ağda var.
- **Normal `custom_normal` özniteliğine doğrudan vektör yazılır** (Blender 5.3'te denendi). `normals_split_custom_set` iki ağacın ince dallarında FBX'e 30 köşede sıfıra yakın normal gönderdi; papatya ve geniş yaprakta da birkaç köşe saptı.
- Kontrol dosyanın kendisinden yapılır. Blender'a geri alıp bakmak yanıltır: içe aktarıcı köşe rengini varsayılan olarak sRGB sayar, 0,29 fark görünür.

## Dağıtım [D]

- `dagit.py`: zemine 0–1 maske yaz (yol, eğim), Poisson ile saç, örnek kalsın. Çıktı CSV: `tur,x,y,z,qx,qy,qz,qw,olcek` (Unity ekseni).
- Sahne: 13.356 çimen örneği, toplam 2,54 milyon üçgen (LOD karışık). Oyunda LOD ve uzaklık kesmesi şart.
- Notun "çalıştırılmadı" dediği taslak çalıştı. `unity/BitkiSac.cs` CSV'yi sahneye dizer, ama yalnız derlendi (Unity 6000.6), **hiç çalıştırılmadı**; malzeme bağlamaz, örnek başına bir nesne açar (binlercesi için ağır; instancing kullan).
- CSV `tur`: listeden `koleksiyon` adları ad + A, B, C olur; `tur` FBX dosya adıyla aynı olsun diye `{FBX adı: Ag}` sözlüğü ver (`ornek_sogut.py`).
- Küre gezegen: bu skill'de ayrı bir saçıcı yok, denenmedi.

## Unity sonucu [U] (2026-12-23, 6000.6.10, URP 17.6, Linear, boş proje)

- Gölgelendirici hatasız derlendi. 16 türün hepsi dik ve 1:1 boyda; `LODGroup` üç kademeyle kendiliğinden kuruldu (0,25 / 0,13 / 0,01). İki UV ve köşe rengi yerinde.
- Arkadan bakınca yapraklar kararmıyor. Rüzgârda taç oynuyor, gövde dibi duruyor; kopan kart görülmedi.
- CSV'deki 13.356 örneğin dönüşü doğru okundu (yukarı yönü en az 0,994).
- FBX içindeki malzeme adları `Kabuk_*` ve `Bitki_Atlas*`; malzemeyi elle ya da betikle bağla (`BitkiDene.cs` örneği).
- Ölçülmedi: kare hızı, Forward+/Deferred, telefon, oynatma kipi.

`BitkiDene.cs` kendi FBX adlarını bekler. Kendi bitkilerin için değiştir: `hep.Add(Koy(...))` satırı, `kc` dizisi, çimen döngüsü (`Cimen_A` / `Cimen_B`) ve LOD listesi (`Mese_A`, `Cam_A`). `Koy` kabuk dokusunu addan seçer (`Cam`, `Kuru`, yoksa `mese`; `Sogut` `mese` kullanır).

## Yeni projede bakılacak [U]

1. `unity/BitkiAktar.cs` → `Assets/.../Editor/`; FBX ve doku → yolunda `/Bitki/` geçen klasör.
2. İki malzeme, `Blendwright/Bitki`: kabuk (`_Cutoff` 0, normal map, `_Titreme` 0) ve atlas (`_Cutoff` 0,5). Çimen için üçüncüsü (`_KartFaz` 0,8).
3. Ağaç dik ve 1:1 boyda mı; LODGroup kuruldu mu.
4. Yaprağın arka yüzü ön yüzle aynı parlaklıkta mı.
5. Rüzgârda dip sabit mi, kart daldan kopuyor mu.
6. Renk Blender görseline yakın mı (proje Linear olmalı).
7. **Static Batching kapalı**: birleşen ağ pivotu kaybeder, örnek fazı bozulur [N].
