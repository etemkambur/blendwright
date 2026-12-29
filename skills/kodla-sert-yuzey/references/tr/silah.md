# Silah ve eklenti

Aşağıdakiler bir oyun projesinin silah sözleşmesinden, başka oyunda da geçerli olan çekirdek.

## Kemikler

`Model(..., ek='Wpn_')`, pivot = tetik elinin avuç merkezi. Kemik adlarında silah adı olmaz; bütün silahlarda aynı adlar kullanılır.

| Kemik | Not |
|---|---|
| `Slide` / `Pump` / `Bolt` / `Break` | Tam biri. İlk üçü yerel -Z'de geri gider; `Bolt` önce Z'de döner; `Break` menteşede X'te döner |
| `Mag` | +Y giriş yönü, -Y'ye çekilir. Yere düşen şarjör `m.static` ile aynı fonksiyondan |
| `Trigger`, `Hammer`, `Selector` | X'te döner |
| `SightFront`, `SightRear` | Nişangâh takılınca sıfıra ölçeklenir |
| `Rail_Optic`, `Rail_Under` | Ray geometrisi yalnız burada |
| `Socket_Optic`, `Socket_Muzzle`, `Socket_Mag`, `Socket_Under` | Takma yeri; `rot_x = 0` (şarjör hariç) |
| `Grip_R`, `Grip_L` | +Y elin sardığı eksen |
| `Cover`, `Bipod`, `Stock` | Kapak, iki ayak, katlanır dipçik; kapaktaki ray ve soket `Cover`'ın çocuğu |

Yakın dövüşte yalnız `Root`, `Grip_R`, gerekiyorsa `Grip_L`; `rot_x=90` (+Y uca, +Z ağız yönüne).

`HAREKET` örneği: `{'Slide': ((0, 0, -32), (0, 0, 0)), 'Trigger': ((0, 0, 0), (-14, 0, 0)), 'Mag': ((0, -85, 0), (0, 0, 0))}`

## Ray ve eklenti

- **Ray boyu eklenti ayağından çıkar.** Sokete göre öne / arkaya bütün ayakları taşımalı; soket rayın ortasında olmak zorunda değil.
- Rayı oynayan parçanın yoluna, katlı parçanın ya da başka eklentinin yerine koyma. Yeni ray yerini **bütün** eklentilerle dene (süngü çakışması onaydan sonra çıkmıştı).
- Hep görünen ray nişan hattının altında kalır: gözden arpacık tepesine ışın at. Olmuyorsa alçak ray (`rail(height=3)`), o da olmuyorsa varsayılan gizli.
- Gez deliği ile arpacık tepesi aynı yükseklikte ve rayın üstünde olur.
- Eklentinin pivotu takıldığı yüzeydedir; sokete sıfır ofsetle oturur.
- Eklenti her silaha uymak zorunda değil: sığmayanı zorlama, uyum tablosundan çıkar.
- Uzun şarjör = silahın kendi şarjöründen bant tekrarı; yüzleri esnetme. Eğri şarjörde taşıma yay merkezi çevresinde dönmedir.
- Takılan parçanın yerini parçanın kendi köşeleriyle tara (`BVHTree.find_nearest`); elle seçilen birkaç nokta çarpışmayı kaçırır.

## Tarz (örnek proje)

Mid ile high arası, köşeli değil; bant, ip, pas yok; marka yazısı ve logo yok; doku yok. Başka projede tarzı kullanıcıya sor.
