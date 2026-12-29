# A1 · Temel: zamanlama, aralık, eğri

**Zamanlama** olay hangi karede. **Aralık** iki kare arasında alınan yol, yani hız. Ağırlığı aralık verir.

## Denendi (`scripts/top.py`, zıplayan top, 30 fps)

Çarpmadan önceki dört karede kare başına yol (cm):

| Eğri | Yol | Sonuç |
|---|---|---|
| Baştan sona doğrusal | 12,5 · 12,5 · 12,5 · 12,5 | Robot; tepede asılı kalma yok |
| Her anahtar yumuşak | 17 · 14 · 9,5 · 3,5 | Yere konuyor, çarpmıyor |
| Tepede yatay, yerde kırık | 16,4 → 18,7, hep artıyor | Doğru |

- **Çarpan şeye yavaşlama koyma.** Tablo anahtarına `SERT` yaz. Top, yumruk, basan ayak, şarjörün oturması hep böyle.
- **Yerdeki ayak `LIN`.** Yumuşak eğride ayak kayar.
- Kalan her şey kendiliğinden (`egri` = Auto Clamped gibi: uçta yatay, hedefi aşmaz). Aşma isteniyorsa **ayrı anahtar** yaz.
- Uzatma karesi: yön değiştiren harekette asıl pozdan 1-3 kare sonra aynı poz biraz daha ileri. Çömelme, iniş ve beklentide denendi; ağırlığı en çok bu verdi.
- Hedefe varan her kanal aynı karede durmasın. `gec=` ile 1-3 kare kaydır.

## Poz → ara poz → eğri

1. Yalnız ana kareleri yaz, `serit` ile bak. Siluet okunmuyorsa eğri düzeltmez.
2. Ara pozu yaz: A'dan B'ye **nasıl** gidiyor (yay, önde giden parça).
3. En son gecikme, aşma, asimetri.

Kodda "stepped" aşaması gerekmedi: tablo zaten yalnız ana karelerdir, şerit de tam o karelere bakar.

## Blender 5 tuzakları (hepsi görüldü)

- `action.fcurves` yok. `ata(arm, act)` channelbag döner, slotu da bağlar. Slot boşsa hata vermez, hareket görünmez.
- Döngüde kare N = kare 0. Eğriye Cycles ekleme; FBX'e gitmez.
- `use_cyclic` yalnız niyet bildirir; FBX'e de gitmez.

**Denenmedi:** NLA "Stepped" görünümü, squash-stretch (oyun iskeletinde ölçek yok), Noise değiştiricisi.
