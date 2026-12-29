"""Sac ve sakal motoru (sac.py kullanir; dogrudan cagirman gerekmez): yuzey alani, bolge (sac cizgisi), akis izi, tutam agi, kaynatma.
Birim: cene z=-1, tepe z=+1, yuz -Y. Kafa her zaman uzaklik alanindan okunur; gomulu derinlik sayisi yok."""
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,(__import__('os').environ.get('KODLA_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/kodla-sculpt/scripts')
from sahne import *; from hacim import smin,smax_,zincir,yumru; from heykel import egri; from mathutils.kdtree import KDTree; import openvdb
bir=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
def ag_oku(o):
    me=o.data; me.calc_loop_triangles(); v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); t=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',t); return v.reshape(-1,3),t.reshape(-1,3)
def duzey(v,t=None,q=None,dx=.0125,bant=4):
    b=np.zeros((0,3),np.uint32); c=np.zeros((0,4),np.uint32)
    return openvdb.FloatGrid.createLevelSetFromPolygons(np.asarray(v,np.float32),triangles=b if t is None else np.asarray(t,np.uint32),quads=c if q is None else np.asarray(q,np.uint32),transform=openvdb.createLinearTransform(voxelSize=dx),halfWidth=float(bant))
def orgu(A,lo,dx):
    G=openvdb.FloatGrid(float(4*dx)); G.copyFromArray(np.clip(A,-4*dx,4*dx).astype(np.float32)); v,q=G.convertToQuads(isovalue=0); return (v+lo)*dx,q
class Alan:
    """Izgara uzerinde alan + egimi; istenen noktada okunur. lo: tam sayi kose"""
    def __init__(s,A,lo,dx): s.A=A; s.lo=np.asarray(lo,int); s.dx=dx; s.n=np.array(A.shape); g=np.gradient(A,dx); s.F=np.stack([A]+list(g),-1).astype(np.float32)
    def oku(s,p):
        sh=p.shape[:-1]; q=np.asarray(p,float).reshape(-1,3)/s.dx-s.lo; q=np.clip(q,0,s.n-1.001); i=q.astype(int); f=(q-i).astype(np.float32); o=np.zeros((len(q),4),np.float32)
        for a in (0,1):
            for b in (0,1):
                for c in (0,1): o+=s.F[i[:,0]+a,i[:,1]+b,i[:,2]+c]*((f[:,0] if a else 1-f[:,0])*(f[:,1] if b else 1-f[:,1])*(f[:,2] if c else 1-f[:,2]))[:,None]
        o=o.astype(float).reshape(*sh,4); return o[...,0],o[...,1:]
    def nor(s,p): return bir(s.oku(p)[1])
    def otur(s,p,h=0,tur=3):
        """p'yi alanin h yuksekligine tasir"""
        for _ in range(tur): d,g=s.oku(p); p=p-g*((d-h)/np.maximum((g*g).sum(-1),.05))[...,None]
        return p
    def noktalar(s): ax=[(s.lo[i]+np.arange(s.n[i]))*s.dx for i in range(3)]; return np.stack(np.meshgrid(*ax,indexing='ij'),-1)
    def ince(s,lo,n,dx):
        """alani daha sik izgaraya tasir (eksen eksen dogrusal)"""
        A=s.A.astype(np.float32)
        for k in range(3):
            q=np.clip((lo[k]+np.arange(n[k]))*dx/s.dx-s.lo[k],0,s.n[k]-1.001); i=q.astype(int); f=(q-i).astype(np.float32); sh=[1,1,1]; sh[k]=-1; f=f.reshape(sh); A=np.take(A,i,k)*(1-f)+np.take(A,i+1,k)*f
        return A
