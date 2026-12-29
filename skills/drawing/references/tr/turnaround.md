# Turnaround ve 3D referans

Örnek: `scripts/ornek_turnaround.py`, `blender_ref.py`.

## Yapım
1. Karakteri 40 derece A-pozda, simetrik iskeletle kur (`apoz()`), aynı modeli yaw 0, 90, 90 kolsuz, 180 ile ortografik çiz.
2. Kolsuz yan görünüş ekle: kol, gövde yan çizgisini saklar.
3. Hizalama çizgisi eklemden gelsin (tepe, kaş, çene, omuz, dirsek, bel, bilek, kasık, diz, ayak bileği, zemin), elle yazma.
4. A-poz geniştir (yaklaşık 5,2 kafa). Görünüş aralığını ona göre aç; soldaki etiketlere pay bırak.
5. Asimetrik parçaya (kürk, kese, kayış) bak: arkada ekranın öbür yanına geçmeli.

## Ayrı kareler
```bash
python ornek_turnaround.py sayfa.png .03 1        # sayfa, 35-50 sn
python ornek_turnaround.py - .035 1 kareler       # on, yan, yan_kolsuz, arka, uc_ceyrek + kaba_govde.obj, 50-60 sn
python ornek_turnaround.py - .035 1 kareler stilize   # stilize oranla; yazdığı "tepe birimi"ni not al
```
2560 px kare, saydam zemin, 290 px/kafa, zemin alttan 100 px. Hepsi aynı ölçekte.

## Blender
```bash
python "<skill>/scripts/blender_sira.py" -- --factory-startup --python-exit-code 1 -P "<skill>/scripts/blender_ref.py" -- "<kareler>" "<cikti.blend>" 1.80
```
Stilize karede sona tepe birimini ekle: `... "<cikti.blend>" 1.20 6.55`.
Zemini z=0'a, boyu verdiğin metreye oturtur; `REF_on`, `REF_yan`, `REF_arka` empty'leri ve `KABA_GOVDE` koleksiyonu ayrı bir .blend'e yazılır. Kullanıcının açık Blender penceresine dokunma; dosyayı kullanıcı açar. Sıra "yer ya da bellek açılmadı" derse `--bekle 1500` ekle. Yalnız ortografik görünüşte kullanılır.
`PX, PAY, N` iki dosyada aynı olmalı.

## Sınama (hepsini yap)
| Sınama | Ölçüt | Denemede |
|---|---|---|
| Satır: ilk ve son dolu satır her görünüşte aynı | fark 0-2 px | 0 |
| Ayna: ön ile aynalı arka silüeti | IoU ≥ .98 | .985 |
| Model: Blender'da kaba gövde ile kare | IoU ≥ .97 | ön .982, yan .984, arka .982; stilize .984, .986, .983 |

Model sınamasındaki fark büyük ölçüde çizgi kalınlığıdır: kare çizgiyi de içerir. Parmak gibi ince yerde birkaç piksel dışarı taşar.

## Sınır
- Kaba gövde modelleme ölçüsüdür, oyun ağı değildir: üçgenli, iç içe geçmiş 41 parça.
- Karede ışık ve gölge pişmiştir. Doku kaynağı olarak kullanma.
- Notlardaki genişlik tablosu (her yükseklikte tek en) kullanılmadı; model aynı işi daha doğru yaptı.
