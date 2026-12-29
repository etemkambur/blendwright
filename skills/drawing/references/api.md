# Calls you need

`from malzeme import *` brings the `cizim` and `form` functions. For figures `from karakter import *` (also brings `beden`, `bas`, `oturt`); for `vur` use `from kafa import vur`. `el_ag` lives in `beden`. Axes: x right, y up, z into the screen.

## Camera and parts

| Call | Meaning |
|---|---|
| `Kam(W,H,goz,hedef,fov=40,olcek=None,kay=(0,0))` | Perspective; give `olcek` (px per unit) for orthographic. `kay` shifts the picture in pixels, y grows downward. |
| `K.iz(P)` `K.sigdir(P,pay=.08)` `K.ufuk()` | `iz`: Nx3 → x, y, depth. `sigdir` takes a list of `Parca` and returns `K`. `ufuk`: horizon row (perspective only). |
| `don(yaw=0,pitch=0,roll=0)` | Rotation matrix in degrees, used as `P@don(...)`. Negative pitch leans the top toward -z (forward for the character); positive roll lifts the x > 0 side. |
| `Parca(V,F,N,hat=(),mat='',ad='',T=None)` | Mesh. The paint recipe is looked up by `ad`, then `mat`. `T`: texture position. |
| `p.tasi(R=None,t=(0,0,0),olcek=1.)` `p.ayna()` | Both return a new part: scale, rotate, then move; `ayna` mirrors x. |
| `p.eps` `p.sus` `p.detay` | Set on the part: own hidden-line tolerance, silhouette mute spheres, surface lines. |

## Ready forms

| Call | Meaning |
|---|---|
| `kutu(c,boy,R=None,sivri=1.,**k)` | Box: center, full size. `sivri`: top to bottom ratio. `**k` is `mat`, `ad`. |
| `torna(a,yon,profil,n=72,**k)` | Lathe from point `a` along `yon`; `profil` is `[(height, radius[,1])]`, 1 = sharp ring. |
| `silindir(a,b,r0,r1=None,n=72,**k)` `kure(c,r,n=48,**k)` | Capped cylinder between two points; sphere. |
| `tup(om,r,n=20,kapali=False,yas=1.,yuz=None,**k)` | Pipe along Nx3 spine `om`; `r` number or array; `yas` flattens; `yuz` face direction per point. |
| `levha(p2,kal,R=None,t=(0,0,0),pah=0.,pahk=0.,ara=None,**k)` | Plate of thickness `kal` from a closed 2D outline in x, y; rotate with `R`, move with `t`. |
| `blok(alt,ust,**k)` `cokgen(prof,n=4,**k)` `kaynat(p)` | 8-corner block; flat-sided lathe; weld your own mesh or its outline breaks. |

## Fusing form

| Call | Meaning |
|---|---|
| `Hacim(alt,ust,vox)` | Distance field box. Whatever falls outside the box is cut off. |
| `h.kon(a,b,ra,rb=None,k=.02,yas=1.,yon=(0,0,1),cik=False,kat=0)` | Tapered round pipe; `k` fusion, `cik` subtracts. |
| `h.elips(c,r,R=None,k=.02,cik=False)` `h.kutu(c,boy,yv=.01,R=None,k=.02,cik=False)` `h.zincir(P,r,k=.02)` | Ellipsoid (`r` radii), rounded box, chain of pipes. |
| `h.kes(p,n,k=0.)` | Removes the side of the plane that `n` points to. |
| `h.kusak(p,n,yari,kat=.035,k=.02,kes=())` | Returns a new `Hacim`: a band `kat` thick over this surface within `yari` of the plane. It takes everything the slice crosses. |
| `h.kivrim(a,b,R,yol,r=.04,g=.45,k=.05,D=None,ad='kivrim',n=14,cizgi=(.1,.9))` | Cloth fold along axis `a`-`b`; `yol` is `[(t, angle)]`, angle 0 front, 90 +x, 180 back. |
| `h.yuzey(o,d,uz=1.2,n=400,disaridan=False)` `h.alan(P)` | First surface point along `d` from `o` (`o` inside; outside needs `disaridan`); distance, negative inside. |
| `h.al(o)` `h.yumusat(sig)` `h.ag(**k)` | Hard union with another `Hacim` of the same grid; smooth; make the `Parca`. |

## Buffer, paint, line

