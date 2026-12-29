"""cizim.py: kodla 2B çizim, düz yüzey tarafı.
Tuval (katman, maske, kip), egri, vurus (kalınlığı değişen çizgi), sisir (2B şekle hacim normali),
renk rampaları, gürültü, ressam (fırça izi), denetim (değer, doygunluk, küçük boy).
Birimler piksel; renk 0-1 sRGB ya da '#rrggbb'. Kalınlıklar SON görüntü pikselidir, ss ile kendisi çarpar.
"""
def _yazi_tipi(boy, kalin=False):
    from PIL import ImageFont
    for f in (('segoeuib.ttf', 'arialbd.ttf', 'Arial Bold.ttf', 'DejaVuSans-Bold.ttf') if kalin else ('segoeui.ttf', 'arial.ttf', 'Arial.ttf', 'DejaVuSans.ttf')):
        try: return ImageFont.truetype(f, boy)
        except OSError: pass
    return ImageFont.load_default(boy)
import os
import tempfile; os.environ.setdefault('NUMBA_CACHE_DIR',os.path.join(tempfile.gettempdir(),'blendwright_cizim_onbellek')); os.environ.setdefault('NUMBA_NUM_THREADS','4'); os.environ.setdefault('OMP_NUM_THREADS','4')
import numpy as np, colorsys
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
from numba import njit

# ---------- renk ----------
def rk(c):
    if isinstance(c,str) and len(c)==4: c='#'+''.join(q*2 for q in c[1:])
    if isinstance(c,str): return np.array([int(c[i:i+2],16) for i in (1,3,5)],np.float32)/255
    if np.isscalar(c): return np.full(3,c,np.float32)
    return np.asarray(c,np.float32)
def hsv(h,s,v): return np.array(colorsys.hsv_to_rgb((h%360)/360,s/100,v/100),np.float32)
def lin(c): return np.where(c<=.04045,c/12.92,((np.maximum(c,0)+.055)/1.055)**2.4)
def srgb(c): c=np.clip(c,0,1); return np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
def degerL(im):
    """Algısal açıklık L* 0-100."""
    y=lin(np.asarray(im,float))@[.2126,.7152,.0722]; return np.where(y>.008856,116*np.cbrt(y)-16,903.3*y)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def mix(a,b,m):
    """m: tek sayı, HxW maske ya da son ekseni 1 olan dizi."""
    m=np.asarray(m)
    if m.ndim>=2 and (m.shape[-1]!=1 or (m.ndim==2 and max(np.ndim(a),np.ndim(b))>=3)): m=m[...,None]   # (H,1) sütun maskesi yalnız HxWx3 görüntüde genişler; Nx3 üstünde Nx1 olduğu gibi
    return a*(1-m)+b*m
def rampa(t,duraklar):
    """duraklar: [(t,(H,S,V)) ya da (t,'#hex')...]. Ara değer doğrusal ışıkta."""
    x=[d[0] for d in duraklar]; c=[lin(rk(d[1]) if isinstance(d[1],str) else hsv(*d[1])) for d in duraklar]
    return srgb(np.stack([np.interp(t,x,[q[k] for q in c]) for k in range(3)],-1)).astype(np.float32)

# ---------- eğri ----------
def egri(pts,kapali=False,adim=2.0):
    """Merkezcil Catmull-Rom. Köşe için noktayı (x,y,1) yaz: orada keskin döner. adim: örnek aralığı (px)."""
    P=np.array([p[:2] for p in pts],float); K=[len(p)>2 and bool(p[2]) for p in pts]; n=len(P)
    son=n if kapali else n-1; out=[]
    for i in range(son):
        p1,p2=P[i],P[(i+1)%n]
        p0=P[i-1] if (kapali or i>0) and not K[i] else 2*p1-p2
        p3=P[(i+2)%n] if (kapali or i+2<n) and not K[(i+1)%n] else 2*p2-p1
        d=[max(np.hypot(*(b-a))**.5,1e-4) for a,b in ((p0,p1),(p1,p2),(p2,p3))]
        m1=(p2-p1)+d[1]*((p1-p0)/d[0]-(p2-p0)/(d[0]+d[1])); m2=(p2-p1)+d[1]*((p3-p2)/d[2]-(p3-p1)/(d[1]+d[2]))
        L=np.hypot(*(p2-p1)); m=max(4,int(L/adim)); t=np.arange(m)[:,None]/m
        out.append((2*t**3-3*t**2+1)*p1+(t**3-2*t**2+t)*m1+(-2*t**3+3*t**2)*p2+(t**3-t**2)*m2)
    if not kapali: out.append(P[-1:])
    return np.concatenate(out)