class Kafa:
    """Kafanin alani (deri), kulaksiz/burunsuz sade hali (kafatasi) ve kulak kutusu. Bir kafa icin bir kez kurulur"""
    def __init__(s,o,dx=.0125,ac=.085,lo=(-1.2,-1.35,-1.75),hi=(1.2,1.55,1.4)):
        v,t=ag_oku(o); s.o=o; s.lo=np.round(np.array(lo)/dx).astype(int); s.n=np.round(np.array(hi)/dx).astype(int)-s.lo+1; s.dx=dx; A=s._dizi(duzey(v,t,dx=dx,bant=44)); s.deri=Alan(A,s.lo,dx)
        w,q=orgu(A+ac,s.lo,dx); s.kafatasi=Alan(s._dizi(duzey(w,q=q,dx=dx,bant=52))-ac,s.lo,dx)          # acma: ince parcalar (kulak) kaybolur
        P=s.deri.noktalar(); k=(A<0)&(s.kafatasi.A>.03)&(np.abs(P[...,0])>.45)&(P[...,1]>-.25)&(P[...,1]<.6)&(P[...,2]>-.6)&(P[...,2]<.4)
        s.kulak=np.array([P[k].min(0),P[k].max(0)]) if k.sum()>50 else np.array([[-.8,.05,-.4],[.8,.35,.15]]); s.kulak[0,0]=0; print('KULAK',s.kulak.round(3).tolist(),flush=True)
        w=ss(P[...,1],-.22,-.08)*ss(np.abs(P[...,0]),.38,.50); s.yuz=Alan((A*(1-w)+s.kafatasi.A*w).astype(np.float32),s.lo,dx)          # kulaksiz yuz: sakal kulaga tirmanmaz
        k=np.maximum(A,.02-s.kafatasi.A); k[(np.abs(P[...,0])<.45)|(P[...,1]<-.25)|(P[...,1]>.6)|(P[...,2]<-.65)|(P[...,2]>.45)]=.5; w,q=orgu(k,s.lo,dx); s.kulak_alan=Alan(s._dizi(duzey(w,q=q,dx=dx,bant=6)),s.lo,dx)       # yalniz kulak kepcesi
    def kafatasi_ic(s,pay=.05):
        """ic yuz: derinin pay kadar altindan otesi bosaltilir"""
        return Alan(s.kafatasi.A+pay,s.lo,s.dx)
    def _dizi(s,G): A=np.empty(tuple(s.n),np.float32); G.copyToArray(A,ijk=tuple(int(i) for i in s.lo)); return A
class Bolge:
    """Kapali sinir: e(p) = sinira yuzey uzakligi (icerde arti). c: bakis merkezi, alt/ust: sag yarinin sinir noktalari (yaklasik; yuzeye oturtulur)"""
    def __init__(s,Y,c,alt=None,ust=None,pur=0,engel=None,rng=None,nf=361,ne=181):
        s.c=np.asarray(c,float); s.nf,s.ne=nf,ne; F=np.radians(np.linspace(0,180,nf)); E=np.radians(np.linspace(-90,90,ne)); L={}; s.sinir=[]
        D=np.stack([np.cos(E)[None]*np.sin(F)[:,None],-np.cos(E)[None]*np.cos(F)[:,None],np.broadcast_to(np.sin(E)[None],(nf,ne))],-1); r=np.full((nf,ne),.2)
        for _ in range(60): r+=np.clip(-Y.oku(s.c+D*r[...,None])[0],-.05,.05)*.8
        s.yer=s.c+D*r[...,None]; d=np.full((nf,ne),9.); ic=np.ones((nf,ne),bool)
        for K,yon in ((alt,1),(ust,-1)):
            if K is None: continue
            q=Y.otur(egri(np.asarray(K,float),160)); f,e=s.kutup(q); f=np.maximum.accumulate(f); ee=np.interp(F,f,e); ic&=(E[None]-ee[:,None])*yon>0; ic&=(F[:,None]<=f[-1])|(alt is None)|(ust is None)
            S=Y.otur(q); T=KDTree(len(S)*2); [T.insert(x,i) for i,x in enumerate(np.vstack([S,S*[-1,1,1]]))]; T.balance(); s.sinir.append(S); d=np.minimum(d,np.array([T.find(x)[2] for x in s.yer.reshape(-1,3)]).reshape(nf,ne))
        s.E=np.where(ic,d,-d); s.pur=pur; s.engel=engel; r=np.random.default_rng(3) if rng is None else rng; s.g=r.normal(size=(6,3))*[[14],[17],[22],[30],[36],[44]]/1.7; s.ph=r.uniform(0,6.28,6)
    def kutup(s,p): q=p-s.c; return np.arctan2(np.abs(q[...,0]),-q[...,1]),np.arctan2(q[...,2],np.hypot(q[...,0],q[...,1]))
    def e(s,p):
        f,e=s.kutup(p); a=np.clip(np.degrees(f)/180*(s.nf-1),0,s.nf-1.001); b=np.clip((np.degrees(e)+90)/180*(s.ne-1),0,s.ne-1.001); i=a.astype(int); j=b.astype(int); a=a-i; b=b-j
        d=(s.E[i,j]*(1-a)+s.E[i+1,j]*a)*(1-b)+(s.E[i,j+1]*(1-a)+s.E[i+1,j+1]*a)*b
        if s.pur: d=d+s.pur*sum(np.sin(p@g+h) for g,h in zip(s.g,s.ph))/2.4
        return d if s.engel is None else np.minimum(d,s.engel(p))
