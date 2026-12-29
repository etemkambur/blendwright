"""form.py: kodla 2B çizim, form tarafı.
Kam (perspektif / orto), hazır formlar (kutu, silindir, kure, torna, tup, levha), Hacim (kaynaşan organik form),
sahne() -> derinlik/kimlik/normal tamponu, hatlar() -> gizlisi atılmış VEKTÖR çizgi listesi, golge(), ao().
Eksen: x sağ, y yukarı, z ileri (ekranın içine). Karakter -z'ye bakar. Birim serbest.
"""
import os
import tempfile; os.environ.setdefault('NUMBA_CACHE_DIR',os.path.join(tempfile.gettempdir(),'blendwright_cizim_onbellek')); os.environ.setdefault('NUMBA_NUM_THREADS','4'); os.environ.setdefault('OMP_NUM_THREADS','4')
import numpy as np, math
from scipy import ndimage as ndi
from numba import njit
from cizim import ss, birim, yeniden

def don(yaw=0,pitch=0,roll=0):
    """Dönme matrisi (derece). Satır vektörü: P@don(...). yaw: y ekseni."""
    a,b,c=np.radians([yaw,pitch,roll]); Y=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]])
    X=np.array([[1,0,0],[0,np.cos(b),np.sin(b)],[0,-np.sin(b),np.cos(b)]]); Z=np.array([[np.cos(c),np.sin(c),0],[-np.sin(c),np.cos(c),0],[0,0,1]]); return Z@X@Y

class Kam:
    """Kam(W,H,goz,hedef,fov) perspektif; Kam(W,H,goz,hedef,olcek=px/birim) orto."""
    def __init__(s,W,H,goz,hedef,fov=40,olcek=None,kay=(0,0)):
        s.W,s.H,s.g,s.olcek,s.kay=W,H,np.array(goz,float),olcek,kay
        f=birim(np.array(hedef,float)-s.g).astype(float); r=birim(np.cross([0,1,0],f)).astype(float); u=np.cross(f,r); s.R=np.stack([r,u,f]); s.f=(W/2)/math.tan(math.radians(fov/2))
    def iz(s,P):
        """Nx3 -> x,y (son piksel), derinlik."""
        c=(np.atleast_2d(P)-s.g)@s.R.T; k=s.olcek if s.olcek else s.f/np.maximum(c[:,2],1e-3)
        return np.stack([s.W/2+s.kay[0]+k*c[:,0],s.H/2+s.kay[1]-k*c[:,1],c[:,2]],-1)
    def bak(s,P): return np.broadcast_to(-s.R[2],P.shape) if s.olcek else birim(s.g-P)
    def kacis(s,d):
        c=s.R@np.array(d,float); return None if s.olcek or abs(c[2])<1e-6 else (s.W/2+s.kay[0]+s.f*c[0]/c[2],s.H/2+s.kay[1]-s.f*c[1]/c[2])
    def sigdir(s,P,pay=.08):
        """Kadraja sığdır: perspektifi bozmadan (kamera yerinde) büyüt ve kaydır."""
        q=np.concatenate([s.iz(p.V)[:,:2] for p in P]); a,b=q.min(0),q.max(0); k=min(s.W*(1-2*pay)/(b[0]-a[0]),s.H*(1-2*pay)/(b[1]-a[1])); m=(a+b)/2-[s.W/2+s.kay[0],s.H/2+s.kay[1]]
        if s.olcek: s.olcek*=k
        else: s.f*=k
        s.kay=(-m[0]*k,-m[1]*k); return s
    def ufuk(s): return s.kacis([s.R[2][0],0,s.R[2][2]])[1]

class Parca:
    """V,F,N ağ; hat: [(P,n1,n2)] keskin kenarlar; T: doku konumu (poz değişse de parçaya yapışık)."""
    def __init__(s,V,F,N,hat=(),mat='',ad='',T=None):
        s.V,s.F,s.N=np.asarray(V,float),np.asarray(F,np.int64),birim(N).astype(float); s.hat=list(hat); s.mat,s.ad=mat,ad; s.T=s.V.copy() if T is None else np.asarray(T,float)
    def tasi(s,R=None,t=(0,0,0),olcek=1.):
        R=np.eye(3) if R is None else R; V=s.V*olcek@R+t; q=Parca(V,s.F,s.N@R,[(P*olcek@R+t,a@R,b@R) for P,a,b in s.hat],s.mat,s.ad,s.T); q.eps=getattr(s,'eps',None); q.detay=[(a*olcek@R+t,n@R,x) for a,n,x in getattr(s,'detay',())]; q.sus=[(np.asarray(c,float)*olcek@R+t,r*olcek) for c,r in getattr(s,'sus',())]; return q
    def ayna(s):
        k=np.array([-1.,1,1]); return Parca(s.V*k,s.F[:,::-1],s.N*k,[(P*k,a*k,b*k) for P,a,b in s.hat],s.mat,s.ad,s.T)

# ---------- hazır formlar ----------
def _kenar(a,b,n1,n2,n=24):
    P=np.linspace(a,b,n); return (P,np.tile(np.asarray(n1,float),(n,1)),np.tile(np.asarray(n2,float),(n,1)))
def kutu(c,boy,R=None,sivri=1.,**k):
    """sivri: üst yüzün alta oranı (yamuk kutu)."""
    h=np.array(boy,float)/2; K=np.array([[x,y,z] for x in(-1,1) for y in(-1,1) for z in(-1,1)],float)*h; K[K[:,1]>0]*=[sivri,1,sivri]
    yz=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; V=[];F=[];N=[];kn={}
    for q in yz:
        n=np.cross(K[q[1]]-K[q[0]],K[q[2]]-K[q[0]]); n/=np.linalg.norm(n); n=n if n@K[list(q)].mean(0)>0 else -n; b=len(V)
        V+=[K[i] for i in q]; N+=[n]*4; F+=[(b,b+1,b+2),(b,b+2,b+3)]
        for i in range(4): kn.setdefault(tuple(sorted((q[i],q[(i+1)%4]))),[]).append(n)
    return Parca(V,F,N,[_kenar(K[i],K[j],n[0],n[1]) for (i,j),n in kn.items()],**k).tasi(R,c)
