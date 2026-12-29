# H5 — Dört ayaklıda yüz kemikleri

## Aşama ve tür satırları

- `yuz:<no>` aşaması `yuru` ile `fbx` arasında çalışır. Bitmiş, rig'li ağa ağız yarığı, koyu cep, dil, `Jaw` ve göz kapağı kemikleri ekler. Eski noktalar kıpırdamaz; eski yürüme ve koşu aynı kalır. Türe özel yalnız üç satır: `AGIZ` (formdaki ağız oyuğuyla aynı noktalar), `CENE`, `KAPAK`.
  - `CENE dolgu=(kalınlık, yarıçap)`: ince alt çeneyi ağız yarılmadan önce doldurur; uca doğru söner, sönmezse çene ucu buruşur. Yalnız dolgu bölgesinde eski noktalar yerinden oynar.
  - `KAPAK uz=(burun, şakak)`: kapağı göz köşelerine uzatır. `don` ile verilince şakak ucu dönerken derinin altında tutulur; `koyu(nokta)` doğruysa kapak, kapalıyken o boyalı koyu köşeyi de örter.
  İstenirse `HAYVAN_GIRDI` (başka `ag` klasörü) ve `HAYVAN_ESKI` (karşılaştırılacak onaylı .blend) verilir.

Örnek değerler `ornek/tilki.py` (uzun yüz) ve `ornek/kedi.py` (kısa yüz) dosyalarının son satırlarında. Geçiş ölçütü: `log.txt` içinde `YUZ SORUN YOK` ve `gorsel/yuz_<no>.png` açılıp bakıldı.

## Kurallar

- Ağız en fazla 22°. Kapak kapanınca küre %0 görünmeli; kapak ile küre arasında pay kalmalı (tilki 1,4, kedi 0,8 mm).
- Yüz klibini Unity'de **maskeli ya da additive katmanda** oynat; tek başına oynarsa gövde durur.
- `sinirla` bütün ağırlıkları yeniden yazar; yüzü eklerken yalnız yeni noktalara uygula.
- Unity ölçüsünde ilk kare **ağız açık** olsun. Kapalı ağızda üst ve alt dudak noktaları üst üste durur, eşleme karışır ve sahte 27-78 mm fark yazar (`is_fbx.py` `agiz_once`).