def kilavuz(p,G,sig=.33,sim=True):
    """G satiri: x,y,z, deger...; uzakliga gore yumusak ortalama. sim: |x| ile okunur (yon ise x bileseni aynalanir)"""
    G=np.asarray(G,float); a=np.array(p,float,copy=True); s=np.where(a[...,0]<0,-1,1); 
    if sim: a[...,0]=np.abs(a[...,0])
    W=np.zeros(a.shape[:-1]); O=np.zeros(a.shape[:-1]+(G.shape[1]-3,))
    for g in G: w=np.exp(-((a-g[:3])**2).sum(-1)/(2*sig*sig))+1e-7*np.exp(-np.linalg.norm(a-g[:3],axis=-1)); W+=w; O+=w[...,None]*g[3:]
    O/=W[...,None]
    if sim and O.shape[-1]==3: O[...,0]*=s
    return O if O.shape[-1]>1 else O[...,0]
def serp(q,T,boy,en,rng):
    """tutam yerleri: akis yonunde 'boy', yana 'en' kadar bosluk (elips). T: akis yonu. Fazla ust uste binme agac kabugu gibi gosterir"""
    K=np.empty(q.shape); m=0; sec=[]
    for i in rng.permutation(len(q)):
        if m:
            v=K[:m]-q[i]; a=v@T[i]
            if ((a/boy[i])**2+((v*v).sum(1)-a*a)/en[i]**2<1).any(): continue
        K[m]=q[i]; m+=1; sec.append(i)
    return np.array(sec,int)
def izle(Y,p,yon,L,n=36,sap=0,dalga=None,direnc=.55,h=0):
    """akis boyunca iz. yon(p): istenen yon; sap: tutam basina sapma (rad); dalga: (genlik rad, boy, faz)"""
    p=Y.otur(p,h); P=[p]; ds=(np.asarray(L)/(n-1))[:,None]; o=None; s=np.zeros(len(p))
    for i in range(n-1):
        N=Y.nor(p); d=yon(p); d=bir(d-N*(d*N).sum(-1,keepdims=True)); a=np.asarray(sap)*np.ones(len(p))
        if dalga is not None: a=a+dalga[0]*np.cos(2*np.pi*s/dalga[1]+dalga[2])*ss(s,0,.6*np.mean(dalga[1]))
        d=np.cos(a)[:,None]*d+np.sin(a)[:,None]*np.cross(N,d)
        if o is not None: d=bir(direnc*o+(1-direnc)*d)
        p=Y.otur(p+d*ds,h,1); P.append(p); o=d; s=s+ds[:,0]
    return np.stack(P,1)
def ornekle(P,u):
    """P: (N,n,3) izler, u: (N,m) 0..1 -> (N,m,3)"""
    n=P.shape[1]; q=np.clip(u,0,1)*(n-1.001); i=q.astype(int); f=(q-i)[...,None]; r=np.arange(len(P))[:,None]; return P[r,i]*(1-f)+P[r,i+1]*f
