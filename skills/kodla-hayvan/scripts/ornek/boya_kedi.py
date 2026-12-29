# tekir boyasi: gri-kahve zemin, koyu cizgi, acik agiz/gogus/karin/corap. Nokta rengi, H=1 olcusunde
from form import *; from sahne import ss, mix, boya, boru
import kedi
GRI,KOYU,KREM,BUR,PEMBE=(.225,.170,.122),(.034,.025,.020),(.66,.57,.46),(.40,.125,.10),(.56,.30,.24)
def cizgi2(U,Q,r0,r1):
    """2B duzlemde (U: n x 2) kirik cizgiye uzaklik / o yerdeki yari en; 1 = kenar"""
    Q=egri(np.asarray(Q,float),40); rr=np.linspace(r0,r1,40); rr=np.maximum(rr*np.minimum(1,np.linspace(0,1,40)*5+.35),.002); D=np.linalg.norm(U[:,None]-Q[None],axis=2)/rr[None]; return D.min(1)
def renkler(v,n,kab,P):
    hh=kedi.h; X,Y,Z=np.abs(v[:,0]),v[:,1],v[:,2]; A=np.c_[X,Y,Z]; nx=n[:,0]*np.sign(v[:,0]); tir=.010*np.sin(X*95+Y*70)+.007*np.sin(Y*160-X*60)
    C=np.tile(GRI,(len(v),1)); Ah=kedi.ters_h(A); Yh,Zh=Ah[:,1],Ah[:,2]; Xh=Ah[:,0]; kafa=((Xh/.42)**2+((Yh+.37)/.34)**2+((Zh-1.22)/.25)**2<1)|(Zh>1.36)&(Y<.1)
    kuyr=(Y>.70)&(Z>.70)|(Z>1.05)&(Y>.4); bacak=1-ss(Z,.50,.58)
    # acik yerler
    d=np.sqrt((X/.115)**2+((Y+.27)/.20)**2+((Z-.80)/.26)**2); C=mix(C,KREM,(1-ss(d+tir*2,.90,1.06))*(Y<-.05)*(~kafa))                                                          # gogus
    C=mix(C,KREM,ss(-n[:,2],.40,.80)*(1-ss(X+tir,.05,.10))*(Z>.50)*(1-ss(Z,.66,.72))*ss(Y,-.16,-.04)*(1-ss(Y,.52,.64))*.85)                                                     # karin
    # govde cizgileri: sirttan asagi incelen, hafif one yatik
    f=Y*7.6-.55*(Z-.80)+.10*np.sin(Z*17)+.06*np.sin(Y*23); th=np.interp(Z,[.62,.72,.96],[1.12,.62,.30]); g=np.sin(2*np.pi*f); C=mix(C,KOYU,ss(g,th-.10,th+.10)*ss(Y,-.12,-.05)*(1-ss(Y,.66,.72))*(~kuyr)*(~kafa)*ss(Z,.60,.68)*.92)
    C=mix(C,KOYU,(1-ss(X+tir*.6,.020,.032))*ss(n[:,2],.3,.7)*(Y>-.12)*(Z>.86)*(~kafa)*(~kuyr))                                                                                   # sirt cizgisi
    # bacak bantlari ve corap
    fb=Z*9.5+.12*np.sin(np.arctan2(X-.117,Y-np.where(Y<.25,-.02,.66))*2); C=mix(C,KOYU,ss(np.sin(2*np.pi*fb),.42,.62)*(1-ss(Z,.56,.64))*(Z>.17)*(X>.03)*(.35+.65*ss(nx,-.4,.1))*.9)
    C=mix(C,KREM,1-ss(Z+.018*np.sin(np.arctan2(X-.115,Y-np.where(Y<.25,-.06,.62))*5),.125,.145))
    # kuyruk halkalari
    dq,t=boru(v,egri(np.array(P['kuyruk']),200),1.,sim=False); C=mix(C,KOYU,ss(np.sin(2*np.pi*(t*8.5+.1)),.15,.40)*ss(t,.10,.16)*kuyr); C=mix(C,KOYU,ss(t,.90,.925)*kuyr)
    # ---- yuz
    xz=np.c_[Xh,Zh]; yz=np.c_[Yh,Zh]; on=kafa*(n[:,1]<.35)
    m=np.sqrt((Xh/.150)**2+((Yh+.57-kedi.BR)/.17)**2+((Zh-1.105)/.082)**2); C=mix(C,KREM,(1-ss(m+tir*.8,.86,1.10))*kafa); C=mix(C,KREM,(1-ss(Zh+tir*.3,1.060,1.095))*kafa*(Yh<-.30))                              # agiz, cene
    gc,R,b=P['goz']; ka=P['kapak']; gd=np.linalg.norm(A-gc,axis=1); w=np.zeros(len(v)); i=gd<2.2*R; w[i]=1-ss(ka(A[i]),.22,.50); C=mix(C,tuple(.55*np.array(KREM)+.45*np.array(GRI)),w*(Y<-.36)*.8)       # goz cevresi acik
    for Q,a,e in (([(0,1.335),(0,1.39),(0,1.47)],.010,.013),([(.030,1.322),(.046,1.365),(.044,1.47)],.010,.013),([(.078,1.338),(.092,1.385),(.092,1.46)],.010,.011)): C=mix(C,KOYU,(1-ss(cizgi2(xz,Q,a,e),.8,1.15))*on*(Zh>1.31)*(Xh<.13))    # alin M'si
    for Q,a,e in (([(-.425,1.222),(-.34,1.215),(-.22,1.175),(-.13,1.11)],.012,.014),([(-.455,1.150),(-.37,1.135),(-.27,1.09),(-.20,1.03)],.011,.013)): C=mix(C,KOYU,(1-ss(cizgi2(yz,Q,a,e),.8,1.15))*kafa*(Xh>.13))                            # yanak cizgileri
    ense=ss(np.sin(2*np.pi*(Xh*11+.25)),.35,.6)*kafa*(n[:,1]>.0)*(Zh>1.18)*(Xh<.16); C=mix(C,KOYU,ense*.8)
    # kulak
    U=kedi.KULAK; q0,q1=U['q0'],U['q1']; y=bir(q1-q0); nz=V3(U['yuz']); f=bir(nz-y*(nz@y)); s=np.cross(f,y); L=np.linalg.norm(q1-q0); u=((A-q0)@y)/L; a=np.abs((A-q0)@s)/U['en']; kl=(Zh>1.355)&(u>.02)&(u<1.2)&(np.abs((A-q0)@f)<.11)
    ic=kl*ss((n*np.c_[np.sign(v[:,0]),np.ones(len(v)),np.ones(len(v))])@f,.15,.5)*(1-ss(a/np.interp(u,[0,.3,.65,1],[.62,.66,.44,.08]),.80,1.02))*ss(u,.14,.26); C=mix(C,KOYU,kl*ss(u+.04*np.sin(a*9),.66,.82)*(1-ic)*.9); C=mix(C,PEMBE,ic)
    for K_,w_,b_,s_ in P['tutam']:                                     # ayri tutam tek renk
        Q=egri(np.c_[np.asarray(K_),np.broadcast_to(w_,len(K_))],24); lo,hi=Q[:,:3].min(0)-.08,Q[:,:3].max(0)+.08; i=np.flatnonzero(((A>lo)&(A<hi)).all(1))
        if not len(i): continue
        D=np.linalg.norm(A[i][:,None]-Q[None,:,:3],axis=2); j=D.argmin(1); t_=j/23; m=D[np.arange(len(i)),j]<1.12*Q[j,3]+.004
        c=KREM if kedi.ters_h(K_[-1])[2]<.97 else GRI; C[i]=mix(C[i],c,m*ss(t_,.22,.34))
        if K_[-1][2]>.8: C[i]=mix(C[i],KOYU,m*ss(t_,.74,.84)*(.9 if c is GRI else .0))
    w=np.zeros(len(v)); i=gd<1.7*R; w[i]=(1-ss(ka(A[i]),.08,.15)); C=mix(C,(.020,.014,.012),w*(Y<-.36))
    C=mix(C,BUR,1-ss(np.sqrt((Xh/(.030*ss(Zh,1.118,1.150)+.006))**2+((Yh+.622-kedi.BR)/.030)**2+((Zh-1.155)/.026)**2),.90,1.08))
    return np.clip(C*(.92+.20*np.clip(kab/.010,0,1))[:,None],0,1)
def goz_rengi(x,y,r,yu,mx,ss,G):
    """goz dokusu: x,y piksel, r merkezden uzaklik (1 = kenar), yu yukari"""
    c=np.ones((G,G,3))*(.90,.88,.84); kehr=np.array((.30,.34,.045))
    c=mx(c,(.03,.025,.01),1-ss(r,.80,.835)); c=mx(c,kehr,1-ss(r,.73,.77)); c=mx(c,(.72,.70,.16),(1-ss(r,.35,.74))*(1-ss(yu,.30,.65))); c=mx(c,(.010,.007,.007),1-ss(np.hypot((x-G/2)/.46,(y-G/2)/1.18)/(G/2),.44,.465)); c=mx(c,(.06,.07,.015),(1-ss(r,.72,.77))*ss(yu,.55,.92)*.7)
    return c
