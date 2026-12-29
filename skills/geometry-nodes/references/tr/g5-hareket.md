# G5 · Hareket ve simülasyon

**Araç:** `hareket.py` → `bayrak_agaci` (formül, döngü), `yayilma_agaci` (Simulation Zone). **Denendi:** bayrakta 1. ve 49. kare farkı 0 mm; yayılmada üçgen sayısı bütün karelerde sabit (6288).

- Önce formül dene. Formülle olan işte simülasyon kurma: karışık kare okuma, önbellek ve pişirme derdi yok.
- Dikişsiz döngü: `açı = fract((kare−1)/N)·2π`; gürültüyü 4B çemberde gezdir (cos, sin). İki gürültüyü karıştırma, ortada hareket söner. Klip 1..N; N+1 oynatılırsa bir kare takılır.
- Simülasyonda kareler 1'den **sırayla** ilerler (`ilerlet`). Doğrudan 30. kareye atlarsan neredeyse boş gelir.
- Hız, büyüme ve doğum **Delta Time** ile çarpılır.
- Durum nokta başına tutulacaksa öznitelik olarak sakla; tek değer bütün noktaları aynı yaşta yapar.
- `frame_end` simülasyondan önce ayarlanır. Kaydetmeden önce `pisir_sim`.
- Oyuna giderken nokta sayısı sabit kalsın (VAT, kemik, shape key için şart).

**Denenmedi:** yay/çarpışma simülasyonu, bez, sıvı, Alembic.
