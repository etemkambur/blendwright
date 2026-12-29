# G7 · Matris, hizalama, topoloji

**Araç:** `hizala.py` → `merdiven_agaci`, `panel_agaci`. **Denendi:** sarmal/düz merdiven ve cıvatalı panel (492 üçgen), sorunsuz.

- Merdivenin yeri: ilk basamak orijinde, genişlik +X, çıkış +Y; son basamağın üstü = basamak sayısı × yükseklik. Korkuluk yalnız dış (+X) yanda.
- Zincirleme dizilim (merdiven, yığın, omurga): Combine Transform → **Accumulate Field (Transform)** → `Trailing` → Separate Transform. Trailing kendinden öncekiler, Leading kendisi de dahil.
- Ölçeği matrise katma; biriktikçe küçülür.
- `Multiply(A, B)`: B, A'nın yerelinde olur. Ters hareket ediyorsa girişleri takas et.
- Tek vektöre hizalanan örnek kendi çevresinde rastgele döner. İkinci ekseni ver: Axes to Rotation (Z = normal, X = teğet/kenar).
- Yüzün köşesinde gezinmek için Index+1 değil **Offset Corner in Face**; Vertex of Corner → Evaluate at Index (Point).
- Başka geometriden okurken domain doğru olmalı (köşe için `CORNER`, örnek için `INSTANCE`).
- Aynalı matriste yüzler ters döner: determinant < 0 ise Flip Faces.
- Panel: yüzü içeri al, çerçeve ve cıvata payını **metre** ver; yüz boyuna oran verirsen büyük yüzde dev cıvata çıkar.

**Denenmedi:** içbükey yüzde köşe payı, matrisli sarsıntı simülasyonu, Matrix SVD.
