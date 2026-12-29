"""Teknik sculpt araclari. heykel.py fircalarinin ustune: bolge, parca, kabuk, duzleme, doldurma, ayrinti. Tarif: references/arac.md

ALAN = f(p) -> uzaklik; icerisi ARTI, disarisi EKSI. Hepsi |x| ile calisir (X simetrik). Kesisim np.minimum, birlesim np.maximum, tersi -f.
cokgen_alan(C, yon)              bakis yonunden cizilen cokgen (Box/Lasso/Polyline mask)
bant_alan(K, en)                 egri boyunca serit; en: yari genislik
ada(h)                           ayri parca numarasi, buyukten kucuge (Face Sets by Loose Parts)
yalniz(h, x)                     yalniz bu yer islenir (Auto-masking). x: nokta basina True/agirlik ya da ALAN. Bitince h.ac()
kaynat_no(parcalar, ad, vox)     parcalari kaynatir -> h, L: her noktanin geldigi parca (Face Set)
panel(h, A, t, pah, merkez)      alani normali boyunca kaldirir (t<0 gomer); kenari pah genisliginde yumusak
oluk(h, A, en, der, merkez)      alanin SINIRI boyunca oluk (panel arasi)
kabuk(h, A, kalin, aralik, dx)   govdeden ayri, kapali, kalin kabuk: zirh, kask, kiyafet (Mask Extract)
yasla(h, nokta, normal, yum)     duzlemin disini duzleme yapistirir, kesmez (Line Project)
dolgu(h, x)                      cikinti ya da cukuru yok edip cevresine uyan yuzeyle doldurur (Fair Positions)
belirgin(h, guc, tur, x)         ayrintiyi guclendirir (ters Smooth)
ayir(h,tur) / geri(h,K,oran)     ayrintiyi sakla, formu degistir, geri ver (Multires). Arada remesh YOK
dis_yol(h, K, merkez)            kabugun DIS yuzunde yol: h.yol ince kabukta ic yuze atlayabilir
cek_bagli(h, c, delta, r)        Grab, ama yandaki ayri uzantiyi (parmak) oynatmaz

EN: technical sculpt tools on top of heykel.py (references/arac.md). A field = f(p) -> distance, inside POSITIVE; all work with |x|.
cokgen_alan polygon mask, bant_alan strip, ada loose part ids, yalniz work only here, kaynat_no weld keeping part ids, panel raise a plate, oluk groove,
kabuk separate shell (armour, helmet), yasla flatten onto a plane, dolgu fill a defect, belirgin boost detail, ayir/geri store and restore detail,
dis_yol path on the outer face of a shell, cek_bagli grab without moving a separate neighbour
"""
import sys; sys.dont_write_bytecode=True
from heykel import *; from sahne import *; from hacim import smin,smax_,yumru,zincir
# ---- alanlar
def _esle(p): p=np.array(p,float); p[:,0]=np.abs(p[:,0]); return p
def cokgen_alan(C,yon=(0,-1,0),derin=None):
    """C: noktalar, 3B (yon boyunca olan bileseni onemsiz). derin: yalniz p.yon > derin olan yer (arka yuze gecmesin)"""
    C=np.asarray(C,float); y=np.asarray(yon,float); y/=np.linalg.norm(y); u=np.cross([0,0,1] if abs(y[2])<.9 else [0,1,0],y); u/=np.linalg.norm(u); w=np.cross(y,u); Q=np.c_[C@u,C@w]
    def f(p):
        p=_esle(p); q=np.c_[p@u,p@w]; d=np.full(len(q),9e9); ic=np.zeros(len(q),bool)
        for a,b in zip(Q,np.roll(Q,-1,0)):
            e=b-a; t=np.clip(((q-a)@e)/max(e@e,1e-12),0,1); d=np.minimum(d,np.linalg.norm(q-a-t[:,None]*e,axis=1))
            with np.errstate(divide='ignore',invalid='ignore'): ic^=((a[1]>q[:,1])!=(b[1]>q[:,1]))&(q[:,0]<(b[0]-a[0])*(q[:,1]-a[1])/(b[1]-a[1])+a[0])
        d=np.where(ic,d,-d); return d if derin is None else np.minimum(d,p@y-derin)
    return f
def bant_alan(K,en,n=60): return lambda p:-zincir(_esle(p),K,[en,en],n)
def _agirlik(h,x):
    if callable(x): return (x(h.v)>0).astype(float)
    x=np.asarray(x); return x.astype(float)
# ---- parcalar
def ada(h):
    a,b=h.e.T; L=np.arange(len(h.v))
    while True:
        m=np.minimum(L[a],L[b]); y=L.copy(); np.minimum.at(y,L[a],m); np.minimum.at(y,L[b],m)
        while (y!=y[y]).any(): y=y[y]
        if (y==L).all(): break
        L=y
    _,k,s=np.unique(L,return_inverse=True,return_counts=True); sira=np.empty(len(s),int); sira[np.argsort(-s,kind='stable')]=np.arange(len(s)); return sira[k]
