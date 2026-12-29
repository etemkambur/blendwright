# G8 · SDF ve hacim

**Araç:** `sdf.py` → `kaynastir_agaci`, `kaya_agaci`, `oyuna`. **Denendi:** kaynaştır 17132 → 900 üçgen; kaya 700 ve 220 üçgene (LOD0/1) indi; sorunsuz. Yassı kayanın alt kenarında küçük tırtık kalıyor (`Yumuşatma`yı artır).

- Voksel = en uzun boy / Çözünürlük. 40 ile dene, 80–120 ile bitir. İki katı ≈ 4 kat nokta; offset 5–7 kat süre.
- İç köşeyi doldur: offset **+r, sonra −r**. Dış köşeyi yuvarla: **−q, sonra +q**. İkincisi döndürülmüş kutudaki basamakları da siler.
- `Dış köşe` parçanın yarı kalınlığını aşarsa biçim yok olur; ağaç uyarı verip o adımı atlar.
- r'yi 14 vokselle sınırla (betikte var); büyük offset çok uzar.
- SDF grid'e Math değince artık SDF sayılmaz; sonraki Offset/Fillet boş ağ verir. Sıra: önce SDF düğümleri, sonra Math.
- Girdi ağları **kapalı** olmalı. Açık ağda sonuç boş ya da kabuk olur.
- Kayanın `Boy`u yarı boya yakındır: (1,15 0,85 0,8) → 2,9 × 1,5 × 1,3 m. İstediğin boyun yarısından başla, ölç, düzelt.
- Kaya yalnız gürültüyle patates gibi olur. Rastgele düzlemlerin kesişimi (15 kesim), çok az pürüz, dar yumuşatma açısı (28°) kırık yüz verir.
- SDF çıktısı oyuna doğrudan gitmez: `oyuna(ob, üçgen, ad)` seyreltir, UV açar.

**Denenmedi:** duman/VDB okuma, bulut, mağara, dallanan kök.
