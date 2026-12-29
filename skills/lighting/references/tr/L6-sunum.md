# L6 · Kompozitör ve sunum

Hepsi `scripts/sunum.py` içinde.

## Kompozitör
`kompozit(...)` çağrısından sonraki her `cek` etkilenir; boş `kompozit()` hepsini kaldırır.
| İş | Hafif (önerilen) | Denenen aşırı |
|---|---|---|
| Parlama | `parlama=.15`, `esik=1` | 1 / 0,3: her kenar parladı |
| Vinyet | `.25–.35` | 1: köşeler siyah |
| Keskinlik | `.2` | 0,8: kenar cızırdadı |
| Gren | 0 | 0,6: kum gibi |
| Renk | `golge=(.85,1,1.2), isikli=(1.06,1,.93)`: hafif soğuk gölge | |

- Sıra: pus → renk → parlama → vinyet → keskinlik → gren.
- **Renk için Lift kullanma.** Doğrusal ışıkta küçücük mavi bile koyu resmi baştan başa laciverte boyadı. `kompozit` ASC-CDL kullanır (Power gölgede, Slope parlakta).
- **Saydam PNG'de parlama kullanma.** Alfa değişmiyor, parlayan renk alfa 0'da kalıyor; kesip yapıştırınca kenar kirlenir. Saydam çıktıyı efektsiz al.
- 5.3 adları: `scene.compositor_effects.new(ad).node_group`, `NodeGroupOutput`, Glare `inputs["Type"] = 'Bloom'`. `scene.node_tree` ve Composite düğümü yok.
- Hazır gruplarda görüntü girişinin adı her grupta aynı değil; ada değil türe (`RGBA`) bak.

## Geçişler
`gecis_kaydet(klasor, ['Normal','Mist',...])`, sonra `cek`. EEVEE'de yazıldı: Normal, Mist, AO, Diffuse Direct/Color, Glossy Direct, Emission.
- Kullanılan: Mist (pus), Emission (yalnız göz/rune parlasın: `yalniz_isiyan=True`, **denenmedi**), Normal ve AO (denetim).
- PNG geçişte AgX işlenmiş olur; sayı gerekiyorsa `exr=True` (**denenmedi**).
- Tek model sunumunda geçişleri yeniden toplamaya gerek yok.

## Dönen model
```python
st = studyo(nes, 'klasik', az=0, el=10, serit=12, silindir=True, boyut=(640,480)); eevee()
dondur(nes, st, K + '/don', kare=48); video(K + '/don/don_*.png', K + '/don.mp4', fps=16)
```
- Model döner, ışık ve kamera durur: ışık yüzeyde gezer, malzeme okunur.
- 48 kare 640×480 EEVEE **13,7 sn**, MP4 0,8 sn, 0,5 MB. Yarıda kalırsa aynı çağrı kaldığı kareden sürer; **ayar değiştiyse eski kareleri sil**.
- Uzun model tam önden incecik görünür. Sayfada ön kareyi yan kareden küçük göster.

## Sayfa: ön, yan, arka × doku, kil, tel
`gorunus(nes, 'doku'|'kil'|'tel')` + `dondur(..., kare=4)` + sonunda `aslina(nes)`. Kareleri `pano.py` ile diz.
- Kil dokudaki normal ayrıntısını da siler: gövdede kas düzleşti. Yontu denetimi için iyi, sunum için eksik.
- Tel kopyası da modelle birlikte dönmeli; `dondur` bunu yapar.

## Denenmedi
Cryptomatte, view layer/holdout, lens bozulması, saydam video, çok katmanlı EXR.
