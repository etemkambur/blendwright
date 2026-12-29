# Işık, malzeme, doku

Örnek: `scripts/ornek_balta.py`, `malzeme.py`, `doku.py`.

## Işık
- Tek ana ışık, sol üst önden: dünya `(-.6,.8,-.6)`. Sonra düşen gölge, kuytu, en son kenar ışığı.
- `isikT`: ışık yanı .62-1, gölge yanı 0-.38. Aradaki boşluk iki aileyi ayırır; daraltma.
- Kuytu iki ölçekte: `ao(B,.25)*(.5+.5*ao(B,.07))`.
- Soğuk kenar ışığı ışığın karşı yanında, ince ve zayıf (alfa .4).
- Zemin: konunun arkası açık, köşeler koyu.

## Malzeme
| Malzeme | Onu ayıran | Ayar |
|---|---|---|
| Çelik | Koyu ufuk şeridi, sert geçiş, mavi gök | `metal(.14,.42)`; göze dönük levhada `duz`, 3/4 dönük yüzde `yassi(metal(...))` |
| Pirinç | Aynı, sıcak renkle | `metal(renk='#e8b45a',gok=(44,12,86),yer=(24,55,40))` |
| Ahşap | Boyuna damar, zayıf parlama | `ahsap(acik,koyu,olcek)` |
| Deri | Geniş, yumuşak parlama; kenarda aşınma | `deri(renk,asinma=.5)` |
| Kumaş | Parlama yok, hafif doku | `kumas(renk,golge)` |
| Cam | Arkası görünür; eğik açık şerit, kenarda koyulaşma | `ornek_fener.py`: ayrı katman, zayıf alfa |
| Işık veren | Kendisi en açık, çevresi sıcak; hale zemine ve camın içine düşer | `ornek_fener.py` |
| Ten | Gölge sınırında sıcak geçiş, yanakta kızarıklık | `ten` + `yuz_boya` |

Yeni malzeme: `f(c)` yaz, renk dizisi döndür. `c.isik`, `c.ao`, `c.N`, `c.W` (dünya yeri), `c.T` (parçanın kendi koordinatı), `c.R` (yansıma) hazır. Çoğu zaman `rampa(c.isik*(.6+.4*c.ao), duraklar)` yeter.

- Doygunluğu düşük tut; tek vurgu rengi ver. Konsept denemesinde atkı tek kırmızı.
- `ressam` ile boyalı hali, düz halle yarı yarıya karıştır. Yüzde karışımı sıfırla.
- Boyayı kenarda silüet dışına taşır (en yakın renkle doldur), sonra maskele; yoksa kenarda zemin rengi sızar.

## Elle boyama doku
```bash
python doku.py klasor 1024     # tas.png, ahsap.png; iki yönde döşenir
```
- Sıra: taban → alt taraf soğuk koyu → üst taraf sıcak açık → fırça izi → ışıksız kenar → kenar parlatma → derz.
- 2x2 döşeyip bak: dikiş görünmedi. Göze çarpan tek taş tekrarı belli ediyor; tohumu değiştir ya da `k`'yı 6 yap.
- Üç taşın buluştuğu köşede derz fazla genişliyor (bilinen kusur).
- Oyunda dönen parçaya yandan ışık boyama; `tas(isik=(0,-1))`. Bu ayar ve Unity'de görünüş denenmedi.

## Tutmayan
- Metali küre gibi gölgelemek: düz levha tek renk kaldı.
- Parlatma çizgisini her kenara çekmek: plastik görünüyor.
- Kumaş gürültüsünü eksene paralel örneklemek: ızgara gibi görünüyordu, örnekleme döndürüldü.
