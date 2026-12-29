# A4 · İkincil hareket: saç, kayış, kuyruk

## Denendi: `kemik_zinciri` + `yayla`

Yay-sönüm benzetimi kare kare çalışır, sonuç kemik anahtarı olur; Unity'de fizik gerekmez. Sıra: zinciri kur → deriyi bağla → `Karakter` → `pisir` → `yayla`. Yay **en son**: klibi yeniden pişirince yay silinir.

| | Döngü | Aksiyon |
|---|---|---|
| saç `hz` (kökten uca) | 4,5 · 4 · 3,5 · 3,5 | 6 · 5,5 · 5 · 5 |
| saç `sonum` | 0,65 | 0,75 |
| kayış `hz` / `sonum` | 5 / 0,6 | 5 / 0,6 |
| `tavan` (derece) | 35-45 | 35-45 |
| `agirlik` | 0,3 | 0,3 |

- Döngü kapanışı: 4 tur ön koşudan sonra iki tur arasındaki fark 0,0°.
- En çok açılma: yürüyüş 4-8°, koşu 9-33°, yumruk ve zıplama 32-45°. **Aksiyonda tavana dayanıyor**; daha sakin istenirse `hz` artır, tavanı düşürme (tavan sert durur).
- `carpis` kapsülleri şart: olmadan saç sırta giriyor. Yarıçapı gövdenin o yerdeki yarı kalınlığı yap.
- Kökten uca `hz` azalsın; uç geç gelir.
- Yayın olmadığı gecikme (göğüs, omuz, dirsek, bilek, baş) tabloda `gec=` ile: kalça 0, göğüs 1-2, üst kol 3, dirsek 4-5.

**Notta yazıp tutmayan:** 4 Hz ve 0,5-0,7 sönüm yürüyüşte iyi, yumrukta kırbaç gibi savurdu.

**Denenmedi:** kumaş benzetimini kemiğe aktarma, kaslı titreme, gerçek saç ağı (yalnız boru ile denendi), Unity'de çalışma anı yayı.