def cerceve(d):
    d=birim(np.array(d,float)).astype(float); u=np.cross(d,[0,1,0] if abs(d[1])<.9 else [1,0,0]); u/=np.linalg.norm(u); return u,np.cross(d,u),d
def torna(a,yon,profil,n=72,**k):
    """Döndürme gövdesi. profil: [(eksen boyu, yarıçap[,1])]; 1 = keskin halka (çizgisi çizilir)."""
    a=np.array(a,float); u,v,d=cerceve(yon); th=np.linspace(0,2*np.pi,n,endpoint=False); cs=np.cos(th)[:,None]*u+np.sin(th)[:,None]*v
    V=[];N=[];F=[];hat=[]; pr=[(p[0],max(p[1],1e-5),len(p)>2 and p[2]) for p in profil]; sn=[]
    for i in range(len(pr)-1):
        dt,dr=pr[i+1][0]-pr[i][0],pr[i+1][1]-pr[i][1]; L=math.hypot(dt,dr) or 1; sn.append((dt/L,-dr/L))
    def nr(q): m=cs*q[0]+d*q[1]; return m/np.linalg.norm(m,axis=1)[:,None]
    for i in range(len(pr)-1):
        for j,yan in ((i,i-1),(i+1,i+1)):
            q=np.array(sn[i]); 
            if not pr[j][2] and 0<=yan<len(sn): q=q+np.array(sn[yan])
            V.append(a+d*pr[j][0]+cs*pr[j][1]); N.append(nr(q))
        b=2*i*n; i0=np.arange(n); i1=(i0+1)%n; F+=[np.c_[b+i0,b+i1,b+n+i0],np.c_[b+i1,b+n+i1,b+n+i0]]
    for i,p in enumerate(pr):
        if p[2] and p[1]>1e-4:
            n1=nr(sn[i-1]) if i>0 else np.tile(-d,(n,1)); n2=nr(sn[i]) if i<len(sn) else np.tile(d,(n,1)); q=np.r_[0:n,0]
            hat.append(((a+d*p[0]+cs*p[1])[q],n1[q],n2[q]))
    return kaynat(Parca(np.concatenate(V),np.concatenate(F),np.concatenate(N),hat,**k))
def kaynat(p):
    """Yeri ve normali aynı köşeleri birleştirir. Ayrık halkalarda siluet halka halka kopar, küçük parçada hiç çizilmez. torna kendisi çağırır; kendi yazdığın ağda sen çağır."""
    k=np.round(np.c_[p.V,p.N],5); _,ix,inv=np.unique(k,axis=0,return_index=True,return_inverse=True); q=Parca(p.V[ix],inv.ravel()[p.F],p.N[ix],p.hat,p.mat,p.ad,p.T[ix]); q.eps=getattr(p,'eps',None); return q
def blok(alt,ust,**k):
    """8 koseli duz yuzlu blok: alt ve ust dortgen (ayni sirada)."""
    K=np.r_[np.array(alt,float),np.array(ust,float)]; o=K.mean(0); V=[];F=[];N=[];kn={}
    for q in [(0,1,2,3),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]:
        n=np.cross(K[q[1]]-K[q[0]],K[q[2]]-K[q[0]]); n/=np.linalg.norm(n); n=n if n@(K[list(q)].mean(0)-o)>0 else -n; b=len(V)
        V+=[K[i] for i in q]; N+=[n]*4; F+=[(b,b+1,b+2),(b,b+2,b+3)]
        for i in range(4): kn.setdefault(tuple(sorted((q[i],q[(i+1)%4]))),[]).append(n)
    H=[(np.linspace(K[i],K[j],24),np.tile(n[0],(24,1)),np.tile(n[1],(24,1))) for (i,j),n in kn.items()]
    return Parca(V,F,N,H,**k)
def cokgen(prof,n=4,**k):
    """Duz yuzlu cok kenarli torna. prof: [(y, kenara uzaklik[,1=keskin])]; yuzler dunya eksenlerine bakar."""
    pr=[(p[0],max(p[1],1e-5),len(p)>2) for p in prof]; sn=[]; V=[];F=[];N=[];H=[]
    for a,b in zip(pr[:-1],pr[1:]): dy,dr=b[0]-a[0],b[1]-a[1]; L=np.hypot(dy,dr); sn.append((dy/L,-dr/L))
    w=np.arange(n)*2*np.pi/n; nk=np.c_[np.sin(w),0*w,-np.cos(w)]; kz=lambda k:np.array([np.sin((k+.5)*2*np.pi/n),0,-np.cos((k+.5)*2*np.pi/n)])/np.cos(np.pi/n); up=np.array([0,1.,0])
    nor=lambda k,q:birim(nk[k%n]*q[0]+up*q[1]).astype(float)
    for k_ in range(n):
        a,b=kz(k_-1),kz(k_)
        for i in range(len(pr)-1):
            bb=len(V)
            for j,yan in ((i,i-1),(i+1,i+1)):
                q=np.array(sn[i])
                if not pr[j][2] and 0<=yan<len(sn): q=q+sn[yan]
                for c in (a,b): V.append(c*pr[j][1]+up*pr[j][0]); N.append(nor(k_,q))
            F+=[(bb,bb+1,bb+2),(bb+1,bb+3,bb+2)]
        for i,p in enumerate(pr):
            if p[2] and p[1]>1e-3:
                q1=sn[i-1] if i else (0,-1); q2=sn[i] if i<len(sn) else (0,1); H.append((np.linspace(a,b,24)*p[1]+up*p[0],np.tile(nor(k_,q1),(24,1)),np.tile(nor(k_,q2),(24,1))))
        # kose cizgisi: keskin halkalar arasinda
        P=[];n1=[];n2=[]
        for i in range(len(pr)-1):
            for t in np.linspace(0,1,8): P.append(b*(pr[i][1]*(1-t)+pr[i+1][1]*t)+up*(pr[i][0]*(1-t)+pr[i+1][0]*t)); n1.append(nor(k_,sn[i])); n2.append(nor(k_+1,sn[i]))
        H.append((np.array(P),np.array(n1),np.array(n2)))
    return Parca(V,F,N,H,**k)