def yalniz(h,x): h.m=1-np.clip(_agirlik(h,x),0,1)
def kaynat_no(parcalar,ad,vox,sim=True,tur=6):
    """L sonraki remesh'te bozulur: once agi bitir, sonra isaretle"""
    T=[]; bpy.context.view_layer.update()
    for o in parcalar: M=o.matrix_world; T.append(BVHTree.FromPolygons([M@v.co for v in o.data.vertices],[q.vertices[:] for q in o.data.polygons]))
    h=Heykel(birlestir(list(parcalar),ad),sim); h.remesh(vox); h.yumusat(w=np.ones(len(h.v)),tur=2); D=np.array([[t.find_nearest(Vector(p))[3] for t in T] for p in h.v]); return h,cogunluk(h,D.argmin(1),tur)
def cogunluk(h,L,tur=6):
    """iki bolge arasinda kalan kirintilari komsu cogunluguna katar"""
    a,b=h.e.T; k=L.max()+1; n=len(L)
    for _ in range(tur): S=np.stack([np.bincount(a,L[b]==j,n)+np.bincount(b,L[a]==j,n)+.5*(L==j) for j in range(k)],1); L=S.argmax(1)
    return L
# ---- panel, oluk, kabuk
def _dis(h,merkez,w): return w if merkez is None else w*((h.n*(h.v-np.asarray(merkez,float))).sum(1)>0)
def panel(h,A,t,pah=.02,merkez=None):
    """merkez: kabukta yalniz disa bakan yuz islensin diye govdenin ici. pah en az 3 x voxel"""
    w=_dis(h,merkez,ss(A(h.v),0,pah))*(1-h.m); h.v+=h.n*(t*w)[:,None]; h.nor(); h.bvh=None
def oluk(h,A,en,der,merkez=None):
    d=np.abs(A(h.v))/en; w=_dis(h,merkez,np.where(d<1,(1-np.minimum(d,1)**2)**2,0))*(1-h.m); h.v-=h.n*(der*w)[:,None]; h.nor(); h.bvh=None
def _bulanik(F,k):
    for x in range(3):
        for _ in range(2):
            G=np.pad(F,[(k+1,k) if i==x else (0,0) for i in range(3)],mode='edge').cumsum(x,dtype=np.float64); al=lambda a,b:G[tuple(slice(a,b) if i==x else slice(None) for i in range(3))]; F=((al(2*k+1,None)-al(None,-(2*k+1)))/(2*k+1)).astype(np.float32)
    return F
def kabuk(h,A,kalin=.05,aralik=.02,dx=.01,pah=.012,yum=0,taban=None,ad="kabuk"):
    """yum: alttaki bicimi bu yaricapta duzler (kulak, burun kabuga cikmasin). taban(p): kabugun altina eklenen dolgu, isaretli uzaklik (hacim.py). Donen: Heykel"""
    import openvdb; h.nor(); me=h.o.data; pay=aralik+kalin+max(yum,.0)+4*dx; lo=np.floor((h.v.min(0)-pay)/dx).astype(int); n=np.ceil((h.v.max(0)+pay)/dx).astype(int)-lo+1; me.calc_loop_triangles(); T=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',T)
    G=openvdb.FloatGrid.createLevelSetFromPolygons(h.v.astype(np.float32),triangles=T.reshape(-1,3).astype(np.uint32),transform=openvdb.createLinearTransform(voxelSize=dx),halfWidth=float(np.ceil((pay+yum)/dx))); F=np.empty(tuple(n),np.float32); G.copyToArray(F,ijk=tuple(int(i) for i in lo)); del G
    if taban is not None:
        for i in range(n[0]): p=np.stack(np.meshgrid([(lo[0]+i)*dx],*[(lo[k]+np.arange(n[k]))*dx for k in (1,2)],indexing='ij'),-1).reshape(-1,3); F[i]=smin(F[i].ravel(),taban(_esle(p)),.10).reshape(n[1],n[2])
    if yum: F=_bulanik(F,max(1,int(round(yum/dx/2))))
    s=np.abs(F-(aralik+kalin/2))-kalin/2; D=np.full(F.shape,dx*4,np.float32); i=np.nonzero(s<4*dx); p=(np.stack(i,1)+lo)*dx; D[i]=smax_(s[i],-A(p),pah); del F,s
    G=openvdb.FloatGrid(float(dx*4)); G.copyFromArray(np.clip(D,-dx*4,dx*4)); v,q=G.convertToQuads(isovalue=0); o=nesne(ad,(v+lo)*dx,[tuple(int(k) for k in f) for f in q]); bm=bmesh.new(); bm.from_mesh(o.data)
    if bm.calc_volume(signed=True)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces); bm.to_mesh(o.data)
    bm.free(); k=Heykel(o,h.sim); k.yumusat(w=np.ones(len(k.v)),tur=3); return k
