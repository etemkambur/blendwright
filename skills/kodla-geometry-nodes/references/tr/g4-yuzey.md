# G4 · Yüzey: kar, toz, yosun

**Araç:** `yuzey.py` → `birikme_agaci()`. **Denendi:** kapı modelinde örtüyle birlikte 1584 üçgen, sorunsuz; FBX geri okuma aynı.

- Üst yüzeye **ayrı kabuk** koyar. Kabuğun kenarı yüzeyin altına batar; görünen çizgi kesişimdir, üçgen kenarı görünmez.
- Üstü kapalı yer yukarı ışınla bulunur (`Siper uzaklığı`).
- `Yön` (0,0,1) kar; yan yön ve büyük `Dağınıklık` yosun olur.
- `Col.R` = birikme miktarı; gövdenin malzemesi de aynı maskeyi okuyabilir.
- FBX'te `colors_type='LINEAR'` şart; sRGB yazılırsa maske kayar.
- Alanı kaydırmadan **önce** yakala, yoksa renk biçimle birlikte kayar.
- Malzemedeki Attribute düğümünün adı `Col` ile aynı olmalı. Unity URP Lit köşe rengini okumaz; Shader Graph'ta Vertex Color gerekir.
- Örtü, gövdenin kendi yüzlerinden üretilirse ince pah şeritlerinde ayrık dudak ve düz kesikler çıkar. `Eşit ağ` (açık gelir) gövdeyi SDF ile eşit aralıkla yeniden örer; `Karo` aralıktır. Gövde açık ağsa `Eşit ağ`ı kapat, `Bölme` kullan.
- Örtü çok üçgen tutarsa `disari.seyrelt`.

**Denenmedi:** kenar aşınması, temas kiri, eğriyle bükme, Unity'de köşe rengi.
