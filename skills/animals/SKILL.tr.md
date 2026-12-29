# Kodla stilize hayvan

> Bu dosya [SKILL.md](SKILL.md) ile aynı içeriktir; konuşma Türkçeyse yalnız bunu ve `references/tr/` klasörünü oku. Kullanıcı hangi dilde yazıyorsa o dilde cevap ver.

Oran tablosundan Unity'de yürüyen hayvana: form → sculpt ve kürk → oyun ağı → bake → iskelet → yürüyüş → FBX. Kural: **önce siyah silüet, sonra yüzey. Silüeti kötü hayvanı kürk kurtarmaz.**

Durum: tilki ve tekir kedi (yüz kemikli) ile tombul kuş uçtan uca denendi.

## Başlangıç

Kullanıcının açık Blender penceresine ve Unity'sine dokunma; kopya üzerinde arka planda çalış. Ortak sıradan ve **arka planda** çalıştır (Windows'ta sıra 1-20 dk bekletebilir); denemeleri tek açılışta topla. Önce `scripts/` klasörünün **tamamını** iş klasörüne kopyala:

```bash
export HAYVAN_CIKTI="C:/.../cikti"; export HAYVAN_TUR=kedi      # tilki | kedi | kendi tür dosyan
python "<skills>/animals/scripts/blender_sira.py" --agir --sure 900 --bekle 3400 -- --factory-startup --python-exit-code 1 \
  -P scripts/ornek/hepsi.py -- form:.006,.009,f1 ayrinti:t1 ag olc pisir:2048,1 rig:poz yuru:1,kos yuz:1 fbx video:Yuru,5
```

`<skills>` bu skill'lerin durduğu klasördür. Windows'ta `python` yoksa `py -3` yaz. `blender_sira.py` Blender'ı önce `BLENDER_EXE` değişkeninde, sonra PATH'te, sonra olağan klasörlerde arar; Windows'ta işi sıraya koyar (aynı anda en çok 3, ağır iş 1), macOS ve Linux'ta doğrudan çalıştırır. `blender_sira.py` dosyasını skill klasöründen çalıştır: kopyalanan betikler öteki kodla skill'lerini onun verdiği `BLENDWRIGHT_SKILLS` değişkeniyle bulur (başka yoldan çalıştırıyorsan bu değişkeni kendin ver).

- **Yeni dört ayaklı:** yalnız iki dosya yaz: `ornek/<tür>.py` ve `ornek/boya_<tür>.py`. Uzun yüzlü tür için `tilki.py`, kısa yüzlü için `kedi.py` kopyala. `is_*.py` aşamaları ortaktır, dokunma.
- Aşamalar ayrı çalışır; yalnız değişeni ve sonrasını yeniden çalıştır. Form ararken `form:.012,0,f1` hızlıdır (kaydetmez, silüet sayfası verir).
- Tür dosyasında sırayla: kafa pivotu, ölçek `S`, göz, kulak, kuyruk, `kur()` (form), `HAT` ve sıra numaraları, eklem `J`, `AG`, `KEMIK`, ağız, kürk, kafa ağırlığı, kuyruk salınımı.
- **Yüz (dört ayaklı):** `yuz` aşaması bitmiş, rig'li ağa ağız yarığı, dil, çene ve göz kapağı kemikleri ekler; yürüme ve koşu aynı kalır. İstemiyorsan aşamayı yazma. Önce `references/tr/H5-yuz.md` oku.
- **Kuş:** ayrı aşamalar, ayrı dosyalar. Önce `references/tr/H4-kus.md` oku.
  `HAYVAN_TUR=kus`, `hepsi.py -- kusag:.005,1 kuspisir:1024,1 kusrig:1 kushareket:1 kusvideo` (sırada beklemezse yaklaşık 2 dk).
- Kütüphane: `form.py` (kütle), `kurk.py` (yatık kürk), `oyun.py` (oyun ağı, tutam, renk bake), `yuruyus.py` (adım), `bak.py` (görsel), `yuz.py` (ağız, dil, kapak), `kabuk.py` (kanat, tüy, gaga gibi ayrı kapalı parça).
- Gerekli skill'ler: blendwright:sculpt, blendwright:retopology, blendwright:rig. Ağ, bake ve ağırlık kuralları orada; burada yalnız hayvana özel olan var.
- Notlar: `references/tr/H1-oran-kutle.md` (oran tablosu, stil çarpanı), `references/tr/H2-kurk-tuy.md`, `references/tr/H3-rig-hareket.md` (ayak anları), `references/tr/H4-kus.md`, `references/tr/H5-yuz.md`.

## Sıra