def yeniden(p,adim=2.0,ek=None):
    """Eşit aralıkla yeniden örnekle. ek: nokta başına değerler, birlikte örneklenir."""
    p=np.asarray(p,float); s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
    if s[-1]<1e-6: return (p[:1],None if ek is None else np.asarray(ek)[:1])
    q=np.linspace(0,s[-1],max(2,int(s[-1]/adim)+1)); r=np.stack([np.interp(q,s,p[:,k]) for k in (0,1)],-1)
    return r,(None if ek is None else np.interp(q,s,ek))
def incelt(s,giris=.12,cikis=.35,us=.8):
    return np.minimum(np.clip(s/max(giris,1e-6),0,1)**us,np.clip((1-s)/max(cikis,1e-6),0,1)**us)
def yay(p0,p1,ok,n=60):
    """İki nokta arası yay; ok = sehim/boy."""
    p0,p1=np.array(p0,float),np.array(p1,float); d=p1-p0; t=np.linspace(0,1,n)
    return p0+np.outer(t,d)+np.outer(np.sin(np.pi*t)*ok,[-d[1],d[0]])

@njit(cache=True)
def _vurus(M,p,r):
    H,W=M.shape
    for i in range(len(p)-1):
        ax,ay,bx,by=p[i,0],p[i,1],p[i+1,0],p[i+1,1]; R=max(r[i],r[i+1])+1.5
        x0=max(0,int(min(ax,bx)-R)); x1=min(W-1,int(max(ax,bx)+R)+1); y0=max(0,int(min(ay,by)-R)); y1=min(H-1,int(max(ay,by)+R)+1)
        dx,dy=bx-ax,by-ay; L=dx*dx+dy*dy+1e-9
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                t=((x-ax)*dx+(y-ay)*dy)/L; t=0. if t<0 else (1. if t>1 else t)
                q=r[i]+(r[i+1]-r[i])*t; d=((x-ax-t*dx)**2+(y-ay-t*dy)**2)**.5
                c=q-d+.5; c=0. if c<0 else (1. if c>1 else c)
                if q<.5: c*=q*2
                if c>M[y,x]: M[y,x]=c

# ---------- gürültü ----------
def gurultu(h,w,olcek,tohum=0,oktav=3,yon=(1,1)):
    """0-1 yumuşak gürültü. olcek: leke boyu (px). yon=(5,1): x yönünde 5 kat uzun iz."""
    r=np.random.default_rng(tohum); out=np.zeros((h,w),np.float32); g=1.; top=0
    for o in range(oktav):
        sx,sy=max(olcek*yon[0]/2**o,1.),max(olcek*yon[1]/2**o,1.)
        a=r.random((int(h/sy)+4,int(w/sx)+4)).astype(np.float32)
        yy=np.arange(h)/sy+1+r.random(); xx=np.arange(w)/sx+1+r.random()
        out+=g*_ornek(a,yy,xx); top+=g; g*=.5
    out/=top; return np.clip((out-.5)*1.6+.5,0,1)
def _ornek(a,yy,xx):
    iy=np.clip(yy.astype(int),0,a.shape[0]-2); ix=np.clip(xx.astype(int),0,a.shape[1]-2)
    fy=ss(0,1,yy-iy)[:,None].astype(np.float32); fx=ss(0,1,xx-ix)[None].astype(np.float32)
    A=a[np.ix_(iy,ix)]*(1-fx)+a[np.ix_(iy,ix+1)]*fx; B=a[np.ix_(iy+1,ix)]*(1-fx)+a[np.ix_(iy+1,ix+1)]*fx
    return A*(1-fy)+B*fy