def silindir(a,b,r0,r1=None,n=72,**k):
    a,b=np.array(a,float),np.array(b,float); r1=r0 if r1 is None else r1; L=np.linalg.norm(b-a)
    return torna(a,b-a,[(0,0),(0,r0,1),(L,r1,1),(L,0)],n,**k)
def kure(c,r,n=48,**k):
    t=np.linspace(-np.pi/2,np.pi/2,n//2+1); return torna(c,(0,1,0),[(r*np.sin(x),r*np.cos(x)) for x in t],n,**k)
def tup(om,r,n=20,kapali=False,yas=1.,yuz=None,**k):
    """Omurga boyunca boru (ip, kayış, boynuz, saç tutamı). r: sayı ya da dizi. yas: kesitin ikinci ekseni/birincisi. yuz: şeridin baktığı yön (nokta başına); basık şerit burulmaz."""
    om=np.asarray(om,float); m=len(om); r=np.broadcast_to(np.asarray(r,float),(m,)); t=np.gradient(om,axis=0) if not kapali else np.roll(om,-1,0)-np.roll(om,1,0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-12
    u=cerceve(t[0])[0]; U=[]
    for i in range(m): u=u-t[i]*(u@t[i]); u/=np.linalg.norm(u)+1e-12; U.append(u)
    U=np.array(U)
    if yuz is not None: y=np.asarray(yuz,float); y=birim(y-t*(y*t).sum(1)[:,None]); U=np.cross(y,t)
    W_=np.cross(t,U); th=np.linspace(0,2*np.pi,n,endpoint=False)
    V=om[:,None]+r[:,None,None]*(np.cos(th)[None,:,None]*U[:,None]+yas*np.sin(th)[None,:,None]*W_[:,None]); N=yas*np.cos(th)[None,:,None]*U[:,None]+np.sin(th)[None,:,None]*W_[:,None]
    i,j=np.meshgrid(np.arange(m if kapali else m-1),np.arange(n),indexing='ij'); f=lambda a,b:(a%m)*n+b%n
    F=np.concatenate([np.stack([f(i,j),f(i,j+1),f(i+1,j)],-1).reshape(-1,3),np.stack([f(i,j+1),f(i+1,j+1),f(i+1,j)],-1).reshape(-1,3)])
    return Parca(V.reshape(-1,3),F,N.reshape(-1,3),**k)
def levha(p2,kal,R=None,t=(0,0,0),pah=0.,pahk=0.,ara=None,**k):
    """2B kapalı çokgenden (x,y) kalınlıklı levha. pah: kenardan içe eğimli pay, pahk: kenarda kalan kalınlık oranı (0 = bıçak ağzı).
    İç hat uzaklık alanından bulunur; sivri köşede de katlanmaz."""
    from scipy.spatial import Delaunay; from matplotlib.path import Path; import contourpy
    p=np.asarray(p2,float); al=.5*np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]); p=p if al>0 else p[::-1]; boy=np.ptp(p,axis=0).max(); ara=ara or boy/70
    p=np.concatenate([a+(b-a)*np.linspace(0,1,max(1,int(np.linalg.norm(b-a)/ara+.5)),endpoint=False)[:,None] for a,b in zip(p,np.roll(p,-1,0))]); n=len(p); h=kal/2; hk=h*pahk if pah else h
    A,Bb=p,np.roll(p,-1,0); yol=Path(np.r_[p,p[:1]])
    def uz(q):
        o=np.full(len(q),1e9); nr=np.zeros((len(q),2))
        for a,b in zip(A,Bb):
            v=b-a; u=np.clip((q-a)@v/(v@v),0,1); w=q-a-u[:,None]*v; d=np.hypot(*w.T); m=d<o; o[m]=d[m]; nr[m]=w[m]/np.maximum(d[m],1e-9)[:,None]
        return o,nr
    gx=np.arange(p[:,0].min()-ara,p[:,0].max()+2*ara,ara); gy=np.arange(p[:,1].min()-ara,p[:,1].max()+2*ara,ara); G=np.stack(np.meshgrid(gx,gy),-1); q=G.reshape(-1,2); ic=yol.contains_points(q); d,_=uz(q); sd=np.where(ic,d,-d).reshape(G.shape[:2]); IC=[]
    nokta=[p]
    if pah:
        IC=[yeniden(c,ara*.8)[0] for c in contourpy.contour_generator(gx,gy,sd).lines(pah) if len(c)>5]; nokta+=[c[:-1] for c in IC]
    g=q[ic&(d>ara*.55)&((np.abs(d-pah)>ara*.5) if pah else True)]; Q=np.concatenate(nokta+[g]); tr=Delaunay(Q).simplices; c=Q[tr].mean(1); a2=np.cross(np.c_[Q[tr[:,1]]-Q[tr[:,0]],np.zeros(len(tr))],np.c_[Q[tr[:,2]]-Q[tr[:,0]],np.zeros(len(tr))])[:,2]; tr=tr[yol.contains_points(c)&(np.abs(a2)>1e-9)]; dq,nq=uz(Q); dq[:n]=0; dc,_=uz(Q[tr].mean(1))
    z=hk+(h-hk)*np.clip(dq/pah,0,1) if pah else np.full(len(Q),h); e=np.roll(p,-1,0)-np.roll(p,1,0); e/=np.linalg.norm(e,axis=1)[:,None]; dis=np.c_[e[:,1],-e[:,0]]; nd=-nq; nd[:n]=dis
    eg=(h-hk)/pah if pah else 0; V=[];F=[];N=[];hat=[]; qq=np.r_[0:n,0]; pm=dc<pah*.985 if pah else np.zeros(len(tr),bool)
    for s_ in (1,-1):
        for mm,egim in ((pm,True),(~pm,False)):
            if not mm.any(): continue
            b=sum(map(len,V)); V.append(np.c_[Q,s_*z]); N.append(np.c_[nd*eg,np.full(len(Q),s_*1.)] if egim else np.tile([0.,0,s_],(len(Q),1))); F.append(tr[mm]+b)
        no=birim(np.c_[dis*eg,np.full(n,s_*1.)]) if pah else np.tile([0.,0,s_],(n,1)); yn=np.c_[dis,np.zeros(n)] if hk>1e-6 else no*[1,1,-1]
        if hk>1e-6 or s_==1: hat.append((np.c_[p,np.full(n,s_*hk)][qq],no[qq],yn[qq]))
        for c in IC: hat.append((np.c_[c,np.full(len(c),s_*h)],birim(np.c_[-uz(c)[1]*eg,np.full(len(c),s_*1.)]),np.tile([0.,0,s_],(len(c),1))))
    if hk>1e-6: b=sum(map(len,V)); i0=np.arange(n); i1=(i0+1)%n; V+=[np.c_[p,np.full(n,hk)],np.c_[p,np.full(n,-hk)]]; N+=[np.c_[dis,np.zeros(n)]]*2; F+=[np.c_[b+i0,b+i1,b+n+i0],np.c_[b+i1,b+n+i1,b+n+i0]]
    return Parca(np.concatenate(V),np.concatenate(F),np.concatenate(N),hat,**k).tasi(R,t)

