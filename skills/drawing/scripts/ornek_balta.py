"""Malzemeli prop: metal, ahşap, deri, pirinç. python ornek_balta.py cikti.png ss   (ss=1 deneme, 2 son)"""
import sys; from malzeme import *
def balta(sap=1.):
    """sap: sap ve sargı kalınlık katsayısı (asa boyu baltada .6)."""
    P=[]; D=[]
    p2=egri([(-.05,.985,1),(-.20,1.02),(-.42,1.14),(-.68,1.36,1),(-.765,1.17),(-.782,1.065,1),(-.757,1.045,1),(-.788,1.02,1),(-.795,.82),(-.775,.70,1),(-.752,.690,1),(-.768,.665,1),(-.73,.47),(-.60,.24,1),(-.50,.42),(-.38,.60),(-.22,.72),(-.05,.765,1)],True,.018)
    g=levha(p2,.15,pah=.10,pahk=.0,ad='agiz',mat='celik'); kz=lambda x:np.interp(x,[-.8,-.55,-.25,0],[.30,.42,.85,1.25])
    for A in [g.V]+[h[0] for h in g.hat]: A[:,2]*=kz(A[:,0])
    P.append(g)
    # oyma: ağza koşut iki hat ve küçük baklava
    for w in (0,.03): q=egri([(-.58+w,1.10-w*1.2),(-.635+w,.96),(-.645+w,.80),(-.61+w,.62),(-.555+w,.50+w*1.2)],adim=.02); D.append((np.c_[q,-.075*kz(q[:,0])-.004],(0,0,-1),'oyma'))
    c=np.array([-.38,.88]); q=egri([(c[0],c[1]+.10,1),(c[0]+.055,c[1],1),(c[0],c[1]-.10,1),(c[0]-.055,c[1],1)],True,.01); D.append((np.c_[q,-.075*kz(q[:,0])-.004],(0,0,-1),'oyma'))
    P.append(torna((0,.715,0),(0,1,0),[(0,.085,1),(0,.118,1),(.035,.128,1),(.06,.112,1),(.26,.112,1),(.285,.128,1),(.32,.118,1),(.32,.08,1)],64,ad='goz_',mat='celik'))
    R=don(0,0,90); P.append(kutu((.15,.875,0),(.10,.15,.13),ad='tepe',mat='celik')); P.append(kutu((.245,.875,0),(.12,.215,.19),ad='tepe',mat='celik'))
    # sap: boyuna S eğrili, uçta topuz
    y=np.linspace(-1.55,1.12,80); x=.045*np.sin((y+1.55)/2.67*np.pi*1.7)-.02; x-=np.interp(.875,y,x); om=np.c_[x,y,0*y]; r=np.interp(y,[-1.55,-1.50,-1.40,-1.28,-.9,0,.7,1.12],[.05,.078,.082,.062,.060,.056,.064,.066])*np.interp(y,[-1.55,-1.4,.5,.75],[1,sap,sap,1]); s=tup(om,r,36,yas=1.25,ad='sap',mat='ahsap'); n=36; T=np.zeros_like(s.V); a=np.tile(np.arange(n)*2*np.pi/n,80); T[:,0]=s.V[:,1]; T[:,1]=np.cos(a)*.06+.3; T[:,2]=np.sin(a)*.06+.3; s.T=T; P.append(s)
    P.append(torna((np.interp(1.12,y,x),1.115,0),(0,1,0),[(0,.066,1),(.03,.055,1),(.03,0)],36,ad='uc',mat='ahsap')); P.append(torna((x[0],-1.555,0),(0,1,0),[(0,0),(0,.060,1),(.05,.100),(.10,.106),(.14,.098),(.165,.080,1)],40,ad='topuz',mat='pirinc'))
    # deri sargı: sarmal şerit
    u=np.linspace(0,1,700); yy=-1.28+u*.86; th=u*2*np.pi*11; xx=np.interp(yy,y,x); rr=np.interp(yy,y,r)+.008; sr=tup(np.c_[xx+np.cos(th)*rr,yy,np.sin(th)*rr*1.25],.046,12,yas=.30*(.5+.5*sap),yuz=np.c_[np.cos(th),0*th+.22,np.sin(th)],ad='sargi',mat='deri')
    P.append(sr)
    for yb in (-1.30,-.40): xb=np.interp(yb,y,x); P.append(torna((xb,yb-.02,0),(0,1,0),[(0,.02+.060*sap,1),(.0,.03+.058*sap),(.045,.03+.058*sap),(.045,.02+.058*sap,1)],40,ad='bag',mat='deri2'))
    # sarkan kayış
    k=egri([(.07,-1.31),(.16,-1.42),(.15,-1.62),(.20,-1.80)],adim=.02); P.append(tup(np.c_[k,-.06-.02*np.sin(k[:,1]*6)],np.interp(np.linspace(0,1,len(k)),[0,.9,1],[.022,.026,.008]),10,yas=.35,ad='kayis',mat='deri2'))
    for yy_ in (.81,.94): P.append(kure((.0,yy_,-.105),.022,24,ad='percin',mat='pirinc'))
    return P,D
