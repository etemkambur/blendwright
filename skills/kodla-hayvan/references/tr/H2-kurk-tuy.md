# H2 özeti · kürk ve tüy

Kaynak: 5 video. Kanat tüyü sıraları, gaga, tırnak videoda yok, kaynak notun önerisi.

## Hangi yöntem nereye
| Yer | Yöntem | Araç | Denendi mi |
|---|---|---|---|
| Silüete taşan küme: yanak, göğüs, dirsek, but | **ayrı tutam**, yoğun modelde kaynaşık, oyun ağında gövdeye kaynatılmış | yoğun modelde `form.tutam`, oyunda `oyun.tutam_kaynak` + `kaynat` | tilki |
| Yüzeye yatık: ense, sırt, but üstü | sculpt damgası + normal bake (0 ek üçgen) | `kurk.dok` + `kurk.tutam_bas` | tilki |
| Kıvrık, kalın kuyruk | eğri boyunca SDF tutam sıraları | `form.firca_kuyruk` | tilki; düz damga kuyruk ucunda bozuldu |
| Kanat, kuyruk tüyü | her tüy ayrı `form.tutam`, sıra sıra | `ornek/kus.py` | kuş (yalnız yoğun model) |
| Kürk kartı, kabuk (shell), saç eğrisi | – | – | **denenmedi** |

## Ölçüler
- Tutam boy/en 2,5-2,9. Aralık 1,1-1,45 × en. Açı oynaması az (`oynat` 0,10-0,35).
- Boy: ense 0,21 H, sırt 0,17 H, but 0,19 H. Kabartma enin 0,13-0,17'si. Kısa tüylü kedi: 0,17 / 0,15 / 0,15, sırt ve butta kabartma 0,09.
- Sayı: gövdede 35-40 damga + 14 civarı ayrı tutam yetti. Yüz, bacak, karın **boş**.
- Akış: burundan geriye, boyunda geriye-aşağı, sırtta kuyruğa, butta aşağı, kuyrukta uca. `KY` kılavuz listesiyle verilir.
- Büyükten küçüğe; orta çizgideki tutam aynalanmaz.
- Tüy boy/en: uçuş 5-7, örtü 1,8-2,5, gövde ~2.

## Tuzak: ters yüz
`openvdb` ağının yüzleri içe bakıyordu. Damgalar **içeri** bastı ve kürk "buruşuk folyo" gibi göründü; oranları suçlayıp boşuna değiştirdim. `form.disa_cevir` ekledikten sonra notun oranları da (2,5 / 1,1) iyi çıktı.
Kural: kürk kötüyse önce işaretli hacme bak (`disa_cevir` kendiliğinden bakar), sonra orana.

## Tutmayan
- **Yanakta tek geniş tutam** balık yüzgeci gibi durdu. Yaprak profili + üç kademeli boy iyi.
- **Göğüs yanındaki tutam** kola benzedi; orta küme yeter.
- **Kısa tüylü kedide** alt yanak tutamı krem kalınca yaka gibi durdu; dirsek ve but tutamı hiç gerekmedi.
- **Dirsek ve but tutamı dışa bakınca** diken gibi; bacak boyunca aşağı yatır.
- **Kuş göğsüne damga** çizik gibi durdu; düz bırak.
- **Tek tutamın sivri ucu voksele sığmazsa** kopuk parçacık bırakır: `tek_parca`.

## Belirti → düzeltme
| Belirti | Düzeltme |
|---|---|
| Kürk çukur, buruşuk | yüzler ters: `disa_cevir` |
| Tutam çizgi gibi | kabartma enin 0,13'ünden az; artır |
| Saman yığını | `oynat` düşür, `KY` kılavuzu ekle |
| Kuyruk düz torba | `firca_kuyruk(tas=1.24, k=.02)` |
| Oyun ağında tutam dibi dikişli | gövdeye kaynat (`kip='kaynat'`); yatıksa `kabart` |