# ---------- kaynaşan organik form ----------
class Hacim:
    """Uzaklık alanı. kon/elips/kutu ekle (k: kaynaşma payı), oy ile çıkar, ag() ile Parca al."""
    def __init__(s,alt,ust,vox): s.o=np.array(alt,float); s.vox=vox; s.n=np.ceil((np.array(ust,float)-s.o)/vox).astype(int)+1; s.D=np.full(s.n,.5*np.ptp(s.n)*vox+vox*20,np.float32)
    def _alt(s,a,b,pay):
        i0=np.maximum(((np.minimum(a,b)-pay-s.o)/s.vox).astype(int),0); i1=np.minimum(((np.maximum(a,b)+pay-s.o)/s.vox).astype(int)+2,s.n)
        if np.any(i1<=i0): return None,None
        sl=tuple(slice(p,q) for p,q in zip(i0,i1)); return sl,np.stack(np.meshgrid(*[s.o[k]+np.arange(i0[k],i1[k])*s.vox for k in range(3)],indexing='ij'),-1).astype(np.float32)
    def _kat(s,sl,d,k,cik):
        A=s.D[sl]
        if cik: d=-d; h=np.clip(k-np.abs(A-d),0,None)/max(k,1e-6); s.D[sl]=np.maximum(A,d)+h*h*k/4
        else: h=np.clip(k-np.abs(A-d),0,None)/max(k,1e-6); s.D[sl]=np.minimum(A,d)-h*h*k/4
    def kon(s,a,b,ra,rb=None,k=.02,yas=1.,yon=(0,0,1),cik=False,kat=0):
        """a-b arası incelen yuvarlak uçlu boru. yas<1: yon yönünde basık."""
        a,b=np.array(a,float),np.array(b,float); rb=ra if rb is None else rb; R=max(ra,rb)*max(1,yas); sl,P=s._alt(a,b,R+k*1.6+3*s.vox)
        if sl is None: return s
        ba=b-a; q=P-a
        if yas!=1: yon=birim(np.array(yon,float)-ba*(np.dot(yon,ba)/max(ba@ba,1e-12))).astype(float); q=q+(q@yon)[...,None]*yon*(1/yas-1)
        t=np.clip(q@ba/max(ba@ba,1e-12),0,1); d=np.linalg.norm(q-t[...,None]*ba,axis=-1)-(ra+(rb-ra)*t)
        s._kat(sl,d*min(1,yas)**.5+kat,k,cik); return s
    def zincir(s,P,r,k=.02,**kw):
        for i in range(len(P)-1): s.kon(P[i],P[i+1],r[i],r[i+1],k=k,**kw)
        return s
    def elips(s,c,r,R=None,k=.02,cik=False):
        """r: yarıçaplar (x,y,z). R: don(...)"""
        c=np.array(c,float); r=np.broadcast_to(np.array(r,float),(3,)); sl,P=s._alt(c,c,r.max()+k*2+3*s.vox)
        if sl is None: return s
        q=P-c; q=q if R is None else q@np.asarray(R).T; k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); s._kat(sl,k0*(k0-1)/np.maximum(k1,1e-9),k,cik); return s
    def kutu(s,c,boy,yv=.01,R=None,k=.02,cik=False):
        c=np.array(c,float); h=np.array(boy,float)/2-yv; sl,P=s._alt(c,c,np.linalg.norm(h)+yv+k+3*s.vox)
        if sl is None: return s
        q=P-c; q=q if R is None else q@np.asarray(R).T; q=np.abs(q)-h; s._kat(sl,np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-yv,k,cik); return s
    def kes(s,p,n,k=0.):
        """Düzlemin n tarafını at."""
        sl,P=s._alt(s.o,s.o+s.n*s.vox,0); s._kat(sl,-((P-np.array(p,float))@birim(np.array(n,float))),k,True); return s
    def al(s,o): s2=o.D; s.D=np.minimum(s.D,s2); return s
    def alan(s,P): return ndi.map_coordinates(s.D,((np.atleast_2d(P)-s.o)/s.vox).T,order=1,mode='nearest')
    def yuzey(s,o,d,uz=1.2,n=400,disaridan=False):
        """o noktasından d yönüne giden ışının ilk yüzey noktası. o formun içinde olmalı; dışarıdan atılan ışında ya da içi boş kabukta disaridan=True (uz ve n büyüt)."""
        t=np.linspace(0,uz,n); q=np.array(o,float)+t[:,None]*np.array(d,float); a=(s.alan(q)<0)&((q>=s.o)&(q<=s.o+(s.n-1)*s.vox)).all(1) if disaridan else s.alan(q)>0; return q[np.argmax(a)] if a.any() else q[0]
    def kivrim(s,a,b,R,yol,r=.04,g=.45,k=.05,D=None,ad='kivrim',n=14,cizgi=(.1,.9)):
        """Kumaş kıvrımı: a-b ekseni çevresinde yol=[(t,açı)] boyunca sırt. açı 0 ön, 90 dış(+x), 180 arka. g: sırtın dışarı çıkma payı.
        D verilirse sırtın dibine çizgi de ekler."""
        a,b=np.array(a,float),np.array(b,float); u=np.linspace(0,1,n); x=np.linspace(0,1,len(yol)); T=np.interp(u,x,[q[0] for q in yol]); A=np.radians(np.interp(u,x,[q[1] for q in yol])); P=[]
        for t,w in zip(T,A): d=np.sin(w)*R[0]-np.cos(w)*R[2]; o=a+(b-a)*t; q=s.yuzey(o,d); P.append(q-d*r*(1-g))
        P=np.array(P); P=ndi.gaussian_filter1d(P,1.,axis=0,mode='nearest'); rr=r*np.sin(np.pi*np.clip(u*.94+.03,0,1))**.5; s.zincir(P,np.maximum(rr,r*.25),k)
        if D is not None: v=birim(b-a); q=P+v*r*1.1; m=(u>=cizgi[0])&(u<=cizgi[1]); D.append((s,q[m],ad))
        return s
    def kusak(s,p,n,yari,kat=.035,k=.02,kes=()):
        """Bu yüzeyin üstüne oturan bant (kemer, kolluk ağzı, çapraz kayış): yüzeyi kat kadar şişir, düzlem dilimiyle kes. kes: [(nokta, atılan yön)]."""
        q=Hacim.__new__(Hacim); q.o,q.vox,q.n=s.o,s.vox,s.n; q.D=s.D-np.float32(kat); sl,P=q._alt(q.o,q.o+q.n*q.vox,0); d=np.abs((P-np.array(p,float))@birim(np.array(n,float)))-yari; q._kat(sl,-d,k,True)
        for a,b in kes: q._kat(sl,-((P-np.array(a,float))@birim(np.array(b,float))),k,True)
        return q
    def cevre(s,a,b,R,t,acilar,uz=1.4,pay=.0):
        """a-b ekseninin t yerinde, verilen açılarda yüzey noktaları (dikiş, etek çizgisi). 0 ön, 90 +x, 180 arka."""
        o=np.array(a,float)+(np.array(b,float)-a)*t; w=np.radians(np.asarray(acilar,float)); return np.array([s.yuzey(o,np.sin(x)*R[0]-np.cos(x)*R[2],uz) for x in w])
    def yumusat(s,sig): s.D=ndi.gaussian_filter(s.D,sig); return s
    def ag(s,**k):
        D=s.D; S=D<0; nx,ny,nz=D.shape; c=np.zeros((nx-1,ny-1,nz-1),np.int8)
        for i in (0,1):
            for j in (0,1):
                for l in (0,1): c+=S[i:nx-1+i,j:ny-1+j,l:nz-1+l]
        akt=(c>0)&(c<8); I=np.argwhere(akt); idx=-np.ones(akt.shape,np.int64); idx[akt]=np.arange(len(I)); top=np.zeros((len(I),3)); say=np.zeros(len(I)); K=[(i,j,l) for i in(0,1) for j in(0,1) for l in(0,1)]
        for a in range(8):
            for b in range(a+1,8):
                if sum(abs(np.subtract(K[a],K[b])))!=1: continue
                da=D[tuple((I+K[a]).T)]; db=D[tuple((I+K[b]).T)]; m=(da<0)!=(db<0); t=np.where(m,da/np.where(m,da-db,1),0)
                top+=m[:,None]*(np.array(K[a])+t[:,None]*np.subtract(K[b],K[a])); say+=m
        G=I+top/say[:,None]; F=[]
        for e in range(3):
            u,v=[(1,2),(2,0),(0,1)][e]; d=np.zeros(3,int); d[e]=1; A=S[tuple(slice(0,D.shape[q]-d[q]) for q in range(3))]; B=S[tuple(slice(d[q],None) for q in range(3))]
            E=np.argwhere(A!=B); E=E[(E[:,u]>0)&(E[:,v]>0)&(E[:,u]<D.shape[u]-1)&(E[:,v]<D.shape[v]-1)]; ter=A[tuple(E.T)]; du,dv=np.zeros(3,int),np.zeros(3,int); du[u]=1; dv[v]=1
            q=[idx[tuple(x.T)] for x in (E,E-du,E-du-dv,E-dv)]; q=np.stack(q,-1); q=np.where(ter[:,None],q,q[:,::-1]); F+=[q[:,[0,1,2]],q[:,[0,2,3]]]
        F=np.concatenate(F); g=[ndi.gaussian_filter(D,.6)]; nr=np.stack([ndi.map_coordinates(np.gradient(g[0],axis=q),G.T,order=1,mode='nearest') for q in range(3)],-1); nr=birim(nr)
        return Parca(G*s.vox+s.o,F,nr,**k)

