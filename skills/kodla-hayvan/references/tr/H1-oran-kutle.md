# H1 özeti · oran ve kütle

Kaynak: 5 video (ayı ve kedi satırları videoda yok, öneri).
Ölçek: **H = cidago (omuz üstü) = 1.** Baş −Y, yukarı +Z, yer z = 0.

## Oranlar (H = 1)
| Ölçü | Köpek | Geyik | At | Kedi* | Ayı* | **Tilkide kullandığım** |
|---|---|---|---|---|---|---|
| Gövde boyu | 1,10 | 0,91 | 0,98 | 1,20 | 1,30 | ~0,80 (kısa = sevimli) |
| Göğüs derinliği | 0,52 | 0,45 | 0,45 | 0,42 | 0,60 | ~0,45 |
| Karın → yer | 0,57 | 0,57 | 0,55 | 0,60 | 0,40 | ~0,57 |
| Kafa boyu | 0,37 | 0,33 | 0,35 | 0,32 | 0,40 | ~0,60 (×1,16 büyütüldükten sonra) |
| Dirsek z | 0,50 | 0,56 | 0,55 | 0,53 | 0,48 | 0,50 |
| Diz z (arka) | 0,46 | 0,55 | 0,61 | 0,50 | 0,42 | 0,50 |
| Topuk z | 0,33 | 0,40 | 0,37 | 0,30 | 0,10 | 0,29 |
| Bilek z | 0,23 | 0,29 | 0,33 | 0,23 | 0,18 | 0,235 |
| Bacak kalın → ince | 0,18→0,09 | 0,12→0,06 | 0,14→0,06 | 0,12→0,07 | 0,24→0,18 | köpeğe yakın |
| Kuyruk | 0,45 | 0,12 | 0,65 | 0,9 | 0,08 | ~1,15 (ana abartı) |

\* videoda yok; gerçek yan fotoğrafla karşılaştır.

**Kuş** (gövde boyu L = 1): derinlik 0,5, eksen ~12° kuyruğa eğik, bacak kökü göğüsten 0,35-0,48 L geride. Küçük ötücü kuşta kafa 0,40-0,45 L, boyun yok gibi.

## Kedide kullandığım (H = 1, tekir, formdan ölçüldü)
| Ölçü | Değer | Ölçü | Değer |
|---|---|---|---|
| Burun → kıç | 1,44 | Dirsek / diz / topuk / bilek z | 0,53 / 0,50 / 0,295 / 0,235 |
| Karın → yer (göğüs / bel) | 0,55 / 0,62 | Ön bacak kalın → ince | 0,17 → 0,095 |
| Bel derinliği | 0,36 | Arka bacak kalın → ince | 0,19 → 0,09 |
| En: göğüs / bel / sağrı | 0,38 / 0,29 / 0,39 | Kuyruk boyu / yarıçap | 1,23 / 0,05, uç 0,026 |
| Kafa boyu / eni | ~0,58 / 0,63 (`KS` 1,16) | Göz R / merkez x / eğim | 0,089 / 0,137 / 8° |
| Kafa tepesi / kulak ucu z | 1,42 / 1,61 | Tüy | 3 yanak + 2 göğüs tutamı |

Tilkiden ayıran: kısa ağız kutusu, yuvarlak ve geniş kafa, ince uzun gövde, ince dik kuyruk, sırtla aynı yükseklikte sağrı.

## Stil çarpanı
| | Sevimli | Tarafsız | Tehditkâr |
|---|---|---|---|
| Kafa | ×1,5-1,8 | ×1,15-1,3 | ×1, alçakta |
| Göz | ×2-3 | ×1,3-1,5 | ×0,8 |
| Ağız kutusu boyu | ×0,4-0,65 | ×0,85 | ×1,2 |
| Bacak boyu | ×0,55-0,8 | ×1 | ×1, katlı |
| Pati | ×1,4-1,7 | ×1,25 | ×1,3 |
| Kulak | ×1,3-2 | ×1,2 | küçük |

**Tek abartı kuralı:** bir ana (kuyruk), bir ikinci (kulak) seç. Gerisi sade.

## Göz yönü (önden yana sapma)
Kedi 10-15° (kullandığım 18°), köpek ve ayı 20-30°, at ve geyik 60-70°, kuş 60-80° (baykuş 15°), balık 80-90°.

## Ne tuttu, ne tutmadı
- **Tuttu:** eklem yükseklikleri, arka bacak Z'si (diz önde, topuk geride), göğüs > bel, tek abartı kuralı, siyah silüetle bakmak.
- **Yetmedi:** notun ağız kutusu yarıçapı (0,085 → 0,06) tilkide ince boru oldu. Kökte ~0,11, elmacığı ayrı kütle yap.
- **Yetmedi:** göz egimi. 14° kızgın durdu, 8° iyi.
- **Kullanmadım:** `kesit_govde` + `birlestir` + remesh yolu. Yerine parça başına yumuşaklığı ayrı SDF (`form.py`): tek seferde kaynıyor, kasıkta remesh deliği çıkmıyor.
- **Denenmedi:** ayı, at, geyik, balık, tehditkâr stil.
