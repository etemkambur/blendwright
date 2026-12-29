# Unity'ye alma ve sınama

Unity 6000.6.10f1'de, boş projede denendi (`Root` ve çok klip de: insan 2 klip, köpek, tilki, 13 klipli dosya).

## Boş projede sınama

`fbx(...)` ve `unity_kontrol(...)` aynı klasöre yazdıktan sonra:

```bash
python <skills>/rig/scripts/unity_dene.py "<klasör>" "<isteğe bağlı normal.png>"
```

15–25 sn. Proje varsayılan olarak bulunduğun klasördeki `blendwright_unity_deneme` (`--proje` ile değişir); yoksa kurar. Unity yeri bulunamazsa `--unity` ile ver. Ölçü dosyasındaki her klip ayrı ayrı oynatılır; görselde her klip bir satırdır. Kullanıcının açık Unity'sine dokunmaz. İçinde `.blendwright-rig-deneme` olmayan projede çalışmayı reddeder; o dosyayı oyun projesine koyma.

| Çıktı | Beklenen |
|---|---|
| Generic `pisirilmis` ve `betikli` | En çok 0,01 mm. Fazlaysa ölçek, eksen ya da ağırlık sınırı bozulmuş |
| `N klip: …` | Dosyadaki klip sayısı ve süreleri. `SORUN:` satırı eksik klibi söyler |
| `avatar gecerli True insan True` | Humanoid kuruldu |
| `eslenen kemik` | Bizim adlarla 52; eksikse kemik adına bak |
| Humanoid `betikli` | Ortalama 4–6 mm, en çok ~46 mm. Humanoid kas uzayından geçtiği için sıfır olmaz |
| `(kok hareketi acik)`, `karakter (x, y, z) m` | Yer değiştiren klip Humanoid'de Apply Root Motion ile oynatıldı; `x` işareti Unity'de terstir (sola = eksi) |
| `ara kemik 0` | İskelette ara kemik yok ya da adı değişmiş |

## Oyun projesine alırken

- Rig: karakter **Humanoid**, Create From This Model. Hayvan ve prop **Generic**.
- Animation: Root Transform Rotation, Position (Y), Position (XZ) üçünde de Bake Into Pose açık, Based Upon = Original. Kapalıyken çömelme 36 cm kaydı. `Root`'u ilerleyen klipte (kaçınma, atılma) Rotation ve XZ kapalı kalır, Animator'da Apply Root Motion açılır.
- **Generic rig'de kök hareketi** kendiliğinden yanlış eksene gider: `animation/scripts/unity/KlipAyar.cs`'yi `Assets/Editor`'a koy, `fbx(klipler=…)`'in yazdığı `.json`'u FBX'ten önce kopyala. Humanoid'e gerek yok.
- `scripts/unity/YarimKemik.cs` projeye kopyalanır ve karakterin en üst nesnesine eklenir; `Half` (ara), `Twist` (burma) kemiklerini ve `KapakNormal` şeklini duruş pozunda kendi bulur. Generic klipte bunlar zaten vardır, betik şart değil. Humanoid klip insan kemiği olmayanı almaz: ya bu betik ya da `blendwright:animation`'un `KlipAyar.cs`'si (maskede `Hips` altını açar).
- **Humanoid'de en iyisi `KlipAyar.cs`** (burma kemikli gövde): betiksiz en çok sapma 86 → 32 mm. Kol ve bacak burulmasını da üst kemikte bırakır. `YarimKemik.cs` ile birlikte durabilir.
- Humanoid'in tanıdığı yüz kemikleri yalnız `LeftEye`, `RightEye`, `Jaw`; ötekiler maskeyle gelir (yüzde denenmedi). `YarimKemik.cs` kaş, dudak, yanak sürmez.
- Betik `LateUpdate`'te çalışır. Aynı uzva IK yazan başka betik varsa ondan sonra çalışmalı (Script Execution Order).
- Quality > Skin Weights: 4 Bones. 2'de eklemler kırılır.
- Kontrol kemikleri FBX'e gitmez; animasyon deri kemiklerine pişer.
- Göz, silah, kask ayrı nesneyse kemiğin altına konur, deri ağına katılmaz.
- Unity ağda ya da `Iskelet` nesnesinde -90° X dönüşü gösterebilir (`r(270,0,0)`), kök 0 ve ölçek 1'dir. Zararsız.
- Projedeki mevcut klipler başka iskeletten geliyorsa yalnız Humanoid üzerinden aktarılır; denenmedi.

## Kapalı kapağın ışığı (`KapakNormal.L/.R` şekilleri)

- Şekil konumu değiştirmez, yalnız normali düzeltir. Kapalı gözde sapma ortalama 12,1° → 0,0°; açık gözde fark 0.
- **Sıra (Blender):** `yuz_sina` → `kapak_normali(o, arm, POZ, I)` → `animasyon` → `fbx(…, klipler=…)` → `sekil_json('<ad>.json', o)`. `fbx` `.json`'u baştan yazar, `sekil_json` hep sonra gelir.
- **Unity:** `scripts/unity/KapakNormal.cs` `Assets/Editor`'a; `.json` FBX'ten önce, aynı klasöre, aynı adla. FBX tek başına yetmez: Unity 6000.6 FBX'teki şekil normalini 0 okudu. `Import Blend Shapes` açık, ölçek 1. `KlipAyar.cs` aynı `.json`'u okur; ikisi birlikte denendi, sorunsuz.
- **Sürme (0-100):** `LidUp`'ın kapanma açısı / tam kapanma açısı × 100. Klibe pişer. Kodla sürülen gözde `YarimKemik.cs` yapar; `kapakAcisi` alanına `ornek_yuz.py`'nin yazdığı "kapatma acisi ust" girilir (denenen kafada 40,7).