# ---------- tampon ----------
@njit(cache=True)
def _raster(X,Z,F,no,zb,ib,tb,ba,persp):
    H,W=zb.shape
    for f in range(len(F)):
        a,b,c=F[f]; xa,ya,xb,yb,xc,yc=X[a,0],X[a,1],X[b,0],X[b,1],X[c,0],X[c,1]; al=(xb-xa)*(yc-ya)-(yb-ya)*(xc-xa)
        if abs(al)<1e-9: continue
        if Z[a]<=1e-3 or Z[b]<=1e-3 or Z[c]<=1e-3:
            if persp: continue
        x0=max(0,int(np.floor(min(xa,xb,xc)))); x1=min(W-1,int(np.ceil(max(xa,xb,xc)))); y0=max(0,int(np.floor(min(ya,yb,yc)))); y1=min(H-1,int(np.ceil(max(ya,yb,yc))))
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                w1=((x-xa)*(yc-ya)-(y-ya)*(xc-xa))/al; w2=((xb-xa)*(y-ya)-(yb-ya)*(x-xa))/al; w0=1-w1-w2
                if w0<-1e-4 or w1<-1e-4 or w2<-1e-4: continue
                if persp:
                    w0/=Z[a]; w1/=Z[b]; w2/=Z[c]; t=w0+w1+w2; z=1/t; w0*=z; w1*=z; w2*=z
                else: z=w0*Z[a]+w1*Z[b]+w2*Z[c]
                if z<zb[y,x]: zb[y,x]=z; ib[y,x]=no; tb[y,x]=f; ba[y,x,0]=w0; ba[y,x,1]=w1; ba[y,x,2]=w2
