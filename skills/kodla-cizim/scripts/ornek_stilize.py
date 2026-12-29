"""Stilize oran: 3,7 baş boyu, büyük baş, iri el, kısa bacak. python ornek_stilize.py cikti.png voksel ss   (deneme .05 1, 25 sn; son .03 2, 105 sn)"""
import sys; from karakter import *; import ornek_balta as e_balta
YUZ=dict(goz=1.34,burun=1.45,cene=1.12,kas=-.45)          # büyük göz, iri burun, geniş çene
RENK=dict(yun=kumas('#a35a3c','#4c2632'),bordur=kumas('#d3ab58','#5a4038',doku=.05),keten=kumas('#d8c9a6','#7a6a68',doku=.04),kaba=kumas('#56666b','#2b3140'),atki=kumas('#3f7f78','#1f3a4a',doku=.05),sac=sac('#7c3f22',.28,tel=(.016,.35,.016)),kurk=sac('#94887a',.18,tel=(.05,.3,.05)))
def poz():
    """Ağırlık s=+1 bacakta, el belde; öteki el yere dayalı kısa baltada."""
    i=Iskelet(olcu=Iskelet.STILIZE,leg=(-8,2,6),gogus=(6,-3,-6),bas=(16,2,4),kay=(.10,0,0)); a=.36*i.o['ayak']
    i.ayak_koy(1,(.34,a+.02,.10),(.2,0,-1),(.34,0,-1)); i.ayak_koy(-1,(-.60,a,-.20),(-.45,0,-1),(-.75,0,-1)); i.taban()
    kok=np.array([-1.62,0,-.62]); yon=B1((.0,1,.02)); kv=kok+yon*2.72; fr=B1((-.88,-.05,-.48)); i.el_koy(-1,kv-fr*.5,(-.75,-.35,.6),(fr,yon)); m=(.86+.14*i.o['kol'])*i.o['el']; R=i.Re[-1]
    i.bi[-1]=kv+R[1]*.285*m-R[0]*.150*m; i.di[-1],_,o=i._ik(i.om[-1],i.bi[-1],i.Lu,i.Lf,(-.75,-.35,.6)); u,f=i.di[-1]-i.om[-1],i.bi[-1]-i.di[-1]; i.Ru[-1]=cer(u,-o); i.Rf[-1]=cer(f,f-u*(f@u)/(u@u))
    i.el_koy(1,i.P((1.02,.22,-.02)),(1,-.05,.35),((-.55,-.42,-.80),(0,1,.1))); return i,kok,yon
def silah(kok,yon,k=1.5):
    A,D=e_balta.balta(.62); x=np.array([1,0,.35]); x=B1(x-yon*(x@yon)); R=np.stack([x,yon,np.cross(x,yon)]); t=kok+yon*1.57*k
    return [p.tasi(R,t,k) for p in A if p.ad!='kayis'],[(np.asarray(a)*k@R+t,np.array(n,float)@R,q) for a,n,q in D]
if __name__=='__main__':
    ad,vox,s_=cikti('h_stilize.png',.05,1); W,H=2920,1330; t=Tuval(W,H,s_,'#d6d0c4'); L=(-.45,.75,.55); Y0=H-90; TARIF.update(RENK); E=e_balta.TARIF; TARIF.update({k:v for k,v in E.items() if k not in TARIF},sargi=E['deri'],bag=E['deri2'],sap=E['ahsap'],uc=E['ahsap'])
    kad=kalin(.85,kas=lambda s:4.2*np.interp(s,[0,.12,.6,1],[.5,1,.8,.15]),oyma=.3,**CIZGI)
    def ciz(P,D,yaw,cx,OL,pit=0,B0=3.4):
        g=np.array([0,0,-20.])@don(yaw,pit); K=Kam(W,H,g,(0,0,0),olcek=OL,kay=(cx-W/2,Y0-H/2)); B,C,hh=kare(P,D,K,L,s_); t.boya(B['var']*1.,C); t.cizgiler(agirlik(hh,B0,isik=(-.5,.8),kademe=kad),'#211a1e'); return B
    sol=890; i,kok,yon=poz(); P,D=karakter(i,vox,(dict(kivrim=.30,basparmak=.35),dict(kivrim=.80,basparmak=.9)),vox*.5,yuz=YUZ); A,AD=silah(kok,yon); OL=165
    xx,yy=np.meshgrid(np.arange(W*s_)/s_,np.arange(H*s_)/s_); t.boya(np.exp(-(((xx-470)/380)**2+((yy-Y0-6)/34)**2)*1.6),'#6f6876',.7,'carp'); ciz(P+A,D+AD,-14,470,OL,4,3.8)
    i=apoz(Iskelet.STILIZE); P,D=karakter(i,vox,kvox=vox*.5,yuz=YUZ); u=i.o['bas']; tepe=i.F((0,(1-.06)*u,0))[1]; OL=150; X=((1300,0,'Önden'),(1900,90,'Yandan'),(2470,180,'Arkadan')); y=lambda h:Y0-h*OL
    n=tepe/u; print('baş boyu',round(n,2)); cz=[(np.array([[sol,y(tepe-k*u)],[W-40,y(tepe-k*u)]]),1.3,dict(giris=0,cikis=0)) for k in range(int(n)+1)]+[(np.array([[sol,Y0],[W-40,Y0]]),2,dict(giris=0,cikis=0))]; t.cizgiler(cz,'#7fa3b8',.9)
    for k in range(int(n)+1): t.yazi((W-36,y(tepe-k*u)-10),str(k),16,'#54707f')
    for cx,yaw,x in X: ciz(P,D,yaw,cx,OL); t.yazi((cx,16),x,26,'#444',orta=True)
    t.yazi((470,16),'Duruş',26,'#444',orta=True); t.yazi((W-250,Y0+30),f'{n:.1f} baş boyu'.replace('.',','),20,'#54707f'); t.kaydet(ad)
