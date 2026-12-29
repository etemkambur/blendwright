# Form, perspektif, çizgi

Örnek: `scripts/ornek_cizgi.py`.

## Kamera
- `Kam(W,H,goz,hedef,fov)` perspektif, `Kam(W,H,goz,hedef,olcek=px/birim)` ortografik.
- Prop için fov 24-35. Geniş açı (60 ve üstü) yalnız çevrede.
- `K.sigdir(P,.08)` nesneyi kareye oturtur. `K.ufuk()` ufkun satırını verir: kare dışındaysa kamera çok yukarıdan bakıyordur; prop için sorun değil, çevrede sorun.

## Hangi form
| Parça | İşlev |
|---|---|
| Sandık, levha, blok | `kutu` |
| Namlu, tekerlek, şişe, halka: ekseni olan her şey | `torna(a, yön, [(yükseklik, yarıçap[,1=keskin])])` |
| Balta ağzı, bıçak, yan levha: düz ama dış çizgisi serbest | `levha(p2, kalınlık, pah=, pahk=)` |
| Sap, ip, kablo, sargı | `tup(omurga, yarıçap)` |
| Beden, kumaş, kürk, kaya: kaynaşan | `Hacim` + `kon`, `elips`, `zincir`, `kes`, `kusak`, `ag` |

Karın gibi yuvarlak profilde 15-20 nokta ver; üç noktayla köşeli olur.

## Çizgi
- Türler: `dis` (ardı boş), `siluet`, `ic` (keskin kenar), `temas`, `detay`.
- Kalınlık: 1000-1500 px resimde dış 4-6,5 px. İç çizgi bunun %25-35'i.
- `derin=.45` uzak çizgiyi inceltir. `isik_guc=.45-.7` ışık tarafını inceltir.
- Uç inceltme yalnız açık uçta; parçaların birleştiği yerde kalın kalır. Bunu `agirlik` yapıyor.
- Zemin çizgisi için `sahne(P+[zemin])` ayrı tampon: çizgiyi yalnız `P`'nin tamponundan çıkar.

## Tutmayan
- Pahı çokgeni içe öteleyerek yapmak: sivri köşede yüzey ters dönüyor. `levha` uzaklık alanı kullanır.
- Kalın çizgiyi kısa parçalarla çizmek: ek yerleri boncuk gibi görünür. `vurus` tek kapalı şekil çizer.
- Değen küçük nesnelerde (gülle yığını) temas yerinde kısa kesik çizgi hâlâ kalıyor.