def sahne(P,kam,ss_=2):
    """P: Parca listesi. Dönen sözlük: z, id (-1 boş), N (ekran: x sağ y yukarı z göze), W (dünya), T (doku konumu)."""
    H,W=kam.H*ss_,kam.W*ss_; z=np.full((H,W),np.inf); ib=-np.ones((H,W),np.int32); tb=np.zeros((H,W),np.int64); ba=np.zeros((H,W,3),np.float32)
    for no,p in enumerate(P): q=kam.iz(p.V); _raster(q[:,:2]*ss_,q[:,2],p.F,no,z,ib,tb,ba,not kam.olcek)
    N=np.zeros((H,W,3),np.float32); Wd=N.copy(); T=N.copy(); N[...,2]=1
    for no,p in enumerate(P):
        m=ib==no
        if m.any():
            f=p.F[tb[m]]; b=ba[m][:,:,None]; Wd[m]=(p.V[f]*b).sum(1); T[m]=(p.T[f]*b).sum(1); n=birim((p.N[f]*b).sum(1)); n=n@kam.R.T; n[:,2]*=-1; N[m]=n
    return dict(z=z,id=ib,N=N,W=Wd,T=T,P=P,kam=kam,ss=ss_,var=(ib>=0))
def sec(B,f):
    """Parça seçen maske: ad, mat ya da f(parca)."""
    g=f if callable(f) else (lambda p:p.ad==f or p.mat==f); return np.isin(B['id'],[i for i,p in enumerate(B['P']) if g(p)])

# ---------- vektör çizgi ----------
def _siluet(p,kam):
    v=kam.bak(p.V); g=(p.N*v).sum(1); g=np.where(np.abs(g)<1e-9,1e-9,g); s=g>0; F=p.F; f=F[(s[F].sum(1)%3)!=0]; kom={}; nok={}
    for a,b,c in f:
        u=[]
        for i,j in ((a,b),(b,c),(c,a)):
            if s[i]!=s[j]:
                k=(i,j) if i<j else (j,i); u.append(k)
                if k not in nok: t=g[k[0]]/(g[k[0]]-g[k[1]]); nok[k]=(p.V[k[0]]*(1-t)+p.V[k[1]]*t,p.N[k[0]]*(1-t)+p.N[k[1]]*t)
        if len(u)==2: kom.setdefault(u[0],[]).append(u[1]); kom.setdefault(u[1],[]).append(u[0])
    gez=set(); out=[]
    for bas in sorted(kom,key=lambda k:len(kom[k])):
        if bas in gez: continue
        z=[bas]; gez.add(bas)
        for _ in range(2):
            while True:
                q=[k for k in kom[z[-1]] if k not in gez]
                if not q: break
                gez.add(q[0]); z.append(q[0])
            z.reverse()
        if len(z)>2 and z[0] in kom[z[-1]]: z.append(z[0])
        if len(z)>2: out.append((np.array([nok[k][0] for k in z]),np.array([nok[k][1] for k in z])))
    return out
def _topla(m,mn=1):
    """True koşuları [i,j)."""
    d=np.diff(np.r_[0,m.astype(int),0]); return [(a,b) for a,b in zip(np.where(d==1)[0],np.where(d==-1)[0]) if b-a>=mn]