| Aşama | Yapılacak | Geçiş ölçütü |
|---|---|---|
| 1 Oran | H1 tablosundan eklem yüksekliklerini yaz, stil çarpanını seç | Bir ana, bir ikinci abartı var |
| 2 Form | `Alan` + `yumru`, `et`, `kulak`, `pati`, `goz_yeri` → `ag` | Yan **silüette** tür tanınıyor; parça 1, açık kenar 0 |
| 3 Yüz | Göz, kapak, ağız, burun | Yakın planda önden ve ¾'ten bakıldı |
| 4 Kürk | Silüette ayrı `tutam`, yüzeyde `dok` + `tutam_bas` | Akış burundan kuyruğa; yüz, bacak, karın boş |
| 5 Oyun ağı | Tutamsız "sade" forma `Kafes`; ucu boşta tutam gövdeye kaynar (`tutam_kaynak`, `kaynat`), yatık tutam kabartılır | `denetle`: %100 dörtgen, açık kenar 0; `hepsi.py -- kaynak` tel görüntüsüne bakıldı |
| 6 Bake, renk | `pisir.hepsi`, `renk_pisir` | Renk ve yakın yüz görseli açıldı |
| 7 Rig | `iskelet`, `agirla`, tutama kökünün ağırlığı | `sina` temiz, poz sayfası açıldı |
| 8 Yürüyüş | `Bacaklar`, `yaz_dongu`, `kayma` | Kayma < 1 mm/kare, erişim < 1, dikiş 0, **videoya bakıldı** |
| 9 Çıkış | `fbx`, `unity_kontrol` | Geri okuma farkı < 0,1 mm |

## Oran ve kütle

- Her ölçü **H = cidago yüksekliği = 1** cinsinden. Baş −Y, yer z = 0. Oyun ölçeğine en son çevir (tilki 0,5 m).
- Eklem yüksekliğini tablodan al, uydurma: dirsek ~0,50, diz ~0,46-0,50, topuk ~0,30, bilek ~0,23.
- **Arka bacak Z çizer:** diz önde, topuk geride. Düz arka bacak hayvanı masaya çevirir.
- Göğüs belden derin. Ön bacak kökü göğsün altında değil yanında (kürek).
- Kafa: elmacık ayrı kütle, ağız kutusu kökte kalın (~0,11 H). İnce başlarsa boru görünür.
- Abartı: biri ana (tilkide kuyruk ~1,15 H), biri ikinci (kulak). Gerisi sade.
- Göz eğimi 8°. 14° kızgın duruyor.
- Kafayı parça parça büyütme; bir pivot ve tek çarpanla (`KS`, `KP`, `KK`) bütün ölçekle.
- Yumuşaklık (`k`) parçaya göre: kas ~0,06-0,08, ince iş 0,01-0,02. Tek değer her yeri sabuna çevirir.

## Tür dosyasında kolay yanlış girilenler

- **`HAT` (gövde halkaları):** her halkanın merkezi formun **içinde** olmalı; dışarıdaysa `isin bosa gitti` yazar ve burun katlanır. Sıklık: yüzde sık, gövdede seyrek. Gözün önünde en az bir halka kalsın.
- **`GO, KU, BO, ON, AR`:** göz, kulak, boyun, ön ve arka bacağın oturduğu halkanın sırası. Bir kayınca bacak kökü katlanır ve **uyarı çıkmaz**; `DENE ... kotu yuz` sayısına ve tel görüntüsüne bak.
- **`AG=None`:** bacak halkalarını kaydıran 8 ayar denenir, en az katlanan seçilir. `SECILDI` satırındaki ayarı `AG` olarak yaz.
- **Kısa yüz:** göz halkası orta çizgiye dayanır, burun-göz arası katlanır. `GOZ['dis']` ve `AG['dis']` 1,2; `AG['duz']=200`, `AG['pay']=.3`. Uzun yüzde 1,36 / 0 / None.
- **İnce kuyruk:** `firca_kuyruk` değil `et(KUY, KUR, n=60)`. Dik kuyrukta Z dönüşü görünmez; `kuyruk_yuru` içinde `y` ver.
- **Dikey göz bebeği:** formda `GOZ_ON=dict(..., dikey=True)`, dokuda `boya_kedi.goz_rengi`.

## Kürk

- Üç yol: silüette **ayrı kapalı tutam**, yüzeyde **damga + normal bake**, kalın kuyrukta **`firca_kuyruk`**. Saç kartı ve kabuk (shell) denenmedi.
- Az ve büyük: gövdede 35-40 damga, 14 kadar ayrı tutam yetti. Boy/en ~2,5, açı oynaması ≤ 0,35.
- Tutam uzuv boyunca aşağı yatar. Dışa bakarsa diken olur.
- Kürk çukur görünüyorsa **önce yüz yönüne bak** (`disa_cevir`), sonra orana.

