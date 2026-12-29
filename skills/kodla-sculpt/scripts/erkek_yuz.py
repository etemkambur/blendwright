"""Erkek yuzu: kas kemeri, elmacik, cene ve ayri halka olarak dikilen goz kapagi. Anlatim: references/kafa.md, ornek: ornek_erkek_yuz.py
Birim: cene z=-1, tepe z=+1, on yuz -Y; 1 birim ~ 11,5 cm. kafa_yuz.yuz_kur("erkek")in yerini alir; oteki tipler hala yuz_kur ile kurulur.
o,N,c = erkek_yuz()                 onaylanan yuz: o kafa, N kafa + goz nesneleri, c goz merkezi
o,N,c = erkek_yuz(govde=dict(sakal=.2), goz=dict(iris=(.06,.16,.22)), asim=0)
h,c   = govde_kur(**ayar)            gozsuz kafa: tek yuzey + burun, kulak, agiz + deri rengi
G     = goz_tak(h.o,c,**ayar)        goz ve kapak; doner: goz nesneleri. Kafa agi yenilenir, eski h kullanilmaz

EN: male face: brow ridge, cheekbone, jaw, eyelids as separate rings. Guide: references/kafa.md, example: ornek_erkek_yuz.py
Units: chin z=-1, crown z=+1, face to -Y.
o,N,c = erkek_yuz(govde={}, goz={}, asim=1.)   o head, N head + eye objects, c eye centre
h,c = govde_kur(...)   head without eyes        G = goz_tak(h.o, c, ...)   eyes and lids (rebuilds the head mesh)
"""
from kafa_yuz import *
from agiz import mix
import agiz as AG,goz_cevresi as GC,time
from mathutils.bvhtree import BVHTree; from mathutils.kdtree import KDTree
# ---------------- alan: yarim kafa izgarasi
YG=-.830; DERI=.045; PAY=.20          # glabella kemiginin onu, deri kalinligi, kutu payi
class Izgara:
    def __init__(s,dx=.0125,lo=(0,-1.08,-1.80),hi=(1.25,1.10,1.10)):
        s.dx=dx; s.lo=np.round(np.asarray(lo)/dx).astype(int); s.n=np.round(np.asarray(hi)/dx).astype(int)-s.lo+1; ax=[((s.lo[i]+np.arange(s.n[i]))*dx).astype(np.float32) for i in range(3)]; s.a=np.stack(np.meshgrid(*ax,indexing='ij'),-1).reshape(-1,3)
    def tam(s,F): F=F.reshape(tuple(s.n)); return np.concatenate([F[:0:-1],F],0)
    def orgu(s,F):
        A=np.clip(s.tam(F),-s.dx*4,s.dx*4).astype(np.float32); A[:,:,0]=s.dx*4; G=openvdb.FloatGrid(float(s.dx*4)); G.copyFromArray(A); v,q=G.convertToQuads(isovalue=0); return (v+[-(s.n[0]-1),s.lo[1],s.lo[2]])*s.dx,q
    def oku(s,F):
        """alani herhangi bir noktada okuyan islev (uc yonlu dogrusal ara deger), |x| ile"""
        F=F.reshape(tuple(s.n))
        def f(p):
            q=np.c_[np.abs(p[:,0]),p[:,1:]]/s.dx-s.lo; q=np.clip(q,0,np.array(s.n)-1.001); i=q.astype(int); t=q-i; r=0
            for a in (0,1):
                for b in (0,1):
                    for c in (0,1): r=r+F[i[:,0]+a,i[:,1]+b,i[:,2]+c]*(t[:,0] if a else 1-t[:,0])*(t[:,1] if b else 1-t[:,1])*(t[:,2] if c else 1-t[:,2])
            return r
        return f
def yer(a,lo,hi,f,dis=9.):
    """f yalniz kutu icinde hesaplanir"""
    m=np.all((a>=np.asarray(lo,np.float32)-PAY)&(a<=np.asarray(hi,np.float32)+PAY),axis=1); o=np.full(len(a),dis,np.float32); i=np.flatnonzero(m); o[i]=f(a[i].astype(float)); return o
def pchip(x,Y,q):
    """satir satir (son eksen) tasmasiz C1 ara deger"""
    h=np.diff(x); d=np.diff(Y,axis=-1)/h; m=np.zeros_like(Y); a,b=d[...,:-1],d[...,1:]; w1,w2=2*h[1:]+h[:-1],h[1:]+2*h[:-1]; ok=a*b>0; m[...,1:-1]=np.where(ok,(w1+w2)/(w1/np.where(ok,a,1)+w2/np.where(ok,b,1)),0); m[...,0]=d[...,0]; m[...,-1]=d[...,-1]
    k=np.clip(np.searchsorted(x,q)-1,0,len(h)-1); t=(q-x[k])/h[k]; H=h[k]; return (1+2*t)*(1-t)**2*Y[...,k]+t*(1-t)**2*H*m[...,k]+t*t*(3-2*t)*Y[...,k+1]+t*t*(t-1)*H*m[...,k+1]
def nesne_yap(H,F,ad='kafa',tur=2):
    v,q=H.orgu(F); o=nesne(ad,v,[tuple(int(i) for i in k) for k in q]); bm=bmesh.new(); bm.from_mesh(o.data)
    if bm.calc_volume(signed=True)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces); bm.to_mesh(o.data)
    bm.free(); h=Heykel(o); tur and h.yumusat(w=np.ones(len(h.v)),tur=tur); h.bvh=None; return h
def otur(h,f,w,tur=2,e=.004):
    """noktalari alanin sifir yuzeyine ceker; w: nokta agirligi"""
    for _ in range(tur):
        i=np.nonzero(w>0)[0]; p=h.v[i]; d=f(p); g=np.stack([(f(p+u)-f(p-u))/(2*e) for u in np.eye(3)*e],1); h.v[i]-=(np.clip(d/np.maximum((g*g).sum(1),.3),-.05,.05)*w[i])[:,None]*g
    h.nor(); h.bvh=None