def hatlar(B,eps=.01,enaz=8,hale=0,hale_z=.1,yum=1.5,temas=True,detay=()):
    """Görünen çizgiler: [{p (Nx2 px), z, tur, n (ekran normali), no}]. tur: 'dis' ardı boş, 'siluet' tek yüz görünür, 'ic' iki yüz, 'temas' iki parça birleşimi.
    detay: [(P,n[,ad])] yüzey üstü çizgi (damar, dikiş, yüz); normali göze bakıyorsa görünür; tur = ad ya da 'detay'.
    eps: gizlilik payı (sahne birimi); ince kabuk altındaki parçaya p.eps ile küçüğü verilir. p.sus=[(merkez,yarıçap)]: o bölgede parçanın iç silueti çizilmez. hale: öndeki nesnenin çevresinde kesilen px."""
    kam,s=B['kam'],B['ss']; z=B['z']; H,W=z.shape; zM=ndi.maximum_filter(z,3); zm=ndi.minimum_filter(z,int(2*hale*s)+1) if hale else None; bos=ndi.maximum_filter((~B['var']).astype(np.uint8),int(3*s)|1); out=[]
    def ekle(P,n1,n2,no,sil,ad=None):
        q=kam.iz(P)
        if not np.isfinite(q).all() or (not kam.olcek and q[:,2].min()<1e-2): return
        L=np.r_[0,np.cumsum(np.hypot(*np.diff(q[:,:2],axis=0).T))]
        if L[-1]<enaz: return
        t=np.linspace(0,L[-1],int(L[-1]/1.5)+2); ip=lambda A:np.stack([np.interp(t,L,A[:,k]) for k in range(A.shape[1])],-1); q,P,n1,n2=ip(q),ip(P),ip(n1),ip(n2)
        x,y=np.round(q[:,0]*s).astype(int),np.round(q[:,1]*s).astype(int); ic=(x>=0)&(y>=0)&(x<W)&(y<H); xi,yi=x.clip(0,W-1),y.clip(0,H-1)
        v=kam.bak(P); on=np.ones(len(q),int) if sil else ((n1*v).sum(1)>1e-4).astype(int)+((n2*v).sum(1)>1e-4); g=ic&(on>0)&(q[:,2]<=zM[yi,xi]+(eps if ad or no is None or getattr(B['P'][no],'eps',None) is None else B['P'][no].eps))
        g=ndi.binary_closing(np.pad(g,6),np.ones(5))[6:-6]&ic; g=ndi.binary_opening(np.pad(g,6,mode='edge'),np.ones(5))[6:-6]
        if hale: g&=~(zm[yi,xi]<q[:,2]-hale_z)
        nn=(n1+n2)@kam.R.T; dis=(bos[yi,xi]>0)&(on==1); tur=np.where(on==2,2,np.where(dis,0,1))
        if sil and no is not None and no>=0:
            for c,r in getattr(B['P'][no],'sus',()): g&=dis|(((P-c)**2).sum(1)>r*r)
        # kısa tür kırpışmalarını sil
        if len(tur)>12: tur=np.where(ndi.uniform_filter1d((tur==0).astype(float),11)>.5,0,np.where(ndi.uniform_filter1d((tur==2).astype(float),11)>.5,2,1))
        for i,j in _topla(g,3):
            k=i
            while k<j:
                e=k
                while e<j and tur[e]==tur[k]: e+=1
                e2=min(e+1,j)
                if (e2-k)*1.5>=min(enaz,(j-i)*1.5*.9):
                    pp=q[k:e2,:2].copy(); kap=np.hypot(*(pp[0]-pp[-1]))<2 and e2-k>8
                    if yum and len(pp)>6 and sil:
                        f=ndi.gaussian_filter1d(pp,yum*2,axis=0,mode='wrap' if kap else 'nearest'); 
                        if not kap: f[0],f[-1]=pp[0],pp[-1]
                        pp=f
                    out.append(dict(p=pp,z=q[k:e2,2],tur=ad or ('dis','siluet','ic')[tur[k]],n=np.c_[nn[k:e2,0],nn[k:e2,1]],no=no,W=P[k:e2],kap=kap))
                k=e
    for no,p in enumerate(B['P']):
        for P,n in _siluet(p,kam): ekle(P,n,n,no,True)
        for P,a,b in p.hat: ekle(P,a,b,no,False)
    for d in detay: ekle(np.asarray(d[0],float),np.broadcast_to(np.asarray(d[1],float),np.shape(d[0])),np.broadcast_to(np.asarray(d[1],float),np.shape(d[0])),-1,False,d[2] if len(d)>2 else 'detay')
    for p in B['P']:
        for a,n,x in getattr(p,'detay',()): ekle(a,n,n,-1,False,x)
    if temas: out+=_temas(B,eps*3,enaz)
    return out
def _temas(B,eps,enaz):
    import contourpy
    s=B['ss']; ib,z=B['id'],B['z']; H,W=ib.shape; out=[]
    for a in np.unique(ib[ib>=0]):
        m=ib==a; ys,xs=np.where(m); y0,y1,x0,x1=max(ys.min()-6,0),ys.max()+7,max(xs.min()-6,0),xs.max()+7; f=ndi.gaussian_filter(np.pad(m[y0:y1,x0:x1],2).astype(np.float32),1.2*s)
        for c in contourpy.contour_generator(z=f).lines(.5):
            if len(c)<enaz: continue
            c,_=yeniden(c,1.5*s); c=c-2+[x0,y0]
            if len(c)<4: continue
            t=np.gradient(c,axis=0); t/=np.hypot(*t.T)[:,None]+1e-9; n=np.c_[-t[:,1],t[:,0]]; r=2.2*s
            o=lambda q,A:A[np.round(q[:,1]).astype(int).clip(0,H-1),np.round(q[:,0]).astype(int).clip(0,W-1)]
            i1,i2=o(c+n*r,ib),o(c-n*r,ib); z1,z2=o(c+n*r,z),o(c-n*r,z); b=np.where(i1==a,i2,i1); dz=np.where((i1>=0)&(i2>=0),np.abs(np.where(np.isfinite(z1),z1,1e9)-np.where(np.isfinite(z2),z2,-1e9)),1e9)
            ayni=np.isin(b,[k for k,q in enumerate(B['P']) if q.ad and q.ad==B['P'][a].ad]); g=(b>a)&(dz<eps*3)&~ayni; g=ndi.binary_closing(np.pad(g,4),np.ones(5))[4:-4]
            for i,j in _topla(g,int(enaz/1.5)): out.append(dict(p=c[i:j]/s,z=np.where(np.isfinite(z1[i:j]),z1[i:j],0),tur='temas',n=n[i:j]*0,no=int(a),kap=False,W=None))
    return out