## Oyun ağı

- Gövdeyi tutamsız forma ör; tutamlı forma örülen ağ katlanır. Tutamı sonra **aynı yüzeye kaynat**: ayrı kabuk olarak sokulan tutamın dibinde dikiş ve başka renkte ince bir iz kalır.
- Tutamın türünü `T(..., kip=)` ile seç. **Yerine göre değil, ölçüye göre:** `olc` aşaması her tutam için `disarida kalan pay` yazar.
  - pay ≥ 0,38 → `kaynat`: ucu boşta. Gövdede delik açılır, tutam delikten çıkar.
  - pay ≤ 0,30 → `kabart`: gövdeye yatık. Delik açılmaz, gövde dışarı itilir. Bunu kaynatırsan yüz ters döner, LOD1'de siyah delik çıkar ve `acik kenar 0` bunu **yakalamaz**.
  - Arası: tutamı uzat ya da kısalt. Sınır tilki ve kedinin 14 tutamından; orta göğüs tilkide `kaynat` (0,38), kedide `kabart` (0,05) oldu.
- LOD1'de tutam ayrı kabuk kalır; kökü `kok_iceri` ile 0,012 H içeri alınır.
- Bacak kökü halkaları gövdeye doğru **kademeli eğilir** (`tan` 50° → 5°). Yatay halka kasıkta katlanır.
- Boyayı tutamda tek renk yap; sınır tutamın ortasından geçince saçak görünür.
- Bacak çorabı sınırını bacak çevresine göre tırtıkla; rastgele gürültü benek bırakır.

## Rig

- En altta `Root` (blendwright:rig `iskelet` ekler): yerde durur, yürüyüşte kıpırdamaz. Kendi anahtar kodunda `Hips` konumunu da yaz (`if not b.bone.use_connect`); yazılmazsa gövde inip kalkmaz, ayaklar yere 15 mm batar.
- Omurga Hips-Spine-Chest-Neck-Head; ön bacak **kürek dahil** 5 kemik, arka 4, kuyruk 5, kulak 2, göz 1.
- Ağırlığı tutamsız, delikleri kapatılmış gövde kopyasında hesapla; tutama kökünün ortalamasını ver: tutam eğilmez, sallanır. Orta çizgideki tutama sağ ve soldan eşit pay.
- Kafa ve yanak tamamen Head (`kafa_agirlik`). Boyun geçişi ensede. Kulak ağırlığı kulağın kökünde kesilir, yoksa kulak oynayınca yüz sürüklenir.
- `iskelet_denetle`'yi tutamsız kopyada çalıştır; açık kabuk varken yanlış alarm verir.

## Yürüyüş

- Sıra: gövde pozu → pati yeri (formül) → iki kemikli IK → anahtar. Kısıt yok, Unity'ye olduğu gibi gider.
- **Kök hızı = A / (DF × süre).** Yerdeki pati bu hızla geri gider; hız aksiyonun `hiz_m_sn` özelliğinde yazar.
- Ayak anları H3 tablosundan. Yürüme: sol arka 0, sol ön .16, sağ arka .50, sağ ön .66; yerde kalma .62.
- Ağırlık basan arka ayağa kayar (~%2 H). Baş ön ayak basarken en alçak. Kuyruk kemikleri sırayla gecikir.
- Hayvan yerinde yürür (in-place). Unity'de kökü `hiz_m_sn` ile it, yoksa kayar.

## Belirti → düzeltme