# ---------- tuval ----------
class Tuval:
    def __init__(s,W,H,ss=2,zemin='#ffffff'):
        s.W,s.H,s.ss=W,H,ss; s.a=np.empty((H*ss,W*ss,3),np.float32); s.a[:]=rk(zemin)
    # maske: son piksel koordinatlı çokgen(ler) -> tuval boyunda 0-1
    def maske(s,*poly,yumusak=0,kes=None):
        k=2; im=Image.new('L',(s.W*s.ss*k,s.H*s.ss*k),0); d=ImageDraw.Draw(im)
        for p in poly: d.polygon([tuple(q) for q in np.asarray(p,float)*s.ss*k],fill=255)
        m=np.asarray(im.reduce(k),np.float32)/255
        if yumusak: m=ndi.gaussian_filter(m,yumusak*s.ss)
        return m if kes is None else m*kes
    def bos(s): return np.zeros(s.a.shape[:2],np.float32)
    def boya(s,m,renk,alfa=1.,kip='normal'):
        c=rk(renk) if not (isinstance(renk,np.ndarray) and renk.ndim==3) else renk
        a=s.a
        if kip=='carp': y=a*c
        elif kip=='perde': y=1-(1-a)*(1-c)
        elif kip=='ekle': y=np.minimum(a+c,1)
        elif kip=='kapla': y=np.where(a<.5,2*a*c,1-2*(1-a)*(1-c))
        else: y=c
        s.a=(a+(y-a)*(np.asarray(m)[...,None]*alfa)).astype(np.float32)
    def vurus_m(s,M,p,w,giris=.12,cikis=.35,titreme=0,tohum=0):
        """Vuruşu M maskesine işler. w: sayı (uçları incelir), dizi (nokta başına) ya da f(s)."""
        p=np.asarray(p,float); n=len(p)
        dizi=None if (np.isscalar(w) or callable(w)) else np.asarray(w,float)
        q,e=yeniden(p,1.5,dizi)
        if len(q)<2: return
        t=np.linspace(0,1,len(q))
        kal=e if dizi is not None else (w(t) if callable(w) else np.full(len(q),float(w)))
        if giris or cikis: kal=kal*incelt(t,giris,cikis)
        if titreme:
            r=np.random.default_rng(tohum); g=np.gradient(q,axis=0); g/=np.hypot(*g.T)[:,None]+1e-9
            q=q+np.c_[-g[:,1],g[:,0]]*(titreme*np.sin(2*np.pi*(t*r.uniform(.6,1.2)+r.random())))[:,None]
        _vurus(M,(q*s.ss).astype(np.float64),(kal*s.ss/2).astype(np.float64))
    def vurus(s,p,w,renk='#16141a',alfa=1.,kes=None,**k):
        M=s.bos(); s.vurus_m(M,p,w,**k)
        if kes is not None: M=M*kes
        s.boya(M,renk,alfa)
    def cizgiler(s,liste,renk='#16141a',alfa=1.,kes=None,kalem=0,**k):
        """liste: [(noktalar, kalınlık)] hepsi tek maskede; üst üste binen yer koyulaşmaz. kalem: 0-1 kurşun dokusu."""
        M=s.bos()
        for i,q in enumerate(liste): s.vurus_m(M,q[0],q[1],**{**k,**(q[2] if len(q)>2 else {}),'tohum':i})
        if kalem: M=M*(1-kalem*ss(.35,.75,gurultu(*M.shape,3*s.ss,7,2)))
        if kes is not None: M=M*kes
        s.boya(M,renk,alfa)
    def yazi(s,xy,t,boy=22,renk='#333333',kalin=False,orta=False):
        im=Image.new('L',(s.W,s.H),0); d=ImageDraw.Draw(im)
        f=_yazi_tipi(boy,kalin)
        x,y=xy; x=x-d.textlength(t,font=f)/2 if orta else x; d.text((x,y),t,255,font=f)
        s.boya(np.asarray(im.resize((s.W*s.ss,s.H*s.ss),Image.BICUBIC),np.float32)/255,renk)
    def yapistir(s,im,xy):
        x,y=[int(v*s.ss) for v in xy]; h,w=im.shape[:2]; s.a[y:y+h,x:x+w]=im[:s.a.shape[0]-y,:s.a.shape[1]-x]
    def son(s):
        im=Image.fromarray((np.clip(s.a,0,1)*255+.5).astype(np.uint8)); return im.resize((s.W,s.H),Image.LANCZOS) if s.ss>1 else im
    def kaydet(s,yol): im=s.son(); im.save(yol); return im