def agirlik(H,B0,isik=None,kademe=None,derin=0.,isik_guc=.6,kutle=0.,uc=(.10,.16)):
    """Hat listesine kalınlık ver -> Tuval.cizgiler listesi. B0: en ağır çizgi (px). isik: ekrandaki ışık yönü (x sağ, y yukarı).
    derin: 0-1, uzak çizgi incelmesi. isik_guc: ışık tarafının incelmesi. Açık uçlar uc oranında incelir. kademe değeri f(s) de olabilir (kaş gibi)."""
    kd=dict(dis=1.,siluet=.62,ic=.34,temas=.45,detay=.2); kd.update(kademe or {}); zz=np.concatenate([h['z'] for h in H]); z0,z1=np.percentile(zz,1),np.percentile(zz,99); out=[]
    for h in H:
        kk=kd.get(h['tur'],.2); w=B0*kk(np.linspace(0,1,len(h['p']))) if callable(kk) else np.full(len(h['p']),B0*kk)
        if derin: y=np.clip((z1-h['z'])/max(z1-z0,1e-9),0,1); w*=(1-derin)+derin*y**1.3
        if isik is not None and h['tur'] in ('dis','siluet'):
            l=np.array(isik,float)/np.hypot(*isik); n=h['n']/np.maximum(np.hypot(*h['n'].T)[:,None],1e-6); w*=1-isik_guc*np.clip((n@l+.25)/1.25,0,1)
        if kutle and len(h['p'])>20:
            t=np.unwrap(np.arctan2(*np.gradient(ndi.gaussian_filter1d(h['p'],6,axis=0),axis=0).T[::-1])); e=ndi.gaussian_filter1d(np.abs(np.gradient(t)),6); w*=1+kutle*np.clip(e/.03,0,1)-kutle*.4
        w=ndi.gaussian_filter1d(w,5,mode='nearest') if len(w)>10 else w
        if h['tur'] in('dis','ic') or h['kap']: g=(0,0)
        elif h['tur'] in ('siluet','temas'): g=uc
        else: g=(0,0) if callable(kk) else (.06,.12) if h['tur'] in('parmak','ara') else (.25,.3)
        out.append((h['p'],w,dict(giris=g[0],cikis=g[1])))
    return out

# ---------- ışık yardımcıları ----------
def golge(B,L,boy=2000,pay=None,yum=1.2,kapsam=None):
    """Düşen gölge: 1 aydınlık, 0 gölge. L: ışığa giden yön (dünya)."""
    L=birim(np.array(L,float)).astype(float); P=B['P'] if kapsam is None else kapsam; V=np.concatenate([p.V for p in P]); c=(V.min(0)+V.max(0))/2; R=np.linalg.norm(V-c,axis=1).max(); k=Kam(boy,boy,c+L*R*2,c,olcek=boy/2/R*.98)
    if abs(L[1])>.99: k.R=np.stack([[1,0,0],[0,0,1],[0,-1,0]]).astype(float)
    z=np.full((boy,boy),np.inf); ib=-np.ones((boy,boy),np.int32); tb=np.zeros((boy,boy),np.int64); ba=np.zeros((boy,boy,3))
    for p in P: q=k.iz(p.V); _raster(q[:,:2],q[:,2],p.F,0,z,ib,tb,ba,False)
    pay=R*.006 if pay is None else pay; m=B['var']; q=k.iz(B['W'][m]+_dunyaN(B)[m]*pay); g=np.zeros(len(q))
    for dx,dy in ((0,0),(.7,.7),(-.7,.7),(.7,-.7),(-.7,-.7)): g+=q[:,2]<z[np.round(q[:,1]+dy).astype(int).clip(0,boy-1),np.round(q[:,0]+dx).astype(int).clip(0,boy-1)]+pay
    o=np.ones(m.shape,np.float32); o[m]=g/5; return maskeli_bulanik(o,m,yum*B['ss']) if yum else o
def maskeli_bulanik(a,m,s):
    m=m.astype(np.float32); return np.where(m>0,ndi.gaussian_filter(a*m,s)/np.maximum(ndi.gaussian_filter(m,s),1e-3),a)
def _dunyaN(B): n=B['N'].copy(); n[...,2]*=-1; return n@B['kam'].R
def ekranL(kam,L): v=kam.R@birim(np.array(L,float)); return np.array([v[0],v[1],-v[2]])
@njit(cache=True)
def _ao(z,N,zp,O0,kpx,r,out):
    H,W=z.shape; O=O0.copy()
    for y in range(H):
        for x in range(W):
            if not np.isfinite(z[y,x]): continue
            k=kpx if kpx>0 else -kpx/z[y,x]; t=0.;n=0.; u=(x*52.9829189*.06711056+y*.00583715*52.9829189)%1*6.2832; c_,s_=np.cos(u),np.sin(u)
            for i in range(len(O)):
                ox,oy,oz=O[i]; ox,oy=ox*c_-oy*s_,ox*s_+oy*c_; d=ox*N[y,x,0]+oy*N[y,x,1]+oz*N[y,x,2]
                if d<0: ox,oy,oz=-ox,-oy,-oz; d=-d
                n+=d; px=int(x+ox*r*k+.5); py=int(y-oy*r*k+.5)
                if px<0 or py<0 or px>=W or py>=H: continue
                q=z[y,x]-oz*r+zp; f=q-z[py,px]
                if f>0: t+=d*(1. if f<r*2 else r*2/f)
            out[y,x]=1-t/n
def ao(B,r=.1,ornek=48,yum=2):
    """Temas/kuytu koyuluğu: 1 açık, 0 kapalı. r: yarıçap (sahne birimi)."""
    g=np.random.default_rng(1); O=birim(g.normal(size=(ornek,3))).astype(np.float64)*(g.random((ornek,1))**.6); k=B['kam']; o=np.ones(B['z'].shape,np.float32)
    _ao(B['z'],B['N'].astype(np.float64),r*.06,O,float(k.olcek*B['ss'] if k.olcek else -k.f*B['ss']),r,o); return maskeli_bulanik(o,B['var'],yum*B['ss'])
def obj_yaz(P,yol):
    """Blender'da kaba gövde olarak açmak için. Blender'a alırken: ileri -Z, yukarı Y."""
    b=1
    with open(yol,'w') as f:
        for i,p in enumerate(P):
            f.write(f'o {p.ad or "parca"}_{i}\n'); f.writelines('v %.5f %.5f %.5f\n'%tuple(v*[1,1,-1]) for v in p.V); f.writelines('f %d %d %d\n'%tuple(q[::-1]+b) for q in p.F); b+=len(p.V)