# ---------------- bicim: uc egri (on, yan, arka) + adli parcalar. Eksen (0,-.10) cevresinde her aci ve yukseklik icin uzaklik
Z0=[1.0,.9,.8,.6,.4,.2,0,-.3,-.6,-.85,-1.05]
ON_=[0,.32,.48,.64,.715,.74,.735,.745,.76,.735,.66]; YAN_=[0,.34,.48,.61,.655,.645,.63,.60,.54,.47,.38]; ARKA_=[0,.57,.71,.85,.93,.94,.89,.76,.67,.66,.66]
# ad: (aci, z, aci genisligi, z genisligi, egim: aci basina z, miktar). Miktar + ise disari
PARCA=dict(kas_ic=(15,.222,8.5,.050,.0030,.042),glabella=(0,.205,8,.060,0,.013),alin_tumsek=(27,.60,12,.11,0,.008),kas_dis=(32,.172,10,.062,-.0032,.043),sakak=(56,.24,13,.16,0,-.030),goz_yatagi=(17,.045,9,.070,0,-.055),elmacik=(38,-.17,13,.105,.0022,.035),elma_on=(24,-.30,10,.10,0,.012),yanak_cukuru=(52,-.50,12,.13,0,-.020),agiz_kavisi=(0,-.490,17,.115,0,.073),cene_ucu=(0,-.835,17,.085,0,.042),cene_yani=(40,-.84,13,.12,0,-.028),cigneme=(74,-.48,12,.13,0,.021),alin_yani=(46,.68,16,.24,0,-.045),arka_yan=(127,.45,22,.42,0,.058),burun_yani=(20,-.17,8,.13,0,-.050),cene_dar=(56,-.93,18,.10,0,-.075),pinar_cukuru=(11,.03,4.5,.075,0,-.040))
def kubik(x,X,Y):
    'dogal kubik egri: koseli gecis (yatay bant) birakmaz'
    X,Y=np.array(X,float),np.array(Y,float); h=np.diff(X); n=len(X); A=np.eye(n); r=np.zeros(n)
    for i in range(1,n-1): A[i,i-1:i+2]=[h[i-1],2*(h[i-1]+h[i]),h[i]]; r[i]=6*((Y[i+1]-Y[i])/h[i]-(Y[i]-Y[i-1])/h[i-1])
    M=np.linalg.solve(A,r); i=np.clip(np.searchsorted(X,x)-1,0,n-2); a,b=(X[i+1]-x)/h[i],(x-X[i])/h[i]; return a*Y[i]+b*Y[i+1]+((a**3-a)*M[i]+(b**3-b)*M[i+1])*h[i]**2/6
def yaricap(th,z,P=None,n=2.25):
    P={**PARCA,**(P or {})}; u=lambda q:np.sqrt(np.maximum(1-np.asarray(q,float),0)); f,s,b=(kubik(u(z),u(Z0),k) for k in (ON_,YAN_,ARKA_)); t=np.radians(th); c,q=np.abs(np.cos(t)),np.sin(t); on=t<=np.pi/2; m=np.where(on,n,2.1); d=np.maximum(np.where(on,f,b),1e-6); R=((c/d)**m+(q/np.maximum(s,1e-6))**m)**(-1/m)
    for a0,z0,ga,gz,eg,k in P.values(): R=R+k*np.exp(-.5*((th-a0)/ga)**2-.5*((z-z0-eg*(th-a0))/gz)**2)*(np.asarray(z)<.99)
    return R
EKSEN=-.10; TH=[0,5,11,17,24,31,38,46,55,66,80,95,115,140,180]
def tablo(P=None): return {float(z):[float(yaricap(float(t),float(z),P)) for t in TH] for z in np.r_[1.0,np.arange(.97,-1.06,-.03)]}
CENE_ALTI=np.array([(-1.1,-.930),(-.80,-.978),(-.66,-.975),(-.45,-.905),(-.28,-.80),(-.12,-.67),(.02,-.52),(.14,-.42),(.40,-.36),(.80,-.20),(1.1,-.1)])          # cene alti -> cene kosesi -> kulak memesi -> ense
class Kutup:
    """satirlar u=sqrt(1-z) uzerinde aralanir: tepe kendiliginden yuvarlak kapanir"""
    def __init__(s,KT,sz=2.4,st=2.6,hu=.008,ht=1.5):
        z=np.array(sorted(KT,reverse=True)); u=np.sqrt(np.maximum(1-z,0)); T=np.array([KT[k] for k in z],float); s.hu,s.ht=hu,ht; U=np.arange(0,u[-1],hu); t=np.arange(0,180+ht/2,ht); G=pchip(np.array(TH,float),pchip(u,T.T,U).T,t)
        n=int(4*st)+1; k=np.exp(-.5*(np.arange(-n,n+1)/st)**2); k/=k.sum(); P=np.pad(G,((0,0),(n,n)),mode='reflect'); G=np.apply_along_axis(lambda v:np.convolve(v,k,'valid'),1,P)
        n=int(4*sz)+1; k=np.exp(-.5*(np.arange(-n,n+1)/sz)**2); k/=k.sum(); P=np.pad(G,((n,n),(0,0)),mode='reflect',reflect_type='odd'); s.G=np.apply_along_axis(lambda v:np.convolve(v,k,'valid'),0,P)
    def __call__(s,p):
        x,y,z=p.T; r=np.hypot(x,y-EKSEN); th=np.degrees(np.arctan2(np.abs(x),-(y-EKSEN))); u=np.sqrt(np.maximum(1-z,1e-4)); G=s.G
        i=np.clip(u/s.hu,0,G.shape[0]-1.001); j=np.clip(th/s.ht,0,G.shape[1]-1.001); a,b=i.astype(int),j.astype(int); q,w=i-a,j-b; A,B,C,D=G[a,b],G[a,b+1],G[a+1,b],G[a+1,b+1]
        R=(A*(1-w)+B*w)*(1-q)+(C*(1-w)+D*w)*q; gt=((B-A)*(1-q)+(D-C)*q)/np.radians(s.ht)/np.maximum(R,.15); gz=((C-A)*(1-w)+(D-B)*w)/s.hu/(2*u)
        return np.maximum((r-R)/np.sqrt(1+np.minimum(gt*gt+gz*gz,60)),z-1.0)