| Belirti | Düzeltme |
|---|---|
| Tür belli değil | Silüete dön: kulak, ağız kutusu, kuyruk oranı |
| Kürk buruşuk folyo gibi | Yüzler ters: `disa_cevir` |
| Yanak tutamı balık yüzgeci | Tek geniş yerine üç kademe, yaprak profili |
| Kopuk parçacık | Uç voksele sığmıyor: `tek_parca` |
| Kasıkta kat | Eğik halka; gerekirse ilk iki halkayı at |
| Renk bake'i siyah | Üretilen görüntüde renk uzayını sonradan değiştirme; pikseller sıfırlanır |
| "BACAK YETİŞMİYOR" | `A` küçült, gövdeyi alçalt, ön ayağın yolunu geriye al (`orta`). `is_yuru.py` koşuda bunu kendisi tarar |
| Tutamın dibinde dikiş ya da yabancı renkte şerit | Tutam ayrı kabuk kalmış: `kip='kaynat'` |
| Tutamda katlanmış kare yüz, çatlak, LOD1'de siyah delik | Tutam gövdeye fazla yatık: `kip='kabart'` |
| Burun ile göz arası katlanıyor | Kısa yüz ayarı: `dis` 1,2, `duz` 200, `pay` .3 |
| `isin bosa gitti` | O `HAT` halkasının merkezi formun dışında |
| Yanak tutamı yaka gibi | Kısa tüylü türde alt tutamı kısalt, rengini yanakla aynı yap |
| Havada pati boynuna yapışıyor | `kaldir` küçült (ön ≤ .09 H) |
| Pati yerde kayıyor | Erişim 1'i aşıyor demektir; önce onu düzelt |
| Normal dokusu yüzde leke bırakıyor | 16 bit PNG sRGB okunmuş: `oku_im(..., veri=True)` |
| Açık kanadın ucu sarkıyor | `kanat()` içindeki düzleştirme payları (9°, 12°, 20°) |
| Kapalı kanat arkada gövdeden ayrık | `KIS` ve `ICE` büyüt; `kusag` "kanat parca paylari" satırına bak |
| Gaga, tüy ya da yaprak ucu yakından köşeli | Sırayı çoğaltma, uca sıklaştır: `Kabuk(uc=…)` |
| Kapalı gözün köşesinde koyu aralık | `KAPAK uz=(burun, şakak)` büyüt |
| Unity ölçüsünde yalnız dudaklarda büyük fark | İlk ölçülen karede ağız kapalı: `is_fbx.py` `agiz_once` |
| Yürürken donuk | Gövde iner çıkar (2 kez), leğen döner, göğüs tersine döner, kuyruk gecikir |

## Sınırlar

**Denendi (2026-12-24), yüzsüz:** tilki uçtan uca (LOD0 9.862, LOD1 3.338, göz 480 üçgen; 2048 doku; 46 kemik, 12'si ara kemik), yürüme ve dörtnal. FBX Unity 6'ya girdi (Generic, 46 kemik, `blendwright:rig` `unity_dene.py`): yürüme ve koşu Blender'dan en çok 0,01 mm uzakta. **Tekir kedi** (H 0,30 m) aynı ortak betiklerle uçtan uca: LOD0 9.548, LOD1 2.868 üçgen, yürüme 0,28 ve koşu 1,93 m/sn, 15 poz temiz; `Root` kemiğiyle yeniden kuruldu (47 kemik), hareket aynı kaldı; Unity: ikisi de en çok 0,01 mm uzakta (Generic). Renk dokusu Unity'de denenmedi.

**Yüz ve kuş (2026-12-24):** yüzlü tilki LOD0 11.182, LOD1 3.856; yüzlü kedi 10.670 / 3.336 üçgen. Kuş 10.108 / 2.424, göz 480 üçgen, 45 kemik, 1024 doku, 6 hareket. Üçü de Unity 6'da (Generic) Blender'dan en çok 0,01 mm uzakta.

**Bilinen kusurlar:**
- Kedi: alt yanak tutamları yaka gibi, krem göğsün kenarı tırtıklı, kuyruk ucu küt, bacaklar önden düz boru gibi. Ön bacak kökünde 3 katlanmış dörtgen.
- Dik kuyruk koşuda da dik kalır; `is_yuru.py` `kos_govde` kuyruğu türe göre değiştirmez.
- Tilkide çene tutamının altında çok yakından ince, koyu bir çizgi seçilir; oyun mesafesinde görünmez.
- LOD1'de tutam sayısı azalmaz; üçgenin dörtte biri tutama gider.
- Tilki LOD0'da 8 katlanmış dörtgen (boyun altı, bacak kökü); normal görüşte belli olmuyor. Ön bacak uç pozlarında karşı yanda 8 nokta hafif oynar.
- Kuş: 25° kalkan kuyruğun dibinde kat, kapalı gözün çevresinde ince koyu çizgi, kanat örtü tüyü az belirgin, tepede hafif halka izi.
- Yüz: LOD1 ağzında dil yok; tilkinin iç göz köşesinde dokudan gelen küçük kahverengi pürüz. Ağız açıkken tilkide 11, kedide 21 kenar katlanır; normal görüşte belli olmuyor.

**Denenmedi:** kuşta süzülme, havada dönüş, yürürken kalkma, ikinci bir kuş türü; kalkış ve konmanın Unity'de gerçek root motion ile, yüz klibinin katmanla oynatılması; balık, ayı, at, toynak, saç kartı, shell kürk, gerçekçi hayvan, duruş/dönüş/oturma klipleri, tırıs, eğimde yürüme, LOD1'in Unity'de hareketi, AG aramasının üçüncü bir türde ne kadar tuttuğu.

**Yapma:** tilkinin sayılarını başka türde bırakma; tür dosyasını kopyalayınca her satırı H1 tablosundan ve formdan yeniden yaz. Çok uzun tüylü hayvanı bu yolla yapma, saç kartı gerekir.
