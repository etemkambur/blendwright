"""Kodla sculpt fircalari (Blender arka plan, numpy).

h = Heykel(nesne)            X simetrisi acik; kapatmak icin sim=False
PN = h.yol(noktalar, yon)    firca izi: noktalari yuzeye oturtur. yon=(1,0,0) -> +X'ten bakip isin atar,
                             yon=None -> en yakin yuzey. Tek nokta da olur.
bas                          kalem baskisi: iz boyunca t=0..1 -> 0..1. Uclarda 0 olursa iz sivrilerek biter
                             lambda t: np.sin(np.pi*np.clip(t,0,1))**.8
KUTLE
h.cek(merkez, delta, r)          Grab
h.uzat(yol, r0, r1, vox)         Snake Hook: ilk nokta yuzeyde; kol, boynuz, dal. Icinde remesh eder
h.kil(PN, r, h, sert, bas)       Clay Strips (h<0 oyar). sert 0..1: duz tepe payi
h.ciz(PN, r, h, bas)             Draw: yuvarlak sirt / oyuk
h.sisir(PN, r, h, tur, bas)      Inflate: dudak, kas alti dolgunlugu
h.yumusat(c,r) | (PN=,r=) | (w=) Smooth. tur: tekrar, guc: 0..1, w: nokta agirligi (np.ones(len(h.v)) = hepsi)
CIZGI (der<0 sirt yapar)
h.kivrim(PN, r, der, sik, bas)   Crease Polish: yumusak kivrim, kenari toplar
h.cizgi(PN, r, der, sik, bas)    Crease Sharp: keskin yarik, kenari toplar
h.keskin(PN, r, der, bas)        Draw Sharp: keskin yarik, toplamaz
h.kis(PN, r, guc, tur, bas)      Pinch: derinlik vermeden iki yani toplar (guc<0 acar)
DUZLEME VE KESME
h.kazi(PN, r, guc, tur, kip, pay, n)  Scrape. kip='doldur' Fill, 'duzle' Flatten; n=(..) yonu kilitler (Trim fircasi, Plateau)
h.sirt(PN, r, aci, ust)          Scrape Multiplane: iz boyunca keskin kenar
h.kes_duz(nokta, normal, vox)    Trim Line: duzlemin normal tarafini atar
h.kes(cokgen, yon, vox, derinlik, ekle)  Trim Box/Lasso/Polyline; ekle=True parca ekler
h.kenar_bul(adet, rng)           keskin dis kenarlardan rastgele nokta (asinma icin kazi'ye ver)
MASKE
h.kilitle(PN, r, sert, guc)      boyali yer korunur (guc<0 siler); h.ters() cevirir; h.ac() kaldirir
h.maske([PN,...], r)             yalniz agirlik doner: boya ve yumusat(w=) icin, kilitlemez
DIGER
h.ortustur(parcalar, kalinlik)   pul / kiremit
h.ekle([nesneler], voxel)        sculpt ortasinda yeni parca kaynatir (boynuz, kapak, dis)
ciz_,u,w = h.takim(PN)           tek noktada yan/yukari takimi: ciz_([(a,b),...]) o noktanin cevresinde iz verir
h.remesh(voxel)                  nokta sirasi degisir, kilit tasinir
Form degisince yeni yol almadan once h.bvh=None yap.

EN: sculpt brushes (Blender background, numpy).
    h = Heykel(obj)              X symmetry on; sim=False turns it off
    PN = h.yol(points, yon)      stroke path: points snapped to the surface. yon=(1,0,0): ray cast as seen from +X; yon=None: nearest surface
    bas                          pen pressure along the stroke, t=0..1 -> 0..1
MASS    cek (grab), uzat (snake hook), kil (clay strips, h<0 carves), ciz (draw), sisir (inflate), yumusat (smooth)
LINES   kivrim (crease polish), cizgi (crease sharp, der<0 = ridge), keskin (draw sharp), kis (pinch)
FLATTEN kazi (scrape/fill/flatten), sirt (multiplane ridge), kes_duz (plane cut), kes (polygon cut/add), kenar_bul (edge points)
MASK    kilitle (protect), ters (invert), ac (clear), maske (weights only)
OTHER   ortustur (overlapping scales), ekle (weld parts), takim (local frame at a point), remesh
After the form changes set h.bvh=None before a new yol. egri(K, n) = evenly spaced Catmull-Rom curve. See references/api.md.
"""
import bpy, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

