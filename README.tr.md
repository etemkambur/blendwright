# Blendwright — yapay zekâ araçları için Blender ve çizim skill'leri

[English](README.md) · **Türkçe**

Yapay zekâya (Claude Code ya da `SKILL.md` okuyan başka bir araç) **kod yazarak** oyun görseli yapmayı öğreten on iki skill: sculpt, retopoloji, rig, animasyon, malzeme, ışık, bitki, hayvan, geometry nodes, 2B konsept çizimi ve 128 görsel tarz.

![Örnek betiklerin sonuçları](docs/ornekler.jpg)
*Resimlerin hepsini bu depodaki örnek betikler yaptı. Elle modelleme ve görsel üreten yapay zekâ yok.*

Her skill çalışan bir not defteri gibidir: adımların sırası, işe yarayan sayılar, sık çıkan hatalar ve düzeltmeleri. Yanında yapay zekânın kopyalayıp değiştirdiği Python kütüphaneleri ve tam örnekler var.

| Skill | Ne işe yarar |
|---|---|
| `kodla-sculpt` | Organik form: yüz, göz, el, saç, vücut, mimik, balık, kask |
| `kodla-sert-yuzey` | Sert yüzey: silah, alet, makine; referans fotoğrafa göre |
| `kodla-retopoloji` | Sculpt'tan temiz oyun ağı, UV, LOD, normal ve AO pişirme |
| `kodla-malzeme` | Malzeme ve doku: PBR, aşınma, elle boyama, atlas, Unity URP haritaları |
| `kodla-rig` | İskelet, ağırlık, düzeltme şekilleri, Unity Humanoid, dört ayaklı |
| `kodla-animasyon` | Bekleme, yürüme, koşu, zıplama, saldırı, darbe, şarjör; tek FBX'te çok klip |
| `kodla-hayvan` | Stilize hayvan: gövde, kürk, yürüyüş, yüz kemiği, kuş uçuşu |
| `kodla-agac-bitki` | Ağaç, çalı, çimen; yaprak kartı, rüzgâr rengi, LOD, dağıtım |
| `kodla-geometry-nodes` | Prosedürel araçlar: çit, boru, dağıtım, kar, SDF, yıkım, efekt ağı |
| `kodla-isik-render` | Stüdyo ışığı, EEVEE, Cycles, gökyüzü, sis, kamera, dönen video |
| `kodla-cizim` | Kodla 2B çizim: konsept, turnaround, eşya, çevre |
| `kodla-tarz` | 128 görsel tarz: oran, renk, olmazsa olmazlar ve sık hatalar |

Skill'ler birbirine yaslanır; on ikisini birlikte kur.

