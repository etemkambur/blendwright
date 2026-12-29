"""su_sis.py: düz su, yansıma ve sis. / Flat water, reflection and mist.

Sıra / order: Tuval'e gök ve uzak kıyı -> su_yuzeyi -> yansima -> sis_bandi -> nesneler (3B) -> ön sis.
(paint sky and far shore on the Tuval -> su_yuzeyi -> yansima -> sis_bandi -> 3D objects -> front mist.)
Sınır / limits: su y=su_y düzlemidir; su_yuzeyi arka planı ufuk satırından aynalar, yalnız yatay bakan kamerada
ve uzak şeylerde doğrudur. Water is the plane y=su_y; su_yuzeyi mirrors the backdrop about the horizon row,
which is right only for a level camera and for far things. Ayrıntı / details: references/cevre-kompozisyon.md
"""
from malzeme import *

def yansit(P,su_y=0.):
    """Parçaları su düzlemine göre aynala; bütünüyle su altında kalan üçgenleri at.
    Mirror parts about the water plane; triangles fully under water are dropped."""
    out=[]
    for p in P:
        F=p.F[(p.V[p.F][...,1]>su_y).any(1)]
        if not len(F): continue
        V=p.V*[1,-1,1]+[0,2*su_y,0]; out.append(Parca(V,F[:,::-1],p.N*[1,-1,1],mat=p.mat,ad=p.ad,T=p.T))
    return out

def _dalga(t,u,genlik,tohum):
    """Satır başına yatay kayma (dalgacık): ufukta az, yakında çok. / Horizontal ripple shift, growing toward the viewer."""
    H,W=t.a.shape[:2]; n=gurultu(H,W,3*t.ss,tohum,3,(16,1))-.5; k=np.clip((np.arange(H)-u)/max(H-u,1),0,1)[:,None]
    return (np.arange(W)[None]+n*(genlik[0]+(genlik[1]-genlik[0])*k)*t.ss).astype(int).clip(0,W-1)

def su_yuzeyi(t,K,derin='#1f3a48',koyu=.62,dalga=(2,46),tohum=5):
    """Ufkun altını su yap: üstteki arka planın dalgalı aynası, yakına doğru 'derin' renge koyulaşır.
    Fill below the horizon with a rippled mirror of the backdrop, darkening toward 'derin'. dalga: (far, near) px."""
    H=t.a.shape[0]; u=int(K.ufuk()*t.ss)
    if not 0<u<H: raise ValueError('ufuk kare disinda / horizon is outside the frame')
    d=np.arange(u,H); ay=np.clip(2*u-d,0,u-1); ayna=t.a[ay[:,None],_dalga(t,u,dalga,tohum)[u:]]
    k=(ss(0,1,(d-u)/(H-u))*koyu)[:,None,None]; t.a[u:]=ayna*(1-k)*np.array([.90,.94,.96],np.float32)+rk(derin)*k

def yansima(t,K,P,L,tarif,su_y=0.,alfa=.94,kis=(.6,.68,.76),dalga=34,parlak=('isik',),tohum=11):
    """P'nin gerçek aynasını (yansit) çizip suya bas. L: ekran ışığı, tarif: boya_sahne tarifi.
    kis: yansımanın renk çarpanı. parlak: yansıması parlak kalacak parça adları (pencere ışığı).
    Render the true mirror of P onto the water. Returns the mask. Gölge yok / no shadows in the reflection."""
    B=sahne(yansit(P,su_y),K,t.ss); C=boya_sahne(B,L,tarif); H,W=t.a.shape[:2]; u=int(K.ufuk()*t.ss)
    sat=np.arange(H)[:,None]; ix=_dalga(t,u,(0,dalga),tohum); M=(B['var']*1.)[sat,ix]*(sat>u); C=C[sat,ix]
    C=C*np.array(kis,np.float32)+rk('#22404c')*.12
    kes=1-.75*ss(.55,.75,gurultu(H,W,2.6*t.ss,tohum+2,4,(30,1)))   # yatay kopukluk / horizontal breaks
    t.boya((M*kes).astype(np.float32),C.astype(np.float32),alfa)
    for ad in parlak:
        q=ndi.gaussian_filter(M*sec(B,ad)[sat,ix],(3*t.ss,1.5*t.ss))
        if q.max()>0: t.boya(q.astype(np.float32),'#ffc472',.75)
    return M

def sis_bandi(t,y,kalinlik,renk='#e6e2d8',guc=.9,leke=70,tohum=21):
    """Ekranda yatay, parçalı sis şeridi. y: merkez satırı, kalinlik: yarı kalınlık (son piksel).
    A patchy horizontal mist strip in screen space; y is the center row, kalinlik the half thickness (final px)."""
    H,W=t.a.shape[:2]; yy=np.arange(H)[:,None]/t.ss
    m=np.exp(-((yy-y)/kalinlik)**2)*(.35+.65*gurultu(H,W,leke*t.ss,tohum,4,(5,.6)))
    t.boya(np.clip(m*1.15,0,1).astype(np.float32),renk,guc)

def derinlik_sisi(C,B,bas=12.,uzak=26.,guc=.62,renk='#c3cbcc'):
    """boya_sahne çıktısını uzaklıkla sise kat (t.boya'dan önce). bas: sisin başladığı derinlik, uzak: yayılma.
    Blend boya_sahne colors into mist by depth, before t.boya. Returns the new HxWx3."""
    D=np.where(B['var'],B['z'],0); return mix(C,rk(renk),guc*(1-np.exp(-np.clip(D-bas,0,None)/uzak)))