def deri(H,parca=None,boyun=1.06):
    a=H.a; K=Kutup(tablo(parca)); F=yer(a,(0,-1.05,-1.12),(.95,1.05,1.05),K)
    i=np.flatnonzero((F<8)&(a[:,2]<.1)); p=a[i].astype(float); y,z=p[:,1],p[:,2]; zt=pchip(CENE_ALTI[:,0],CENE_ALTI[:,1][None],y)[0]; e=(pchip(CENE_ALTI[:,0],CENE_ALTI[:,1][None],y+.02)[0]-pchip(CENE_ALTI[:,0],CENE_ALTI[:,1][None],y-.02)[0])/.04
    zt=zt+.085*ss(np.abs(p[:,0]),.10,.34)*(1-ss(y,-.55,-.25)); F[i]=smax_(F[i],(zt-z)/np.sqrt(1+e*e),.055+.045*ss(y,-.45,.1))
    # boyun: onaylanan kafadaki kurgu, ense .03 onde
    k=boyun; i=np.flatnonzero(a[:,2]<.02); b=a[i].astype(float); f=F[i]; f=smin(f,zincir(b,[(0,-.44,-.79),(0,-.20,-.80)],[.165,.22],4,olcu=(1.25,1,1)),.07)
    for Q,r,n,o,kk in [([(0,.37,-1.95),(0,.27,-1.60),(0,.155,-1.22),(0,.115,-.86),(0,.13,-.40)],np.array([.49,.46,.435,.42,.41])*k,20,(1.0,1.02,1),.15),([(.12,.52,-.24),(.19,.41,-.74),(.38,.40,-1.24),(.80,.37,-1.60),(1.20,.34,-1.84)],[.09,.13,.17,.20,.22],20,None,.16),([(.42,.25,-.26),(.375,.185,-.70),(.318,.02,-1.12),(.185,-.125,-1.48),(.06,-.165,-1.74)],[.105,.098,.090,.070,.052],20,None,.14),([(.32,.30,-.26),(.285,.26,-.70),(.26,.24,-1.15)],[.16,.165,.17],8,None,.14),([(0,-.185,-1.10),(0,-.215,-1.20),(0,-.16,-1.40),(0,-.10,-1.7)],[.055,.075,.07,.08],12,(1.2,1,1),.09)]:
        f=smin(f,zincir(b,Q,r,n,olcu=o) if o else zincir(b,Q,r,n),kk)
    f=smin(f,yumru(b,(0,.27,-2.02),(1.30,.52,.50)),.16); F[i]=smax_(np.maximum(f,-1.72-b[:,2]),(np.sqrt((b[:,0]/1.0)**2+((b[:,1]-.24)/.66)**2)-1)*.66-np.maximum(b[:,2]+1.30,0)*2,.05); return F
# ---------------- kisilik: burun-agiz kivrimi, goz yasi olugu, sakal koku, asimetri
def _imza(x,z,K,n=60):
    'egriye isaretli uzaklik (+ = yanak tarafi) ve egri orani'
    Q=egri(np.array(K,float),n); p=np.c_[x,z]; D=((p[:,None]-Q[None])**2).sum(2); k=D.argmin(1); L=len(Q)-1; en=np.full(len(p),9.); S=np.zeros(len(p)); R=np.zeros(len(p))
    for j in (np.clip(k-1,0,L-1),np.clip(k,0,L-1)):          # en yakin NOKTA degil en yakin PARCA: yoksa yuzeyde ince dalga kalir
        a,e=Q[j],Q[j+1]-Q[j]; q=np.clip(((p-a)*e).sum(1)/(e*e).sum(1),0,1); f=p-a-q[:,None]*e; u=np.linalg.norm(f,axis=1); m=u<en; en[m]=u[m]; S[m]=(np.sign(e[:,0]*f[:,1]-e[:,1]*f[:,0])*u)[m]; R[m]=((j+q)/L)[m]
    return S,en,R
def etler(h,kivrim=.010,oluk=.003,kanat=.0055):
    v=h.v; i=np.nonzero((v[:,1]<-.45)&(v[:,2]<.05)&(v[:,2]>-.80))[0]; x,z=np.abs(v[i,0]),v[i,2]; yan=np.where(v[i,0]>0,1.,.72)
    s,d,t=_imza(x,z,[(.165,-.325),(.205,-.400),(.262,-.500),(.295,-.600)]); uc=ss(t,.0,.35)*(1-ss(t,.45,.95)); u=np.where(s>=0,ss(s,-.022,.050)*np.exp(-(np.maximum(s-.05,0)/.10)**2),ss(s,-.022,.050)); m=kivrim*yan*uc*u*(d<.32)
    s2,d2,t2=_imza(x,z,[(.165,-.045),(.215,-.105),(.285,-.140)]); m-=oluk*np.exp(-(d2/.028)**2)*np.sin(np.pi*np.clip(t2,.04,.96))**.8
    s3,d3,t3=_imza(x,z,[(.070,-.292),(.088,-.254),(.122,-.236),(.153,-.258),(.161,-.305),(.152,-.352)]); m-=kanat*np.exp(-(d3/.026)**2)*np.sin(np.pi*np.clip(t3,.05,.97))**.6*(v[i,1]<-.72)          # kanat olugu: kanadi uctan ve yanaktan ayirir
    v[i]+=h.n[i]*m[:,None]; h.o.data.vertices.foreach_set('co',h.v.astype(np.float32).ravel()); h.o.data.update(); h.oku(); h.nor(); h.bvh=None
    w=np.zeros(len(h.v)); w[i]=np.exp(-(d/.05)**2)*uc; h.yumusat(w=w,tur=40,guc=.5); print('ETLER en cok %.4f'%np.abs(m).max())
