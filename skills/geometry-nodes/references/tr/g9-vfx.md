# G9 · VFX ağları

**Araç:** `vfx.py` → `slash`, `halka`, `kalkan`, `girdap`, `patlama` (`_agaci`), `mat_vfx`, `mat_patlama`. **Denendi:** 144 / 192 / 476 / 400 / 5120 üçgen; FBX geri okuma aynı.

- 0–1 UV'li düz ızgara **önce UV'sini yazar, sonra bükülür**. Açma (unwrap) gerekmez.
- Anlaşma: **U = akış yönü, V = enine**. Tek shader hepsine yeter.
- `Col` alfası sabit sönüm maskesidir. Doku akar, maske akmaz.
- Kapalı ağda dikiş çevresinde döşeme **tam sayı** olsun.
- Sivrilen uçta doku zikzak yapar: enine en az 3 dilim, ucu sıfıra indirme.
- Pivot: slash savuranın ekseni, halka ve girdap taban, kalkan merkez. İleri −Y.
- Patlama ağı (5120) oyuna ağ olarak gitmez; `doku.flipbook` ile atlasa pişirilir.
- Parçacık ağında eksen pişirilmiş olmalı, yoksa Unity'de yan yatar (`fbx_yaz` yapar).

## mat_vfx'in Unity Shader Graph karşılığı (Unity'de denenmedi)
Unlit, Transparent, Additive, Render Face Both.
1. UV0 → Tiling And Offset (Tiling = döşeme, Offset.x = −Time × hız) → gürültü dokusu.
2. Gürültü ^ güç × Vertex Color alfası = maske.
3. Renk = Lerp(ana renk, çekirdek renk, maske) × maske × parlaklık (HDR).
4. Kalkanda + Fresnel × kenar. Zemine değen efektte Soft Particles / Depth Fade.

**Denenmedi:** kılıç izi simülasyonu (gerçek savurmadan), şimşek, kuyruk, Particle System'de kullanım.
