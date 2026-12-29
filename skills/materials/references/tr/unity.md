# Unity 6 · URP Lit eşleme

**Unity 6000.6 + URP 17.6 boş projesinde denendi** (`scripts/unity/MalzemeDene.cs`; Linear, bir güneş, bir dolgu ışığı, gökyüzü yansıması). Klok, palet Klok ve sandık dört yandan gözle Blender'daki gibi: metal, aşınma, pürüz ve doku yönü doğru; ölçü ve dönüş 1:1. Dosya ayarlarını aşağıdaki tabloyla `AssetPostprocessor` verdi. Gaz lambası (saydam cam, alev haritası; gündüz ve gece) ve gövde (stilize ve gerçekçi cilt) da denendi. Denenmeyen: Forward+/Deferred, oyun hızı, üst üste birkaç cam.

**Kısa yol:** `scripts/unity/MalzemeKur.cs`'yi projede bir `Editor` klasörüne koy, `Ad_Base.png`'yi seç, *Assets > Kodla > Dokudan malzeme kur*. Aşağıdaki iki tabloyu kendisi uygular, camı Base'in alfasından tanır. Koddan: `MalzemeKur.Kur(yol, isik, puruzsuz)`.

## Doku içe aktarma

| Dosya | Texture Type | sRGB | Not |
|---|---|---|---|
| `Ad_Base.png` | Default | **açık** | 8 bit RGB |
| `Ad_Normal.png` | **Normal map** | – | 16 bit, OpenGL +Y. Flip Green kapalı |
| `Ad_Maske.png` | Default | **kapalı** | 8 bit RGBA. Alpha Source: Input Texture Alpha, *Alpha Is Transparency* kapalı |
| `Ad_Isik.png` | Default | **açık** | `isik()` kullanıldıysa |
| `Ad_AO.png` | Default | kapalı | Maske G ile aynı veri; Maske kullanılıyorsa gerekmez |
| Palet (`Base`, `Maske`) | Default | yukarıdaki gibi | Filter **Point**, mipmap kapalı, sıkıştırma yok |

## Malzeme (Universal Render Pipeline/Lit)

| URP Lit alanı | Kod adı | Değer |
|---|---|---|
| Workflow | `_WorkflowMode` | Metallic (1) |
| Surface Type | `_Surface` | Opaque; cam için Transparent |
| Base Map / renk | `_BaseMap`, `_BaseColor` | `Ad_Base`, renk **beyaz** |
| Metallic Map | `_MetallicGlossMap` | `Ad_Maske` (R metal, A smoothness) |
| Smoothness | `_Smoothness` | **1**: harita varken bu sayı A ile çarpılır |
| Source | `_SmoothnessTextureChannel` | Metallic Alpha (0) |
| Normal Map | `_BumpMap`, `_BumpScale` | `Ad_Normal`, 1 |
| Occlusion Map | `_OcclusionMap`, `_OcclusionStrength` | `Ad_Maske` (G okunur), 1. Stilize dokuda **boş bırak** |
| Emission | `_EmissionMap`, `_EmissionColor` | `Ad_Isik`, renk = beyaz × 1; yoksa kapalı. Aşağıdaki *Işık veren yüzey*'e bak |

Koddan kurulursa anahtar kelimeler de açılır: `_NORMALMAP`, `_METALLICSPECGLOSSMAP`, `_OCCLUSIONMAP`, `_EMISSION`.

## Taşınmayanlar

| Blender | Unity'de |
|---|---|
| Sheen (kumaş), Subsurface (cilt) | Lit'te yok; pişen dokuya girmez. Stilize ciltte sıcaklık `allik` ile renge boyanır, Unity'de Blender'dakiyle aynı durdu. **Gerçekçi ciltte Smoothness 0,7** yap: 1'de göğüs ve omuz ıslak gibi parlar. Gölge kenarında kızıl geçiş yoktur; yakın plan yüz için cilt shader'ı gerekir (denenmedi) |
| Transmission (cam) | Ayrı nesne, Lit Transparent. Alfa `Ad_Base` içinde gelir (kalın fanus 0,04–0,07, tek kat 0,1–0,25, el feneri merceği 0,045; kirli yer opak), `_BaseColor` alfa 1, Smoothness 1, Preserve Specular açık. Kırılma yok |
| Coat | Complex Lit |

## Işık veren yüzey (alev, ekran, lamba)
- `_EmissionColor` 1'de renk Blender'daki gibi. 3'te turuncu alev sarıya döner, Neutral ya da ACES ton eşlemede soluklaşır. Bloom için 2 yeter.
- Harita yalnız kendini parlatır, çevreyi aydınlatmaz: içine **Point Light** koy.
- O ışık camı ve gövdeyi birkaç santimden bembeyaz yakar. İki ışık kur: zemini aydınlatan (0,35) lambanın katmanını Culling Mask'ta görmez; yalnız lambayı gören ikincisi çok kısık (0,012). Sayılar 30 cm'lik fener içindir.
- Bloom görünmüyorsa: kamerada Post Processing ve Renderer Data'da Post Process Data dolu olmalı.

## Metal siyah durursa
Metalin kendi rengi yoktur, çevreyi yansıtır. Sahneye Reflection Probe ya da gökyüzü koy; malzemeyi parlatmadan önce buna bak.