def _dalga(p,tohum,n=26,f=7.):
    r=np.random.default_rng(tohum); K=r.normal(size=(n,3))*f; F=r.uniform(0,6.28,n); return sum(np.sin(p@k+q) for k,q in zip(K,F))/np.sqrt(n/2)
def canli_boya(h,sakal=.42):
    a=h.o.data.color_attributes['Renk']; C=np.empty(len(h.v)*4,np.float32); a.data.foreach_get('color',C); C=C.reshape(-1,4); c=C[:,:3].astype(float); v=h.v; x,y,z=np.abs(v[:,0]),v[:,1],v[:,2]
    dudak=1-ss(np.hypot(x/.245,(z+.565)/.085),.80,1.15); ust=.55*ss(z,-.545,-.50)*(1-ss(z,-.445,-.405))*(1-ss(x,.17,.27)); alt=1-ss(z,-.72+.30*ss(x,.20,.62),-.46+.40*ss(x,.20,.62)); m=np.maximum(ust,alt*(.75+.25*(1-ss(x,.1,.35))))*(1-dudak)*ss(z,-1.22,-1.02)*(1-ss(y,-.12,.06))*np.clip(.86+.14*_dalga(v,5,f=16.),0,1)*sakal
    g=(c@[.3,.55,.15])[:,None]; c=c*(1-m[:,None])+(g+(c-g)*.62)*np.array([.70,.72,.76])*m[:,None]          # kil koku: doygunluk ve parlaklik duser, mavi boya surulmez
    q=_dalga(v,2)[:,None]; c*=1+q*np.array([.010,.030,.026]); C[:,:3]=np.clip(c,0,1); a.data.foreach_set('color',C.ravel())
def asimetri(p,k=1.):
    'asimetri: + x = kisinin bir yani. 0,01 birim ~ 1,15 mm'
    x,y,z=p.T; r=lambda a,b,u,w,i=.25:1-ss(np.hypot((x-a)/u,(z-b)/w),i,1.); on=1-ss(y,-.45,-.05); D=np.zeros_like(p)
    D[:,2]+=.013*r(.29,.215,.27,.13)*on; D[:,2]-=.007*r(-.28,.045,.34,.34,.44)*on          # bir kas yukarida, oteki goz biraz asagida (goz cevresi birlikte tasinir)
    D[:,0]+=.011*r(0,-.31,.24,.24,.15)*on; D[:,2]+=.010*r(.20,-.565,.16,.13,.1)*on          # burun ucu yana, bir agiz kosesi yukari
    b=r(-.46,-.20,.26,.24,.1)*on; D[:,0]-=.007*b; D[:,1]-=.005*b; D[:,0]-=.008*r(0,-.92,.60,.42,.1)*on; return D*k          # bir elmacik dolgun, cene ucu yana
def carpit(o,G,k):
    for q in [o]+list(G):
        n=len(q.data.vertices); c=np.empty(n*3,np.float32); q.data.vertices.foreach_get('co',c); M=np.array(q.matrix_world); w=c.reshape(-1,3)@M[:3,:3].T+M[:3,3]; d=asimetri(w,k); w=(w+d-M[:3,3])@np.linalg.inv(M[:3,:3]).T; q.data.vertices.foreach_set('co',w.astype(np.float32).ravel()); q.data.update()
        if q is o: print('ASIMETRI en cok %.4f'%np.linalg.norm(d,axis=1).max())
# ---------------- gozsuz kafa
def derinlik(h):
    'burunsuz, agizsiz yuzun one cikintisi: agiz ve burun buna gore oturur'
    from mathutils.bvhtree import BVHTree
    T=BVHTree.FromPolygons([tuple(v) for v in h.v],[tuple(p.vertices) for p in h.o.data.polygons]); X=np.linspace(-.6,.6,121); Z=np.linspace(-1.1,.1,121); D=np.array([[-(T.ray_cast(Vector((x,-3,z)),Vector((0,1,0)))[0] or Vector((0,-.2,0))).y for z in Z] for x in X]); D=(D+D[::-1])/2
    def f(x,z):
        u=np.clip((x+.6)/.01,0,119.999); w=np.clip((z+1.1)/.01,0,119.999); i,j=u.astype(int),w.astype(int); p,q=u-i,w-j; return (D[i,j]*(1-p)+D[i+1,j]*p)*(1-q)+(D[i,j+1]*(1-p)+D[i+1,j+1]*p)*q
    return f