def yumusak(t):
    t=np.clip(t,0,1); return (1-t*t)**2
def plato(t,sert=.5):
    t=np.clip((t-sert)/(1-sert),0,1); return 1-t*t*(3-2*t)
def sivri(t):
    return (1-np.clip(t,0,1))**2
def egri(K,n):
    """Catmull-Rom, esit aralikli ornek"""
    K=np.asarray(K,float)
    if len(K)==1: return K
    P=np.vstack([2*K[0]-K[1],K,2*K[-1]-K[-2]]); out=[]
    for i in range(1,len(P)-2):
        t=np.linspace(0,1,24,endpoint=False)[:,None]; a,b,c,d=P[i-1:i+3]
        out.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3))
    Q=np.vstack(out+[K[-1:]]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]
    u=np.linspace(0,s[-1],n); return np.stack([np.interp(u,s,Q[:,k]) for k in range(Q.shape[1])],1)

class Heykel:
    incel=True                                         # kalem baskisi (bas) firca boyunu da kucultur: iz ucu sivrilir
    def __init__(s,obj,sim=True): s.o=obj; s.sim=sim; s.m=np.zeros(0); s.oku()
    def oku(s):
        me=s.o.data; n=len(me.vertices); a=np.empty(n*3,np.float32); me.vertices.foreach_get('co',a)
        s.v=a.reshape(-1,3).astype(float); e=np.empty(len(me.edges)*2,np.int32); me.edges.foreach_get('vertices',e)
        s.e=e.reshape(-1,2); s.der=np.bincount(s.e.ravel(),minlength=n).astype(float); s.nor(); s.bvh=None
        if len(s.m)!=n: s.m=np.zeros(n)
    def nor(s):
        me=s.o.data; me.vertices.foreach_set('co',s.v.astype(np.float32).ravel()); me.update()
        a=np.empty(len(s.v)*3,np.float32); me.vertex_normals.foreach_get('vector',a); s.n=a.reshape(-1,3).astype(float)
    def remesh(s,vox):
        s.nor(); v,m=s.v,s.m; bpy.context.view_layer.objects.active=s.o; s.o.select_set(True)
        s.o.data.remesh_voxel_size=vox; s.o.data.remesh_voxel_adaptivity=0
        bpy.ops.object.voxel_remesh(); s.oku(); s.m=np.zeros(len(s.v))
        if m.any():                                    # maske yeni aga tasinir
            T=KDTree(len(v)); [T.insert(p,i) for i,p in enumerate(v)]; T.balance(); s.m=m[[T.find(p)[1] for p in s.v]]
    def yol(s,K,yon=None,adim=.02):
        """Kontrol noktalarini yuzeye oturt. yon verilirse o yonden bakar gibi isin atar."""
        if s.bvh is None:
            s.nor(); bpy.context.view_layer.update(); s.bvh=BVHTree.FromObject(s.o,bpy.context.evaluated_depsgraph_get())
        K=np.asarray(K,float).reshape(-1,3); L=np.linalg.norm(np.diff(K,axis=0),axis=1).sum() if len(K)>1 else 0
        Q=egri(K,max(1 if len(K)==1 else 4,int(L/adim)+1)); P=[];N=[]
        for q in Q:
            if yon is None: h=s.bvh.find_nearest(Vector(q))
            else:
                y=Vector(yon).normalized(); h=s.bvh.ray_cast(Vector(q)+y*4,-y)
            if h[0] is not None: P.append(h[0]);N.append(h[1])
        P=np.array(P).reshape(-1,3); N=np.array(N).reshape(-1,3)
        if len(P)>4:                                   # el titremesini al (Stabilize Stroke)
            for _ in range(3):
                P[1:-1]=(P[:-2]+2*P[1:-1]+P[2:])/4; M=np.vstack([N[:1],N,N[-1:]]); N=(M[:-2]+2*M[1:-1]+M[2:])/4
            for _ in range(8): M=np.vstack([N[:1],N,N[-1:]]); N=(M[:-2]+2*M[1:-1]+M[2:])/4
            N/=np.linalg.norm(N,axis=1)[:,None]
        return P,N
    def _alan(s,PN,r,on=True,bas=None):
        P,N=PN; m=len(P); b=np.ones(m) if bas is None else bas(np.linspace(0,1,m))
        if s.sim: P=np.vstack([P,P*[-1,1,1]]);N=np.vstack([N,N*[-1,1,1]]);b=np.r_[b,b]
        c=np.zeros(len(s.v),bool)
        for part in ((P[:m],P[m:]) if s.sim else (P,)):
            c|=np.all((s.v>part.min(0)-r)&(s.v<part.max(0)+r),axis=1)
        i=np.nonzero(c)[0]; d=np.empty(len(i)); k=np.empty(len(i),int)
        for a in range(0,len(i),20000):
            D=((s.v[i[a:a+20000],None]-P[None])**2).sum(2); kk=D.argmin(1); k[a:a+20000]=kk; d[a:a+20000]=np.sqrt(D[np.arange(len(kk)),kk])
        # en yakin ornek degil, en yakin CIZGI PARCASI: boncuklanmayi onler
        v=s.v[i]; Pn=P[k].copy(); Nn=N[k].copy(); bn=b[k].astype(float); parca=(np.arange(len(P))//m)
        for y in (-1,1):
            j=np.clip(k+y,0,len(P)-1); j=np.where(parca[j]==parca[k],j,k); A=P[j]-P[k]; L=(A*A).sum(1)
            t=np.clip(((v-P[k])*A).sum(1)/np.maximum(L,1e-12),0,1); C=P[k]+A*t[:,None]; dd=np.linalg.norm(v-C,axis=1); g=dd<d
            d[g]=dd[g];Pn[g]=C[g];Nn[g]=(N[k]*(1-t)[:,None]+N[j]*t[:,None])[g];bn[g]=(b[k]*(1-t)+b[j]*t)[g]
        ok=d<r
        if on: ok&=(s.n[i]*Nn).sum(1)>.05          # Front Faces Only
        i,t,Pn,Nn,bn=i[ok],d[ok]/r,Pn[ok],Nn[ok],bn[ok]
        if bas is not None and s.incel: t=t/np.maximum(bn,1e-3)**.7; k=t<1; i,t,Pn,Nn,bn=i[k],t[k],Pn[k],Nn[k],bn[k]
        return i,t,Pn,Nn,bn
    def kil(s,PN,r,h,sert=.3,bas=None):               # Clay Strips; h<0 = Ctrl
        i,t,P,N,b=s._alan(PN,r,bas=bas); s.v[i]+=N*(h*plato(t,sert)*b)[:,None]; s.nor()
    def cizgi(s,PN,r,der,sik=.35,bas=None):           # Crease; der<0 = Ctrl (sirt)
        i,t,P,N,b=s._alan(PN,r,bas=bas); f=P-s.v[i]; f-=N*(f*N).sum(1)[:,None]
        s.v[i]+=-N*(der*sivri(t)*b)[:,None]+f*(sik*yumusak(t)*b*np.minimum(1,t*3))[:,None]; s.nor()
    def cek(s,c,delta,r):                             # Grab
        c=np.asarray(c,float);D=np.asarray(delta,float); w=yumusak(np.linalg.norm(s.v-c,axis=1)/r)
        if s.sim:
            m=np.array([-1,1,1]); w2=yumusak(np.linalg.norm(s.v-c*m,axis=1)/r); b=np.maximum(np.maximum(w,w2),1e-9)
            s.v+=(w[:,None]*D+w2[:,None]*(D*m))*(b/np.maximum(w+w2,1e-9))[:,None]
        else: s.v+=w[:,None]*D
    def ortustur(s,parcalar,kalinlik,geri=(0,1,0),us=1.3):
        """parcalar: [(PN tek nokta, yaricap)]. Arkadan one islenir; ondeki, arkadakinin YERINE gecer.
        geri: parcanin kalkik kenarinin baktigi yon. Nokta basina yukseklik doner (boyada ise yarar)."""
        g=np.asarray(geri,float); g/=np.linalg.norm(g); H=np.zeros(len(s.v)); HN=np.zeros_like(s.v)
        for PN,r in sorted(parcalar,key=lambda p:-float(p[0][0][0]@g)):
            i,t,P,N,b=s._alan(PN,r); q=((s.v[i]-P)@g)/r; H[i]=kalinlik*np.clip((q+1)/2,0,1)**us; HN[i]=s.n[i]
        s.v+=HN*H[:,None]; s.nor(); s.bvh=None; return H
    def maske(s,izler,r,us=1):
        w=np.zeros(len(s.v))
        for PN in izler: i,t,*_=s._alan(PN,r,on=False); w[i]=np.maximum(w[i],yumusak(t)**us)
        return w
    def yumusat(s,c=None,r=None,tur=5,guc=.5,PN=None,w=None):  # Smooth (Shift)
        if PN is not None: i,t,*_=s._alan(PN,r); w=np.zeros(len(s.v)); w[i]=yumusak(t)
        elif w is None:
            c=np.asarray(c,float); w=yumusak(np.linalg.norm(s.v-c,axis=1)/r)
            if s.sim: w=np.maximum(w,yumusak(np.linalg.norm(s.v-c*[-1,1,1],axis=1)/r))
        a,b=s.e.T; n=len(s.v); sec=(w[a]>0)|(w[b]>0); a=a[sec];b=b[sec]
        for _ in range(tur):
            o=np.stack([np.bincount(a,s.v[b,k],n)+np.bincount(b,s.v[a,k],n) for k in range(3)],1)
            m=w>0; s.v[m]+=(o[m]/s.der[m,None]-s.v[m])*(w[m]*guc)[:,None]
        s.nor()
    def ekle(s,parcalar,vox):
        import sahne
        s.nor(); m=s.m; n=len(s.v); sahne.birlestir(list(parcalar)+[s.o],s.o.name); s.m=np.zeros(0); s.oku()
        if m.any(): s.m[:n]=m                          # join ana parcanin noktalarini basta tutar
        s.remesh(vox)
    def takim(s,PN):
        """Yuzey noktasinda a: yana (+X tarafinda arkaya dogru), b: yukari"""
        p,N=PN[0][0],PN[1][0]; u=np.cross([0,0,1],N); u/=np.linalg.norm(u); w=np.cross(N,u)
        return (lambda L:s.yol([p+u*a+w*b for a,b in L])),u,w
    # --- 2. ders
    def ciz(s,PN,r,h,bas=None):
        i,t,P,N,b=s._alan(PN,r,bas=bas); s.v[i]+=N*(h*yumusak(t)*b)[:,None]; s.nor()
    def _topla(s,i,t,P,N,b,guc):
        f=P-s.v[i]; f-=N*(f*N).sum(1)[:,None]; return f*(guc*yumusak(t)*b*np.minimum(1,t*3))[:,None]
    def kivrim(s,PN,r,der,sik=.35,bas=None):
        i,t,P,N,b=s._alan(PN,r,bas=bas); s.v[i]+=-N*(der*yumusak(t)**1.5*b)[:,None]+s._topla(i,t,P,N,b,sik); s.nor()
    def keskin(s,PN,r,der,bas=None):
        i,t,P,N,b=s._alan(PN,r,bas=bas); s.v[i]-=N*(der*sivri(t)*b)[:,None]; s.nor()
    def sisir(s,PN,r,h,tur=6,bas=None):
        i,t,P,N,b=s._alan(PN,r,bas=bas); w=(h/tur*yumusak(t)*b)[:,None]
        for _ in range(tur): s.v[i]+=s.n[i]*w; s.nor()      # normal her adimda tazelenir: yanlara da siser
    def kis(s,PN,r,guc=.25,tur=4,bas=None):
        for _ in range(tur):
            i,t,P,N,b=s._alan(PN,r,bas=bas); s.v[i]+=s._topla(i,t,P,N,b,guc)
            s.nor()
    def uzat(s,yol,r0,r1,vox,ara=3):
        """yol: ilk nokta yuzeyde. r0->r1 uca dogru incelme. vox: ara remesh olcusu"""
        yol=np.asarray(yol,float); L=np.linalg.norm(np.diff(yol,axis=0),axis=1).sum(); n=max(4,int(L/(.22*(r0+r1)/2))); Q=egri(yol,n+1)
        for k in range(n):
            r=r0+(r1-r0)*k/n; c,d=Q[k],Q[k+1]-Q[k]
            for m in ((1,-1) if s.sim else (1,)):
                a=np.array([m,1,1]); w=plato(np.linalg.norm(s.v-c*a,axis=1)/r,.25); s.v+=(w*(1-s.m))[:,None]*(d*a)
            if k%ara==ara-1 or k==n-1: s.remesh(vox); s._doldur(Q[:k+2],r0,r1,n); s.remesh(vox)
        s.bvh=None
    def _doldur(s,Q,r0,r1,n):
        """Suruklenen uc incelip kurdeleye doner; ekseni cevresinde hedef kalinligi geri verir"""
        for m in ((1,-1) if s.sim else (1,)):
            E=egri(Q,len(Q)*6)*[m,1,1]; i=np.nonzero(np.all((s.v>E.min(0)-r0)&(s.v<E.max(0)+r0),axis=1))[0]; D=((s.v[i,None]-E[None])**2).sum(2); k=D.argmin(1); d=np.sqrt(D[np.arange(len(i)),k])
            u=k/(len(E)-1)*(len(Q)-1)/n; hedef=.62*(r0+(r1-r0)*u); g=np.clip(k/(len(E)-1)*(len(Q)-1)/2.5-.4,0,1); y=(s.v[i]-E[k])/np.maximum(d,1e-6)[:,None]
            s.v[i]+=y*(np.maximum(hedef-d,0)*g*(1-s.m[i]))[:,None]
        s.nor()
    # --- maske
    def kilitle(s,PN,r,sert=.6,guc=1):
        i,t,*_=s._alan(PN,r,on=False); w=np.zeros(len(s.v)); w[i]=plato(t,sert)*abs(guc); s.m=np.maximum(s.m,w) if guc>0 else s.m*(1-w)
    def ters(s): s.m=1-s.m
    def ac(s): s.m=np.zeros(len(s.v))
    # --- duzleme
    def kazi(s,PN,r,guc=.8,tur=3,kip='kazi',pay=0,n=None,sert=.5,bas=None):
        P,N=PN; k=max(1,len(P)//max(1,int(np.linalg.norm(np.diff(P,axis=0),axis=1).sum()/(.3*r)))) if len(P)>1 else 1
        J=np.arange(0,len(P),k); B=np.ones(len(P)) if bas is None else bas(np.linspace(0,1,len(P))); yon=None if n is None else np.asarray(n,float)/np.linalg.norm(n); v0=s.v.copy()
        for _ in range(tur):
            for j in J:
                for m in ((1,-1) if s.sim else (1,)):
                    a=np.array([m,1,1]); d=np.linalg.norm(s.v-P[j]*a,axis=1); i=np.nonzero(d<r)[0]; i=i[(s.n[i]@(N[j]*a))>.05]
                    if len(i)<4: continue
                    w=yumusak(d[i]/r); D=(s.n[i]*w[:,None]).sum(0) if yon is None else yon*a; D/=np.linalg.norm(D)
                    o=(s.v[i]*w[:,None]).sum(0)/w.sum() if yon is None else P[j]*a; h=(s.v[i]-o-D*pay*r)@D       # duzleme gore yukseklik
                    h=np.maximum(h,0) if kip=='kazi' else np.minimum(h,0) if kip=='doldur' else h
                    s.v[i]-=D*(h*plato(d[i]/r,sert)*guc*B[j]*(1-s.m[i]))[:,None]
            s.nor()
    def sirt(s,PN,r,aci=35,ust=0,guc=1,tur=2,bas=None):
        """aci: her yan duzlemin inis acisi (derece). ust: kenarin yuzeye gore yuksekligi"""
        P,N=PN; T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; tg=np.tan(np.radians(aci))
        for _ in range(tur):
            for m in ((1,-1) if s.sim else (1,)):
                a=np.array([m,1,1]); PP,NN,TT=P*a,N*a,T*a; i=np.nonzero(np.all((s.v>PP.min(0)-r)&(s.v<PP.max(0)+r),axis=1))[0]
                D=((s.v[i,None]-PP[None])**2).sum(2); k=D.argmin(1); d=np.sqrt(D.min(1)); g=d<r; i,k,d=i[g],k[g],d[g]; f=s.v[i]-PP[k]; f-=TT[k]*(f*TT[k]).sum(1)[:,None]
                h=(f*NN[k]).sum(1); yan=np.linalg.norm(f-NN[k]*h[:,None],axis=1); b=1 if bas is None else bas(k/(len(P)-1))
                fark=np.maximum(h-(ust-yan*tg),0)*((s.n[i]*NN[k]).sum(1)>.05); s.v[i]-=NN[k]*(fark*plato(d/r,.6)*guc*b*(1-s.m[i]))[:,None]
            s.nor()
    def kenar_bul(s,adet,rng,oran=.03):
        """Disa bakan keskin kenarlardan rastgele noktalar (tas/ahsap asinmasi icin)"""
        a,b=s.e.T; n=len(s.v); o=np.stack([np.bincount(a,s.v[b,k],n)+np.bincount(b,s.v[a,k],n) for k in range(3)],1)/s.der[:,None]
        c=((s.v-o)*s.n).sum(1); return s.v[rng.choice(np.nonzero(c>=np.quantile(c,1-oran))[0],adet)]
    # --- kesme
    def _bool(s,o,ekle,vox):
        s.nor(); m=s.o.modifiers.new("kes",'BOOLEAN'); m.operation='UNION' if ekle else 'DIFFERENCE'; m.object=o
        try: m.solver='MANIFOLD'                       # kapali aglarda EXACT'ten cok hizli
        except TypeError: m.solver='EXACT'
        bpy.context.view_layer.objects.active=s.o; bpy.ops.object.modifier_apply(modifier=m.name); me=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me); s.oku(); s.remesh(vox)
    def kes(s,cokgen,yon,vox,derinlik=20,ekle=False):
        """cokgen: bakis duzleminde noktalar, yon: bakis yonu; derinlik: cokgenin iki yanina toplam uzunluk"""
        import sahne                                       # sahne de heykel'i cagirir; dongu olmasin
        C=np.asarray(cokgen,float); y=np.asarray(yon,float); y/=np.linalg.norm(y)
        for m in ((1,-1) if s.sim else (1,)):
            a=np.array([m,1,1]); c,z=C*a,y*a*derinlik/2; k=len(c)
            s._bool(sahne._kapat(sahne.nesne("kesici",np.vstack([c-z,c+z]),[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(j,(j+1)%k,k+(j+1)%k,k+j) for j in range(k)])),ekle,vox)
    def kes_duz(s,nokta,normal,vox):
        n=np.asarray(normal,float); n/=np.linalg.norm(n); u=np.cross(n,[0,0,1] if abs(n[2])<.9 else [1,0,0]); u/=np.linalg.norm(u); w=np.cross(n,u); p=np.asarray(nokta,float); b=10
        s.kes([p+n*b+(-u-w)*b,p+n*b+(u-w)*b,p+n*b+(u+w)*b,p+n*b+(w-u)*b],n,vox,derinlik=2*b)

def _korumali(ad):                                     # kilitli yer hicbir fircadan etkilenmez
    asil=getattr(Heykel,ad)
    def f(s,*a,**k):
        if not s.m.any(): return asil(s,*a,**k)
        v0=s.v.copy(); r=asil(s,*a,**k); s.v=v0+(s.v-v0)*(1-s.m)[:,None]; s.nor(); return r
    f.__name__=ad; f.__doc__=asil.__doc__; return f
for _a in ("ciz","kivrim","keskin","sisir","kis","kil","cizgi","cek","yumusat","ortustur"): setattr(Heykel,_a,_korumali(_a))
