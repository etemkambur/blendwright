# Sık kullanılan çağrılar

`from malzeme import *` `cizim` ve `form` işlevlerini getirir. Figür için `from karakter import *` (`beden`, `bas`, `oturt` da gelir); `vur` için `from kafa import vur`. `el_ag` işlevi `beden` içindedir. Eksen: x sağ, y yukarı, z ekranın içine.

## Kamera ve parçalar

| Çağrı | Anlamı |
|---|---|
| `Kam(W,H,goz,hedef,fov=40,olcek=None,kay=(0,0))` | Perspektif; ortografik için `olcek` (birim başına px) ver. `kay` resmi piksel olarak kaydırır, y aşağı büyür. |
| `K.iz(P)` `K.sigdir(P,pay=.08)` `K.ufuk()` | `iz`: Nx3 → x, y, derinlik. `sigdir` `Parca` listesi alır, `K` döndürür. `ufuk`: ufuk satırı (yalnız perspektif). |
| `don(yaw=0,pitch=0,roll=0)` | Derece cinsinden dönme matrisi, `P@don(...)` diye kullanılır. Eksi pitch tepeyi -z'ye yatırır (karakter için öne); artı roll x > 0 yanını kaldırır. |
| `Parca(V,F,N,hat=(),mat='',ad='',T=None)` | Ağ. Boya tarifi önce `ad`, sonra `mat` ile aranır. `T`: doku konumu. |
| `p.tasi(R=None,t=(0,0,0),olcek=1.)` `p.ayna()` | İkisi de yeni parça döndürür: ölçekle, döndür, sonra taşı; `ayna` x'i aynalar. |
| `p.eps` `p.sus` `p.detay` | Parçaya atanır: kendi gizlilik payı, siluet susturma küreleri, yüzey çizgileri. |

## Hazır formlar

| Çağrı | Anlamı |
|---|---|
| `kutu(c,boy,R=None,sivri=1.,**k)` | Kutu: merkez, tam boy. `sivri`: üstün alta oranı. `**k`: `mat`, `ad`. |
| `torna(a,yon,profil,n=72,**k)` | `a` noktasından `yon` boyunca torna; `profil` `[(height, radius[,1])]`: boy, yarıçap, 1 = keskin halka. |
| `silindir(a,b,r0,r1=None,n=72,**k)` `kure(c,r,n=48,**k)` | İki nokta arası kapaklı silindir; küre. |
| `tup(om,r,n=20,kapali=False,yas=1.,yuz=None,**k)` | Nx3 omurga `om` boyunca boru; `r` sayı ya da dizi; `yas` basıklık; `yuz` nokta başına yüz yönü. |
| `levha(p2,kal,R=None,t=(0,0,0),pah=0.,pahk=0.,ara=None,**k)` | x, y'deki kapalı 2B çerçeveden `kal` kalınlığında levha; `R` ile döndür, `t` ile taşı. |
| `blok(alt,ust,**k)` `cokgen(prof,n=4,**k)` `kaynat(p)` | 8 köşeli blok; düz yüzlü torna; kendi ağını kaynat, yoksa dış çizgi kopar. |

## Kaynaşan form

| Çağrı | Anlamı |
|---|---|
| `Hacim(alt,ust,vox)` | Uzaklık alanı kutusu. Kutunun dışında kalan kesilir. |
| `h.kon(a,b,ra,rb=None,k=.02,yas=1.,yon=(0,0,1),cik=False,kat=0)` | İncelen yuvarlak boru; `k` kaynaşma, `cik` çıkarır. |
| `h.elips(c,r,R=None,k=.02,cik=False)` `h.kutu(c,boy,yv=.01,R=None,k=.02,cik=False)` `h.zincir(P,r,k=.02)` | Elipsoit (`r` yarıçaplar), köşesi yuvarlak kutu, boru zinciri. |
| `h.kes(p,n,k=0.)` | Düzlemin `n` tarafını atar. |
| `h.kusak(p,n,yari,kat=.035,k=.02,kes=())` | Yeni `Hacim` döndürür: düzleme `yari` uzaklığında, yüzeyin üstünde `kat` kalınlığında bant. Dilimin kestiği her şeyi alır. |
| `h.kivrim(a,b,R,yol,r=.04,g=.45,k=.05,D=None,ad='kivrim',n=14,cizgi=(.1,.9))` | `a`-`b` ekseni boyunca kumaş kıvrımı; `yol` `[(t, angle)]`, açı 0 ön, 90 +x, 180 arka. |
| `h.yuzey(o,d,uz=1.2,n=400,disaridan=False)` `h.alan(P)` | `o` noktasından `d` yönünde ilk yüzey noktası (`o` içeride; dışarıdan `disaridan`); uzaklık, içeride eksi. |
| `h.al(o)` `h.yumusat(sig)` `h.ag(**k)` | Aynı ızgaralı başka `Hacim` ile sert birleşim; yumuşat; `Parca` üret. |

## Tampon, boya, çizgi

