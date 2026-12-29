# `anim.py` kanalları ve çağrıları

Uzunluklar 1,7 m'lik insana göre metredir (rig'de `R.s` ile çarpılır). Açılar derece. Yönler karakterin kendi yönleri: ileri +, yukarı +, sola +. `L`/`R` karakterin solu ve sağı; karakter -Y'ye bakar. Kanal `T.koy(ad, {kare: değer}, yan=…)` ile yazılır.

## Uzaylar

| Ad | Başlangıç ve eksenler | Kullanan |
|---|---|---|
| kök uzayı | karakterin altında yerde, `Root` kemiğiyle gider; eksenler karakterin eksenleri | `dunya` = 1 iken `ex ey ez`, `gogse`'nin girdisi, `R.uzan`'ın çıktısı |
| göğüs uzayı | başlangıç `UpperChest` kemiğinin başında; eksenler `gyaw gyat gegim` ile döner (duruşta kök uzayıyla aynı) | `dunya` = 0 iken `ex ey ez` (**varsayılan budur**); `sx sy sz` |

Göğüs uzayında `ez` yerden değil üst göğüsten ölçülür: omuz hizasındaki elin `ez` değeri küçüktür.

## Gövde kanalları (tek değer)

| Kanal | Anlamı ve işareti |
|---|---|
| `kok_x kok_y kok_z kok_yaw` | kök: sola, ileri, yukarı, dönüş (+ sola); yalnız `pisir(..., kok=True)` ile |
| `kx ky kz` | kalça, duruştan: sola, ileri, yukarı |
| `kyaw kyat kegim` | kalça: dönüş + sola, yana yatma + sola, öne eğim + |
| `gyaw gyat gegim` | göğüs, aynı işaretler; karakter uzayında, kalçaya göre değil |
| `byaw byat begim` | baş, aynı işaretler |

## Yan kanalları (`.L` ve `.R`)

`yan='L'`, `'R'` ya da `'LR'`. Döngüde yalnız `L` yazmak sağa da aynı hareketi yarım döngü sonra verir; o yüzden önce `L`, sonra `R` yaz.

| Kanal | Anlamı ve işareti | Hiç yazılmazsa |
|---|---|---|
| `ax ay az` | ayak: gövdeden dışa, ileri, yukarı | 0 |
| `aeg` | ayak eğimi: + burun yukarı (topukta döner), - topuk yukarı (parmak kökünde döner) | 0 |
| `ayaw` / `diz` / `parmak` | burun dışa / diz dışa (derece) / 1: topuk kalkarken parmaklar düz kalır | 0 / 0 / 1 |
| `kol` / `yan` | IK'sız üst kol: dikeyden öne + ya da arkaya - / gövdeden açıklık | 0 / 12 |
| `ic` / `dirsek` | IK'sız: ön kol büküşünün içe dönmesi / dirsek bükümü, 0 düz | 15 / 18 |
| `bilek` | bilek avuca doğru + | 0 |
| `bur` | elin kendi ekseninde burulması, **ön kola göre**; 0 duruş pozu | 0 |
| `omuz` / `omuz_z` | köprücük öne + / yukarı + | 0 |
| `yumruk` | 0 açık el, 1 yumruk | 0,25 |
| `isaret orta yuzuk serce basp` | işaret, orta, yüzük, serçe, başparmak: -1 `yumruk` ile aynı, 0 düz, 1 kapalı | -1 |
| `basyan` | başparmağın kökten yana açılması, derece | 0 |
| `el` | el IK ağırlığı: 0 `kol yan ic dirsek`, 1 bileği `ex ey ez` yerine koyar | 0 |
| `ex ey ez` | **bilek** hedefi: orta çizgiden dışa, ileri, yukarı | 0 |
| `dunya` | `ex ey ez` uzayı: 0 göğüs, 1 kök; arası karışım | 0 |
| `dyon` | dirsek yönü: 0 aşağı, 90 dışa | 20 |
| `dile` | dirsek yönünün ileri payı: - geri, + ileri | -0,35 |
| `yere` | el yere yatar: 1 avuç aşağı, -1 avuç yukarı | 0 |
| `dizyat` / `gevsek` / `burun` | yatan bacak: diz dışa / 1: ayak baldırdan sarkar / o ayağın aşağı bükülmesi | 0 / 0 / 35 |
| `tut sarj surgu` | tüfek (`silah.py`): 1 eli silaha / şarjöre / sürgüye koyar | 0 |