def pencere(t,K,x0,y0,w,h,s):
    """Büyük sayfada bellek için: t'nin (ss=1) yalnız w x h penceresini ss=s ile açar -> (küçük Tuval, kaydırılmış kamera). Çizdikten sonra yapistir."""
    import copy; x0,y0,w,h=map(int,(x0,y0,w,h)); q=Tuval(w,h,s); im=Image.fromarray(np.uint8(np.clip(t.a[y0:y0+h,x0:x0+w],0,1)*255+.5)).resize((w*s,h*s),Image.BICUBIC); q.a=np.asarray(im,np.float32)/255
    k=copy.copy(K); k.W,k.H=w,h; k.kay=(K.W/2+K.kay[0]-x0-w/2,K.H/2+K.kay[1]-y0-h/2); return q,k
def yapistir(t,q,x0,y0): x0,y0=int(x0),int(y0); t.a[y0:y0+q.H,x0:x0+q.W]=np.asarray(q.son(),np.float32)/255
def cikti(ad,*vars):
    """Komut satırı: [çıktı] [sayı...]. Çıktı klasörse içine <ad> yazılır, uzantı yoksa .png eklenir, verilmezse bulunulan klasöre yazılır. Eksik sayı yerine varsayılan."""
    import sys; a=sys.argv[1:]; y=a[0] if a else ad; getattr(sys.stdout,'reconfigure',lambda **k:0)(encoding='utf-8')
    if y!='-':
        if os.path.isdir(y) or y[-1] in '/\\': y=os.path.join(y,ad)
        elif not os.path.splitext(y)[1]: y+='.png'
        os.makedirs(os.path.dirname(os.path.abspath(y)),exist_ok=True)
    try: q=[type(v)(a[k+1]) if len(a)>k+1 else v for k,v in enumerate(vars)]
    except ValueError: sys.exit('Sayı bekleniyordu: '+' '.join(a[1:]))
    return (y,*q) if vars else y

# ---------- 2B şekle hacim ----------
def sisir(m,kat=1.0,n=220):
    """Maskeyi balon gibi şişirir (Poisson: daire -> tam yarım küre). Dönen: normal HxWx3 (x sağ, y yukarı, z göze), yükseklik."""
    from scipy.sparse import coo_matrix; from scipy.sparse.linalg import spsolve
    ys,xs=np.where(m>.5); H,W=m.shape; N=np.zeros((H,W,3),np.float32); N[...,2]=1
    if len(ys)<9: return N,np.zeros((H,W),np.float32)
    y0,y1,x0,x1=max(ys.min()-3,0),min(ys.max()+4,H),max(xs.min()-3,0),min(xs.max()+4,W); c=m[y0:y1,x0:x1]
    o=max(c.shape)/n; hh,ww=max(int(c.shape[0]/o),4),max(int(c.shape[1]/o),4)
    k=np.pad(np.asarray(Image.fromarray(np.asarray(c,np.float32)).resize((ww,hh),Image.BOX))>.5,1)
    ix=-np.ones(k.shape,int); ix[k]=np.arange(k.sum()); yy,xx=np.where(k); q=ix[yy,xx]; I,J,D=[q],[q],[np.full(len(q),4.)]
    for dy,dx in ((0,1),(1,0),(0,-1),(-1,0)):
        j=ix[yy+dy,xx+dx]; v=j>=0; I.append(q[v]); J.append(j[v]); D.append(np.full(v.sum(),-1.))
    u=np.zeros(k.shape); u[k]=spsolve(coo_matrix((np.concatenate(D),(np.concatenate(I),np.concatenate(J)))).tocsc(),np.full(len(q),4.))
    u=np.asarray(Image.fromarray(u[1:-1,1:-1].astype(np.float32)).resize((c.shape[1],c.shape[0]),Image.BICUBIC))*o*o
    u=ndi.gaussian_filter(np.maximum(u,0),o*.8); h=np.sqrt(u+1e-3)*kat
    gy,gx=np.gradient(u); b=2*h/kat; nx,ny=-gx*kat/np.maximum(b,1e-3),gy*kat/np.maximum(b,1e-3)
    L=np.sqrt(nx*nx+ny*ny+1); N[y0:y1,x0:x1]=np.stack([nx/L,ny/L,1/L],-1); hy=np.zeros((H,W),np.float32); hy[y0:y1,x0:x1]=h
    return N,hy

