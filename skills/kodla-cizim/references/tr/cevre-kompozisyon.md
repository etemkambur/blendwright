# Çevre ve kompozisyon

Örnek: `scripts/ornek_cevre.py`.

## Kuruluş
1. Göz yüksekliği 1,65 m, fov 62. Ufuk karenin biraz altında; figürün gözü ufka denk gelir, ölçek böyle okunur.
2. Üç plan: koyu ön çerçeve, orta planda konu ve yol, açık arka dağlar.
3. Yol S çizerek konuya gider. Konu üçte bir çizgisinde (denemede sağda kule).
4. En kuvvetli açık-koyu ve doygun renk farkı konuda: kırmızı çatı ve bayrak, arkası açık gök.

## Değer
| Plan | L ortanca (denemede) |
|---|---|
| Ön çerçeve | 15 |
| Orta | 63 |
| Arka | 74 |

- Sis: `a=.72*(1-exp(-(z-13)/34))`, rengi güneşe yakın sıcak, uzakta mavi. Uzakta siyah kalmasın.
- Kadraj dışındaki bir ağacın gölgesini ön zemine düşür: gözü ortaya iter, boş çimeni doldurur.

## Parçalar
- Arazi yükseklik işlevi `yuk(x,z)`; her nesne `koy` ile üstüne oturur.
- Çimen eşit serpilmez: gölge sınırı, yol kenarı, kaya dibi. Olasılık haritasından seçilir.
- Ağaç: `Hacim` ile kat kat dal, üstüne yaprak yönlü kısa `ressam` vuruşu. 3 ağaç, farklı boy ve dönüşle çoğaltılır.
- Kaya: dış bükey örtü + gürültülü leke. Yalnız düz yüzlerle bırakılınca karton gibi durdu.
- Ön dalda yaprak kümeleri: dalın dibinde dolgun, uçta seyrek. Tek tek dizilince kolye gibi göründü.

## Su, yansıma, sis
Yardımcı: `scripts/su_sis.py`. Su y=0 düzlemidir (`su_y`); sıra arkadan öne.

```python
from su_sis import *                       # t: Tuval, K: yatay bakan Kam, P: Parca listesi
su_yuzeyi(t,K)                             # t üstünde gök ve uzak kıyı hazır
yansima(t,K,P,Le,TARIF)                    # Le=ekranL(K,L3)
sis_bandi(t,K.ufuk()+4,17)                 # su üstü sis, nesnelerin arkasında
B=sahne(P,K,t.ss); C=boya_sahne(B,Le,TARIF,golge(B,L3),ao(B,.45))
C=derinlik_sisi(C,B,bas=12,uzak=26)
t.boya(B['var']*1.,C.astype(np.float32))
sis_bandi(t,K.ufuk()+58,16,guc=.6,tohum=41)   # ön sis
```

- Kamera yatay (göz ve hedef aynı yükseklikte), ufuk karenin içinde.
- 3B parçaların yansıması gerçek ayna geometrisidir; boyanmış arka planınki yalnız ufuk satırından çevirmedir, uzak şeylerde doğrudur.
- Ön plandaki kara sudan sonra boyanır. Aynadaki parçalarda düşen gölge yoktur, suya da nesne gölgesi düşmez.
- Dalgacık yalnız yana kaymadır: durgun göl. Dalga, kıyı köpüğü ve dibi görünen sığ su yoktur.

## Sınama
`kucuk` ile 160 px gri: kule ve figür okunmalı. İlk denemede açık taşlı kule göğe karışıyordu; taş koyulaştırılınca gri halde ayrıldı. İki değerli halde kule hâlâ yarım okunuyor: konu çok önemliyse arkasındaki göğü ayrıca aç. Figürü kapat: konu yine duruyor mu?

## Eksik
- Bulut ve dağ gürültüden geliyor, şekli zayıf. Önemliyse elle çokgen çiz.
- Ön ağaç gövdesi düz leke gibi; ayrıntı isteyen işte ayrı form kur.
- İç mekân, şehir ve gece denenmedi. Su yalnız bir durgun göl sahnesinde denendi.
