# G1 · Alanlar, domain'ler, öznitelik

**Denendi (5.3.1):** aşağıdaki her madde `scripts/gn.py` içinde kullanılıyor.

- Yeşil hat geometri taşır; öbür hatlar **alan** taşır: bağlandığı düğümün geometrisinde hesaplanan talimat. Aynı `a.konum` iki yerde iki ayrı sonuç verir.
- Geometri değişecekse değeri önce `a.yakala(g, 'POINT', ad=('FLOAT', x))` ile al. Başka geometriden okumak için Sample Index / Sample Nearest Surface / Raycast. Dışarı çıkacaksa `a.yaz(...)`.
- Alan, tek değer isteyen girişe (Count, Vertices X…) bağlanmaz. Blender uyarmaz, sonuç boş çıkar. `bitir()` içindeki `denetle` yakalar.
- Sayı domain değiştirirken **ortalanır**; doğru/yanlış değeri yüz → noktada büyür, nokta → yüzde küçülür. Yüz başına sabit kalacaksa FACE ya da CORNER'da sakla. Kimlik numarasını domain değiştirerek taşıma.
- Ara değer üretecek veri FLOAT/VECTOR olsun; INT yuvarlanır.
- UV yalnız `FLOAT2` + `CORNER` ise UV'dir (`a.uv`). Renk `FLOAT_COLOR` + `CORNER`, ad `Col` (`a.renk`).
- Örnek (instance) kopya değil göstergedir. Gerçekleştirilmeden `new_from_object` 0 nokta verir, FBX boş çıkar.
- Named Attribute yanlış adda hata vermez, 0 döner.

## 4.x'ten kalan alışkanlık → 5.3.1

| Eski | Yeni |
|---|---|
| `m["Socket_2"] = x` | `m.properties.inputs.Socket_2.value = x` → `girdi(ob, Ad=x)` |
| öznitelik bağlama `["Socket_2_use_attribute"]` | `.type='ATTRIBUTE'; .attribute_name='w'` |
| `t.inputs.new(...)` | `t.interface.new_socket(...)` |
| düğüm özelliği `.mode` (Resample, Fillet, Transform, Merge, Raycast…) | **menü soketi**, değer arayüz yazısı: `'Length'`, `'Count'`, `'Poly'`, `'Z Up'`, `'Minimum Twist'`, `'Matrix'` |
| Capture `.data_type` | `capture_items.new('VECTOR','ad')` |
| Transfer Attribute | Sample Index / Nearest / Nearest Surface, Raycast |
| Align Euler to Vector | Align Rotation to Vector (varsayılan eksen Z) |
| Musgrave | Noise Texture `noise_type` |
| `mesh.use_auto_smooth` | Set Shade Smooth + sert kenar (`a.yumusak(g, açı)`) |

Hâlâ düğüm özelliği olanlar: `domain`, `data_type`, `operation`, Extrude/Delete `.mode`, Distribute `.distribute_method`, Boolean `.solver`.

## İç içe bölge
For Each içinde Repeat kurarken dıştaki alan (öğe, sıra) Repeat'e **girdi öğesi** olarak verilir; doğrudan bağlanırsa bağ geçersiz olur ve sonuç boş çıkar. Örnek: `kir.py`.

**Denenmedi:** Bundle, Closure, List soketleri.
