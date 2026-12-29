# Figür ve baş

Örnek: `scripts/ornek_figur.py`, `ornek_bas.py`, `ornek_stilize.py`, `karakter.py`.

## Oran (yetişkin erkek, 1 birim = 1 kafa)
- Boy 7,5 kafa. Diz boyun %71-73'ünde (üstten). "Bacağın yarısı" demek %75 verir; denemede %71-73 kullanıldı ve doğal durdu.
- `Iskelet` kemik boyunu `olcu`den alır ve pozda sabit tutar; poz değişince oran bozulmaz.

## Stilize oran
```python
i=Iskelet(olcu=dict(Iskelet.STILIZE, bacakb=.55))        # hazır oran 3,7 baş; istediğini ez
P,D=karakter(i, vox, yuz=dict(goz=1.34,burun=1.45,cene=1.12)); print(i.boyu())
```
- `bas`, `el`, `ayak`: büyüklük. `parmak`: parmak kalınlığı. `govdeb`, `kolb`, `bacakb`: kemik boyu. `omuz`, `kol`, `bacak`...: en ve kalınlık.
- Baş 1,75 kat, el 1,36, parmak 1,28, bacak 0,60 denendi. Eli yalnız büyütmek yetmez; parmağı da kalınlaştır, yoksa el tırmık gibi durur.
- Zemine göre verilen yükseklikleri ölçekle: ayak bileği `.36*i.o['ayak']`. Kemik boyunu elle yazma, `i.Lu, i.Lf, i.Lt, i.Ls` kullan.
- Kaşı kalınlaştır (`kalin(kas=...)`); küçük boyda ifade kaştan okunuyor.

## El
- Çerçeve `(parmak yönü, on)`; `on` başparmağın baktığı yan. Önden okunması için el sırtını 50 derece kadar göze çevir (`apoz()`).
- `kivrim` 0 açık, .13 doğal, .3 bele dayalı, .85 sap kavrama. .6'dan sonra başparmak sapın üstüne sarılır.
- Ayrım, boğum ve tırnak çizgisi parçanın `.detay`'ında; `hatlar` kendisi çizer.

## Poz
```python
i=Iskelet(leg=(yaw,pitch,roll), gogus=(...), bas=(...), kay=(.14,0,0))
i.ayak_koy(1,(x,.40,z),dizin_yonu,ayak_yonu); i.taban()
i.el_koy(1, i.P((.98,.34,.05)), dirsek_yonu, (parmak_yonu, on))
```
- s=+1 karakterin solu, önden bakınca ekranın sağı.
- roll > 0, x > 0 yanını yukarı kaldırır. Omuz ve kalçaya ters işaret ver (3 ile 7 derece yetti).
- Kalça ağırlık veren bacağın üstüne kayar (`kay`).
- El bir şey tutacaksa sıra: önce nesne, sonra kavrama noktası, sonra bilek. `ornek_konsept.py` içindeki `poz()` hazır çözüm.

## Beden
- İki yanın şişkinliği aynı yükseklikte olmasın: dış baldır içten yukarıda, dış uyluk içten yukarıda. Kukla hissini en çok bu ve kaynaşma payı kaldırdı.
- Giysi: aynı bedeni `kat` payıyla şişir, `kes` ile kısalt, `kusak` ile bordür ve kemer ekle.
- Kıvrım: dirsek, diz ve bilekte 2-4 tane. Başka yere serpme.

## Yeni kıyafet, yeni ölçü
Örnek: `ornek_demirci.py` (önlük, sıvalı yen, askı, iri sakal).
- Ölçü `Iskelet(olcu=dict(...))` ile gelir. `Iskelet.STILIZE`'dan başla, üç şeyi değiştir: `bas`, `el`, `bacakb`. Tıknaz için `gog`, `bel`, `kol` 1,3-1,4.
- Önce kıyafetsiz silüete bak, sonra giydir; kıyafet yanlış oranı gizlemez.
- Kabuk giysi (önlük, manto): duvar en az .12 ya da 2,5 voksel. 1,4 vokselde yüzey delik deşik oldu.
- Üstüne oturan parça (düğme, cep, askı): yerini `yuzey(o, d)` ile yüzeyden bul. İçi boş kabukta `disaridan=True`.
- Kol üstündeki ayrıntıya `"kol"` etiketi ver; kolsuz yan görünüş onları atar.