def kisalt(P,oran): return ornekle(P,np.asarray(oran)[:,None]*np.linspace(0,1,P.shape[1])[None])
EN=lambda u,kok=.45,ucp=2.6:(kok+(1-kok)*ss(u,0,.38))*np.maximum(1-u**ucp,0)**.85        # en: ortada dolu, ucta sivri
def tutam_ag(Y,P,W,H,rng,oluk=3,der=.38,kok=.45,ucp=2.6,yuk=None,egim=0,alt=1.0,ns=26,nu=31,kat=None,ince=.25):
    """N tutam: P (N,n,3) eksen, W yari en, H kalinlik (N). yuk(u): eksenin yuzeyden yuksekligi / H. Doner: V (N,ns*2+..,3), yuz sablonu"""
    N=len(P); u=np.linspace(0,1,ns)**.9; C=ornekle(P,np.broadcast_to(u,(N,ns))); T=bir(np.gradient(C,axis=1)); n=Y.nor(C); B=bir(np.cross(n,T))
    W=np.asarray(W)[:,None]*EN(u,kok,ucp); H0=np.asarray(H)[:,None]*(1 if kat is None else ornekle(kat[...,None],np.broadcast_to(u,(N,ns)))[...,0]); t=H0*(.25+.75*ss(u,0,.3))*np.maximum(1-u**2.6,0)**.7; h=(H0*(yuk(u) if yuk else (-.50+.62*ss(u,0,.40)+.22*u)))
    s=-np.cos(np.linspace(0,np.pi,nu))*.999; sa=-np.cos(np.linspace(0,np.pi,9)[1:-1]); ust=(1-np.abs(s)**2.4)**.72; altp=-(1-sa**2)**.6
    f=rng.uniform(0,6.28,(N,1,1)); f2=rng.uniform(-1.6,1.6,(N,1,1)); ok=np.asarray(oluk)*np.ones(N); A=(ss(u,.0,.16)*(1-ss(u,.74,.98)))[None,:,None]                                         # oluk iki ucta soner
    g=(.5+.5*np.cos(np.pi*ok[:,None,None]*s[None,None]+f+f2*u[None,:,None]+.5*np.sin(5*u[None,:,None]+f*2)))**1.6; g2=(.5+.5*np.cos(np.pi*np.round(ok[:,None,None]*2.3)*s[None,None]+f*3+2*f2*u[None,:,None]))**2
    yt=t[...,None]*(ust[None,None]-(der*g+ince*der*g2)*A*(1-s**6)*(ok>0)[:,None,None]); yb=t[...,None]*alt*altp[None,None]
    X=np.concatenate([np.broadcast_to(s,(N,ns,nu)),np.broadcast_to(sa[::-1],(N,ns,7))],-1); Z=np.concatenate([yt,yb[...,::-1]],-1)+h[...,None]+X*np.tan(np.asarray(egim)*np.ones(N))[:,None,None]*(W*ss(u,0,.35))[...,None]          # yatiklik kokte sifir: yoksa kokun bir kenari kutleden kut cikar
    q=C[:,:,None]+B[:,:,None]*(X*W[...,None])[...,None]; d0,_=Y.oku(C); V=Y.otur(q,Z+d0[...,None],2); v=V-q; b=np.linalg.norm(v,axis=-1,keepdims=True); V=q+v*np.minimum(1,(.06+2.5*np.abs(Z)[...,None])/np.maximum(b,1e-9))          # kilavuzun kenarinda savrulan nokta igne gibi cikmasin
    m=nu+7; j=np.arange(m); j2=(j+1)%m; Q=np.concatenate([np.c_[i*m+j,i*m+j2,(i+1)*m+j2,(i+1)*m+j] for i in range(ns-1)]); k=ns*m
    V=np.concatenate([V.reshape(N,-1,3),V[:,0].mean(1,keepdims=True),V[:,-1].mean(1,keepdims=True)],1); Tt=np.concatenate([np.c_[np.full(m,k),j2,j],np.c_[np.full(m,k+1),(ns-1)*m+j,(ns-1)*m+j2]]); return V,Tt,Q