TARIF=dict(celik=metal(.14,.42,'#eef2f8',leke=.55,ol=.3),pirinc=metal(.14,0,'#e8b45a',gok=(44,12,86),yer=(24,55,40),leke=.5,ol=.12),ahsap=ahsap('#a98660','#54362a'),deri=deri('#6a4033',ol=.03,asinma=.5),deri2=deri('#4e2a22',ol=.03))
if __name__=='__main__':
    ad,s_=cikti('e_balta.png',1); W,H=1000,1400; t=Tuval(W,H,s_,'#a9a49b'); P,D=balta(); R=don(0,0,-24); P=[p.tasi(R) for p in P]; D=[(a@R,np.array(n,float)@R,x) for a,n,x in D]
    K=Kam(W,H,(-1.6,.9,-6.),(0,0,0),fov=30).sigdir(P,.09); L3=np.array([-.65,.8,-.75]); Le=ekranL(K,L3); B=sahne(P,K,s_); g=golge(B,L3,pay=.006); a=ao(B,.10)*(.35+.65*ao(B,.035)); m=B['var']*1.
    # zemin: ortası açık, köşe koyu (nesneyle fark >= 30 L)
    yy,xx=np.mgrid[0:H*s_,0:W*s_]/s_; v=np.hypot((xx-W*.5)/W,(yy-H*.45)/H); zem=mix(rk('#cfc8bb'),rk('#8b867f'),ss(.1,.75,v)[...,None]); zem=ressam(zem,((70*s_,.5),(36*s_,.35)),oynama=.02,esik=-1); t.a[:]=zem
    gm=np.roll(ndi.gaussian_filter(m,16*s_),(30*s_,34*s_),(0,1)); t.boya(gm,'#6f6878',.55,'carp')
    C=boya_sahne(B,Le,TARIF,g,a); hh=hatlar(B,eps=.012,enaz=8,hale=0,detay=D); dol=C.copy(); ix=ndi.distance_transform_edt(~B['var'],return_indices=True)[1]; dol=C[ix[0],ix[1]]
    C2=ressam(dol,((16*s_,.55),(8*s_,.55)),oynama=.03,esik=.012); C=C*.55+C2*.45; t.boya(m,C)
    L2=Le[:2]; ke=kenar_isigi([h for h in hh if P[h['no']].mat in('celik','pirinc')],L2,4.2,k=.36); t.cizgiler(ke,'#e8ebee',.85,kes=m); ke=kenar_isigi([h for h in hh if P[h['no']].mat in('ahsap','deri2')],L2,3.5,k=.3); t.cizgiler(ke,'#e6bd8c',.6,kes=m)
    t.cizgiler([(h['p']+[1.6,1.6],1.6) for h in hh if h['tur']=='oyma'],'#dfe6ee',.7); t.cizgiler(agirlik(hh,4.2,isik=L2,isik_guc=.65,kademe=dict(siluet=.5,ic=.26,temas=.42,oyma=.30)),'#221a1e',.92); t.kaydet(ad); im=t.son(); denetim(im); kucuk(im,ad.replace('.png','_kucuk.png'))
