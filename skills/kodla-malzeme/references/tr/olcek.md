# Doku boyu, yoğunluk, atlas, palet

## Doku boyu
`doku_boyu(o, hedef)` modelin UV'sinden gereken piksel sayısını söyler: `yoğunluk = doku × kök(UV alanı / yüzey alanı)`.

| Kullanım | piksel/m (başlangıç; ölçülmüş değil, öneri) |
|---|---|
| Stilize, uzak kamera | 128–256 |
| Stilize, yakın kamera | 256–512 |
| Gerçekçi, üçüncü şahıs | 512 |
| Birinci şahıs, elde tutulan | 2000–4000 |

- Aynı sahnede fark iki katı geçmesin. Küçük ve elde tutulan eşyaya atlas içinde ağırlık ver.
- **En küçük ayrıntı ≥ 2,5 piksel.** `Mal(yog=...)` deseni buna göre büyütür. Daha ince ayrıntı normale değil pürüze gider.
- Yoğunluğu UV açıldıktan **sonra** ölçüp `yog`'a ver; tahminle verilen yoğunlukta ince desen kaybolur.

## Boşluk
Taşma (margin) `doku / 256` piksel, en az 4. İki ada arası bunun iki katı. Kalan boş yer `doldur` ile en yakın renge boyanır; boş siyah kalırsa Unity'nin uzak mip'lerinde kenara sızar.

## Atlas mı, palet mi, ayrı doku mu

| | Ne zaman | Bedel |
|---|---|---|
| **Palet** (`palet_uv`) | Düz renkli model; çok malzemeli silah, eşya | 64×64, pişirme yok. Aşınma, geçiş, desen olmaz |
| **Atlas** (`atlas_uv`, `atlas_pisir`) | Birlikte görünen küçük eşyalar | Tek doku seti; biri değişince hepsi yeniden pişer |
| **Ayrı doku** | Kahraman eşya, karakter, elde tutulan | Eşya başına malzeme |
| Trim sheet | Modüler bina, uzun kenar | **Denenmedi** |