KAS_YOLU=[(.105,.146),(.20,.168),(.34,.186),(.435,.166),(.500,.112)]          # boyali kas: kuyrugu sakaga tasmaz
GOVDE=dict(gx=.28,gz=.045,korn=.094,dz=.056,kok=.838,uc=1.025,uc_yuk=.008,kemer=.012,kanat_en=.136,burun_alt=.049,az=-.558,ust_dol=.042,boyun=1.06,sakal=.5,vox=.011,dx=.0125)
def govde_kur(burun={},kulak={},agiz={},parca={},boya={},**ayar):
    """gozsuz kafa. ayar: GOVDE (onaylanan olculer). burun, kulak, agiz: o modulun ayarlari. parca: {PARCA adi: miktar}. boya: ten_boya ayarlari (ten, kas, kas_en). Doner: Heykel, goz merkezi"""
    t0=time.time(); sure=lambda m:print('%-10s %.0f sn'%(m,time.time()-t0),flush=True); a={**GOVDE,**ayar}; assert not set(a)-set(GOVDE),'bilinmeyen ayar: %s'%(set(a)-set(GOVDE)); assert not set(parca)-set(PARCA),'bilinmeyen parca: %s'%(set(parca)-set(PARCA)); P={**PARCA,**{k:(*PARCA[k][:5],x) for k,x in parca.items()}}; gx,gz,dz=a['gx'],a['gz'],a['dz']
    BK=dict(kok=a['kok'],uc=a['uc'],et=.012,pinar=.004,kok_z=.035+dz*.8,uc_z=-.326+dz+a['uc_yuk'],kanat_z=-.364+dz,taban_z=-.421+dz,kanat_en=a['kanat_en'],alt=a['burun_alt'],kemer=a['kemer'],kanat_kal=.029,oluk=.040,delik=1.12,delik_z=.007,direk=.022,uc_en=.050); AK=dict(z=a['az'],ust_dol=a['ust_dol'],alt_dol=.042,ust=.066,alt=.090)
    H=Izgara(a['dx']); F=deri(H,P,a['boyun']); f=H.oku(F); sure('alan'); h=nesne_yap(H,F,tur=2); h.remesh(a['vox']); h.yumusat(w=np.ones(len(h.v)),tur=2); h.bvh=None; sure('ag')
    c0=np.array([gx,YG-DERI+a['korn']+1.094*.105,gz])
    DR=derinlik(h); _alan=AG.alan; DUZ=dict(ust_dol=0,alt_dol=0,kose_cukur=0,kose_kabar=0,cene_oluk=0,filtrum=0,kenar=0,cizgi=0,on=0)
    def alan_(x,z,A): return DR(np.asarray(x,float),np.asarray(z,float))+A['on']*AG.G(z-A['z'],.12)+_alan(x,z,{**A,'on':0})-_alan(x,z,{**A,**DUZ})          # dudak = alttaki yuz + kabarti; kendi derinligini dayatmaz
    dy=lambda z:float(DR(np.zeros(1),np.array([z]))[0]); BK['taban']=dy(BK['taban_z'])
    B=burun_kur(h,'sade',**{**BK,**burun}); sure('burun'); K=kulak_kur(h,'sade',**{'boy':.90,'don':37,**kulak}); sure('kulak'); AG.alan=alan_
    try: A=agiz_kur(h,'sade',**{**AK,**agiz}); sure('agiz')
    finally: AG.alan=_alan
    # siklastirma ve parca kaynaklari kas/elmacik kenarini yumusatti: parcalarin disinda kalan deri alana geri oturur
    v=h.v; x,z=np.abs(v[:,0]),v[:,2]; r=np.hypot((x-gx)/.205,(z-gz-.005)/np.where(z>gz,.125,.135)); w=np.ones(len(v)); w*=ss(np.hypot(x/.215,(z+.225)/.24),.90,1.45)*np.where(z>-.05,ss(x/.13+np.maximum(z-.09,0)/.10,.75,1.2),1); w*=ss(np.hypot(x/.285,(z+.578)/.145),.95,1.75); w*=1-ss(v[:,1],-.14,-.04); w*=ss(z,-.98,-.90)
    otur(h,f,w,tur=2); h.yumusat(w=np.clip(4*w*(1-w),0,1),tur=30); v=h.v; gg=lambda x,z,rx,rz:(1-ss(np.hypot((np.abs(v[:,0])-x)/rx,(v[:,2]-z)/rz),.45,1.))*(v[:,1]<-.5); h.yumusat(w=gg(.215,-.175,.075,.060),tur=90,guc=.5); etler(h); sure('otur')
    n_=len(h.v); S=dict(m=np.zeros(n_),yan=np.zeros(n_),du=np.full(n_,9.),dl=np.full(n_,9.),kt=np.zeros(n_),U=np.zeros(n_),oy=np.zeros(n_),et=np.zeros(n_),kapali=False,ak=0)
    ten_boya(h,S,c0,**{'kas_yol':KAS_YOLU,**boya}); dudak_boya(h,A); burun_boya(h,B); kulak_boya(h,K); canli_boya(h,a['sakal']); kirik(h.o); sifir_temizle(h.o); h.o.name='kafa'; sure('govde bitti'); return h,c0