## Baş (Loomis)
- Çeneden yukarı: ağız .19, burun altı .29, göz .50, kaş .57, saç çizgisi üst üçte birin başı.
- Küre + yanlardan kesik + çene. Üstte yapı, altta bitmiş hal birlikte çizilirse hata hemen görünür.
- Göz aralığı küre üstünde açıyla tanımlı (`kapak()`): dış köşe 80 derece yana sarar. Yandan üçgen göz bundan çıkar; önden çizilmiş badem yandan yok oluyordu.
- Yandan bakışta iris göze 15 derece kadar döner (`goz_boya`): bilerek yapılan çizer hilesi, yoksa küçük boyda iris kayboluyor. 3B modelde göz bebeğini buna göre koyma.
- Göz: üst kapak kalın, alt kapak ince, bebeğin üstü kapağın altında.
- Kaş, göz, burun çizgisi `vur` ile yüzeye oturtulur; 3/4'te kendiliğinden döner.
- Sakal ve saç ayrı `Hacim`; tel çizgisi az ve uçları ince.

## Tuzaklar: kalça ve yaka
- `govde` ile iki ayrı `bacak`, palto ya da önlük örtmüyorsa kalçada büyük boşluk bırakır. `pantolon()` kullan: kalça ve iki bacak tek `Hacim`. Çizme için `kes` ile kısalt.
- Yakayı boyun hizasında `kusak` ile yapma: dilim omuzları da keser, düz bir raf kalır. Yakayı kendi `kon` parçasından kur, altını üstünü kes.

```python
P.append(pantolon(i,vox,kat=.08).ag(ad='pantolon',mat='kaba'))   # beden.py
yk=Hacim(i.boy-1.2,i.boy+1.0,vox); yk.kon(i.C((0,.80,-.02)),i.C((0,1.10,-.04)),.37,.30,.02)
yk.kes(i.C((0,1.08,0)),i.Rc[1]); yk.kes(i.C((0,.86,0)),-i.Rc[1]); P.append(yk.ag(ad='yaka',mat='kazak'))
```

## Yaşlılık
Bir kez, önden denendi; en çok ak saç ve sakaldan okundu.
- Duruş: `gogus` içinde eksi pitch göğsü öne eğer (`gogus=(0,-9,-3)`), hafif roll, dizler kilitli değil. Kambur önden pek görünmez; yan görünüşten bak.
- Ak saç, kaş ve sakal: açık renk `sac` tarifi (`sac('#dcd8ce',.2)`); kalın kaş ayrı küçük `Hacim`.
- Kırışık: alında, göz kenarında ve burun yanında `vur` ile birkaç kısa eğri, ince (kademe .34 kadar). `bas` içinde yaş ayarı yok.

## Taslak görünümü
`agirlik` → `cizgiler(..., kalem=.18)`, kâğıt rengi tuval, renkler kâğıda hafif karışık (`C*.86+rk('#e6ddca')*.14`). Bu, renkli temiz çizim verir; serbest el eskizi değil.

## Tutmayan ya da eksik
- 3/4'te uzak yanak biraz çıkık, bıyık altında ağız hafif asık kalıyor.
- Yandan alın ve çene biraz geride; profil tek tip. `burun=1.45`'te burun kökünde iki kısa çizgi çıkıyor.
- Saç teli yolu yüzeye izdüşünce zikzak yapabiliyor; `telle` bozukları eliyor, bu yüzden bazı yerler boş kalır.
- `KADIN` ölçüleri ve `kadin=True` yazıldı, çizilip bakılmadı.