def demet(Y,P,W,H,rng,K=3,yay=.35,boy=(.72,1.),**k):
    """Ana tutamlari K alt tutama ayirir: ayni kokten cikar, uca dogru boylari ve yonleri ayrilir"""
    N,n=P.shape[:2]; T=bir(np.gradient(P,axis=1)); B=bir(np.cross(Y.nor(P),T)); u=np.linspace(0,1,n); O=[]; WW=[]; HH=[]; EG=[]; W=np.asarray(W); H=np.asarray(H); eg=np.asarray(k.pop('egim',0))*np.ones(N); kat=k.pop('kat',None); KT=[]
    for j in range(K):
        x=((j+.5)/K*2-1 if K>1 else 0)+rng.uniform(-.12,.12,N); o=x[:,None]*W[:,None]*(.55+.30*ss(u,0,.35)-.30*ss(u,.45,1)+yay*rng.uniform(-.3,1,N)[:,None]*np.maximum(u-.5,0)**1.5*2.5)
        q=P+B*o[...,None]; b=rng.uniform(*boy,N)*(1-.10*np.abs(x)); O.append(kisalt(q,b)); KT.append(None if kat is None else kisalt(kat[...,None],b)[...,0]); WW.append(W*(1.0 if K==1 else 1.75/K*rng.uniform(.8,1.3,N))); HH.append(H*rng.uniform(.78,1.15,N)*(1-.18*np.abs(x))); EG.append(eg+x*-.18+rng.uniform(-.12,.12,N))
    return tutam_ag(Y,np.concatenate(O),np.concatenate(WW),np.concatenate(HH),rng,egim=np.concatenate(EG),kat=None if kat is None else np.concatenate(KT),**k)
class Kaynak:
    """Ince izgara: taban kutlesi + tutamlar tek yuzeyde kaynar"""
    def __init__(s,lo,hi,dx): s.dx=dx; s.lo=np.floor(np.array(lo)/dx).astype(int); s.n=np.ceil(np.array(hi)/dx).astype(int)-s.lo+1; s.F=np.full(tuple(s.n),4*dx,np.float32); s.I=np.zeros(tuple(s.n),np.int16); s.k=0; print('IZGARA',s.n.tolist(),round(float(np.prod(s.n))/1e6,1),'M',flush=True)
    def alan(s,A): s.F=np.minimum(s.F,np.clip(A.ince(s.lo,s.n,s.dx),-4*s.dx,4*s.dx))
    def tutam(s,V,T,Q,k=2.6):
        dx=s.dx; kk=k*dx
        for v in V:
            s.k+=1; a=np.maximum(np.floor(v.min(0)/dx).astype(int)-4,s.lo); b=np.minimum(np.ceil(v.max(0)/dx).astype(int)+5,s.lo+s.n)
            if (b-a<3).any() or not np.isfinite(v).all() or max(np.linalg.norm(v[Q[:,0]]-v[Q[:,3]],axis=1).max(),np.linalg.norm(v[Q[:,0]]-v[Q[:,1]],axis=1).max())>.12: continue          # savrulan tutam igne gibi cikar, atla
            d=np.empty(tuple(b-a),np.float32); duzey(v,T,Q,dx,4).copyToArray(d,ijk=tuple(int(i) for i in a)); c=tuple(slice(*z) for z in zip(a-s.lo,b-s.lo)); F=s.F[c]; m=d<F; s.I[c][m]=s.k%30000; h=np.clip(.5+.5*(F-d)/kk,0,1); s.F[c]=F*(1-h)+d*h-kk*h*(1-h)
    def bitir(s,ad,kes=(),yum=2):
        """kes: [(Alan, pay)] -> alanin pay kadar yakini oyulur (kulak, dudak, ic yuz)"""
        for A,pay in kes: s.F=np.maximum(s.F,pay-A.ince(s.lo,s.n,s.dx))
        F=s.F; np.clip(F,-4*s.dx,4*s.dx,F)
        for k in range(3):                                   # hafif bulaniklik: voxel basamagi ve boncuk izi gider
            c=[slice(None)]*3; o=[slice(None)]*3; u=[slice(None)]*3; c[k]=slice(1,-1); o[k]=slice(0,-2); u[k]=slice(2,None); G=F.copy(); G[tuple(c)]*=.5; G[tuple(c)]+=.25*F[tuple(o)]; G[tuple(c)]+=.25*F[tuple(u)]; F=G
        s.F=F; del G; s.F[[0,-1]]=s.F[:,[0,-1]]=s.F[:,:,[0,-1]]=4*s.dx; v,q=orgu(s.F,s.lo,s.dx); s.F=None; del F; v=v.astype(float); q=q.astype(np.int64); n=len(v); L=np.arange(n); a=q.ravel(); b=np.roll(q,-1,1).ravel()
        while True:
            y=L.copy(); m=np.minimum(L[a],L[b]); np.minimum.at(y,a,m); np.minimum.at(y,b,m); y=y[y]
            if (y==L).all(): break
            L=y
        c=np.bincount(L,minlength=n); iyi=L==c.argmax(); q=q[iyi[q[:,0]]]; y=np.cumsum(iyi)-1; v=v[iyi]; q=y[q]; print('ADA',int((c>0).sum()),'atilan',int((~iyi).sum()),flush=True)
        a=np.r_[q[:,0],q[:,1],q[:,2],q[:,3]]; b=np.r_[q[:,1],q[:,2],q[:,3],q[:,0]]; n=len(v); der=np.maximum(np.bincount(a,minlength=n)+np.bincount(b,minlength=n),1)[:,None]; ort=lambda x:np.stack([np.bincount(a,x[b,k],n)+np.bincount(b,x[a,k],n) for k in range(x.shape[1])],1)/der
        for _ in range(yum): v+=.5*(ort(v)-v); v-=.52*(ort(v)-v)
        for _ in range(12):                                 # coken yuz: yalniz orada noktalari ac
            z=np.linalg.norm(np.cross(v[q[:,2]]-v[q[:,0]],v[q[:,3]]-v[q[:,1]]),axis=1)<4e-3*s.dx**2
            if not z.any(): break
            i=np.unique(q[z]); v[i]+=.5*(ort(v)[i]-v[i])
        o=nesne_hizli(ad,v,q); bm=bmesh.new(); bm.from_mesh(o.data)
        if bm.calc_volume(signed=True)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces); bm.to_mesh(o.data)
        bm.free(); puruzsuz(o); nn=np.empty(n*3,np.float32); o.data.vertex_normals.foreach_get('vector',nn); nn=nn.reshape(-1,3); c=((ort(v)-v)*nn).sum(1)[:,None]/s.dx
        for _ in range(3): c=.4*c+.6*ort(c)
        i=np.clip(np.round(v/s.dx).astype(int)-s.lo,0,s.n-1); s.v=v; s.cukur=c[:,0]; s.kim=s.I[i[:,0],i[:,1],i[:,2]]; s.ort=ort; s.I=None; return o
