# L3 · Cycles

Ölçüm: RTX 5060 (8 GB), OPTIX, gövde klasik düzende 480×600. "Fark" = 1024 örneklik kareye uzaklık; küçük iyi. Tablo ağaç açıkken ölçüldü; `sunum` ağaç kapalıyken 1,0–1,1 sn.

| Ayar | Süre | Fark | Sonuç |
|---|---|---|---|
| CPU, 32 örnek | 11,4 sn | — | aynı ayar GPU'da 0,8 sn: **14 kat** |
| `deneme` (32, eşik 0,1) | 0,8 sn | 0,012 | ışık ve kadraj kararı |
| **`sunum` (128, eşik 0,03)** | 1,4 sn | 0,010 | varsayılan |
| `son` (256, eşik 0,01) | 2,1 sn | 0,009 | yalnız büyük son kare |
| `sunum`, eşik 0,01 | 3,1 sn | 0,010 | 2 kat süre, görünür kazanç yok |
| 32 örnek, denoise yok | 0,9 sn | 0,066 | çok kumlu |
| 128 örnek, denoise yok | 1,2 sn | 0,030 | kumlu; denoise'lu 32'den kötü |
| Denoise CPU'da | 3,3 sn | 0,010 | GPU'da 1,4: `denoising_use_gpu` açık kalsın |
| 12 sekme (8 yerine) | 1,3 sn | 0,010 | stüdyoda fark yok |
| Fast GI | 1,2 sn | 0,013 | kazanç az, gerek yok |
| Kostik açık (tabanca) | 0,9 sn | 0,003 | süre ve görüntü aynı |

Süreler küçük karede; 1600 pikselde ölçülenler SKILL.tr.md'de. İlk kare hazırlık yüzünden yavaştır.

## EEVEE mi Cycles mı
Stüdyoda süreleri yakın çıktı: gövde 2,3'e 1,4 sn, tabanca 0,7'ye 0,9, kafa 0,9'a 1,1. Seçimi süre değil görüntü belirler.
- **Cycles:** son kare, ışık hüzmesi, yumuşak gölge, seken ışık.
- **EEVEE:** ışık ararken, dış mekân, toon, turntable, oyun önizlemesi.

## Işık ağacı (`use_light_tree`)
**5.3.1'de ışık bağlama ile birlikte yanlış sonuç veriyor.** Sınama: ışıklar tek tek çekilip toplandı, sonra hepsi birden çekildi. İkisi eşit olmalı.

| Bağlı ışık | Ağaç | Toplam (model) | Hepsi birden |
|---|---|---|---|
| var | kapalı | 0,0996 | 0,0996 |
| var | **açık** | 0,0996 | **0,1768** |
| yok | açık | 0,1010 | 0,1008 |

Yaygın öneri "çok ışıkta açık tut" der; `bagla` kullanan stüdyoda **tutmadı**: model %77 fazla parladı. `cycles()` bağlı ışık görürse ağacı kapatır, yoksa açar. Bu yüzden `cycles()` ışıklardan **sonra** çağrılır. Kapalıyken EEVEE ile fark azaldı (EEVEE aynı kürede 0,0906, Cycles'tan %9 koyu).

## Kurallar
- `--factory-startup` GPU tercihini siler. `cycles()` yeniden açar ve aygıtı döndürür; `CPU` dönerse dur, nedenine bak.
- `HIPEW initialization failed` uyarısı AMD içindir, zararsız.
- Persistent data kapalı: bellek başka programlara kalsın. Uzun dizide açmak **denenmedi**.
- Koyu düz duvarda denoise lekesi kalır (hüzme karesi). Örneği ve çözünürlüğü artır; duvara doku ver.

## Denenmedi
Portal, path guiding, deri altı saçılması (SSS), cam ve kostik ürünü, saç kartı, OptiX denoise, tile boyu, animasyon denoise.
