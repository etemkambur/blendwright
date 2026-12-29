"""Fener konsept sayfası: 3/4 boyalı görünüş + aynı ölçekte ön ve yan. Cam, iç ışık, hale, düz yüzlü metal burada. python ornek_fener.py cikti.png ss   (deneme 1, son 2: ~100 sn)"""
import sys; sys.dont_write_bytecode=True
from malzeme import *
A=lambda *q:np.array(q,float)
hw=lambda y:.30+.06*(y-.28)/.80        # govde yarim eni: yukari dogru acilir
Y0_,Y1_=.28,1.08
def dik(x,z,ex,ez,y0,y1,**k):
    """Govde egimini izleyen dikme. x,z: hw carpani + kayma."""
    f=lambda y:[(x[0]*hw(y)+x[1]+a*ex,y,z[0]*hw(y)+z[1]+b*ez) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; return blok(f(y0),f(y1),**k)
def fener():
    P=[]; D=[]
    for sx in (1,-1):
        for sz in (1,-1):
            P.append(torna((sx*.30,0,sz*.30),(0,1,0),[(0,0),(0,.045,1)]+[(.12*u,.045+.043*np.sin(np.pi*u**.9)+.015*u) for u in np.linspace(.05,.95,14)]+[(.12,.06,1)],40,ad='ayak',mat='pirinc'))
            P.append(dik((sx,0),(sz,0),.045,.045,Y0_-.02,Y1_+.02,ad='dikme',mat='demir'))
    P.append(cokgen([(.08,0),(.08,.40,1),(.11,.43,1),(.17,.43,1),(.205,.385,1),(.235,.365),(.28,.36,1),(.28,0)],ad='taban',mat='demir'))
    P.append(cokgen([(1.08,0),(1.08,.43,1),(1.11,.455,1),(1.16,.455,1),(1.16,0)],ad='korniş',mat='demir'))
    # cati: pagoda egrisi
    y=np.linspace(0,1,14); cr=[(1.20+.34*t,.12+.40*(1-t)**2.1) for t in y]
    P.append(cokgen([(1.15,0),(1.15,.53,1),(1.20,.53,1)]+cr[1:-1]+[(1.54,.12,1),(1.54,0)],ad='cati',mat='cati'))
    for sx in (1,-1):
        for sz in (1,-1):
            q=A(*[(sx*r,yy+.004,sz*r) for yy,r in cr]); P.append(tup(q,np.linspace(.028,.018,len(q)),14,ad='sirt',mat='pirinc'))
            e=q[0]+A(sx*.012,-.012,sz*.012); P.append(kure(e,.045,28,ad='kosebas',mat='pirinc'))
    P.append(torna((0,1.53,0),(0,1,0),[(0,0),(0,.20,1),(.03,.20,1),(.03,.105,1),(.12,.105,1),(.12,.165,1),(.15,.165,1)]+[(.15+.11*u,.03+.135*(1-u)**1.5) for u in np.linspace(.06,1,14)]+[(.30-.045*np.cos(w),.052*np.sin(w)+.004) for w in np.linspace(.65,np.pi,16)],64,ad='baca',mat='pirinc'))
    # kemerli yuz levhalari (acikligi altta: delik gerekmiyor)
    ic=[(-.21,.09,1),(-.246,.40),(-.225,.53),(-.16,.65),(-.08,.72),(0,.775,1)]; ic[0]=(-(.30-.09),.0,1); dx=.03
    kem=lambda dx:[(-(.30-dx),0,1)]+ic+[(-a[0],*a[1:]) for a in ic[:-1][::-1]]+[(.30-dx,0,1),(.36-dx,.80,1),(-(.36-dx),.80,1)]
    eg=np.degrees(np.arctan(.06/.80))
    for k_ in range(4):
        w=k_*90; on=k_==0; g=levha(egri(kem(.02 if on else .03),True,.012),.035,ad='kemer%d'%k_,mat='pirinc' if on else 'demir'); R=don(0,-eg)@don(w); u=don(w)
        P.append(g.tasi(R,A(0,.28,-(hw(.28)+(.030 if on else .005)))@u))
        f=lambda y,dz,ez,xx=.31:[(x*xx,y,-(hw(y)+dz)+z*ez) for x,z in ((-1,-1),(1,-1),(1,1),(-1,1))]
        if not on: P.append(blok(f(.27,.016,.022,.262),f(.34,.016,.022,.266),ad='esik',mat='demir').tasi(u))
    # on kapak: yan cubuklar, alt cubuk, mentese, mandal
    P.append(blok(f(.285,.034,.028,.281),f(.355,.034,.028,.286),ad='kemer0',mat='pirinc'))
    for y_ in (.42,.92): P.append(torna((-hw(y_)-.012,y_-.05,-hw(y_)-.062),(0,1,0),[(0,0),(0,.026,1),(.10,.026,1),(.10,0)],28,ad='mentese',mat='demir'))
    y_=.64; P.append(kutu((hw(y_)-.035,y_,-hw(y_)-.062),(.13,.045,.028),ad='mandal',mat='demir')); P.append(kure((hw(y_)-.075,y_,-hw(y_)-.085),.030,28,ad='topuz',mat='pirinc'))
    # askı kolu
    for s in (1,-1): P.append(torna((s*.40,1.12,0),(s,0,0),[(0,0),(0,.075,1),(.06,.075,1),(.06,.045,1),(.185,.045,1),(.185,.062,1),(.215,.062,1),(.215,0)],40,ad='mil',mat='pirinc'))
    h=egri([(-.575,1.12),(-.60,1.42),(-.52,1.80),(-.36,2.04),(-.20,2.085),(.20,2.085),(.36,2.04),(.52,1.80),(.60,1.42),(.575,1.12)],adim=.015); P.append(tup(np.c_[h,0*h[:,0]],.026,18,ad='kol',mat='demir'))
    x=np.linspace(-.26,.26,30); P.append(tup(np.c_[x,0*x+2.085,0*x],.050+.018*np.cos(x/.26*np.pi/2),28,ad='tutamak',mat='deri'))
    for s in (1,-1): P.append(torna((s*.25,2.085,0),(s,0,0),[(0,0),(0,.066,1),(.045,.066,1),(.045,0)],36,ad='bilezik',mat='pirinc'))
    for x0 in np.linspace(-.20,.20,7):
        a=np.radians(np.linspace(0,360,50)); r=.050+.018*np.cos(x0/.26*np.pi/2)+.002
        q=np.c_[x0+.03*np.sin(a),2.085+r*np.cos(a),r*np.sin(a)]; D.append((q,np.c_[0*a,np.cos(a),np.sin(a)],'ara'))
    # isik tasi ve yuvasi
    P.append(torna((0,.27,0),(0,1,0),[(0,0),(0,.17,1),(.025,.17,1),(.045,.08),(.09,.07),(.15,.125,1),(.15,0)],48,ad='yuva',mat='pirinc'))
    kr=cokgen([(0,.04,1),(.10,.085,1),(.34,.105,1),(.56,0)],6,ad='kristal',mat='kristal'); P.append(kr.tasi(don(12),(0,.37,0)))
    for w,r_,s in ((35,24,.55),(-60,-26,.48),(170,-18,.42)): P.append(kr.tasi(don(0,0,r_)@don(w),(0,.39,0),s))
    for p in P[-4:]: p.eps=.003
    C=[]
    for k_ in range(4): f=lambda y:[(x*(hw(y)-.03),y,-(hw(y)-.02)+z*.006) for x,z in ((-1,-1),(1,-1),(1,1),(-1,1))]; C.append(blok(f(.28),f(1.08),ad='cam%d'%k_,mat='cam').tasi(don(k_*90)))
    return P,D,C
def B_(q,x0): n=q.mean(0)-A(x0,2.085,0); n[0]=0; return n/np.linalg.norm(n)
KM=A(0,.68,0)
TARIF=dict(demir=metal(.26,0,'#7f8797',leke=.7,ol=.25),cati=metal(.30,.35,'#73869a',leke=.8,ol=.22),pirinc=metal(.16,0,'#e8b45a',gok=(44,12,88),yer=(24,55,42),leke=.45,ol=.14),deri=deri('#6a4033',ol=.04,asinma=.5),
    kristal=lambda c:rampa(np.clip(.45+.55*c.N[:,2]*.6+.3*c.N[:,1]-.15*c.N[:,0],0,1),[(0,'#f08a2c'),(.45,'#ffc45e'),(.8,'#fff0b8'),(1,'#fffbe8')]))
for k_ in('dikme','taban','korniş','esik','mandal','kemer1','kemer2','kemer3'): TARIF[k_]=yassi(TARIF['demir'])
TARIF['kemer0']=yassi(TARIF['pirinc'],.42,.45)
for k_ in('mil','bilezik'): TARIF[k_]=metal(.16,.35,'#e8b45a',gok=(44,12,88),yer=(24,55,42),leke=.45,ol=.14)
def bl(a,sg):
    """Buyuk yaricapli bulaniklik, kucuk boyda."""
    f=max(1,int(sg/6)); im=Image.fromarray(np.asarray(a,np.float32)); k=np.asarray(im.resize((a.shape[1]//f,a.shape[0]//f),Image.BOX)); return np.asarray(Image.fromarray(ndi.gaussian_filter(k,sg/f,truncate=3)).resize((a.shape[1],a.shape[0]),Image.BILINEAR))+0.
def ciz(t,K,P,D,C,L,B0,parla=1.):
    s=t.ss; Lw=np.array(L,float)*[1,1,-1]@K.R; B=sahne(P,K,s); G=sahne(P+C,K,s); m=B['var']*1.; olc=K.olcek or K.f/np.linalg.norm(K.g)
    a=ao(B,.14)*(.5+.5*ao(B,.05)); x=boya_sahne(B,L,TARIF,golge(B,Lw,2200,pay=.012),a)
    # kristalin ic isigi: nokta isik (dunya)
    n=(B['N']*[1,1,-1])@K.R; v=KM-B['W']; d=np.linalg.norm(v,axis=-1); w=np.clip((n*v).sum(-1)/np.maximum(d,1e-6),0,1)/(1+(d/.30)**2); ic_=(np.abs(B['W'][...,0])<.40)&(np.abs(B['W'][...,2])<.40)&(B['W'][...,1]<1.16)
    kr=sec(B,'kristal'); w=ndi.gaussian_filter(w*ic_*~kr*B['var'],1.*s); x=1-(1-x)*(1-(np.clip(w*2.0*parla,0,1))[...,None]*rk('#ff9a3c'))
    # arka hale (figurun arkasinda)
    e=np.where(kr,1.,0.); hl=bl(e,.30*olc*s); hl/=max(hl.max(),1e-6); t.boya(hl*.55*parla,'#ffb050',1.,'perde'); t.boya(m,x)
    cam=(sec(G,'cam')*1.); cam=ndi.gaussian_filter(cam,.6*s)
    # icerisi: sicak dolgu + kristal cevresinde parlama
    t.boya(cam*(1-kr*.9),'#7a4a2c',.30); yk=bl(e,.10*olc*s); yk/=max(yk.max(),1e-6); gn=bl(e,.22*olc*s); gn/=max(gn.max(),1e-6); t.boya(cam*(.50*gn+.42*yk)*(1-kr*.75)*parla,'#ffb347',1.,'perde')
    # cizgiler: camin ardindaki cizgi soluk
    H=hatlar(B,eps=.012,enaz=8,detay=D); kd=dict(siluet=.55,ic=.28,temas=.40,ara=.32); ln=agirlik(H,B0,isik=L[:2],kademe=kd); t.cizgiler(ln,'#231a1e',.95,kes=1-cam); t.cizgiler(ln,'#7a3d1c',.60,kes=cam)
    met=[h for h in H if h['no']>=0 and P[h['no']].mat in('demir','pirinc','cati')]; t.cizgiler(kenar_isigi(met,L[:2],B0*.95,k=.34),'#eef0ee',.8,kes=m*(1-cam))
    # cam yansimasi: yalniz one bakan camlarda capraz serit
    for p in C:
        q=K.iz(p.V)[:,:2]; no=G['P'].index(p); mk=(G['id']==no)*1.
        if mk.sum()<400*s*s: continue
        T=G['T']; u=T[...,0]+.55*(T[...,1]-.68); sr=ss(-.17,-.16,u)*ss(-.085,-.095,u)+.6*ss(-.06,-.055,u)*ss(-.03,-.035,u); t.boya(mk*sr*.30,'#fff4dc',1.,'perde')
    t.boya(bl(e,.05*olc*s)*.45*parla,'#ffd890',1.,'perde'); return B
if __name__=='__main__':
    ad,s=cikti('fener.png',1); W,H=2800,1480; PX=1060; P,D,C=fener(); t=Tuval(W,H,1,'#d3cec4'); L=(-.5,.75,.6)
    yy,xx=np.mgrid[0:H,0:W]; v=np.hypot((xx-PX*.5)/PX,(yy-H*.52)/H); pn=mix(rk('#7d7f86'),rk('#33363f'),ss(.08,.70,v)); pn=ressam(pn,((90,.6),(46,.4)),oynama=.03,esik=-1,kil=.8); t.boya((xx<PX)*1.,pn)
    # 3/4 boyali gorunus
    K=Kam(W,H,(-3.0,2.5,-5.4),(0,1.05,0),fov=26).sigdir(P,.085); K.kay=(K.kay[0]-(W/2-PX/2),K.kay[1]); ze=kutu((0,-.02,0),(9,.04,9),ad='zemin'); T0=t; t,K=pencere(T0,K,0,0,PX,H,s); yy,xx=np.mgrid[0:H*s,0:PX*s]/s; v=np.hypot((xx-PX*.5)/PX,(yy-H*.52)/H); Z=sahne(P+[ze],K,s); L3=np.array(L,float)*[1,1,-1]@K.R
    zm=sec(Z,'zemin')*(xx<PX)*1.; t.boya(zm*(1-golge(Z,L3,2200,pay=.012,kapsam=P))*ss(1.1,.4,v*1.3),'#4a4a66',.7,'carp'); t.boya(zm*(1-ao(Z,.16)),'#2c2632',.8,'carp'); r=np.linalg.norm(Z['W']*[1,0,1],axis=-1); t.boya(zm*np.where(np.isfinite(Z['z']),np.exp(-(r/.75)**2),0)*.40,'#ff9a3c',1.,'perde')
    del Z; ciz(t,K,P,D,C,L,4.4); yapistir(T0,t,0,0); t=T0
    # olcekli on ve yan
    OL=560; Yz=H-125; CM=36/2.155; X=(('Önden',0,1610),('Yandan',90,2370)); yp=lambda y:Yz-y*OL; duz=dict(giris=0,cikis=0)
    say=[('tutamak',2.085),('çatı tepesi',1.54),('saçak',1.175),('gövde üstü',1.08),('gövde altı',.28),('zemin',0.)]
    t.cizgiler([(np.array([[PX+30,yp(y)],[W-75,yp(y)]]),1.3,duz) for _,y in say],'#7f9fb0',.9)
    for n,y in say: t.yazi((PX+30,yp(y)-24),n,17,'#3f5a68')
    for x,yaw,cx in X:
        g=np.array([0,0,-12.])@don(yaw); K=Kam(W,H,g,(0,0,0),olcek=OL,kay=(cx-W/2,Yz-H/2)); wx=cx-372; q_,K=pencere(t,K,wx,90,744,H-90,s); B=ciz(q_,K,P,D,C,L,3.6,.75); yapistir(t,q_,wx,90); t.yazi((cx,28),x,30,'#3a3a3a',orta=True); r=np.where(B['var'].any(1))[0]; q=np.where(B['var'].any(0))[0]; print(x,'satir',90+r.min()/s,90+r.max()/s,'sutun',wx+q.min()/s,wx+q.max()/s)
        x0,x1=wx+q.min()/s,wx+q.max()/s; t.cizgiler([(np.array([[x0,Yz+34],[x1,Yz+34]]),1.6,duz)]+[(np.array([[k,Yz+26],[k,Yz+42]]),1.6,duz) for k in (x0,x1)],'#54707f'); t.yazi((cx,Yz+44),f'{(x1-x0)/OL*CM:.1f} cm'.replace('.',','),20,'#3f5a68',orta=True)
    xr=W-55; t.cizgiler([(np.array([[xr,yp(0)],[xr,yp(36/CM)]]),1.6,duz)]+[(np.array([[xr-(12 if c%10==0 else 6),yp(c/CM)],[xr,yp(c/CM)]]),1.5,duz) for c in range(0,37,2)],'#54707f')
    for c in (0,10,20,30): t.yazi((xr+6,yp(c/CM)-12),str(c),17,'#54707f')
    t.yazi((PX/2,28),'3/4 görünüş (perspektif, ölçeksiz)',26,'#e8e2d6',orta=True)
    t.kaydet(ad); im=t.son(); denetim(im); kucuk(im.crop((0,0,PX,H)),ad.replace('.png','_kucuk.png'))
