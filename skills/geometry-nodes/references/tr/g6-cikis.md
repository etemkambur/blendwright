# G6 · Oyuna çıkış

**Araç:** `disari.py`, `gn.pisir`. **Denendi:** üretilen bütün FBX'ler aynı Blender sürecinde geri okundu ve uyuştu. `geri_oku` yalnız üçgen sayısını, malzeme yuvası sayısını, boyu, UV sınırlarıyla ortalamasını ve ortalama köşe rengini kıyaslar; malzeme renklerini, shader düğümlerini ve dokuları **kıyaslamaz**. Unity 6 URP'de boy, yön, UV, malzeme yuvası ve LOD Group doğru geldi.

Sıra: `pisir(ob, 'SM_Ad')` → `hazirla(o)` → `denetim(o)` → LOD (`seyrelt` ya da ağacın kendi girdisi) → `carpisma(o)` → `fbx_yaz` → `geri_oku`.

- Örnek kalmasın: `pisir` gerçekleştirilmemiş sonucu fark eder.
- LOD'u mümkünse girdiyle üret (halka aralığı, kenar sayısı); Decimate UV'yi bozar. Tohum ve malzeme yuvası sırası her LOD'da aynı olsun.
- Set Material boş 0. yuva bırakır; `pisir` temizler.
- Panel sınırı Python'dan yazılan değeri kırpmaz. `girdi`/`uret` kırpar; `m.properties` ile elle yazarsan kırpılmaz.
- UV'yi Merge ve örneklemeden önce yaz.
- Çarpışma: dışbükey, ≤ 255 üçgen, `_COL` adıyla. İçbükey nesneyi parçala.
- FBX: eksen pişirilmiş (`bake_space_transform`), renk LINEAR, ölçek 1.
- **Unity'de Bake Axis Conversion KAPALI.** Açıkken model tek başına düzgün görünür ama yer listesi 321 mm, yıkım kemikleri 4,7 m kayar (ölçüldü). `_LOD0…` adları LOD Group'u kendiliğinden kurar.
- Node tool arayüz ister; arka planda operatörü yok. Toplu üretimde modifier kullan.

**Tek ağ mı, liste mi:** az sayıda, birbirinden farklı parça → tek ağ. Aynı parçadan onlarca → `unity_yaz` ile yer listesi.

Unity eksenleri (JSON'da çevrilmiş yazılır): konum `(-x, z, -y)`, quaternion `(x, -z, y, w)`, ölçek `(sx, sz, sy)`.
