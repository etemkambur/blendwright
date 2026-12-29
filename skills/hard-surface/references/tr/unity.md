# Unity'ye aktarma

`disa_aktar(r, klasor)` iki tür dosya yazar. Ayarlar Unity 6000.6 ve Blender 5.3.1'de bir oyun projesinin silahlarıyla doğrulandı.

| | İskeletli `SK_<Ad>.fbx` | İskeletsiz `SM_<Ad>_*.fbx` |
|---|---|---|
| Blender `bake_space_transform` | kapalı | açık |
| Unity Animation Type | **Generic**, Avatar None | None |
| Unity Bake Axis Conversion | **kapalı** | kapalı |
| Kemik ekseni | Y / X, yaprak kemik yok | – |

- **Yön:** Blender -Y → Unity +Z, Blender +X → Unity -X. Her kemiğin yerel +Z'si öne, +Y'si yukarı bakar.
- Bake Axis Conversion açılırsa model 180° döner. Animation Type None olursa kemikler bağlanmaz.
- `_LOD0` / `_LOD1` adları `LODGroup`'u kendiliğinden kurar.
- Malzemeleri adla proje paletine eşle (`ModelImporter.AddRemap`). Projenin ön ekini baştan ver: `palet(on='MAT_Game_')`. İçe aktarmadan sonra eşlenmemiş malzeme ara.
- Parça gizlemek için kemiği sıfıra ölçekle (şarjör, nişangâh).

**Ek meshler (cam):** `disa_aktar(r, klasor, ek=[cam])` onları iskeletin çocuğu olarak `SK_` dosyasına koyar; ebeveyni olmayan nesne iskelete bağlanır. LOD eki taşımayan ad `LODGroup` dışında kalır, yani her uzaklıkta çizilir (Unity'de denenmedi).

## İçe aktardıktan sonra denetle

1. Kök dönüşsüz, ölçek 1; ön uç +Z'de. Bir soketin dünya konumunu ve `forward` / `up` yönünü yazdır.
2. Üçgen sayısı: Unity sıfır alanlı üçgenleri atar, Blender'dan birkaç on eksik çıkabilir. Testi Unity sayısına göre yaz.
3. FBX değiştiyse prefab'larda `null` tara: kalkan node `LODGroup`'ta boş girdi, ebeveyni değişen kemik boş script alanı bırakır.
4. Onaylı FBX'in üstüne doğrudan yazma: geçici klasöre çıkar, yalnız değişeni kopyala (`.meta` ve GUID korunur).
5. `.blend`'i commit'ten hemen önce yeniden açıp üçgen sayısını doğrula; açık bir Blender eski hâlini üstüne kaydedebilir.

Gömülü dokulu ya da derin hiyerarşili sahne başka tarif ister; o tarif bu skill'de yok.