# ---------- ışık ----------
def birim(v): v=np.asarray(v,np.float32); return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def isikT(N,L,golge=1.,sert=.10,golge_tavan=.38):
    """Işık/gölge ailesi ayrık t: gölge 0-.38, boşluk, ışık .62-1. golge: 1 aydınlık, 0 düşen gölge."""
    d=N@birim(L); m=ss(-.02,sert,d)*golge
    isik=.62+.38*np.clip(d/.9,0,1); gol=golge_tavan*(.45+.55*np.clip(-N[...,1]*.55+.35*N[...,1].clip(0)+.25,0,1))
    return gol*(1-m)+isik*m
def parlama(N,L,yum=.05,boy=(.17,.24),bak=(0,0,1)):
    """Pencere biçimli parlama; yum büyüdükçe dağılır."""
    L=birim(L); b=birim(bak); R=2*(N@b)[...,None]*N-b; u=birim(np.cross(L,[0,1,.01])); v=np.cross(u,L)
    kt=lambda q,s:1-ss(s-yum,s+yum,np.abs(q)); return kt(R@u,boy[0])*kt(R@v,boy[1])*(R@L>0)
def metal_cevre(r,puruz=0.,gok=(216,22,70),yer=(30,22,48)):
    """Metal: çevreyi yansıtır. r: yansımanın yukarı bileşeni -1..1. puruz 0 cilalı, .3 aşınmış."""
    hg,sg,vg=gok; hy,sy,vy=yer
    d=[(-1,(hy,sy,vy*.8)),(-.55,(hy,sy,vy*1.15)),(-.12,(hy,sy*.7,vy*1.2)),(-.09,(hg,20,8)),(.12,(hg,25,10)),(.30,(hg,sg+6,vg*.68)),(.55,(hg,sg*.7,vg)),(.8,(hg,sg*.4,min(100,vg*1.3))),(1,(hg,sg,vg*.75))]
    if puruz<=0: return rampa(r,d)
    top=0
    for k in np.linspace(-1,1,11): top=top+lin(rampa(np.clip(r+k*puruz,-1,1),d))
    return srgb(top/11).astype(np.float32)

# ---------- ressam: görüntüyü fırça vuruşlarıyla yeniden boya ----------
@njit(cache=True)
def _firca(A,B,Mk,x,y,yn,boy,en,renk,alf,kil,ks):
    H,W,_=A.shape
    for i in range(len(x)):
        c,s=np.cos(yn[i]),np.sin(yn[i]); R=int(max(boy[i],en[i]))+2; sk=(i*37)%ks.shape[0]
        for yy in range(max(0,int(y[i])-R),min(H,int(y[i])+R+1)):
            for xx in range(max(0,int(x[i])-R),min(W,int(x[i])+R+1)):
                dx,dy=xx-x[i],yy-y[i]; u=(dx*c+dy*s)/boy[i]; v=(-dx*s+dy*c)/en[i]
                if abs(u)>=1 or abs(v)>=1: continue
                k=ks[sk,int((v+1)*.5*(ks.shape[1]-1))]
                uc=1-max(0.,(abs(u)-.55-.35*k)/.12)
                kn=1-max(0.,(abs(v)-.8)/.2)
                a=alf*max(0.,min(1.,uc))*kn*(1-kil+kil*k)
                if a<=0: continue
                for q in range(3): B[yy,xx,q]+= (renk[i,q]-B[yy,xx,q])*a
