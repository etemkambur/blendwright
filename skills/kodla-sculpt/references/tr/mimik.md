# Mimik: ifade, göz kırpma, ağız açma

`scripts/mimik.py`, **bitmiş ve kaydedilmiş** bir insan kafasına ayarlanabilir mimik anahtarları (shape key) ekler. Yüzün kopyasında çalışır, kaynak dosya değişmez. `erkek_yuz` yüzünde denendi ve onaylandı.

```bash
S="<skill>/scripts"; SIRA="$S/blender_sira.py"
python "$SIRA" --sure 600 --bekle 1500 -- --factory-startup --python-exit-code 1 -P "$S/mimik.py" -- kafa.blend mimik.blend
python "$SIRA" --sure 600 --bekle 1500 -- --factory-startup --python-exit-code 1 -P "$S/mimik_denetim.py" -- mimik.blend temel
python "$SIRA" --sure 600 --bekle 1500 -- --factory-startup --python-exit-code 1 -P "$S/mimik_denetim.py" -- mimik.blend ifade
python "$SIRA" --sure 600 --bekle 1500 -- --factory-startup --python-exit-code 1 -P "$S/mimik_pano.py" -- mimik.blend <klasör> pano
python "$S/mimik_pano_yaz.py" <klasör> pano          # Blender'sız: başlıkları yazar, <klasör>/pano.png
```

Yolları tam yaz. Sıra: `mimik.py`, sonra iki denetim ile pano aynı anda koşabilir, en son `mimik_pano_yaz.py`.

## Hangi kafa

Kafa `erkek_yuz.py` ile kurulmuş olmalı (`kafa.md`): göz kapağı orada ayrı bir halkadır ve araç kapağın kenarını ağın yapısından okur. `yuz_kur` ile kurulan yüzlerde kapak halka değildir; `kadin` yüzünde denendi, ifadeler çalıştı ama kapalı gözün dış köşesinde yukarı kıvrılan koyu bir çizgi kaldı. Öteki `yuz_kur` tipleri denenmedi, görsele bak.

Dosyada şunlar aranır: `kafa` nesnesi (boyası `Renk`, anahtarsız, dönüşümü sıfır), `goz`, `goz_aki`, `iris`, `kornea`. Ad farklıysa `kafa=<ad>` ve `goz=ad1,ad2`. Kafa sonradan değişirse mimiği **baştan** çalıştır; kafa dosyası işaret dosyasından yeniyse yüz yeniden ölçülür, eski ölçü `_eski.json` olur. Elle düzelttiğin işareti korumak için `isaret=<dosya>` ile ver.

**Saçlı, sakallı baş.** Sıra: yüz, sonra `sac.md` ile saç, kaş, sakal, **en son** mimik. `kas_sol`, `kas_sag`, `sakal` ve `biyik` kendiliğinden bağlanır; çıktıda her biri için `BAGLI:` satırı görünür. Saç bağlanmaz, yerinde kalır.

## Ayarlar (`ad=değer`, komutun sonuna)

| Ayar | Ne yapar | Varsayılan |
|---|---|---|
| `cene` | ağız tam açıkken çene açısı, derece | 18 |
| `kapak` | kapağın göz küresinden payı | .017 |
| `isaret` | elle düzeltilmiş işaret dosyası | yüzden ölçülür, `<çıktı>_isaret.json` yazılır |
| `n_<işaret>=x,y,z` | tek işareti elle verme | |
| `bagli=ad1,ad2` | kafayla birlikte oynayacak nesneler (kaş, sakal) | adında kas, kirpik, sakal, biyik geçenler |
| `ad=arkit` | anahtar adları ARKit adı olur (`eyeBlink_L` ...) | Türkçe adlar |

## Anahtarlar

`_L` karakterin solu (+X), `_R` sağı. Değer 0–1.

| Bölge | Anahtar |
|---|---|
| Göz | `goz_kirp`, `goz_ac`, `goz_kis` |
| Kaş | `kas_ic_kaldir`, `kas_dis_kaldir`, `kas_cat` |
| Ağız | `gulumse`, `kose_indir`, `ust_dudak_kaldir`, `dudak_buz`, `dudak_sik`, `cene_ac` (tek, sağı solu yok) |
| Burun | `burun_kiris` |

`ara_*` ve `duz_*` düzelticidir, sürücüyle kendiliğinden çalışır; elle oynama. Üst ve alt diş ile dil de eklenir (`dis_ust`, `dis_alt`, `dil`).

**Hazır ifadeler** zaman çizgisinde 20 karede bir, adıyla işaretlidir: kare 0 nötr, sonra Gülümseme, Kızgın, Şaşkın, Üzgün, İğrenme, Göz kırpma. Karışımları `mimik.py` içindeki `IFADE` tablosundadır.