# ---------------- goz ve kapak
GOZ=dict(yan=14.,R=.105,kal_ust=.14,kal_alt=.12,yas=.065,etek=.80,kat=.92,kat_der=.045,ust_et=1.15,alt_et=.84,ust=.80,alt=.96,pre=.025,alt_kat=.010,uc=.05,alt_gen=.62,kose_en=.32,ten0=.62,k1=0.,k2=0.,ic_der=.36,dis_der=.42,kose_s=.60,dis_sol=.60,kirpik=.085,kas_yum=4,dikis=4,katgen=.20)
def goz_tak(o,c,iris=(.10,.055,.025),**ayar):
    """o: gozsuz kafa (govde_kur), c: goz merkezi. Kapak yuzeye kesik degil, goz kuresini saran kalin kenarli ayri halkadir; deligi acilan tene dikilir.
    Cerceve: u disa, w yukari, f one, birim goz yaricapi. Halka sirasi: cep - kenar - kapak - katlanti - ust et - ten"""
    Y={**GOZ,**ayar}; assert not set(Y)-set(GOZ),'bilinmeyen ayar: %s'%(set(Y)-set(GOZ)); t0=time.time(); sure=lambda m:print('%-8s %.0f sn'%(m,time.time()-t0),flush=True)
    R=Y['R']; c=np.asarray(c,float); yan=np.radians(Y['yan']); U_=np.array([np.cos(yan),np.sin(yan),0]); F_=np.array([np.sin(yan),-np.cos(yan),0]); W_=np.array([0,0,1.])
    me=o.data; n=len(me.vertices); V=np.empty(n*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3).astype(float); CR=np.empty(n*4,np.float32); me.color_attributes['Renk'].data.foreach_get('color',CR); CR=CR.reshape(-1,4)
    Q=[tuple(p.vertices) for p in me.polygons]
    ed=np.empty(len(me.edges)*2,np.int32); me.edges.foreach_get('vertices',ed); ed=ed.reshape(-1,2); dr=np.bincount(ed.ravel(),minlength=n)[:,None]; bw=((V[:,1]<0)&(V[:,2]>c[2]+.02)&(V[:,2]<c[2]+.36))[:,None]*.6
    for _ in range(int(Y['kas_yum'])):          # kas boyasinin kenari ag adimi kadar tirtikli kaliyordu
        tp=np.stack([np.bincount(ed[:,0],CR[ed[:,1],k],n)+np.bincount(ed[:,1],CR[ed[:,0],k],n) for k in range(4)],1)/np.maximum(dr,1); CR=(CR+(tp-CR)*bw).astype(np.float32)
    UST=[(-1.27,-.27),(-1.07,-.10),(-.80,.115),(-.50,.275),(-.15,.340),(.25,.295),(.60,.165),(.88,.015),(1.08,-.10)]; ALT_=[(-1.27,-.27),(-1.02,-.325),(-.65,-.415),(-.20,-.50),(.20,-.52),(.55,-.445),(.85,-.28),(1.08,-.10)]
    g=lambda t,s:np.exp(-(t/s)**2)
    _ko=lambda K:[(u,(w0:=np.interp(u,[-1.27,1.08],[-.27,-.10]))+(w-w0)*k) for (u,w),k in zip(K[0],[K[1]]*len(K[0]))]
    UST,ALT_=_ko((UST,Y['ust'])),_ko((ALT_,Y['alt']))
    def yayla(K,m):
        P=egri(np.asarray(K,float),900); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; t=np.linspace(0,1,m); t=t-.11*np.sin(2*np.pi*t)/(2*np.pi)*1.2; t=(t-t[0])/(t[-1]-t[0]); return np.c_[np.interp(t*d[-1],d,P[:,0]),np.interp(t*d[-1],d,P[:,1])]
    def kabuk(u,w,kal):
        'goz kuresinin ustundeki kapak: kureyi izler, kenara dogru teget ayrilir; korneanin kabarigini da orter'
        r=np.hypot(u,w); q=1+kal; r0=Y['etek']*q; z0=np.sqrt(q*q-r0*r0); z=np.where(r<r0,np.sqrt(np.maximum(q*q-r*r,0)),z0-(r-r0)*r0/z0); return GC.smax(z,np.where(r<GC.KR+kal,GC.KD+np.sqrt(np.maximum((GC.KR+kal*.75)**2-r*r,0)),-3),.06)
    def kur(yon):
        m=420; u1=yayla(UST,m); u1[:,1]=np.where(1,u1[:,1],0); a1=yayla(ALT_,m); M=np.r_[u1,a1[::-1][1:-1]]; N=len(M); s=np.r_[np.linspace(0,1,m),np.linspace(1,0,m)[1:-1]]; ustm=np.r_[np.ones(m),np.zeros(m-2)]
        fi=np.r_[np.linspace(np.pi,0,m),-np.linspace(0,np.pi,m)[1:-1]]; B=np.c_[-.06+2.02*np.cos(fi),-.06+1.55*np.sin(fi)]
        kose=np.minimum(s,1-s); G=np.where(ustm>0,.5+.5*ss(kose,0,.10),.5-.5*ss(kose,0,.10))          # koselerde iki kapak birbirine erir
        D=B-M; L=np.linalg.norm(D,axis=1); D/=L[:,None]
        dar=ss(s,.0,.10)*(1-ss(s,.93,1.)); d0=(1-G)*Y['yas']*(.35+.65*dar); geri=G*.02          # on kenar: altta biraz asagida (yas cizgisi gorunur), ustte ayni hizada
        dc=np.interp(s,[0,.12,.38,.70,.90,1],[.10,.19,.265,.24,.17,.13])*Y['kat']; ks=ss(s,.02,.14)*(1-ss(s,Y['dis_sol'],.97))
        t=np.linspace(0,1,170)[None]**1.75; d=d0[:,None]+(L-d0)[:,None]*t; P=M[:,None]+D[:,None]*d[...,None]; u,w=P[...,0],P[...,1]; e=d-d0[:,None]
        # ten: kafanin bu gozun onundeki yuzeyi
        sel=(np.abs(V-c*[yon,1,1])<R*np.array([3.2,3.,3.2])).all(1); ix=np.flatnonzero(sel); tr=-np.ones(n,int); tr[ix]=np.arange(len(ix)); FQ=[tuple(tr[k] for k in q) for q in Q if all(sel[k] for k in q)]; Lq=(V[ix]*[yon,1,1]-c)/R; Lq=np.c_[Lq@U_,Lq@W_,Lq@F_]; T=BVHTree.FromPolygons([tuple(q) for q in Lq],FQ)
        ten=np.array([(lambda h:h[0].z if h[0] else np.nan)(T.ray_cast(Vector((x,y,4)),Vector((0,0,-1)))) for x,y in zip(u.ravel(),w.ravel())]).reshape(u.shape); print('ten bosluk',int(np.isnan(ten).sum())); ten=np.where(np.isnan(ten),0,ten)
        ku,ka=kabuk(u,w,Y['kal_ust']),kabuk(u,w,Y['kal_alt'])
        # ust: plak - katlanti - ust et
        et=GC.smax(ten,Y['ust_et']-.33*(u-.02)**2-.10*np.maximum(e-.45,0),.12); et=np.minimum(et,ten+.45); q=np.clip((e-dc[:,None])/Y['katgen'],0,1); kub=np.sqrt(np.maximum(1-(1-q)**2,0)); pl=ku; UZ=pl+(np.maximum(et,pl)-pl)*kub*ks[:,None]+(GC.smax(et,pl,.2)-pl)*ss(e,0,.35)*(1-ks[:,None]); UZ-=Y['kat_der']*g(e-dc[:,None],.032)*ks[:,None]
        # alt: kenar - kapak dolgunlugu - ince kivrim - goz alti
        ea=GC.smax(ten,Y['alt_et']-.25*(u-.05)**2-.12*np.maximum(-w-1,0),.18); q=ss(e,-.12,Y['alt_gen']); AZ=(ka[:,:1]-.22*e)*(1-q)+ea*q+Y['pre']*g(e-.17,.13)*dar[:,None]-Y['alt_kat']*g(e-.50,.13)*dar[:,None]          # tek yumusak gecis: kenar derinliginden goz altina, arada dalga yok
        re=np.hypot((u+.06)/2.02,(w+.06)/1.55); CZ=ten.copy()          # kose: ten, gercek kafada olculen kose derinligine cansiz halka birakmadan (gauss) iner
        for ku_,kw_,dz_,su,sw in ((-1.27,-.27,Y['ic_der'],Y['kose_s'],.30),(1.08,-.10,Y['dis_der'],Y['kose_s'],.30)):
            t0_=float(ten.ravel()[np.argmin((u-ku_)**2+(w-kw_)**2)]); print('kose ten %.2f hedef %.2f'%(t0_,dz_)); CZ=CZ+min(dz_-t0_,0)*np.exp(-((u-ku_)/su)**2-((w-kw_)/sw)**2); kc=(1-ss(kose,.02,Y['kose_en']))[:,None]; z=(UZ*G[:,None]+AZ*(1-G)[:,None])*(1-kc)+CZ*kc; z=z+(ten-z)*ss(re,Y['ten0'],.985)
        def yum(z,sg):
            q=int(3*sg); k=np.exp(-.5*(np.arange(-q,q+1)/sg)**2); k/=k.sum(); return np.apply_along_axis(lambda v:np.convolve(np.r_[v[-q:],v,v[:q]],k,'valid'),0,z)
        ick=1-ss(re,.62,.92); k1=(1-ss(kose,.03,.10))[:,None]*ick*Y['k1']; k2=(1-ss(kose,.08,.24))[:,None]*ss(e,.02,.16)*ick*Y['k2']; z=z*(1-k1)+yum(z,5)*k1; zg=yum(z,24); z=z*(1-k2)+zg*k2          # koselerde isinlar yelpaze gibi acilir: iki kapagin birlestigi yerde sirt ve cukur kalmasin
        # kenar: on kose yuvarlak, arkada kureye degene kadar iner
        gz=lambda u,w:GC.teget(u,w)*1.0
        E=M-0*D+D*geri[:,None]; ez=np.minimum(gz(E[:,0],E[:,1])-.03,z[:,0]-.05); yuv=.030; nk=16; A=[]
        for j in range(nk):
            p=j/(nk); x=E*(1-p)+(M+D*d0[:,None])*p; h=ez+(z[:,0]-ez)*np.where(p<1,1-(1-p)**2.2,1); A.append(np.c_[x,h])
        kn=np.stack(A,1); dis=np.stack([u,w,z],-1); r=np.minimum(e,.06)/.06; dis[...,2]-=yuv*(1-r)**2*(1-0*G[:,None]); kn[:,:,2]-=yuv*np.linspace(0,1,nk)[None]**1.5
        arka=np.stack([np.c_[E*(1-.10*p),ez*(1-p)-1.15*p] for p in (1,.75,.5,.25)],1); kn=np.concatenate([arka,kn],1); nk+=4          # goz yuvasi: kapagin arkasi kapali cep, ag delik kalmaz
        X=np.concatenate([kn,dis],1); nt=X.shape[1]; ka_=lambda q:q[...,0:1]*U_+q[...,1:2]*W_+q[...,2:3]*F_
        P3=(c+R*ka_(X))*[yon,1,1]; e2=np.concatenate([np.zeros((N,nk)),e],1); return dict(X=X,P=P3,e=e2,G=G,s=s,dc=dc,ks=ks,dar=dar,N=N,nt=nt,nk=nk,ustm=ustm,Lq=Lq,ix=ix,d0=d0)
    S=[kur(1),kur(-1)]; sure('kapak')
    # dikis: ten, kapak halkasinin disindan kesilir; iki halka arasi ucgenle kapanir
    sil=np.zeros(n,bool)
    for K_,yon in zip(S,(1,-1)):
        q=K_['Lq']; r=np.hypot((q[:,0]+.06)/2.02,(q[:,1]+.06)/1.55); sil[K_['ix'][(r<1.012)&(q[:,2]>-1.2)]]=1
    kal=[q for q in Q if not any(sil[k] for k in q)]; ken={}
    for q in Q:
        if any(sil[k] for k in q): continue
        for i in range(len(q)): x,y=q[i],q[(i+1)%len(q)]; ken[(x,y)]=1
    sinir={x:y for x,y in ken if (y,x) not in ken}; VV=[V]; YF=[]; RC=[CR]; PR=[np.full(n,.5,np.float32)]; bas=n; PA=np.full(n,.5,np.float32)
    if 'Parlak' in me.attributes: me.attributes['Parlak'].data.foreach_get('value',PA)
    PA=[PA]
    def boya_kapak(K_):
        X,e,G=K_['X'],K_['e'],K_['G'][:,None]; ix=K_['ix']; kt=KDTree(len(ix)); [kt.insert(tuple(p),i) for i,p in enumerate(K_['Lq'])]; kt.balance(); P=X.reshape(-1,3); ti=np.array([kt.find(Vector((float(p[0]),float(p[1]),float(p[2]))))[1] for p in P]); C=CR[ix[ti],:3].reshape(X.shape).astype(float); mx=lambda C,d,w:C*(1-w[...,None])+np.array(d)*w[...,None]
        dc=K_['dc'][:,None]; C=mx(C,(.46,.15,.105),.36*g(e-.10,.28)*(.6+.4*(1-G))); C=mx(C,(.20,.085,.055),.34*g(e-dc,.07)*G*K_['ks'][:,None]); j=np.arange(X.shape[1])[None]; nk=K_['nk']
        ic=(j<nk)*1.; C=mx(C,(.60,.27,.22),ic*(1-G)*.8); kr=ss(G,.55,.8)*ss(K_['s'][:,None],.05,.22); C=mx(C,(.03,.018,.014),np.maximum(ic,1-ss(e,.02,Y['kirpik']))*kr*.92); C=mx(C,(.10,.045,.03),(1-ss(np.abs(e-.0),.0,.04))*(j>=nk-2)*(1-ss(G,.2,.5))*.30*ss(K_['s'][:,None],.2,.5)); return np.concatenate([C,np.ones((*C.shape[:2],1))],-1).reshape(-1,4)
    yama=[]
    for K_,yon in zip(S,(1,-1)):
        N,nt=K_['N'],K_['nt']; P=K_['P'].reshape(-1,3); P=np.r_[P,P[::nt].mean(0)[None]]; VV.append(P); q_=boya_kapak(K_); RC.append(np.r_[q_,q_[:1]]); PA.append(np.full(len(P),.5,np.float32)); is_=np.clip((np.arange(nt)[None]<K_['nk'])*1.+(1-ss(K_['e'],.0,.03)),0,1)*(1-K_['G'][:,None]); PR.append(np.r_[(.5-.35*is_).ravel(),.5].astype(np.float32)); i=np.arange(N); j=np.arange(nt-1); I,J=np.meshgrid(i,j,indexing='ij'); q=np.stack([I*nt+J,((I+1)%N)*nt+J,((I+1)%N)*nt+J+1,I*nt+J+1],-1).reshape(-1,4)+bas; q=q if yon<0 else q[:,::-1]
        # kapak halkasi u-w duzleminde saat yonunde doner (ic kose->ust->dis->alt)
        or_=bas+N*nt; YF+=q.tolist(); YF+=[(or_,bas+((k+1)%N)*nt,bas+k*nt) if yon<0 else (or_,bas+k*nt,bas+((k+1)%N)*nt) for k in range(N)]; dh=[bas+k*nt+nt-1 for k in range(N)]
        aday={x for x in sinir if V[x,0]*yon>0 and np.abs(V[x]*[yon,1,1]-c).max()<R*3}; x0=next(iter(aday)); H=[x0]
        while sinir[H[-1]]!=x0: H.append(sinir[H[-1]])
        if len(H)<len(aday): print('UYARI: halka',len(H),'aday',len(aday))
        ac=lambda p:(lambda l:np.arctan2(l@W_+.06,(l@U_+.06)/1.3))((p*[yon,1,1]-c)/R)
        aH=np.unwrap(ac(V[H])); aD=np.unwrap(ac(K_['P'][:,-1]))
        if aH[-1]>aH[0]: H=H[::-1]; aH=aH[::-1]
        if aD[-1]>aD[0]: dh=dh[::-1]; aD=aD[::-1]
        k=int(np.argmin(np.abs((aH-aD[0]+np.pi)%(2*np.pi)-np.pi))); H=H[k:]+H[:k]; aH=np.unwrap(ac(V[H])); aH-=2*np.pi*round((aH[0]-aD[0])/(2*np.pi)); H2,D2=H+[H[0]],dh+[dh[0]]; aH=np.maximum.accumulate(-np.r_[aH,aH[0]-2*np.pi]); aD=np.maximum.accumulate(-np.r_[aD,aD[0]-2*np.pi]); x=y=0
        while x<len(H) or y<len(dh):
            if y>=len(dh) or (x<len(H) and aH[x+1]<=aD[y+1]): f=(H2[x],H2[x+1],D2[y]); x+=1
            else: f=(H2[x],D2[y+1],D2[y]); y+=1
            yama.append(f)
        bas+=len(P)
    VT=np.concatenate(VV); CT=np.concatenate(RC).astype(np.float32); F=kal+YF+yama; tut=np.zeros(len(VT),bool); tut[[k for q in F for k in q]]=1; tr=np.cumsum(tut)-1; F=[tuple(int(tr[k]) for k in q) for q in F]; mat=me.materials[0]
    ym=bpy.data.meshes.new('kafa'); ym.from_pydata(VT[tut].tolist(),[],F); ym.update(); at=ym.color_attributes.new('Renk','FLOAT_COLOR','POINT'); at.data.foreach_set('color',CT[tut].ravel()); ym.materials.append(mat); T_=mat.node_tree; bs=next(x for x in T_.nodes if x.type=='BSDF_PRINCIPLED')
    for ad_,D_,gir in (('Parlak',PA,'Specular IOR Level'),('Puruz',PR,'Roughness')):          # deri parlakligi ve islak kapak kenari yeni aga tasinir
        ym.attributes.new(ad_,'FLOAT','POINT').data.foreach_set('value',np.concatenate(D_)[tut])
        if not any(x.type=='ATTRIBUTE' and x.attribute_name==ad_ for x in T_.nodes): qn=T_.nodes.new('ShaderNodeAttribute'); qn.attribute_name=ad_; T_.links.new(qn.outputs['Fac'],bs.inputs[gir])
    o.data=ym; bpy.data.meshes.remove(me)
    bm=bmesh.new(); bm.from_mesh(ym); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); print('ACIK kenar',sum(e.is_boundary for e in bm.edges),'bozuk',sum(not e.is_manifold for e in bm.edges)); bm.to_mesh(ym); bm.free(); puruzsuz(o); sure('dikis')
    h=Heykel(o); q=(np.c_[np.abs(h.v[:,0]),h.v[:,1:]]-c)/R; lu,lw,lf=q@U_,q@W_,q@F_; r=np.hypot((lu+.06)/2.02,(lw+.06)/1.55); w=ss(r,.88,.97)*(1-ss(r,1.03,1.15))*(lf>-1.2); Y['dikis'] and h.yumusat(w=w,tur=int(Y['dikis']),guc=.5); h.nor()
    X=S[0]['X'][:,S[0]['nk']:].reshape(-1,3); gu,gw=np.meshgrid(np.linspace(-1.2,1.05,60),np.linspace(-.5,.33,30)); gu,gw=gu.ravel(),gw.ravel(); P1,P2=egri(np.array(UST,float),200),egri(np.array(ALT_,float),200); ic=(gw<np.interp(gu,*P1.T))&(gw>np.interp(gu,*P2.T)); Kz=GC.izgara(np.r_[X[:,0],gu[ic]],np.r_[X[:,1],gw[ic]],np.r_[X[:,2],kabuk(gu[ic],gw[ic],Y['kal_ust'])],.05)
    KY=GC.kose_yuzeyi(Kz,0,.03,uc=Y['uc'],k=.16); L=insan_gozu(c,R,iris,yan=yan,cevre=dict(K=KY)); sure('goz'); return L
def erkek_yuz(govde={},goz={},asim=1.):
    """butun yuz. asim: asimetri carpani (0 = tam simetrik)"""
    h,c=govde_kur(**govde); o=h.o; G=goz_tak(o,c,**goz)
    if asim: carpit(o,G,asim)
    return o,[o]+G,c