def ressam(im,katlar=((40,.9),(18,.9),(8,.8)),yon=None,tohum=0,oynama=.03,kil=.5,maske=None,esik=.02,uzun=2.6):
    """im HxWx3. katlar: [(fırça boyu px, örtme)], büyükten küçüğe. Küçük fırça yalnız fark kalan yere iner.
    yon: fırça açısı (radyan) haritası; None = şekil boyunca (eğime dik)."""
    r=np.random.default_rng(tohum); H,W=im.shape[:2]; im=np.asarray(im,np.float32); out=ndi.gaussian_filter(im,(katlar[0][0]*.7,)*2+(0,)).astype(np.float32)
    kn=r.random((64,24)).astype(np.float32)
    for boy,ort in katlar:
        ref=ndi.gaussian_filter(im,(boy*.22,)*2+(0,)); g=ref.mean(-1); gg=ndi.gaussian_filter(g,boy*.5); gy,gx=np.gradient(gg)
        Jx=ndi.gaussian_filter(gx*gx-gy*gy,boy); Jy=ndi.gaussian_filter(2*gx*gy,boy); an=.5*np.arctan2(Jy,Jx)+np.pi/2
        ad=boy*.55; yy,xx=np.mgrid[ad/2:H:ad,ad/2:W:ad]; x=(xx+r.uniform(-.5,.5,xx.shape)*ad).ravel().clip(0,W-1); y=(yy+r.uniform(-.5,.5,yy.shape)*ad).ravel().clip(0,H-1)
        i,j=y.astype(int),x.astype(int); fark=np.abs(ndi.uniform_filter(np.abs(ref-out).mean(-1),max(3,int(boy*.6))))[i,j]
        sec=np.ones(len(x),bool) if boy==katlar[0][0] else fark>esik
        if maske is not None: sec&=maske[i,j]>.3
        x,y,i,j=x[sec],y[sec],i[sec],j[sec]; q=r.permutation(len(x)); x,y,i,j=x[q],y[q],i[q],j[q]
        a=(an if yon is None else yon)[i,j]+r.normal(0,.18,len(x))
        c=ref[i,j]*(1+r.normal(0,oynama,(len(x),1)))+r.normal(0,oynama*.3,(len(x),3))
        _firca(out,out,out[...,0],x,y,a,boy*uzun/2*r.uniform(.7,1.25,len(x)),boy*.5*r.uniform(.7,1.2,len(x)),c.astype(np.float32),ort,kil,kn)
    return np.clip(out,0,1)

# ---------- denetim ----------
def denetim(im,maske=None,ad=''):
    """Değer dağılımı, doygunluk, en açık/koyu. Sayı iyi diye resim iyi değildir: yine de aç, bak."""
    a=np.asarray(im,np.float32)/(255 if np.asarray(im).dtype==np.uint8 else 1); a=a[...,:3].reshape(-1,3) if maske is None else a[...,:3][maske>.5]
    L=degerL(a); mx,mn=a.max(-1),a.min(-1); S=np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)*100
    print(f"{ad} L p5/25/50/75/95:",*np.percentile(L,[5,25,50,75,95]).round().astype(int),f"| S ortanca {np.median(S):.0f}, S>70 alan %{(S>70).mean()*100:.0f}")
def kucuk(im,yol,en=160):
    """Küçük boy + gri + iki değer sınaması yan yana."""
    im=im.convert('RGB'); k=im.resize((en,int(im.height*en/im.width)),Image.LANCZOS); g=Image.fromarray(np.uint8(np.clip(degerL(np.asarray(k)/255.)*2.55,0,255))).convert('RGB')
    b=g.point(lambda v:255 if v>127 else 0); t=Image.new('RGB',(en*3+20,k.height),'white')
    for i,q in enumerate((k,g,b)): t.paste(q,(i*(en+10),0))
    t.resize((t.width*2,t.height*2),Image.NEAREST).save(yol)
def tablo(dosyalar,yol,sutun=2,en=900,yazi=None,zemin='#e9e6e0'):
    """Görselleri tek tabloda topla."""
    ims=[Image.open(d).convert('RGB') if isinstance(d,str) else d for d in dosyalar]; ims=[i.resize((en,int(i.height*en/i.width)),Image.LANCZOS) for i in ims]
    f=_yazi_tipi(max(18,en//32)); by=f.size+16; sat=[ims[i:i+sutun] for i in range(0,len(ims),sutun)]
    H=sum(max(i.height for i in s)+by+10 for s in sat)+10; t=Image.new('RGB',(sutun*(en+10)+10,H),zemin); d=ImageDraw.Draw(t); y=10; n=0
    for s in sat:
        for j,i in enumerate(s): t.paste(i,(10+j*(en+10),y+by)); d.text((14+j*(en+10),y+4),(yazi or ['']*99)[n],'#222',font=f); n+=1
        y+=max(i.height for i in s)+by+10
    t.save(yol)
