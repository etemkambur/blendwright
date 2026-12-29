"""malzeme.py: tampondan (form.sahne) boya. Her malzeme fonksiyonu m(c) -> Nx3 sRGB; c: N, T, W, isik (ayrık aile t), d (N·L), g (gölge), ao, R (yansıma).
Değer kuralları: gölge ailesi koyu VE doygun, metal çevreyi yansıtır, parlama doygunluğu düşürür."""
from cizim import *
from form import *
def g3(P,olcek,tohum=0,oktav=2):
    """3B gürültü 0-1; doku konumundan okunur, parçaya yapışık kalır. olcek: sayı ya da (x,y,z)."""
    r=np.random.default_rng(tohum); a=r.random((24,24,24)).astype(np.float32); Q=np.linalg.qr(np.random.default_rng(99).normal(size=(3,3)))[0].astype(np.float32); q=np.asarray(P,np.float32)/np.asarray(olcek,np.float32); q=q@Q if np.isscalar(olcek) else q; o=0;k=1.;t=0
    for i in range(oktav): x=q*2**i+7.3*i; f=np.floor(x); x=f+ss(0,1,x-f); o=o+k*ndi.map_coordinates(a,x.T,order=1,mode='grid-wrap'); t+=k; k*=.5
    return np.clip((o/t-.5)*1.7+.5,0,1)
def carp(C,k): return C*np.asarray(k)[:,None]
def kar(A,B,m): return A*(1-m[:,None])+rk(B)*m[:,None] if not (isinstance(B,np.ndarray) and B.ndim==2) else A*(1-m[:,None])+B*m[:,None]
def _uzun(T):
    """Parçanın uzun ekseni boyunca geçiş (öbür eksenden biraz eğimle). Alçak geniş levhada y'ye bölmek şerit şerit yapıyordu."""
    b=np.ptp(T,axis=0); e=1 if b[1]>=.6*b.max() else int(np.argmax(b)); o=0 if e==1 else 1; return (.9*T[:,e]+.7*T[:,o])/max(b[e],1e-6)
def metal(puruz=.12,duz=0.,renk='#ffffff',gok=(214,16,74),yer=(28,20,44),leke=.5,tohum=1,ol=.25):
    """duz: göze dönük düz yüzey tek renk kalmasın diye yansımaya katılan boyuna geçiş. Yan dönen (3/4) düz yüzde etkisizdir: yassi(metal(...)) kullan."""
    def f(c):
        e=np.zeros(len(c.T)) if not duz else duz*(.45+np.sin(_uzun(c.T)*5.2+1.1))*ss(.80,.97,c.N[:,2]); n1=g3(c.T,ol,tohum,3); n2=g3(c.T,(ol*.12,ol*1.6,ol),tohum+1,2); C=metal_cevre(np.clip(c.R[:,1]+(n1-.5)*.25*leke+(n2-.5)*.10+e,-1,1),puruz,gok,yer)*rk(renk); C=carp(C,.30+.70*ss(.1,.75,c.isik)); C=kar(C,'#4a3a30',leke*.45*ss(.62,.85,n1)); C=carp(C,.45+.55*c.ao)
        p=parlama(c.N,c.L,.05+puruz,(.10+puruz*.3,.16+puruz*.3))*c.g*(1-puruz); return 1-(1-C)*(1-p[:,None]*rk('#fff6e6')*.8)
    return f
def yassi(f,b=.24,k=.42):
    """Duz yuzde yansimayi parcanin uzun ekseni boyunca kaydirir: 3/4'te de tek renk ya da siyah kalmasin."""
    import copy
    def g(c):
        c=copy.copy(c); T=c.T; e=int(np.argmax(np.ptp(T,axis=0))); u=(T[:,e]-T[:,e].min())/max(np.ptp(T[:,e]),1e-6); R=c.R.copy(); R[:,1]+=(b+k*(u-.5))*ss(.75,.2,np.abs(c.N[:,1])); c.R=R; return f(c)
    return g
def ahsap(acik='#b97f4c',koyu='#5a3322',olcek=(.6,.035,.035),tohum=3,vernik=.25):
    """T.x damar boyu."""
    def f(c):
        w=c.T+np.c_[0*c.T[:,0],.03*(g3(c.T,(.5,.2,.2),tohum)-.5),0*c.T[:,0]]; a=g3(w,olcek,tohum,2); b=g3(w,(olcek[0]*1.6,olcek[1]*.45,olcek[2]*.45),tohum+4,1); C=mix(rk(acik),rk(koyu),(.65*ss(.35,.9,a))[:,None]); C=kar(C,rk(koyu)*.6,.6*ss(.74,.86,b))
        C=C*rampa(c.isik,[(0,(12,62,34)),(.38,(16,46,52)),(.62,(26,16,88)),(1,(36,6,112 if False else 100))])*1.12; p=parlama(c.N,c.L,.16,(.10,.5))*c.g*vernik; C=1-(1-np.clip(C,0,1))*(1-p[:,None]*rk('#f3e2cb')); return carp(C,.42+.58*c.ao)
    return f
