# G3 · Eğriden modelleme

**Araç:** `egri.py` → `cit_agaci`, `boru_agaci` (boru + sarkan kablo), `ray_agaci`. **Denendi:** açık kenar 0, UV yoğunluğu ~1 (boru 2), FBX geri okuma aynı.

- UV'de V = eğri **uzunluğu** / karo. Factor kullanma, uzun eğride doku gerilir.
- Kapalı profil UV dikişini bozar: profil 360° açık yay (kenar + 1 nokta), UV yazıldıktan sonra Merge by Distance. Köşe UV'si ayrı kalır.
- `Set Curve Radius` Curve to Mesh'i **etkilemiyor**; yarıçapı `Scale` girişine ver.
- Boru dirseği: Fillet Curve (Poly). Dirsek yarıçapı boru yarıçapından büyük olsun.
- Çit paneli: eğriyi panel boyuna göre tam sayıya böl, paneli iki kazık arasına **ölçekle**; boşluk kalmaz. Kazığın Z'si dik kalır.
- Ray, yan yamaçta toprağa girer. Sol, orta ve sağdaki zeminin en yükseğini alıp yumuşat (betikte var).
- Kapakla gövdeyi Merge by Distance ile birleştir; yoksa kapalı görünen ağ açık kalır.
- Set Curve Normal: arazide `Z Up`, dik çıkan boruda `Minimum Twist`.
- İskele: her tahta iki bölme çizgisi arasına kama gibi oturur. 90° köşede tahtalar biner, yay kullan. Direkler zemini okumaz; `Direk boyu`nu en derin yere göre ver.
- Konak boş ağdır, eğri nesne girdisinden gelir. Object Info `RELATIVE` olduğu için konağı orijinde tut.

**Denenmedi:** kapalı (halka) eğride ray dikişi, kendi üstüne kıvrılan boru, bina/loft, özel pah profili.