def dis_yol(h,K,merkez,adim=.02):
    if h.bvh is None: h.yol([K[0]])
    c=np.asarray(merkez,float); Q=egri(np.asarray(K,float),max(4,int(np.linalg.norm(np.diff(K,axis=0),axis=1).sum()/adim)+1)); P=[];N=[]
    for q in Q:
        y=(q-c)/np.linalg.norm(q-c); r=h.bvh.ray_cast(Vector(c+y*50),Vector(-y))
        if r[0] is not None: P.append(r[0]); N.append(r[1])
    return np.array(P),np.array(N)
# ---- duzleme, doldurma, ayrinti
def yasla(h,nokta,normal,yum=.02,guc=1,A=None):
    """buyuk parcayi atmak icin degil (o kes_duz); sonra ayni voxel'le remesh"""
    n=np.asarray(normal,float); n/=np.linalg.norm(n); p=np.asarray(nokta,float)
    for a in ((np.array([1,1,1]),np.array([-1,1,1])) if h.sim and abs(n[0])>1e-6 else (np.array([1,1,1]),)):
        d=(h.v-p*a)@(n*a); y=smin(d,np.zeros(len(d)),yum); w=guc*(1-h.m)*(1 if A is None else ss(A(h.v),0,2*yum)); h.v-=(n*a)*((d-y)*w)[:,None]
    h.nor(); h.bvh=None
def dolgu(h,x,tur=1500,hata=1e-6):
    """sinir ve komsusu sabit kalir, ici en az bukulen yuzey olur. Donen: cozum adimi"""
    s=_agirlik(h,x)>.5; a,b=h.e.T; ic=s.copy()
    for _ in range(3): y=ic.copy(); y[b[ic[a]]]=True; y[a[ic[b]]]=True; ic=y          # hesap icin uc halka fazlasi
    k=ic[a]&ic[b]; j=np.full(len(s),-1); I=np.nonzero(ic)[0]; j[I]=np.arange(len(I)); a,b=j[a[k]],j[b[k]]; m=len(I); der=np.maximum(np.bincount(a,minlength=m)+np.bincount(b,minlength=m),1.)[:,None]; S=s[I][:,None]
    kom=lambda V:np.stack([np.bincount(a,V[b,c],m)+np.bincount(b,V[a,c],m) for c in range(3)],1); LT=lambda V:V-kom(V/der); La=lambda V:V-kom(V)/der; op=lambda V:LT(La(V*S))*S
    X=h.v[I].copy(); r=-LT(La(X))*S; p=r.copy(); q=(r*r).sum(0); q0=np.maximum(q,1e-30)
    for t in range(tur):
        Ap=op(p); al=q/np.maximum((p*Ap).sum(0),1e-30); X+=p*al; r-=Ap*al; y=(r*r).sum(0)
        if (y<q0*hata**2).all(): break
        p=r+p*(y/np.maximum(q,1e-30)); q=y
    h.v[I]=X; h.nor(); h.bvh=None; return t+1
def _duz(h,tur):
    v=h.v.copy(); a,b=h.e.T; n=len(v)
    for _ in range(tur): v=.5*v+.5*np.stack([np.bincount(a,v[b,k],n)+np.bincount(b,v[a,k],n) for k in range(3)],1)/h.der[:,None]
    return v
def belirgin(h,guc=.6,tur=12,x=None): h.v+=(h.v-_duz(h,tur))*(guc*(1-h.m)*(1 if x is None else _agirlik(h,x)))[:,None]; h.nor(); h.bvh=None
def _cati(h):
    """her noktada yuzeyle donen takim: normal, ilk komsu yonu, dik"""
    n=h.n; a,b=h.e.T; k=np.zeros(len(n),int); k[b]=a; k[a]=b; t=h.v[k]-h.v; t-=n*(t*n).sum(1)[:,None]; t/=np.maximum(np.linalg.norm(t,axis=1),1e-12)[:,None]; return np.stack([n,t,np.cross(n,t)],1)
def ayir(h,tur=40):
    """h'yi kaba forma indirir, ayrintiyi dondurur"""
    v=h.v.copy(); h.v=_duz(h,tur); h.nor(); h.bvh=None; return np.einsum('nij,nj->ni',_cati(h),v-h.v)
def geri(h,K,oran=1): h.nor(); h.v+=np.einsum('nij,ni->nj',_cati(h),K)*oran; h.nor(); h.bvh=None
def cek_bagli(h,c,delta,r):
    for m in ((1,-1) if h.sim else (1,)):
        k=np.array([m,1,1]); q=np.asarray(c,float)*k; d=np.linalg.norm(h.v-q,axis=1); ic=d<r; a,b=h.e.T; e=ic[a]&ic[b]; a,b=a[e],b[e]; g=np.zeros(len(d),bool); g[d.argmin()]=True; n=0
        while g.sum()!=n: n=g.sum(); g[b[g[a]]]=True; g[a[g[b]]]=True
        h.v+=(np.asarray(delta,float)*k)*(yumusak(d/r)*g*(1-h.m))[:,None]
    h.nor(); h.bvh=None