Tüfeğin tek değerli kanalları da var: `sx sy sz` (silah göğüs uzayında sola, ileri, yukarı), `syaw syat segim` (namlu sola, üst sola yatar, namlu aşağı +; kök uzayı) ve `mx my mz megim` (şarjör, yuvasından). Tam liste `anim.py` içindeki `PARAM`.

- `dyon` ve `dile` iki uzayda da yalnız göğsün yaw dönüşüyle döner.
- Bilek kol boyunun %98,5'inden uzağa gitmez.
- `PARAM`'daki `bur` notu "+ avuç aşağı" der. Avucun nereye baktığı kolun yerine bağlıdır; şeritte bak.

## Çağrılar

| Çağrı | Ne yapar |
|---|---|
| `gogse(R, p, yan, h)` | kök uzayındaki `h` = (dışa, ileri, yukarı) noktasını `p = T.kare(t)` pozu için göğüs uzayına çevirir; önce gövde kanallarını yaz |
| `el(T, yan, {kare: (dışa, ileri, yukarı)})` | `ex ey ez` yazar; `el` ve `dunya`'yı **ayarlamaz** |
| `dunya_el(R, T, yan, t, h)` | `gogse(R, T.kare(t), yan, h)` ile aynı |
| `R.uzan(T, t, yan, hedef, oran_=.97)` | `hedef` yönünde, kol `oran_` kadar açık bilek yeri (kök uzayı); `dunya` 1 ile kullan |
| `serit(R, act, kareler, ad, ...)` | kare şeridi, her yön bir satır |

`serit(R, act, kareler, ad, yonler=('yan', 'on'), px=240, gen=2.05, z=.88, izle=True, ek=(), yol=())`:

| Argüman | Anlamı |
|---|---|
| `kareler` / `ad` | kare numaraları / `.png` tam yolu |
| `yonler` | satırlar, yukarıdan aşağı: `on` ön, `yan` sol yanından, `yan_sag` sağ yanından, `arka` arka, `ust` üst, `capraz` sol ön; ya da yön vektörü |
| `px` | bir kare karonun boyu, piksel |
| `gen` / `z` | görüş genişliği / merkezinin yüksekliği, metre |
| `izle` | kamera `Root` ile gider; `'Hips'` düşen gövdeyi izler |
| `ek` | çizilecek başka ağlar |
| `yol` | uç izi çizilecek kemikler, ör. `['Hand.R']` |

Sol taraf mavi, sağ taraf turuncu. Sağ kol hareketi için `yan` değil `yan_sag` kullan.

## Kol hareketleri (el kaldırma, el sallama)

`scripts/ornek_selam.py` denenmiş bir sağ el sallamasıdır: `klipler.bekleme` üstünde 72 karelik döngü, 24 karelik 3 salınım. **Mekanik görünür**: salınımlar birbirinin aynı sinüs, gecikmeli takip az, giriş hareketi yok, döngü kol havadayken başlar. Başsız gövdede Blender'da denendi, Unity'de denenmedi.

1. Ayakta duran bir klipten başla (`KL.bekleme`), yalnız hareketi yapan kolu `yan='R'` ile ez.
2. **Dirseği sabit tut.** Omuzdan dirseğe yön seç: `d` = (dışa, ileri, yukarı) = (0,80, 0,22, -0,52). Dirsek yeri `E` = omuz + `d` × üst kol boyu. Bilek `E` çevresinde döner: `E` + ön kol yönü × ön kol boyu, ön kol yönü (sin a, 0,30, cos a), `a` = 14° ± 22° (+ baştan uzağa). 2 karede bir anahtar yaz. Sonra `dyon` = `d`'nin atan2(dışa, -yukarı) açısı (57), `dile` = ileri / (dışa, yukarı) boyu (0,23). Elin düz bir çizgide gezdirildiği ilk denemede dirsek dolaştı.
3. Bilek yerlerini göğüs uzayında yaz (`gogse`, `el`, `dunya` 0, `el` 1); kol nefes alan gövdeyle gider.
4. **Avucu karşıya çevir.** Avuç normali, `Index1.R` kemiğinin duruştaki +Z eksenidir. Betik `bur` değerini 5° adımla dener, normali ileri çeviren değeri tutar; bu rig'de ve bu kol pozunda 20 çıktı. -60 tahmini eli yandan gösterdi ve yine de `denetle`'den geçti.
5. Küçük ekler: `bilek` ±6, 3 kare geriden; `yumruk` 0,06'dan 0,14'e, 4 kare geriden; `omuz_z` 8'den 10'a.

`denetle` avucun nereye baktığını ve dirseğin dolaşıp dolaşmadığını ölçmez. Şeride önden bak.