## Kurulum
**Gerekenler**
- [Blender](https://www.blender.org/download/) (5.3.1 ile denendi). İki çizim skill'i için gerekmez.
- [Python](https://www.python.org/downloads/) 3.10 ya da üstü
- [Claude Code](https://code.claude.com/docs/en/setup) ya da `SKILL.md` dosyası okuyan başka bir araç

**Claude Code için adımlar**
1. Terminal aç ve eklentiyi kur:
   ```text
   claude plugin marketplace add etemkambur/blendwright
   claude plugin install blendwright@blendwright
   ```
   Açık bir Claude Code oturumunda aynı komutlar `claude plugin` yerine `/plugin` ile başlar.
2. Çizim ve tarz skill'lerinin Python paketlerini kur:
   ```text
   pip install numpy Pillow scipy numba contourpy matplotlib
   ```
3. Çalışman için boş bir klasöre geç ve `claude` yazarak **yeni** oturum aç.
4. Kontrol et: `/kodla` yaz. On iki skill listede görünmeli.

**Diğer araçlar:** Bu depoyu indir (yeşil **Code** düğmesi → Download ZIP), `skills/` içindeki klasörleri yan yana aracın skill klasörüne kopyala.

## İlk deneme
Yeni oturumda şunu yaz:
```text
Stilize bir deniz kaplumbağası sculpt'la, üç yönden göster.
```
Yapay zekâ bir Python betiği yazar, onu görmediğin bir Blender'da çalıştırır, çıkan resimlere bakıp betiği düzeltir. Klasöründe PNG resimler ve bir `.blend` dosyası bulursun. Vücut ya da hayvan gibi büyük işler çok tur ister.

## Takılırsan
| Gördüğün | Yapman gereken |
|---|---|
| `Blender bulunamadi` | `BLENDER_EXE` ortam değişkenine `blender.exe` dosyasının tam yolunu yaz, yeni terminal aç |
| `No module named ...` | Yukarıdaki `pip install` satırını, `python` yazınca açılan Python ile çalıştır |
| Windows'ta `python` bulunamıyor | Python'u yeniden kur, "Add python.exe to PATH" kutusunu işaretle |
| Skill'ler görünmüyor | Yeni oturum aç ya da `/reload-plugins` yaz |
| Sonuç kötü görünüyor | Neyin kötü olduğunu düz sözle söyle ("bacaklar çok ince"); ilk hali taslaktır |

## Kullanım
Türkçe ya da İngilizce iste, skill'i yapay zekâ seçer.
- `Eskimiş yeşil bir el feneri yap, oyuna hazır olsun.`
- `WPA tarzında bir deniz feneri afişi çiz.`
- `Bu klasördeki karakter.blend'i rigle, yürüt, Unity için FBX çıkar.`
- `Küçük ve sakin bir balıkçılık oyununa hangi tarz uyar? Üç aday göster.`
- `Bu varile eskimiş boya dokusu yap.`

Belirli bir skill'i kendin çağırmak istersen adını yaz: `/blendwright:kodla-sculpt`, `/blendwright:kodla-rig`, `/blendwright:kodla-tarz`… On iki ad yukarıdaki tabloda.

İşler **arka plandaki** Blender'da yürür (`scripts/blender_sira.py`; Windows'ta aynı anda kaç işin çalışacağını sınırlayan küçük bir sıra). Açık Blender pencerene dokunulmaz.

Bir örneği yapay zekâ olmadan, elle çalıştırmak için depoyu indir ve klasöründe şunu yaz:
```text
python skills/kodla-rig/scripts/blender_sira.py --sure 500 -- --factory-startup -P skills/kodla-rig/scripts/ornek_govde.py -- examples/govde.blend cikti
```

## Bilmende fayda var
- İşlev adları, argümanlar ve betik mesajları Türkçe, kod içi açıklamaların çoğu da öyle. İngilizce notlar bunları açıklar.
- Tarz arşivinde ölçüler ve kaynak bağlantıları var, referans resimler **yok**; resimler sahiplerine ait. Bağlantılar ölçülen her resmi kapsamıyor. 128 tam tarz kartı Türkçe, İngilizcede her tarzın kısa kartı var (`tarz.py ozet 14 --en`).
- **Henüz hazır değil:** kaya ve ahşap sculpt'ı. İkisi de denendi, sonraya bırakıldı: kayanın formu tutuyor ama çatlağı ve aşınmış kenarı doğal durmuyor. Kumaş sculpt'ı hiç yok. Modelin üstüne boyanan ahşap dokusu (`kodla-malzeme`, yukarıdaki sandık) ayrı şey, o çalışıyor.
- Yapay zekânın yine de renderına bakıp düzeltmesi gerekir. Bu notlar yolu kısaltır, ortadan kaldırmaz.

## v1.0'da ne denendi
**Örnek betikler.** Örnek betikler Windows'ta, Blender 5.3 ile, bu deponun başka bir klasördeki düz kopyasından çalıştırıldı ve hatasız bitiyor.

**Yeni işler.** Bu skill'leri hiç görmemiş yapay zekâlara, örneklerde olmayan işler verildi. Hepsi yapay zekânın ilk denemesi, elle düzeltilmedi:

![Yeni işlerin sonuçları](docs/denemeler.jpg)

| İş | Dil | Sonuç |
|---|---|---|
| WPA tarzında deniz feneri afişi | İngilizce | iyi |
| Sisli gölde kulübe ve yaşlı balıkçı | Türkçe | sahne iyi, figür zayıf: kaskatı, bebek gibi |
| El sallama animasyonu | İngilizce | teknik olarak temiz, hareket biraz mekanik |
| Salkım söğüt, çimen ve çiçek | Türkçe | söğüt olduğu belli, dallar fazla düzenli, üçgen bütçesini aşıyor |
| Ayarları değişebilen halat köprü | İngilizce | çalışıyor, 36,8 bin üçgen |
| Eskimiş yeşil el feneri, oyuna hazır | Türkçe | fena olmayan bir eşya, 11,8 bin üçgen, 2 LOD |
| Deniz kaplumbağası, sculpt'tan oyun modeline | İngilizce | sculpt iyi; oyun ağında yüzgeç köklerinde küçük kusurlar var, betikte yazıyor |

Bu işlerin skill'lerde ortaya çıkardığı hatalar sonradan düzeltildi.

**Denenmeyenler:** Yeni işlerin hiçbiri Unity'de açılmadı. Dokuz Unity C# dosyasından altısı Unity 6000.6 ile derlendi ama bu sürümde çalıştırılmadı. macOS ve Linux denenmedi.

## Güncelleme
`claude plugin marketplace update blendwright`, ardından `claude plugin update blendwright@blendwright`. Değişiklikler [CHANGELOG.md](CHANGELOG.md) içinde.

## Lisans
[MIT](LICENSE)