| Çağrı | Anlamı |
|---|---|
| `sahne(P,kam,ss_=2)` | Sözlük döndürür: `z`, `id`, `N`, `W`, `T`, `var`; boyut `ss_` katıdır. |
| `sec(B,f)` | `ad`, `mat` ya da işlevle parça maskesi. |
| `golge(B,L,boy=2000,pay=None,yum=1.2,kapsam=None)` | Düşen gölge, 1 aydınlık. `L` dünya ekseninde ışığa giden yön. |
| `ekranL(kam,L)` | Dünya ışığı → ekran ışığı (x sağ, y yukarı, z göze). |
| `ao(B,r=.1,ornek=48,yum=2)` | Temas koyuluğu, 1 açık; `r` sahne birimi. |
| `boya_sahne(B,L,tarif,g=None,a=None,yerel=None,sert=.10)` | `L` ekran ışığıdır. Tarifi olmayan parça siyah kalır. |
| `hatlar(B,eps=.01,enaz=8,hale=0,hale_z=.1,yum=1.5,temas=True,detay=())` | Görünen çizgiler; `detay` `[(points, normal, name)]`. |
| `agirlik(H,B0,isik=None,kademe=None,derin=0.,isik_guc=.6,kutle=0.,uc=(.10,.16))` | Çizgilere kalınlık verir; `B0` en ağır çizgi (son px), `isik` 2B ekran yönü. |
| `kenar_isigi(H,L2,B0,turler=('ic','siluet'),k=.35,iz=(.25,.8),tohum=0)` | Işığa bakan kenarlarda kesintili açık çizgi. |

## Tuval

| Çağrı | Anlamı |
|---|---|
| `Tuval(W,H,ss=2,zemin='#ffffff')` | `t.a` `ss` boyunda HxWx3; tüm koordinat ve kalınlıklar son piksel, y aşağı. |
| `t.maske(*poly,yumusak=0,kes=None)` `t.bos()` | Çokgen maskesi; boş maske. |
| `t.boya(m,renk,alfa=1.,kip='normal')` | `kip`: `carp` çarpma, `perde` ekran, `ekle` toplama, `kapla` bindirme. |
| `t.vurus(p,w,renk='#16141a',alfa=1.,kes=None,**k)` `t.vurus_m(M,p,w,giris=.12,cikis=.35,titreme=0,tohum=0)` | Tek vuruş; `w` sayı, dizi ya da 0-1 işlevi. `vurus_m` `M` maskesine çizer. |
| `t.cizgiler(liste,renk='#16141a',alfa=1.,kes=None,kalem=0,**k)` | `agirlik` çıktısını çizer; `kalem` 0-1 kurşun dokusu. |
| `t.yazi(xy,t,boy=22,renk='#333333',kalin=False,orta=False)` `t.son()` `t.kaydet(yol)` | Yazı; son PIL görüntüsü; kaydet. |
| `ressam(im,katlar=((40,.9),(18,.9),(8,.8)),yon=None,tohum=0,oynama=.03,kil=.5,maske=None,esik=.02,uzun=2.6)` | Görüntüyü fırça izleriyle yeniden boyar; fırça boyu tampon pikselidir. |
| `mix(a,b,m)` `rk(c)` `rampa(t,duraklar)` `gurultu(h,w,olcek,tohum=0,oktav=3,yon=(1,1))` | Karışım (`m` sayı, HxW ya da (H,1) maske); renk; renk rampası; 0-1 gürültü. |
| `cikti(ad,*vars)` `denetim(im,maske=None,ad='')` `kucuk(im,yol,en=160)` | Komut satırı; değer denetimi; küçük boy sınaması. |

## Figür

| Çağrı | Anlamı |
|---|---|
| `Iskelet(leg=(0,0,0),gogus=(0,0,0),bas=(0,0,0),kol=None,bacak=None,el=None,ayak=None,kay=(0,0,0),olcu=None)` | Açılar (yaw, pitch, roll). s=+1 karakterin solu, önden ekranın sağı. Yüz -z. |
| `i.ayak_koy(q,hedef,on=(0,0,-1),yon=None,egim=0)` `i.el_koy(q,hedef,on=(0,0,1),el=None)` `i.taban()` | Bileği yerleştir (`q` = s); `on` dizin ya da dirseğin baktığı yön; `taban` tabanı y=0 yapar. |
| `i.P(v)` `i.C(v)` `i.F(v)` `i.uz(a,b,R,t,dis=0,on=0)` | Kalça, göğüs, baş yereli → dünya; uzuv boyunca nokta. |
| `govde(h,i,kat=0,k=.16,kas=1.)` `boyun(h,i,kat=0)` | `Hacim` içine gövde ve boyun kütlelerini ekler. |
| `bacak(h,i,s,kat=0,alt=1.,k=.12)` `kol(h,i,s,kat=0,alt=True,k=.10,ust=True)` `ayak(h,i,s,kat=0,ayakkabi=False)` | Uzuvlar; `kat` giysi payı. |
| `pantolon(i,vox,kat=.08,ust=.16,k=.12)` | Kalça ve iki bacağı tek `Hacim` olarak döndürür. |
| `el_ag(i,s,vox=.018,ad='ten',**k)` | Çizgileriyle el parçası; `**k`: `kivrim`, `ac`, `basparmak`. |
| `bas(vox=.011,sakal=True,sac=True,bakis=(0,0),cene=1.,burun=1.,kas=0.,kadin=False,vk=None,goz=1.,kac=0.)` | Baş yerelinde parça, çizgi, ten `Hacim` döndürür: çene y=0, tepe y=1, yüz -z. |
| `oturt(P,D,R,t,olcek=1.)` `bekleyen(D)` | Başı iskelete oturtur; `kivrim` kayıtlarını çizgiye çevirir. |
| `vur(h,xy,yon=(0,0,1),bas=-1.2,n=160,pay=.004,eksen=None)` | (x, y) eğrisini önden yüzeye düşürür → nokta, normal; `eksen='x'` +x yanından (z, y) alır. |
| `kalin(k=1.,**ek)` | Yüz çizgi kademelerini `k` ile ölçekler, ada göre ek kademe. |
