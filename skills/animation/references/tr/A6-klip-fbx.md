# A6 · Çok klip, NLA, FBX, Unity

## Denendi: `fbx_klipler`

Action başına bir NLA izi, izde tek şerit. **Unity'deki klip adı şerit adıdır.** 13 klip tek FBX'te.

| Ayar | Değer | Neden |
|---|---|---|
| `bake_anim_use_nla_strips` | True | klip = şerit |
| `bake_anim_use_all_actions` | False | deneme action'ları girmesin |
| `bake_anim_simplify_factor` | 0 | vuruş karesi yuvarlanmasın |
| `bake_anim_force_startend_keying` | True | klip boyu tam |
| eksen, ölçek | -Z / Y, `FBX_SCALE_UNITS` | blendwright:rig'de Unity'de sınandı |

- **FBX döngü bayrağı ve olay taşımaz.** Yanına `.json` yazılır: ad, dongu, kok, kare, fps, hiz, olay.
- Ad: `Yer_Tur_Loop`. Döngü `_Loop`, kökü ilerleyen döngü `_RM_`. Sade ASCII. Unity ada değil `.json`'daki `kok` bayrağına bakar: kök yatayda ilerliyorsa açık (`Dodge_L`), yalnız yükseliyorsa kapalı (`Jump`).
- Şerit 0-1 karelik çıkarsa slot boştur; `nla_diz` durur ve söyler.
- **Tanıtım videosu için şeritleri tek ize art arda diz.** İki ize sırayla koyup `HOLD_FORWARD` verince üst izde tutulan son poz öteki klibi ezdi (videoda yumruk yerine duran adam). Her bölümde bir kareyi doğrudan action ile karşılaştır, videodan da kare aç.
- `fbx_denetle` dosyayı geri alır, klip sayısını, boyunu ve her noktanın farkını ölçer. Son sonuç SKILL.tr.md'de.
- Blender'a geri almak Unity'yi kanıtlamaz. Unity karşılaştırması için `klip_kontrol.json` klip başına 4 karede nokta yerlerini saklar.

## Kök hareketi

`Root` kemiği yerde, dönüşsüz; bütün iskelet çocuğu. `kok=True` ise ilerleme yalnız onda; aynı tablodan yerinde ve ilerleyen sürüm çıkar. Yürüme ve koşu yerinde, atılma ve kaçınma kök hareketli olsun.

## Unity (denendi: 6000.6, Generic ve Humanoid)

- `scripts/unity/KlipAyar.cs` her şeyi `.json`'dan kurar: Loop Time, olaylar, avatar, kök kemiği. Önce o ve `.json`, sonra FBX.
- 13 klip: kare sayısı, döngü ve olay kareleri tam; ağ Blender'dan en çok 0,12 mm uzakta.
- **Kök hareketi kendiliğinden yanlış yöne gider.** Blender FBX'inde iskelet nesnesi -90° dönüktür; Unity `Root` hareketini bu dönüşü saymadan uygular, karakter ileri değil yere iner. `bakeAxisConversion` düzeltmez (yalnız yüzü ters çevirir). `KlipAyar` kök eğrisini doğru eksene çevirir.
- Kök kemiği de ilerlerse gövde iki kat yol alır; `KlipAyar` kemiği sabitler.
- Kök hareketli klip: Apply Root Motion açık = karakter ilerler (yürüyüş 3 turda 3,900 m, sola kaçınma 1,200 m; ikisi de beklenen), kapalı = yerinde oynar. Öteki klipler iki durumda da yerinde kalır, zıplamanın yükselmesi korunur.
- Yerinde yürüyüşü koddan `hiz` ile it; farklı hız ayağı kaydırır.
- Loop Pose kapalı: döngü zaten kapanıyor.
- Sıkıştırma Off ile ölçüldü; Optimal denenmedi, ayağa yeniden bak.
- Humanoid: blendwright:rig örneğindeki `Kacin_L` Apply Root Motion ile tam 1,200 m gitti, `KlipAyar` gerekmedi. 21 klibin hepsi Humanoid'de de oynadı. `Walk_RM` 1,300 m, `Run_RM` 2,400 m, `Dodge_L` 1,200 m sola gitti.
- **Humanoid ek kemikleri atar:** insan kemiği olmayan her şeyin (silah, şarjör, ara kemik, yüz kemiği) hareketi varsayılan olarak gelmez; şarjör ele gelmeyip silahta kaldı (738 mm fark). `KlipAyar` bu kemikleri maskede açar: fark 0,02 mm. `Hips`'in üstünü açmaz, yoksa kök yolu iki kez sayılır (denenmedi, bu yüzden kapalı).
- Ara ve burma kemikleri: Generic klip hareketlerini zaten taşır, betik gerekmez. Humanoid'de `KlipAyar` ile koru (`.json` ister) ya da `YarimKemik.cs` kullan.
- `KlipAyar` varken kendi kliplerinde `YarimKemik.cs` gerekmez: ara kemik Blender'daki hareketini oynar, ağ biraz daha yakın çıktı (kaçınmada ortalama 4,3 mm'ye karşı 5,0). Başka karakterden aktarılan klipte ara kemik eğrisi yoktur, orada `YarimKemik` kalır.
- **Humanoid'de kol ve bacak burulması:** Unity burulmanın yarısını alt kemiğe kaydırır (Avatar ayarı 0,5); yerde yatan kol 133 mm kaydı. `KlipAyar` burulmayı üst kemikte bırakır (üst 1, alt 0; elle değiştirilmişse dokunmaz). Alt bacağa 1 vermek 91 mm kaydırdı.
- Bu ayarla nerede kayar (kemik başına ortalama / en çok): el 1 / 3 mm, ayak 1 / 4 mm, parmak ucu 17 / 24 mm, burulma ara kemiklerinin (`…Half`) derisi 24 / 34 mm. Daha hassas parmak teması gerekiyorsa Generic.
- Generic'ten Humanoid'e geçen dosyada eski kök düğümü kalıyordu ve karakter 2 m kayıp yan yatıyordu; `KlipAyar` artık temizler.

## Mocap (DENENMEDİ)

Dosya indirilmedi, aktarım yapılmadı. Notun yöntemi: basılı ayağın ilk karesini hedef al, sonrakileri ona kilitle, giriş-çıkışı 3-5 karede karıştır. Denetim için `denetle` kullanılabilir; `T.basan` listesini elle yaz.