**Kendi ifaden, görsel olarak.** Karışımı bir JSON dosyasına yaz, panoya beşinci değer olarak ver; önden ve 3/4 basar, dosyayı değiştirmez:

```bash
echo '{"Yan gülüş": {"kas_dis_kaldir_L": 1, "kas_ic_kaldir_L": 0.55, "kas_cat_R": 0.25, "gulumse_L": 0.6, "gulumse_R": 0.12, "goz_kis_L": 0.12, "goz_kis_R": 0.22}}' > ifadem.json
python "$SIRA" --sure 600 --bekle 1500 -- --factory-startup --python-exit-code 1 -P "$S/mimik_pano.py" -- mimik.blend <klasör> kendi pano ifadem.json
python "$S/mimik_pano_yaz.py" <klasör> kendi          # pano dışındaki modda ad: kendi_<mod>
```

3/4 görünüş karakterin solunu (`_L`) gösterir; tek yanlı ifadeyi o yana koy.

**Kendi ifaden, kodda.** Kaydedilmiş zaman çizgisi elle verilen değeri ezer; önce onu kapat:

```python
KB = bpy.data.objects["kafa"].data.shape_keys
KB.animation_data.action = None                          # sürücülere dokunma: animation_data_clear() düzelticileri de siler
for k in KB.key_blocks:
    if not k.name.startswith(("Basis", "ara_", "duz_")): k.value = 0
for ad, x in dict(gulumse_L=.6, gulumse_R=.5, goz_kis_L=.2, goz_kis_R=.2, kas_dis_kaldir_R=.4).items(): KB.key_blocks[ad].value = x
bpy.context.view_layer.update()
```

Doğal duran iki yanlı karışım: iki yan birbirinin aynı olmaz (sağ sol arası %5–10 fark; yan gülüşte ise büyük, .6 / .12), gülümsemeye biraz `goz_kis` eşlik eder, şaşkınlıkta çene tam açılmaz (.75).

## Neden böyle

- **Nötrde hiçbir nokta oynamaz.** Yalnız ağız çizgisi yarılır; asıl noktalar yerinde ve aynı sırada kalır.
- **Kapak küreyi izleyerek kayar.** Düz aşağı çekilirse göz küresi deriden çıkar; kapağın iç cebi de kenarla birlikte iner.
- **Ağız köşesi oluk derinliğinden bulunur.** Dik yanaklı, geniş ağızlı yüzde derinlik eşiğin altına hiç inmez; azalma durunca ya da çizgi zıplayınca arama da durur. Yoksa ağız yanağa kadar yırtılır.
- **Alt diş sırası kısadır ve arkaya alçalır.** Uzun olursa 3/4 açıda karşı yanın dişleri çubuk gibi görünür.

## Belirti → düzeltme

| Görünen | Sebep | Düzeltme |
|---|---|---|
| Kırpmada deri çok uzağa sürükleniyor | Kapak kenarı yanlış yerde | `_isaret.json`'da göz noktalarına bak, `n_...` ile ver |
| Ağız yanağa doğru yırtılıyor | Ağız köşesi yanağa kaçmış | ağız köşesi işaretini elle ver |
| Kaş yerine göz kapağı kalkıyor | Açık renkli kaş boyadan ayrılmamış | kaş işaretlerini elle ver |
| Kaş ya da sakal yerinde kalıyor | Nesne bağlanmamış | `bagli=ad1,ad2` |
| Elle verilen değer geri dönüyor | Zaman çizgisi açık | `action = None` |

## Denetim

`mimik_denetim.py` Blender'ın hesapladığı ağda ölçer: `temel` anahtarları tek tek, `ifade` hazır ifadeleri, `ifadem.json` senin karışımını. Beklenen: nötrde farklı nokta 0, kapalı gözde dışarıdan görünen göz ışını 0, birbirine giren dudak noktası 0, kulak ve ensede oynama 0. `KAPAK ... kurenin arkasinda` satırı kapağın iç cebini de sayar; 400–650 nokta ve −25 mm dolayı normaldir, karar `KAPALI` satırınındır. Sonra panoya **kendin bak**: önden ve 3/4, bir de `mimik_pano.py ... yakin` ile göz çevresi. Pano modları: `pano`, `yakin`, `gri`, `yakingri`, `yan`.

## Sınır

- Kapalı göz kapağı hafif kabarık durur. Alt sıranın en öndeki dişi 3/4 açıda biraz uzundur.
- Göz çevresinde birbirini kesen küçük yüzler var (nötrde 785, kırpmada 2.379); görüntüde iz bırakmıyor, ama oyun modeline inerken bunu hesaba kat.
- Bakış yönü (gözün dönmesi) ve ses biçimleri (viseme) yok. Oyuna girecekse önce retopoloji gerekir.