def deri(renk='#6b3d2c',puruz=.22,parlak=.28,tohum=5,ol=.05,asinma=.35):
    def f(c):
        n=g3(c.T,ol,tohum,2); b=g3(c.T,ol*6,tohum+2,2); C=rk(renk)*(.86+.28*b[:,None])*(.93+.14*n[:,None]); C=C*rampa(c.isik,[(0,(6,46,34)),(.38,(12,34,52)),(.62,(24,12,92)),(1,(34,8,100))])*1.2
        p=parlama(c.N,c.L,puruz,(.12,.2))*c.g*parlak*(.6+.8*n); C=1-(1-np.clip(C,0,1))*(1-p[:,None]*rk('#ffe6cf')); C=kar(C,rk(renk)*1.9,asinma*ss(.70,.9,b)*c.g*.5); return carp(C,.38+.62*c.ao)
    return f
def kumas(renk,golge=None,ol=.03,tohum=9,doku=.06,gokten=.18):
    g0=rk(golge) if golge is not None else None
    def f(c):
        n=g3(c.T,ol,tohum,1); b=g3(c.T,ol*18,tohum+1,2); R_=rk(renk); G=g0 if g0 is not None else R_**1.25*np.array([.46,.42,.50]); t=c.isik; C=np.where((t<.5)[:,None],G*(.72+.75*(t/.38))[:,None],R_*(.80+.26*(t-.62)/.38)[:,None]); m=ss(.38,.62,t)[:,None]; C=(G*(.72+.75*np.minimum(t/.38,1))[:,None])*(1-m)+(R_*(.80+.26*np.clip((t-.62)/.38,0,1))[:,None])*m
        C=C*(1+doku*(n-.5)*2)[:,None]*(1+doku*2*(b-.5)*2)[:,None]; C=C+gokten*(1-ss(.4,.7,t))[:,None]*np.clip(c.N[:,1],0,1)[:,None]*rk('#5a6f96')*.5; return carp(np.clip(C,0,1),.40+.60*c.ao)
    return f
def ten(renk='#c08f70',alan=None,sss=.35):
    """alan: Nx3 yerel renk (yüz bölgeleri). Işık sınırında dar kızıl şerit."""
    def f(c):
        R_=c.alan if getattr(c,'alan',None) is not None else rk(renk); C=R_*rampa(c.isik,[(0,(6,38,44)),(.38,(12,30,60)),(.62,(24,10,94)),(1,(36,5,100))])*1.12; s=np.exp(-((c.d-.03)/.09)**2)*c.g*sss; C=C*(1-s[:,None]*.35)+rk('#c4532f')*s[:,None]*.35
        p=parlama(c.N,c.L,.24,(.10,.16))*c.g*.16; C=1-(1-np.clip(C,0,1))*(1-p[:,None]); return C*(1-(1-c.ao)[:,None]*np.array([.50,.66,.70]))
    return f
def sac(renk='#4a2f22',parlak=.35,tohum=11,tel=(.018,.4,.018)):
    def f(c):
        n=g3(c.T,tel,tohum,2); C=rk(renk)*(.62+.62*n[:,None])*(.52+.62*c.isik[:,None]); q=np.exp(-((c.R@birim(np.array(c.L))-.80)/.16)**2)*c.g*parlak*(.4+n); C=C+q[:,None]*rk('#c99a72')*.55; return carp(np.clip(C,0,1),.45+.55*c.ao)
    return f
class _C: pass
def boya_sahne(B,L,tarif,g=None,a=None,yerel=None,sert=.10):
    """L: ekran ışık yönü (x sağ,y yukarı,z göze). tarif: {mat ya da ad: fonksiyon}. yerel: HxWx3 yerel renk (ten için). -> HxWx3, boş yer 0."""
    g=np.ones(B['z'].shape,np.float32) if g is None else g; a=np.ones_like(g) if a is None else a; C=np.zeros(B['N'].shape,np.float32); t=isikT(B['N'],L,g,sert); L=birim(L)
    for no,p in enumerate(B['P']):
        m=B['id']==no; f=tarif.get(p.ad,tarif.get(p.mat))
        if f is None or not m.any(): continue
        c=_C(); c.N=B['N'][m]; c.T=B['T'][m]; c.W=B['W'][m]; c.isik=t[m]; c.d=c.N@L; c.g=g[m]; c.ao=a[m]; c.L=L; c.R=2*c.N[:,2:3]*c.N-[0,0,1]; c.p=p; c.alan=yerel[m] if yerel is not None and p.mat=='ten' and p.ad=='yuz' else None; C[m]=np.clip(f(c),0,1)
    return C
def kenar_isigi(H,L2,B0,turler=('ic','siluet'),k=.35,iz=(.25,.8),tohum=0):
    """Keskin kenarlara kesintili açık çizgi (kenar parlatma). Yalnız ışığa bakan kenar. -> Tuval.cizgiler listesi."""
    r=np.random.default_rng(tohum); o=[]; l=np.array(L2,float)/np.hypot(*L2)
    for h in H:
        if h['tur'] not in turler or len(h['p'])<14: continue
        n=h['n']/np.maximum(np.hypot(*h['n'].T)[:,None],1e-6); w=np.clip((n@l+.15)/1.1,0,1); s=np.linspace(0,1,len(w)); w=w*(iz[0]+(1-iz[0])*(np.sin(s*len(w)*1.5/r.uniform(50,130)+r.random()*6)*.5+.5)); w=ndi.gaussian_filter1d(w,3)
        kay=h['n']*0-n*B0*.45; o.append((h['p']+kay,np.where(w<.12,0,w)*B0*k*2,dict(giris=.05,cikis=.05)))
    return o