def nesne_hizli(ad,v,q):
    me=bpy.data.meshes.new(ad); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.astype(np.float32).ravel()); me.loops.add(len(q)*4); me.loops.foreach_set('vertex_index',q.astype(np.int32).ravel()); me.polygons.add(len(q)); me.polygons.foreach_set('loop_start',np.arange(0,len(q)*4,4,dtype=np.int32)); me.update(calc_edges=True); me.validate()
    o=bpy.data.objects.new(ad,me); bpy.context.scene.collection.objects.link(o); return o
def sac_boya(o,K,renk,rng,puruz=.42):
    """oluk koyu, sirt acik; tutam basina kucuk ton farki"""
    ton=rng.uniform(.82,1.18,30001)[K.kim][:,None]; ton[K.kim==0]=.8
    for _ in range(4): ton=K.ort(ton)
    g=np.clip(1-1.5*np.clip(K.cukur,0,.45)+.9*np.clip(-K.cukur,0,.25),.3,1.3)[:,None]; boya(o,np.clip(np.array(renk)*ton*g,0,1),puruz); return o

def can_ag(G,n=90,m=120):
    """uzun sac govdesi: z kesitleri (z, yari en, on y, arka y) -> kapali ag. Tek parca can bicimi: yan ile arka arasinda bosluk kalmaz"""
    R=egri(np.asarray(G,float),n); a=np.linspace(0,2*np.pi,m,endpoint=False); f=lambda q,u:np.sign(q)*np.abs(q)**(2/u); c,s=f(np.cos(a),2.5),f(np.sin(a),2.5)
    V=np.concatenate([np.c_[w*c,(o+r)/2+(r-o)/2*s,np.full(m,z)] for z,w,o,r in R]+[[(0,(R[0,2]+R[0,3])/2,R[0,0])],[(0,(R[-1,2]+R[-1,3])/2,R[-1,0])]]); j=np.arange(m); j2=(j+1)%m; k=n*m
    return V,np.concatenate([np.c_[np.full(m,k),j2,j],np.c_[np.full(m,k+1),k-m+j,k-m+j2]]),np.concatenate([np.c_[i*m+j,i*m+j2,(i+1)*m+j2,(i+1)*m+j] for i in range(n-1)])
