# G10 · Yıkım, VAT, flipbook

**Araç:** `kir.py` (`kir_agaci`, `parcala`, `dusur`, `kemige`), `doku.py` (`vat_yaz`, `vat_sina`, `flipbook`). **Denendi:** 28 parça, hacim toplamı = duvar (1,8 m³), hepsi kapalı; kemik hatası 0,0003 mm; VAT hatası 0,0047 mm / 0,031°. Unity'de de aynı: kemik 0,001 mm, VAT 0,0001 mm (48 kare, 325 köşe).

| İş | Yol |
|---|---|
| Oyuncu enkaza değecek | `parcala` → parçalar ayrı Rigidbody, dışbükey çarpışma, ≤ 20–40 parça |
| Yönetilen yıkım, az kopya | `dusur` → `kemige` → FBX animasyonu |
| Bez, bükülen şekil, çok kopya | `vat_yaz` (nokta sayısı sabit) |
| Patlama, duman | `flipbook` |

- Kırılacak ağ kapalı, ölçeği uygulanmış olsun. Boolean çözücü MANIFOLD (EXACT çok yavaş).
- Dış yüzün köşe normali kırmadan önce saklanır ve parçaya taşınır; yoksa sağlam duvarda çatlak ve gölge lekesi görünür.
- İç yüz ayrı malzeme yuvası, metre ölçülü UV. Pivot kütle merkezinde.
- Bitişik parça 1. karede savruluyorsa çarpışma payını kapat. Önce kuvvetsiz sına.
- Kuvvet alanı: `bpy.ops.object.effector_add(type='FORCE')`. Boş nesnenin `.field` alanı `None` gelir. Parçalar ağırdır (2400 kg/m³); küçük kuvvet hiçbir şey oynatmaz.
- Son karede enkaz durmuş olsun; en büyük hareketi yazdır. (Örnekte 48. karede parçalar hâlâ kayıyordu; 96'da duruyor.)
- Kuvvet nesnesini `rigidbody.world_remove`'dan **önce** sil, yoksa konsola yüzlerce bağımlılık uyarısı düşer.
- VAT: 16 bit PNG + JSON (min, aralık, kare, satır, fps). 8 bit titrer.

**VAT Unity ayarı (denendi; gölgelendirici hazır: `scripts/unity/KodlaVat.shader` + `.hlsl`, `_Min` `_Aralik` `_KareSay` `_Satir` `_Fps` JSON'dan):** biçim RGBA64, sRGB kapalı, mip kapalı, Compression None, Filter Point, Wrap Clamp, Non Power of 2 None. Modelde Mesh Compression kapalı. JSON'daki sınırı `Renderer.localBounds`'a ver, yoksa kamera dönünce kaybolur. Shader Graph'ta kullanacaksan `KodlaVat.hlsl`'i Custom Function'a koy ki gölge de aynı şekli alsın (bu yolu denenmedi).

**Denenmedi:** sert VAT, iç yüze pürüz, ikincil kırılma, hareket vektörlü flipbook.

**Yıkım klibi Unity'de:** Rig Generic, Resample Curves kapalı, Anim. Compression Off. Avatar'sız gelen modelde Animator yoktur, sen ekle. Kırık iki malzeme yuvasıyla gelir (dış, iç). Düşerken tek parça 13 mm zemine girer, durunca çıkar.