| Call | Meaning |
|---|---|
| `sahne(P,kam,ss_=2)` | Returns a dict: `z`, `id`, `N`, `W`, `T`, `var` at `ss_` times the size. |
| `sec(B,f)` | Mask of parts by `ad`, `mat` or a function. |
| `golge(B,L,boy=2000,pay=None,yum=1.2,kapsam=None)` | Cast shadow, 1 lit. `L` points toward the light in world axes. |
| `ekranL(kam,L)` | World light → screen light (x right, y up, z toward the eye). |
| `ao(B,r=.1,ornek=48,yum=2)` | Contact darkness, 1 open; `r` in scene units. |
| `boya_sahne(B,L,tarif,g=None,a=None,yerel=None,sert=.10)` | `L` is the screen light. Parts without a recipe stay black. |
| `hatlar(B,eps=.01,enaz=8,hale=0,hale_z=.1,yum=1.5,temas=True,detay=())` | Visible lines; `detay` is `[(points, normal, name)]`. |
| `agirlik(H,B0,isik=None,kademe=None,derin=0.,isik_guc=.6,kutle=0.,uc=(.10,.16))` | Gives lines widths; `B0` heaviest line in final px, `isik` 2D screen direction. |
| `kenar_isigi(H,L2,B0,turler=('ic','siluet'),k=.35,iz=(.25,.8),tohum=0)` | Broken light strokes on edges facing the light. |

## Canvas

| Call | Meaning |
|---|---|
| `Tuval(W,H,ss=2,zemin='#ffffff')` | `t.a` is HxWx3 at `ss` size; all coordinates and widths are final pixels, y down. |
| `t.maske(*poly,yumusak=0,kes=None)` `t.bos()` | Polygon mask; empty mask. |
| `t.boya(m,renk,alfa=1.,kip='normal')` | `kip`: `carp` multiply, `perde` screen, `ekle` add, `kapla` overlay. |
| `t.vurus(p,w,renk='#16141a',alfa=1.,kes=None,**k)` `t.vurus_m(M,p,w,giris=.12,cikis=.35,titreme=0,tohum=0)` | One stroke; `w` number, array or function of 0-1. `vurus_m` draws into mask `M`. |
| `t.cizgiler(liste,renk='#16141a',alfa=1.,kes=None,kalem=0,**k)` | Draws `agirlik` output; `kalem` 0-1 pencil grain. |
| `t.yazi(xy,t,boy=22,renk='#333333',kalin=False,orta=False)` `t.son()` `t.kaydet(yol)` | Text; final PIL image; save. |
| `ressam(im,katlar=((40,.9),(18,.9),(8,.8)),yon=None,tohum=0,oynama=.03,kil=.5,maske=None,esik=.02,uzun=2.6)` | Repaints an image with brush marks; brush sizes are in buffer px. |
| `mix(a,b,m)` `rk(c)` `rampa(t,duraklar)` `gurultu(h,w,olcek,tohum=0,oktav=3,yon=(1,1))` | Blend (`m` number, HxW or (H,1) mask); color; color ramp; 0-1 noise. |
| `cikti(ad,*vars)` `denetim(im,maske=None,ad='')` `kucuk(im,yol,en=160)` | Command line arguments; value check; small-size test. |

## Figure

| Call | Meaning |
|---|---|
| `Iskelet(leg=(0,0,0),gogus=(0,0,0),bas=(0,0,0),kol=None,bacak=None,el=None,ayak=None,kay=(0,0,0),olcu=None)` | Angles are (yaw, pitch, roll). s=+1 is the character's left, screen right from the front. Face -z. |
| `i.ayak_koy(q,hedef,on=(0,0,-1),yon=None,egim=0)` `i.el_koy(q,hedef,on=(0,0,1),el=None)` `i.taban()` | Place ankle or wrist (`q` is s); `on` is where knee or elbow points; `taban` puts the soles on y=0. |
| `i.P(v)` `i.C(v)` `i.F(v)` `i.uz(a,b,R,t,dis=0,on=0)` | Hip, chest, head local → world; point along a limb. |
| `govde(h,i,kat=0,k=.16,kas=1.)` `boyun(h,i,kat=0)` | Add torso and neck masses to a `Hacim`. |
| `bacak(h,i,s,kat=0,alt=1.,k=.12)` `kol(h,i,s,kat=0,alt=True,k=.10,ust=True)` `ayak(h,i,s,kat=0,ayakkabi=False)` | Limbs; `kat` is clothing offset. |
| `pantolon(i,vox,kat=.08,ust=.16,k=.12)` | Returns one `Hacim` with pelvis and both legs. |
| `el_ag(i,s,vox=.018,ad='ten',**k)` | Hand part with its lines; `**k`: `kivrim`, `ac`, `basparmak`. |
| `bas(vox=.011,sakal=True,sac=True,bakis=(0,0),cene=1.,burun=1.,kas=0.,kadin=False,vk=None,goz=1.,kac=0.)` | Returns parts, lines, skin `Hacim` in head space: chin y=0, top y=1, face -z. |
| `oturt(P,D,R,t,olcek=1.)` `bekleyen(D)` | Put the head on the skeleton; turn `kivrim` records into lines. |
| `vur(h,xy,yon=(0,0,1),bas=-1.2,n=160,pay=.004,eksen=None)` | Drops an (x, y) curve from the front onto the surface → points, normals; `eksen='x'` takes (z, y) from +x. |
| `kalin(k=1.,**ek)` | Face line levels scaled by `k`, extra levels by name. |
