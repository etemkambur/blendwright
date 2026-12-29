# A5 · Yüz

**Gerçek yüzde denenmedi** (gövdenin kafası yok). Nottaki kod, küre üstünde 4 basit shape key ile çalıştırıldı.

## Denendi (küre, "merhaba" ve bir kırpma, 24 fps)

- `viseme_izi`, `kirpma`, `iz_yaz`, `sekil_ekle`: hata vermeden çalıştı. `m` ve `b` karelerinde çene 0.
- Kırpmanın yarı yol şekli `4a(1-a)` driver'ı doğru değer verdi.
- FBX, tek klip yolu (iki NLA seçeneği kapalı): 4 şekil gitti, yüz klibi çıktı.
- **FBX, yalnız Key bloğuna konan NLA şeridi: klip çıkmadı.** Yüz ayrı klip olacaksa kendi FBX'i olsun.

## Notun kodunda bulunan hata

`driver_pisir` içinden çağrılan `iz_yaz` **bütün** eğrileri `LINEAR` yapar; kırpma ve çene eğrisi 0,09'a kadar değişti. Pişirirken yalnız driver'lı kanalların türünü değiştir ya da en başta her kareye pişir.

## Nottan sayılar (yüzde denenmedi)

| Olay | Kare (24 fps) |
|---|---|
| Kırpma | 2 kapan · 1-2 tut · 4 aç |
| Bakış sıçraması | 1, sonra tut |
| Ağız şekli | 2-4 karede bir |
| p, b, m | dudak en az 1 kare tam kapalı |
| Çene | cümlede 1-2 büyük tepe, kalanı 0,15-0,4 |

Sıra: ifade → kırpma → bakış → çene → harfler. Şekiller yarı değerde.

**Denenmedi:** ARKit 52, ses dosyasından otomatik dudak, düzeltici şekiller, gövde klibiyle birlikte çıkış, Unity'de `blendShape`.
