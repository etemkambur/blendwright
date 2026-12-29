"""Heykel sac, kas ve sakal. Kati, kapali ag; tel degil tutam. Yuzey her zaman kafadan okunur, yeni kafada da calisir:
    Y=Kafa(kafa_nesnesi)                      bir kez (~10 sn); sac_kur/kas_kur/sakal_kur dogrudan nesne de kabul eder
    L=sac_kur(Y,'kisa',**ek)                  tipler: SAC (kisa, yana, uzun, dalgali, topuz, atkuyrugu)      hepsi nesne LISTESI doner
    L=kas_kur(Y,'dogal',**ek)                 tipler: KAS (dogal, kalin, ince); boyali kasi siler
    L=sakal_kur(Y,'tam',**ek)                 tipler: SAKAL (kisa, tam, biyik)
    kontrol(Y,L,gozler)                       kulaga, goze, dudaga giriyor mu; kafa derisi gorunuyor mu
Sira: kutle (kalinlik kilavuzu) -> kil siniri (Bolge) -> akis -> buyuk tutam -> kucuk tutam -> oluk -> kaynatma.

EN: sculpted hair, eyebrows, beard as closed solid meshes on top of a finished head.
Y = Kafa(head)   once (~10 s); sac_kur(Y,'kisa') / kas_kur(Y,'dogal') / sakal_kur(Y,'tam') each return a LIST of objects
kontrol(Y, L, eyes)   does it enter ear, eye or lip; does the scalp show
"""
from tutam import *; import time
ta=lambda *L:np.array(L,float)
RENK=dict(siyah=(.018,.014,.012),koyu=(.070,.038,.023),kahve=(.13,.065,.032),kumral=(.27,.155,.075),sari=(.52,.36,.17),kizil=(.32,.085,.028),kir=(.32,.31,.30))
# --- sac cizgisi (sag yari: x,y,z yaklasik; yuzeye ve kulaga kendisi oturur). Onden arkaya
ERKEK=[(0,-.72,.66),(.16,-.70,.665),(.32,-.62,.69),(.41,-.55,.65),(.47,-.47,.53),(.52,-.40,.39),(.55,-.33,.25),(.575,-.25,.15),(.60,-.17,.08),(.62,-.125,.0),(.62,-.115,-.09),(.63,-.092,-.18),(.63,-.050,-.235),(.63,.002,-.19),(.635,.028,-.10),(.64,.036,-.03),(.66,.05,.10),(.67,.11,.135),(.67,.21,.145),(.66,.29,.10),(.63,.335,0),(.58,.365,-.18),(.52,.43,-.34),(.38,.58,-.43),(.2,.68,-.46),(0,.71,-.46)]
KADIN=[(0,-.72,.64),(.16,-.70,.64),(.32,-.63,.61),(.43,-.53,.53),(.50,-.44,.41),(.54,-.36,.28),(.565,-.28,.17),(.59,-.20,.08),(.61,-.14,.01),(.62,-.105,-.045),(.63,-.065,-.060),(.635,-.025,-.015),(.64,.015,.045)]+ERKEK[16:]
KADIN_T=[(0,-.72,.625),(.10,-.715,.650),(.20,-.685,.660),(.31,-.63,.635),(.40,-.555,.565),(.475,-.47,.445),(.53,-.375,.30),(.565,-.28,.17)]+[(.59,-.20,.08),(.605,-.15,.035),(.615,-.115,.0),(.625,-.08,-.015),(.63,-.04,.01),(.64,.015,.05)]+ERKEK[16:]          # toplanmis sac: favori kisa ve yuvarlak biter, ucunu ince teller cizer
# --- uzun sac govdesi (can): z, yari en, on y, arka y. Son satir boydur
CAN_UZUN=[(.74,.46,-.08,.80),(.50,.735,-.29,.95),(.18,.785,-.28,.98),(-.15,.825,-.25,1.00),(-.55,.83,-.22,.99),(-.95,.82,-.18,1.00),(-1.20,.79,-.14,1.02),(-1.40,.75,-.09,1.02)]
CAN_ORTA=[(.74,.46,-.08,.80),(.50,.75,-.27,.96),(.20,.81,-.25,1.00),(-.05,.850,-.20,.985),(-.25,.830,-.18,.935),(-.42,.775,-.17,.865),(-.58,.685,-.13,.79),(-.72,.59,-.06,.725),(-.86,.52,.00,.67),(-1.12,.50,.05,.63)]          # kilavuz: en genis yer kulak, altta enseye toplanir
CAN_ORTA_IC=[(.74,.46,-.07,.79),(.50,.74,-.26,.95),(.20,.80,-.24,.99),(-.05,.84,-.19,.975),(-.24,.815,-.17,.92),(-.40,.75,-.15,.84),(-.54,.65,-.09,.75),(-.66,.54,-.02,.665),(-.76,.42,.04,.57),(-.84,.30,.09,.47)]          # kutle: boyun derisine kapanip biter, alti tutam uclarindan yukarida ve icerde kalir
def can(Y,G,uz,dal=0,yuk=None):
    """uz: kilavuz asagi uzar, kutle ise uca dogru icerde kalir; tutam uclari kutlenin altini orter"""
    G=np.array(G,float); G[:,2]+=.045*ss(-G[:,0],.1,.6)
    if uz is None: pass
    elif uz: G=np.vstack([G,G[-1]-(uz,0,0,0)])
    else: G=G-(0,.010,-.010,.010); G[-1,0]+=.20; G=np.vstack([G,G[-1]-(.03,.09,-.09,.09)])
    V,T,Q=can_ag(G)
    if dal or yuk:                                            # dal: govde yuzunde genis tutam dalgasi (can / migfer gibi duz durmasin). yuk(aci): alt kenar o yonde ne kadar yukari biter
        x,y=V[:,0],V[:,1]-.28; th=np.arctan2(x,y); z=V[:,2].copy(); V=V.copy(); k=1+dal*ss(-z,-.75,-.1)*(np.sin(6*th+1+1.6*z)+.7*np.sin(11*th+2.6-2.2*z))/np.maximum(np.hypot(x,y),.3); V[:,0]=x*k; V[:,1]=.28+y*k; V[:,2]=z if yuk is None else z+np.minimum(yuk(th),.23)*ss(-z,.30,.72)
    return Y._dizi(duzey(V,T,Q,Y.dx,22))
# --- tipler. kal: (x,y,z,kalinlik) iki yanda ayni; akis: (x,y,z,dx,dy,dz). sim=1: akis aynalanir
_AR=[(0,.86,.3,0,0,-1),(.35,.62,-.3,-.25,.1,-1),(-.35,.62,-.3,.25,.1,-1),(0,.72,-.35,0,0,-1),(.62,-.08,-.05,0,.05,-1),(-.62,-.08,-.05,0,.05,-1)]
_KD=ta((0,0,1,.11),(0,-.55,.80,.10),(.33,-.52,.72,.09),(.45,0,.86,.11),(.62,0,.6,.10),(.67,0,.32,.08),(.56,-.32,.35,.06),(.62,-.08,-.05,.05),(0,.86,.3,.10),(0,.80,0,.09),(0,.72,-.35,.05),(.55,.5,.1,.09),(.5,.5,-.3,.05))
_KC=_KD.copy(); _KC[[4,5,6],3]*=.5; _KC[11,3]*=.75          # can (uzun govde) olan tipte yan kalinligi govde verir; ikisi yarisirsa kulak ustunde kemer cikar
_KT=_KD*[1,1,1,.62]; _KT[[1,2,6,7,10,12],3]=.024,.022,.016,.010,.016,.016          # toplanmis sac: alna, favoriye, enseye dogru incelir (bone gibi durmasin)
_CT=dict(W=(.006,.020),L=(.16,.42),H=(.005,.012),kenar_kat=.55,kok=.05,kok_a=-.044,kok_e=.065,daginik=.20,boy=.30,en=1.25)          # sac cizgisi telleri: sivri kok, dagitik baslangic
SAC=dict(
 kisa=dict(cizgi=ERKEK,kal=ta((0,0,1,.13),(0,-.45,.88,.15),(0,-.68,.68,.12),(.33,-.52,.72,.12),(0,.55,.85,.10),(.45,0,.86,.10),(.62,0,.6,.050),(.67,0,.32,.022),(.56,-.32,.35,.020),(.62,-.08,-.05,.006),(0,.86,.3,.045),(0,.80,0,.022),(0,.72,-.35,.006),(.55,.5,.1,.018),(.5,.5,-.3,.006)),
   akis=ta((0,0,1,.35,-1,0),(.3,-.1,.93,.5,-1,-.1),(-.3,-.1,.93,.2,-1,0),(0,-.5,.85,.45,-1,-.3),(0,-.70,.68,.45,-.6,-.7),(.35,-.55,.68,.5,-.6,-.7),(-.35,-.55,.68,.25,-.6,-.7),(.6,-.1,.62,.3,-.4,-1),(-.6,-.1,.62,-.1,-.4,-1),(.56,-.33,.38,0,.05,-1),(-.56,-.33,.38,0,.05,-1),(.67,.15,.35,0,.15,-1),(-.67,.15,.35,0,.15,-1),(.6,.45,.05,0,.35,-1),(-.6,.45,.05,0,.35,-1),*_AR),
   girdap=(.09,.60,.80,.32,1.0),tasma=.085,W=(.013,.090),L=(.17,.52),H=(.0055,.055),kutu=((-.95,-1.0,-.62),(.95,1.1,1.28)),dx=.0050),
 yana=dict(cizgi=ERKEK,ayrim=(-.36,.05),kal=ta((0,0,1,.17),(0,-.45,.88,.21),(0,-.68,.68,.18),(.33,-.52,.72,.17),(0,.55,.85,.13),(.45,0,.86,.17),(.62,0,.6,.11),(.67,0,.32,.05),(.56,-.32,.35,.04),(.62,-.08,-.05,.008),(0,.86,.3,.08),(0,.80,0,.05),(0,.72,-.35,.012),(.55,.5,.1,.04),(.5,.5,-.3,.012)),
   akis=ta((-.25,-.62,.74,.7,.5,.6),(0,-.70,.68,.75,.45,.5),(.33,-.55,.68,.7,.7,0),(0,-.3,.94,.8,.7,0),(0,.1,1,.7,.8,0),(.4,-.1,.86,.6,.8,-.5),(.62,-.1,.55,.1,.7,-.6),(.56,-.33,.40,.1,.9,-.5),(.67,.2,.32,0,.7,-.8),(-.42,-.50,.66,-.3,.9,-.2),(-.5,-.1,.75,-.4,.8,-.5),(-.62,-.1,.45,0,.8,-.7),(-.56,-.33,.38,0,.8,-.6),(-.67,.2,.32,0,.6,-.9),(.6,.5,.1,-.2,.5,-1),(-.6,.5,.1,.2,.5,-1),(.2,.7,.7,.2,.5,-.8),(-.2,.7,.7,-.1,.5,-.8),*_AR),
   tasma=.026,yama=((.42,-.555,.625,.09),),W=(.014,.105),L=(.19,.85),H=(.006,.060),kutu=((-1,-1.05,-.62),(1,1.15,1.35)),dx=.0052),
 dalgali=dict(cizgi=ERKEK,ayrim=(.16,.05,.45),kal=_KC*[1,1,1,1.35],can=CAN_ORTA,can_ic=CAN_ORTA_IC,can_ek=(.026,.14,.03),icbuk=(.45,.75,.45),uc=-.86,uc_fark=(-.02,.03),uc_yay=.19,uc_kume=(17,.095,.09,.60),kok=.06,cizgi_ek=dict(kok=.05,kok_a=.006,kok_e=.035,dalga=(.25,.36),daginik=.05),ayrim_on=(.075,.60,.16),ayrim_kat=.14,on_tel=dict(gen=.17,tavan=.13,ayrim=.16,sil=(.28,.58),dalga=(.55,.365),kalk=1.2,en=.95),ada=1,on_ince=(.25,.11),bulanik=1,on_kes=(.24,.34),kapat=(.042,.014),yama=((.05,-.74,.70,.13,.045),(.10,.72,-.77,.12,.035)),kulak_ort=(.637,.043,-.390,.085),akis_sig=.22,
   akis=ta((.0,-.68,.70,-.8,.1,.2),(.28,-.60,.72,.7,.15,0),(-.35,-.55,.68,-.7,.3,-.6),(.42,-.5,.66,.5,.3,-.9),(0,-.2,.98,-.9,.3,0),(.3,-.2,.93,.9,.3,-.1),(0,.2,1,-.6,.9,0),(.3,.2,.95,.7,.8,0),(.6,0,.6,.2,.2,-1),(-.6,0,.6,-.2,.2,-1),(.62,-.25,.35,.1,.25,-1),(-.62,-.25,.35,-.1,.25,-1),(.78,.1,-.1,0,.1,-1),(-.78,.1,-.1,0,.1,-1),(.2,.8,.6,.2,.4,-1),(-.2,.8,.6,-.2,.4,-1),(.6,.6,0,0,.1,-1),(-.6,.6,0,0,.1,-1),*_AR),
   dalga=(.66,.37),daginik=.15,ucp=1.7,en=1.22,boy=.35,W=(.055,.115),L=(.60,1.15),H=(.040,.078),kutu=((-1.02,-1.05,-1.12),(1.02,1.18,1.35)),dx=.0059),
 uzun=dict(cizgi=KADIN,ayrim=(.0,.032,.55),kal=_KC,can=CAN_UZUN,uc=-1.45,sim=1,akis_sig=.24,
   akis=ta((.06,-.68,.70,.9,.15,.1),(.35,-.55,.70,.8,.25,-.8),(.1,-.2,.98,1,.12,0),(.1,.3,.97,.8,.6,0),(.45,0,.86,.9,.1,-.7),(.62,-.2,.45,.2,.25,-1),(.75,-.05,0,.05,.05,-1),(.75,-.1,-.6,-.05,-.12,-1),(.65,-.3,-1.1,-.12,-.4,-1),(.15,.75,.65,.2,.6,-1),(.1,.95,.2,0,.1,-1),(.5,.75,0,0,.1,-1),(.3,.95,-.6,0,.05,-1),(.65,.5,-.5,-.05,.2,-1),(.3,1,-1.2,0,.05,-1),(.55,.7,-1.1,-.05,.15,-1)),
   dalga=(.10,.9),daginik=.05,ucp=6,en=1.1,boy=.28,W=(.060,.105),L=(1.0,1.8),H=(.030,.050),kutu=((-1.05,-.95,-1.68),(1.05,1.2,1.25)),dx=.0063),
 topuz=dict(cizgi=KADIN_T,kal=_KT,gen=.16,geri=.031,pur=.024,tel=.0145,yama=((.60,-.125,.0,.10,.018),(-.60,-.125,.0,.10,.018)),yum=4,bulanik=1,kok=.12,kok_e=.09,cizgi_ek=_CT,favori=1,merkez=(0,.62,.86),topuz=.25,W=(.024,.080),L=(.45,.95),H=(.010,.034),daginik=.05,kutu=((-.95,-.98,-.62),(.95,1.45,1.38)),dx=.0052),
 atkuyrugu=dict(cizgi=KADIN_T,kal=_KT,gen=.16,geri=.031,pur=.024,tel=.0145,yama=((.60,-.125,.0,.10,.018),(-.60,-.125,.0,.10,.018)),yum=4,bulanik=1,kok=.12,kok_e=.09,cizgi_ek=_CT,favori=1,merkez=(0,.84,.62),kuyruk=1.,W=(.024,.080),L=(.45,.95),H=(.010,.034),daginik=.05,kutu=((-.95,-.98,-1.36),(.95,1.52,1.25)),dx=.0056,kapat=(.022,.014)),
)
def _kafa(k): return k if isinstance(k,Kafa) else Kafa(k)
def taban(S,B,kal,sim=True,alt=.07,sig=.30,yay=1.1,ayrim=None,gen=.05,geri=0,on=None):
    """kil kutlesi: deri + kalinlik. Sinirda derinin altina iner (kask kenari olmaz), ici dolu tikac gibi kapanir"""
    d=S.A; m=d<.40; P=(np.argwhere(m)+S.lo)*S.dx; dm=d[m]; a=P-bir(S.F[m][:,1:].astype(float))*np.maximum(dm,-.05)[:,None]; e=B.e(a); T=kilavuz(a,kal,sig,sim)
    if ayrim: T=T*(1-(ayrim[2] if len(ayrim)>2 else .75)*np.exp(-((a[:,0]-ayrim[0]-.025*np.sin(a[:,1]*7+1))/ayrim[1])**2)*(1-ss(a[:,1],.25,.6))*ss(a[:,2],.3,.6))          # ayrim cizgisi: ince oluk
    if on: T=T*(1-on[1]*np.exp(-((a[:,0]-ayrim[0]-.025*np.sin(a[:,1]*7+1))/on[0])**2-(np.maximum(e,0)/on[2])**2)*(a[:,1]<0))          # ayrimin alindaki basi: kutle incelir, yumru kalmaz
    if geri: e=e-geri          # kutle cizginin gerisinde baslar, onunde yalniz teller
    t=T*ss(e,-.005,gen+yay*T)-.008*(1-ss(e,0,.035))-alt*ss(-e,0,.07)-1.1*np.maximum(-e-.06,0); A=np.full(d.shape,.5,np.float32); A[m]=dm-t; return A
def hacim_ekle(S,A,h,u,k=.06):
    Z=Alan.__new__(Alan); Z.lo=S.lo//2; Z.dx=S.dx*2; Z.n=S.n//2+2; P=Alan.noktalar(Z).reshape(-1,3); P[:,0]=np.abs(P[:,0]); Z.A=np.asarray(h(P,u)).reshape(tuple(Z.n)); return smin(A,Alan.ince(Z,S.lo,S.n,S.dx),k).astype(np.float32)
def akis_yap(A):
    G=A.get('akis'); W0=A.get('girdap')
    def f(p):
        if 'merkez' in A: return bir(A['_m']+np.array([0,0,.35])*(1-ss(p[...,1:2],-.6,.2))-p)               # topuz / at kuyrugu: her yerden toka noktasina
        v=bir(kilavuz(p,G,A.get('akis_sig',.24),A.get('sim',0)))
        if W0 is not None:                                    # tepe girdabi: merkezden disari, donerek
            c=np.array(W0[:3]); q=p-c; d=np.linalg.norm(q,axis=-1,keepdims=True); w=np.exp(-(d/W0[3])**2); n=bir(p-np.array([0,.1,.1])); y=bir(q-n*(q*n).sum(-1,keepdims=True)); a=W0[4]*np.exp(-d/.3); v=(1-w)*v+w*(np.cos(a)*y+np.sin(a)*np.cross(n,y))
        if 'icbuk' in A: a,b,k=A['icbuk']; q=np.array([0,.28,0])-p*np.array([1,1,0]); v=bir(v+ss(-p[...,2:],a,b)*k*bir(q))          # uclar enseye kivrilir
        if 'uc' not in A: q=np.abs(p[...,:1]); w=ss(q,.45,.55)*ss(-p[...,2:],-.10,.04)*(1-ss(p[...,1:2],.04,.14)); v=v*(1-w)+np.array([0,.03,-1.])*w          # favori hep asagi akar: arkaya yatan akis dar seritte tutam birakmaz
        return v
    return f
def doldur(K,G,B,yon,q,s,A,rng,Y=None,ad='',boy=.40,en=1.35,n=40):
    """tohum = tutamin ORTASI: once akisa ters gidilir (kok), sonra ileri. Boylece ayrim, girdap ve on cizgi ciplak kalmaz. s 0..1: yerel irilik"""
    ol=lambda k:A[k][0]+(A[k][1]-A[k][0])*s; N=G.nor(q); T=yon(q); T=bir(T-N*(T*N).sum(1,keepdims=True)); i=serp(q,T,A.get('boy',boy)*ol('L'),A.get('en',en)*ol('W'),rng); q,s=q[i],s[i]; m=len(q); u=rng.uniform; L=ol('L')*u(.75,1.2,m); W=ol('W')*u(.7,1.3,m); H=ol('H')*u(.75,1.3,m)
    Pb=izle(G,q,lambda p:-yon(p),L*u(.35,.60,m),n=16 if L.max()<.7 else 30,direnc=0); eb=B.e(Pb)<u(A.get('kok_a',-.004),A.get('kok_e',.022),m)[:,None]
    if 'uc' in A: eb&=(Y.kafatasi.oku(Pb)[0]<.045)&(Pb[...,2]>A.get('kok_z',-.12))          # derinin uzagindaki iz geri giderken durmaz: tutam havada (yanak, cene yaninda) kut baslamasin
    eb[:,0]=False; j=np.where(eb.any(1),eb.argmax(1)-1,Pb.shape[1]-1); kok=Pb[np.arange(m),j]
    dl=None
    if A.get('dalga'): dl=(A['dalga'][0]*u(.7,1.2,m),A['dalga'][1]*u(.85,1.15,m),3*np.sin(kok[:,0]*4+1)+2*np.sin(kok[:,1]*5)+rng.normal(0,.5,m))
    P=izle(G,kok,yon,L,n=n,sap=rng.normal(0,A.get('daginik',.12),m)*(.3+1.*s),dalga=dl); ep=B.e(P); son=P[:,-1]; on=son[:,1]<A.get('on_y',-.45); ts=A.get('tasma',.02); fav=(np.abs(son[:,0])>.45)&(son[:,1]<.10)&(son[:,2]<-.08)&('cizgi' in A)&('uc' not in A); tsn=np.where(fav,.05,np.where(on,min(ts,.035)+max(ts-.035,0)*(1-ss(np.abs(son[:,0]),.30,.42)),min(ts,.035))) if 'cizgi' in A else np.where(on,ts,min(ts,.035))
    if 'uc' in A:
        boyu=A['uc']+u(*A.get('uc_fark',(-.09,.07)),m)
        if 'uc_grup' in A: g_,f1,f2,cx,cy=A['uc_grup']; th=np.arctan2(P[:,-1,0]-cx,P[:,-1,1]-cy); boyu=boyu+g_*(np.sin(f1*th+1)+.7*np.sin(f2*th+2.3))          # komsu tutamlar birlikte uzar kisalir: tek basina sarkan kivrim ve duz dis dizisi olmaz
        if 'uc_yay' in A: yf=lambda t:A['uc_yay']*(1-np.cos(np.minimum(np.abs(t),np.pi/2))); aci=lambda p:np.arctan2(p[...,0],p[...,1]-.28); w=P[...,2]<(A['uc']+yf(aci(P))); w[:,-1]=True; th=aci(P[np.arange(m),w.argmax(1)]); boyu=boyu+yf(th)          # alt hat: ortada uzun, yanlara kisalan yay
        if 'uc_kume' in A: kb,kf=A['_kume']; g_=np.clip(np.searchsorted(kb,th)-1,0,len(kf)-1); km=(kb[g_]+kb[g_+1])/2; boyu=boyu+kf[g_]+A['uc_kume'][2]*((th-km)/(kb[g_+1]-kb[g_])*2)**2          # kume: kendi boyu var, ortasi uzun kenari kisa
        kes=(P[...,2]<boyu[:,None])|((ep<-.012)&(Y.kafatasi.oku(P)[0]<.03)&(P[...,2]>-.95))      # uzun sac: ciplak deriye degen ya da boyu dolan iz kesilir
    else: kes=ep<-(tsn*u(0,1,m)**np.where(on|fav,.7,2.2))[:,None]
    if 'uzat' in A: a,b,y0,sy=A['uzat']; kes=ep<-(.012+u(a,b,m)*np.exp(-((kok[:,1]-y0)/sy)**2))[:,None]          # orta teller uzun, yandakiler kisa: yumusak sivri uc
    if 'kok_serbest' in A: kes&=np.maximum.accumulate(ep>.004,1)          # kok cizginin onunde, ciplak deride baslayabilir
    if 'merkez_kes' in A: kes|=np.linalg.norm(P-np.array(A['merkez_kes']),axis=-1)<u(.008,.050,m)[:,None]          # sakal ucu: tutamlar tek noktada dugumlenmesin
    if 'merkez' in A: kes|=np.linalg.norm(P-A['_m'],axis=-1)<A.get('toka',.10)
    k=np.where(kes.any(1),kes.argmax(1),n-1)/(n-1); P=kisalt(P,np.maximum(k,.02)); iyi=(k>.25)&(L*k>(3.2 if 'uc' in A else 1.8)*W); W=W*np.clip(k*1.2,.6,1)
    if 'uc_kume' in A:                                        # kumenin uclari ortasina toplanir: ortak sivri uc
        w=(np.clip((km-th)*A['uc_kume'][3],-.2,.2)*(P[:,-1,2]<boyu+.03))[:,None]*ss(np.linspace(0,1,n),.45,1)[None]; x,y=P[...,0],P[...,1]-.28; P=G.otur(np.stack([x*np.cos(w)+y*np.sin(w),.28+y*np.cos(w)-x*np.sin(w),P[...,2]],-1),0,1)
    if 'uc' not in A and 'cizgi' in A: W=np.minimum(W,np.maximum(np.median(B.e(P),1)+.028,.016))          # sinira paralel yatan genis tutam alna pul gibi tasmasin
    kat=np.ones(P.shape[:2]) if 'uc' in A else A.get('kenar_kat',.55)+(1-A.get('kenar_kat',.55))*ss(B.e(P),-.01,.12); kat[on&(ts>.05)]=np.maximum(kat[on&(ts>.05)],.8)          # sinira yaklasan tutam incelir
    if 'ayrim_kat' in A: a=A['ayrim']; kat=kat*(1-.9*(1-ss(np.abs(P[...,0]-a[0]-.025*np.sin(P[...,1]*7+1)),.02,A['ayrim_kat']))*(1-ss(P[...,1],-.45,-.20)))          # ayrimin alindaki basinda tutam yuzeye gomulu baslar: kut yumru olmaz
    if 'on_ince' in A: a=A['on_ince']; kat=kat*(1-(1-a[0])*(1-ss(B.e(P),.0,a[1]))*(1-ss(P[...,1],-.50,-.35)))          # alin cizgisinde tutam incelir: dik kesik dudak kalmaz
    b=W>A.get('buyuk',.034); print('TUTAM',ad,'buyuk',int((b&iyi).sum()),'kucuk',int((~b&iyi).sum()),flush=True); uz=L.max()>.7
    ok=np.minimum(W/A.get('tel',.0115),4)*(W>.017)          # tel eni sabit: genis tutamda cok, dar tutamda az oluk
    for m_,kk,ol_,ns,nu in ((b&iyi,A.get('alt',3),np.tile(np.clip(W[b&iyi]/.030,2,3.4),A.get('alt',3)),40 if uz else 28,31),(~b&iyi,1,ok[~b&iyi],18,23)):
        if m_.any(): K.tutam(*demet(G,P[m_],W[m_],H[m_],rng,K=kk,oluk=ol_,egim=rng.normal(0,.15,m_.sum()),kat=kat[m_],ns=ns,nu=nu,ince=.25 if kk>1 else 0,ucp=A.get('ucp',2.6),kok=A.get('kok',.45)))
def katlar(K,G,B,yon,v,s,A,rng,Y):
    """iki kat (Bran): once alcak, sik alt kat bosluklari kapatir; ustune iri tutamlar; en son sac cizgisinde ince kisa tutamlar"""
    k=A.get('altkat',(.55,.75,.55)); a={**A,**{x:tuple(np.array(A[x])*y) for x,y in zip('WLH',k)}}; m=s>.22
    if m.any(): doldur(K,G,B,yon,v[m],s[m],a,rng,Y,'altkat',boy=.45,en=1.45)
    doldur(K,G,B,yon,v,s,A,rng,Y,'ana')
    if A.get('cizgi_kat',1):
        e=B.e(v); m=(e>0)&(e<.055)
        if m.any(): doldur(K,G,B,yon,v[m],ss(s[m],0,.8),{**A,'W':(.012,.026),'L':(.12,.30),'H':(.005,.011) if 'merkez' in A else (.006,.015),'buyuk':9,'kenar_kat':.75,**A.get('cizgi_ek',{})},rng,Y,'cizgi',boy=.35,en=1.5)
def sac_kur(kafa,tip='kisa',tohum=1,renk='kahve',**ek):
    A={**SAC[tip],**ek}; Y=_kafa(kafa); S=Y.kafatasi
    if 'uc' in ek and 'uc_kume' in A: raise SystemExit('dalgali sacin boyu sabit: uc verme. Uzunu icin uzun tipi var')
    if 'uc' in ek and 'can' in A:          # boy: yalniz uc verilir, govde (can), tutam boyu ve kutu ona uyar
        z=ek['uc']+.05; e=SAC[tip]['uc']-ek['uc']
        if 'can' not in ek: A['can']=[c for c in A['can'] if c[0]>z+.10]+([(z,.79,-.09,1.03)] if e>0 else [(z,*A['can'][-1][1:])])
        if 'L' not in ek: A['L']=tuple(np.array(A['L'])*(1+.75*e))
        if 'kutu' not in ek: a,b=A['kutu']; A['kutu']=((a[0]-.05*(e>0),a[1],ek['uc']-.23),b)
        if Y.lo[2]*Y.dx>ek['uc']-.29: raise SystemExit('uzun sac icin Kafa alani kisa: Y=Kafa(kafa,lo=(-1.2,-1.35,%.2f))'%(ek['uc']-.45))
    rng=np.random.default_rng(tohum); t0=time.time()
    ky=Y.kulak-np.array([[0,.06,-.41],[.80,.34,.10]]); C=np.array(A['cizgi'],float); w=ss(C[:,1],-.2,0)*(1-ss(C[:,1],.42,.6)); C[:,1]+=w*np.where(C[:,1]<.2,ky[0,1],ky[1,1]); C[:,2]+=w*ss(C[:,2],0,.15)*ky[1,2]          # sac cizgisi kulagi izler
    B=Bolge(S,(0,.12,.10),alt=C,pur=A.get('pur',.012),rng=rng); M=taban(S,B,A['kal'],ayrim=A.get('ayrim'),gen=A.get('gen',.05),geri=A.get('geri',0),on=A.get('ayrim_on')); G=M
    if 'merkez' in A: A['_m']=S.otur(np.array([A['merkez']],float),.02)[0]
    if 'uc_kume' in A:                                        # kume sinirlari ve boylari: iki kat ayni kumeyi kullanir; komsu kumeler .04-.16 farkli biter
        q=np.random.default_rng(11); n_,g_=A['uc_kume'][:2]; w=np.cumsum(np.r_[0,q.uniform(.65,1.45,n_)]); f=[0.]
        while len(f)<n_:
            x=q.uniform(-g_,g_)
            if .04<=abs(x-f[-1])<=.16: f.append(x)
        w=w/w[-1]*2*np.pi-np.pi; f=np.array(f); k=np.abs(w[:-1]+w[1:])/2>1.35; f[k]=np.minimum(f[k],-.02); A['_kume']=(w,f)          # kulak onundeki kumeler kisa kalip kulagi acmasin
    if 'can_ic' in A:
        dal,yy,pay=A.get('can_ek',(0,0,0)); yuk=None
        if 'uc_kume' in A: kb,kf=A['_kume']; yuk=lambda t:pay+yy*(1-np.cos(np.minimum(np.abs(t),np.pi/2)))+np.interp(t,(kb[1:]+kb[:-1])/2,np.maximum(kf,-.03),period=2*np.pi)          # kutlenin alti kume boylarini izler: kisa kumenin altindan duz etek cikmaz
        G=smin(M,can(Y,A['can'],None,dal),.07); M=smin(M,can(Y,A['can_ic'],None,dal,yuk),.07)
    elif 'can' in A: G=smin(M,can(Y,A['can'],.25),.07); M=smin(M,can(Y,A['can'],0),.07)
    G=Alan(smin(G,S.A,.015).astype(np.float32),S.lo,S.dx); yon=akis_yap(A); K=Kaynak(*A['kutu'],A['dx']); K.alan(Alan(M,S.lo,S.dx)); CIZGI_SON[0]=B; print('TABAN',round(time.time()-t0,1),flush=True)
    v=(orgu(G.A,S.lo,S.dx)[0]).astype(float); v=v[(v[:,2]>A.get('uc',-9)+.12)]; e=B.e(v); v=v[(e>.0)|((S.oku(v)[0]>.05)&('uc' in A))]; v=v[rng.permutation(len(v))[:45000]]+rng.normal(0,.004,(min(len(v),45000),3))
    T=kilavuz(v,A['kal'],.30); lo,hi=A['kal'][:,3].min(),A['kal'][:,3].max(); s=ss(T,lo+.08*(hi-lo),lo+.85*(hi-lo)); katlar(K,G,B,yon,v,s,A,rng,Y)
    if 'can_ic' in A:                                         # alt yuz: kutlenin altinda enseye kivrilan ic tutamlar
        g=Alan(smin(M,S.A,.03).astype(np.float32),S.lo,S.dx); w=orgu(g.A,S.lo,S.dx)[0].astype(float); w=w[(w[:,2]<-.22)&(w[:,2]>-.78)&(S.oku(w)[0]>.02)]; w=w[rng.permutation(len(w))[:9000]]
        doldur(K,g,B,yon,w,np.ones(len(w)),{**A,'W':(.036,.036),'L':(.42,.42),'H':(.030,.030),'en':.85,'uc':A['uc']+.02,'uc_fark':(-.03,.03),'kok':.12},rng,Y,'ic')
    if 'favori' in A:                                         # favori ucu: asagi inen ince teller
        b={x:y for x,y in A.items() if x not in('merkez','_m','akis')}; b.update(akis=ta((.62,-.12,.05,0,.10,-1),(.62,-.05,-.05,0,.12,-1)),sim=1,W=(.011,.019),L=(.22,.34),H=(.009,.015),uzat=(.02,.09,-.10,.035),kok=.10,kok_e=.03,daginik=.05,ucp=1.6,buyuk=9,kenar_kat=.8,boy=.25,en=.8)
        e=B.e(v); w=v[(np.abs(v[:,0])>.5)&(v[:,1]>-.19)&(v[:,1]<-.02)&(v[:,2]<.12)&(v[:,2]>-.12)&(e>0)&(e<.075)]
        if len(w): doldur(K,G,B,akis_yap(b),w,rng.uniform(0,1,len(w)),b,rng,Y,'favori')
    if 'merkez' in A: _toka(K,Y,A,rng)
    if 'on_kes' in A:                                         # alnin ortasinda cizgiden sarkan tutam kokleri kesilir
        a,b=A['on_kes']; i=np.argwhere(K.F<3.9*K.dx); p=(i+K.lo)*K.dx; m=(np.abs(p[:,0])<b)&(p[:,1]<-.45)&(p[:,2]<.90); i=i[m]; p=p[m]; i=tuple(i.T)
        K.F[i]=smax_(K.F[i],(-B.e(p)-.002-.3*ss(np.abs(p[:,0]),a,b)).astype(np.float32),.012)
    if 'kapat' in A: kapat(K,*A['kapat'])
    if 'kulak_ort' in A:                                      # kulak ucu sacin onunden delik acip cikmasin: orada kulagin ustune ince sac kabugu
        x,y,z,R=A['kulak_ort']; h=.031-Y.kulak_alan.ince(K.lo,K.n,K.dx); i=np.argwhere(h>0); p=(i+K.lo)*K.dx; d=np.linalg.norm(np.c_[np.abs(p[:,0]),p[:,1:]]-(x,y,z),axis=1); m=d<R; i=tuple(i[m].T); K.F[i]=smin(K.F[i],(-h[i]+.06*ss(d[m],.45*R,R)).astype(np.float32),.010); del h
    for x,y,z,R,*r_ in A.get('yama',()): kapat(K,(r_ or [.034])[0],.004,((x,y,z),R))
    for k in range(3*A.get('bulanik',0)): F=np.pad(K.F,[(int(i==k%3),)*2 for i in range(3)],mode='edge'); n_=K.n[k%3]; K.F=.25*np.take(F,range(n_),k%3)+.5*K.F+.25*np.take(F,range(2,n_+2),k%3)          # sik oluklarda voxel boncugu kalmasin
    if 'on_tel' in A: _on_tel(K,Y,B,yon,A,tohum)
    print('KAYNAK',round(time.time()-t0,1),flush=True); o=K.bitir('sac',[(Y.kulak_alan,.012)],A.get('yum',2)); sac_boya(o,K,RENK.get(renk,renk),rng); ada_sil(Y,o); print('SURE sac',tip,round(time.time()-t0,1),flush=True); return [o]
def _on_tel(K,Y,B,yon,A,tohum):
    """alin bolgesi yeniden orulur. 1) kutlenin deriden YUKSEKLIGI bir acilim (kutbu x ekseninde kure) uzerinde okunur, puruzsuzlestirilir, cizgide sifira iner, ayrimin basi doldurulur: eski kabartma burada silinir.
    2) kokleri sac cizgisinde ve ayrimda duran, tarama yonunde uzayip arkadaki dalgalara karisan uzun tutamlar bu zemine oturur"""
    t=A['on_tel']; S=Y.kafatasi; dx=K.dx; rng=np.random.default_rng(tohum+20); c=B.c; ax,xen=A['ayrim'][0],t.get('ayrim_en',.12); F0=np.clip(K.F,-4*dx,4*dx); E=lambda p:B.e(p)+.45*ss(p[...,1],-.30,.08)          # E: yalniz alin ve sakak cizgisine uzaklik; kulak cevresindeki cizgi sayilmaz (tel kulak ustunde kesilip yatmasin)
    al=np.radians(np.arange(-25,150,.4)); be=np.radians(np.arange(-80,80.1,.4)); ca,cb=np.meshgrid(al,be,indexing='ij'); D=np.stack([np.sin(cb),-np.cos(cb)*np.cos(ca),np.cos(cb)*np.sin(ca)],-1); r=np.full(ca.shape,.2)
    for _ in range(60): r+=np.clip(-S.oku(c+D*r[...,None])[0],-.05,.05)*.8
    a=c+D*r[...,None]; x,y,z=a[...,0],a[...,1],a[...,2]; e=E(a); xa=x-ax-.025*np.sin(y*7+1); R=np.arange(1.5,.35,-2*dx); H=np.full(r.shape,-.05); bul=np.zeros(r.shape,bool); eski=np.full(r.shape,4*dx)
    for q in R:                                               # disaridan iceri ilk yuzey
        i=np.round((c+D*q)/dx-K.lo).astype(int); ic=((i>=0)&(i<K.n)).all(-1); f=np.full(r.shape,4*dx); f[ic]=F0[tuple(i[ic].T)]; m=(f<0)&~bul; H[m]=(q+2*dx*(-f/np.maximum(eski-f,1e-6)))[m]-r[m]; bul|=m; eski=f
    def yay(X,s,w=None):                                      # acilimda Gauss (s: birim uzunluk), w: yalniz sac olan yer sayilir
        n=int(np.ceil(3*s/(.4*np.pi/180*.8))); k=np.exp(-.5*(np.arange(-n,n+1)*(.4*np.pi/180*.8)/s)**2); k/=k.sum(); w=np.ones(X.shape) if w is None else w; O=[]
        for V in (X*w,w):
            for eks in (0,1): V=np.apply_along_axis(lambda v:np.convolve(np.pad(v,n,mode='edge'),k,'valid'),eks,V)
            O.append(V)
        return O[0]/np.maximum(O[1],1e-6)
    ic=(e>.02)*1.; Hs=yay(np.maximum(H,0),t.get('yum',.040),ic); kay=lambda V,f:f([np.roll(V,k,1) for k in range(-26,27,2)],axis=0); dolu=yay(kay(kay(np.where(e>.0,Hs,0),np.max),np.min),.05,ic)          # kapama: iki yanin yuksekligi ayrimin basina koprulenir
    wa=(1-ss(np.abs(xa),.14,.32))*(1-ss(e,t.get('dolgu',.26),t.get('dolgu',.26)+.24)); Hs=Hs*(1-wa)+np.maximum(Hs,dolu)*wa; Hs=yay(Hs,.025,ic)*(1-t.get('ayrim',.30)*np.exp(-(xa/xen)**2)*(1-ss(e,.30,.50)))
    en=e-.004+.010*np.sin(9*x+.5)+.008*(np.sin(23*x+1)+.8*np.sin(41*x+17*z+2)); g_=t.get('gen',.15)*(1+.40*np.exp(-((np.abs(x)-.42)/.10)**2)); Hk=np.minimum(Hs,t.get('tavan',.13)+.35*ss(e,.16,.60)); Hn=Hk*(1-(1-np.clip(en/g_,0,1))**2)**1.1-.024*(1-ss(en,.0,.05)); e1,e2=t.get('sil',(.24,.52)); y1,y2=t.get('sil_y',(-.22,.06))
    w=np.maximum((1-ss(e,e1,e2))*(1-ss(y,y1,y2))*ss(z,.08,.27),(1-ss(np.abs(xa),.08,.26))*(1-ss(e,.28,.48))*ss(z,.4,.6)); w[[0,-1]]=w[:,[0,-1]]=0; T_=r+Hn; ga,gb=np.gradient(T_,al,be); C=1/np.sqrt(1+(ga/(T_*np.maximum(np.cos(cb),.15)))**2+(gb/T_)**2)
    m=e<.30; m&=(e>.0)&(y<-.2)&(z>.3); print('ALIN yukseklik: ham',np.percentile(H[m],[5,50,95]).round(3).tolist(),'yeni',np.percentile(Hn[m],[5,50,95]).round(3).tolist(),flush=True)
    lo=np.maximum(np.round(np.array([-1.,-1.05,.02])/dx).astype(int)-K.lo,1); hi=np.minimum(np.round(np.array([1.,.45,1.34])/dx).astype(int)-K.lo,K.n-1)
    for i0 in range(lo[0],hi[0],12):                          # zemini izgaraya yaz
        k=(slice(i0,min(i0+12,hi[0])),slice(lo[1],hi[1]),slice(lo[2],hi[2])); p=np.stack(np.meshgrid(*[(np.arange(u.start,u.stop)+K.lo[j])*dx for j,u in enumerate(k)],indexing='ij'),-1)-c; q=np.linalg.norm(p,axis=-1); u=(np.arctan2(p[...,2],-p[...,1])-al[0])/(al[1]-al[0]); v=(np.arcsin(np.clip(p[...,0]/np.maximum(q,1e-6),-1,1))-be[0])/(be[1]-be[0]); m=(u>0)&(u<len(al)-1.01)&(v>0)&(v<len(be)-1.01)&(q>.35); u,v,q=u[m],v[m],q[m]; i,j=u.astype(int),v.astype(int); u-=i; v-=j
        o=lambda X:(X[i,j]*(1-u)+X[i+1,j]*u)*(1-v)+(X[i,j+1]*(1-u)+X[i+1,j+1]*u)*v
        W_=o(w); X=K.F[k]; X[m]=np.clip(X[m],-4*dx,4*dx)*(1-W_)+np.clip((q-o(T_))*o(C),-4*dx,4*dx)*W_
    F1=np.clip(K.F,-4*dx,4*dx); F1[[0,-1]]=F1[:,[0,-1]]=F1[:,:,[0,-1]]=4*dx; v,q=orgu(F1,K.lo,dx); g=np.minimum(Y._dizi(duzey(v,q=q,dx=Y.dx,bant=22)),S.A)
    for k in range(t.get('kilavuz_yum',45)): g=.25*np.roll(g,1,k%3)+.5*g+.25*np.roll(g,-1,k%3)
    g=np.minimum(g,S.A+.003); g=Alan(g.astype(np.float32),S.lo,S.dx); v=orgu(g.A,S.lo,S.dx)[0].astype(float); v=v[(v[:,1]<.35)&(v[:,2]>.14)&(v[:,2]<1.25)]; v=v+rng.normal(0,.004,v.shape); e=E(v); ay=lambda p:p[...,0]-ax-.025*np.sin(p[...,1]*7+1)
    def tara(p):                                              # tel cizgiden yukari / geriye cikar, ayrimdan iki yana ayrilir, sonra arkadaki akisa doner
        k=ss(np.abs(p[...,0]),.30,.50)[...,None]; ep=E(p)[...,None]; s=ay(p)[...,None]; return bir(yon(p)*(.32+.68*ss(ep,-.01,.15))+t.get('kalk',1.1)*(1-ss(ep,0,t.get('kalk_en',.30)))*(np.array([0,.6,.9])*(1-k)+np.array([0,.85,-.30])*k)+.7*np.sign(s)*np.exp(-(s/.10)**2)*np.array([1.,0,0]))
    dg=t.get('dalga',(.50,.37))
    def kat_(ad,m,ara,W,L,H,K_,kok=.12,sap=.045,dal=1.,dip=.22,kes=.012,ucp=1.7):
        q=v[m]; 
        if not len(q): return
        q=g.otur(q); T=bir(tara(q)); ar=ara*rng.uniform(.65,1.5,len(q)); i=serp(q,T,ar,ar,rng); q=q[i]; n=len(q); u=rng.uniform; k=u(0,1,n); W=W[0]+(W[1]-W[0])*k; H=(H[0]+(H[1]-H[0])*k)*u(.85,1.15,n); L=u(*L,n); e0=E(q)
        P=izle(g,q,tara,L,n=44,sap=rng.normal(0,sap,n),dalga=(dg[0]*dal*u(.75,1.2,n),dg[1]*u(.92,1.08,n),3*np.sin(q[:,0]*4+1)+2*np.sin(q[:,1]*5)+2*np.pi*e0/dg[1]+rng.normal(0,.20,n))); ep=E(P); s=np.maximum.accumulate(ep>.02,1)&((ep<kes)|((B.e(P)<.015)&(P[...,1]<-.06))); j=np.where(s.any(1),s.argmax(1),43)/43; P=kisalt(P,np.maximum(j,.05)); iyi=(j>.3)&(L*j>3*W); ep=E(P); W=np.minimum(W,np.maximum(np.median(ep,1)+.02,.010))
        kt=dip+(1-dip)*ss(ep,-.01,.19); kt=kt*(1-.40*np.exp(-(ay(P)/.06)**2)*(1-ss(ep,.35,.5)))*(1-.70*ss(ep,.42,.72)); print('TUTAM',ad,int(iyi.sum()),flush=True); P,W,H,kt=P[iyi],W[iyi],H[iyi],kt[iyi]; ol=np.clip(W/(.030 if K_>1 else .013),1,3.4); K.tutam(*demet(g,P,W,H,rng,K=K_,oluk=np.tile(ol,K_),egim=rng.normal(0,.10,len(W)),kat=kt,ns=44,nu=31,ince=.20 if K_>1 else 0,ucp=ucp,kok=kok,der=.48,boy=(.70,1.)))
    s=np.abs(ay(v)); on=(v[:,1]<-.17); gr=v[:,1]<t.get('sil_y',(-.22,.06))[1]-.04; ob=np.sin(13*v[:,0]+2.1)+.8*np.sin(29*v[:,0]+17*v[:,2]+.4)>-.35; be_=t.get('en',1.)
    kat_('arka',gr&(e>.32)&(e<t.get('sil',(.24,.52))[1]+.02),.115,(.050*be_,.080*be_),(.55,1.0),(.032,.050),3,kok=.20)
    kat_('dolgu',gr&(e>.13)&(e<.34),.105,(.050*be_,.080*be_),(.55,.95),(.032,.050),3,kok=.25)
    kat_('govde',on&(e>.035)&(e<.12),.070,(.046*be_,.078*be_),(.65,1.10),(.032,.050),3)
    kat_('ayrim',(s>.012)&(s<.045)&(e>.03)&(e<.52)&(v[:,1]<.05),.044,(.034*be_,.058*be_),(.50,.90),(.022,.034),3)
    kat_('cizgi',on&(e>.0)&(e<.045),t.get('cizgi_ara',.040),(.024,.044),(.40,.85),(.018,.030),2,kok=.30,dip=.30)
    kat_('kok',on&(e>-.030)&(e<.018)&(s>.04),t.get('kok_ara',.052),(.016,.030),(.30,.70),(.014,.026),2,kok=.08,sap=.16,dip=.40)
    kat_('tek',on&ob&(e>-.045)&(e<.004)&(s>.05)&(v[:,2]>.40),t.get('tek_ara',.055),(.012,.020),(.14,.34),(.012,.018),1,kok=.10,sap=.24,dal=.6,dip=.75)
    kapat(K,.034,.014)          # tutam ucu ile eski dalga arasinda kalan dar cukurlar dolar
CIZGI_SON=[None]
def ada_bul(Y,o,h=.004,en=.16):
    """deriden cikan ama gorunen govdeye bagli olmayan kucuk parcalar (tutam alna girip damla gibi yeniden cikar). -> v, d, [nokta dizinleri]"""
    m=o.data; v=np.empty(len(m.vertices)*3,np.float32); m.vertices.foreach_get('co',v); v=v.reshape(-1,3).astype(float); d=Y.deri.oku(v)[0]; e=np.empty(len(m.edges)*2,np.int32); m.edges.foreach_get('vertices',e); e=e.reshape(-1,2); g=d>-.004; e=e[g[e].all(1)]; L=np.arange(len(v))
    while len(e):
        y=L.copy(); k=np.minimum(L[e[:,0]],L[e[:,1]]); np.minimum.at(y,e[:,0],k); np.minimum.at(y,e[:,1],k); y=y[y]
        if (y==L).all(): break
        L=y
    i=np.flatnonzero(g); i=i[np.argsort(L[i],kind='stable')]; P=np.split(i,np.flatnonzero(np.diff(L[i]))+1) if len(i) else []; b=max(P,key=len,default=None); return v,d,[q for q in P if q is not b and np.ptp(v[q],0).max()<en and d[q].max()>h]
def ada_sil(Y,o):
    v,d,P=ada_bul(Y,o); print('KOPUK',o.name,len(P),[tuple(v[q].mean(0).round(2).tolist()) for q in P[:6]],flush=True)
    if not P: return o
    i=np.concatenate(P)
    for _ in range(4): v[i]-=Y.deri.nor(v[i])*np.maximum(Y.deri.oku(v[i])[0]+.008,0)[:,None]
    o.data.vertices.foreach_set('co',v.astype(np.float32).ravel()); o.data.update(); return o
def kapat(K,r=.026,pay=.016,yer=None):
    """dar ve derin delikleri doldurur (r kadar sisir, r kadar geri al); pay: oluk bu kadar derin kalabilir. yer=(merkez,yaricap): yalniz orada"""
    dx=K.dx; F=np.clip(K.F,-4*dx,4*dx); F[[0,-1]]=F[:,[0,-1]]=F[:,:,[0,-1]]=4*dx; h=int(np.ceil(r/dx))+4; A=np.empty(tuple(K.n),np.float32); ij=tuple(int(i) for i in K.lo)
    v,q=orgu(F,K.lo,dx); duzey(v,q=q,dx=dx,bant=h).copyToArray(A,ijk=ij); v,q=orgu(A-r,K.lo,dx); duzey(v,q=q,dx=dx,bant=h).copyToArray(A,ijk=ij); A+=r+pay
    if yer is None: K.F=np.minimum(F,np.clip(A,-4*dx,4*dx)); return
    c,R=np.array(yer[0]),yer[1]; a=np.maximum(np.floor((c-R)/dx).astype(int)-K.lo,0); b=np.minimum(np.ceil((c+R)/dx).astype(int)-K.lo+1,K.n); k=tuple(slice(*x) for x in zip(a,b)); P=np.stack(np.meshgrid(*[(K.lo[i]+np.arange(a[i],b[i]))*dx for i in range(3)],indexing='ij'),-1); A=A[k]+.06*ss(np.linalg.norm(P-c,axis=-1),.5*R,R); K.F[k]=np.where(A<.03,np.minimum(K.F[k],np.maximum(A,-4*dx)),K.F[k])
class _Her:                                                   # sinirsiz bolge
    def e(s,p): return np.full(p.shape[:-1],9.)
def _toka(K,Y,A,rng):
    """topuz (sarmal kure) ya da at kuyrugu (egri boyunca)"""
    S=Y.kafatasi; m=A['_m']; n=S.nor(m[None])[0]; P=S.noktalar()
    if 'topuz' in A:
        r=A['topuz']; c=m+n*r*.72; g=Alan((np.linalg.norm(P-c,axis=-1)-r).astype(np.float32),S.lo,S.dx); d=bir(rng.normal(size=(12000,3)))*r+c; d=d[S.oku(d)[0]>-.02]
        yon=lambda p:np.cross(n,p-c)/r+.30*(c+n*r-p)/r*np.where(((p-c)@n)[...,None]>.7*r,0,1); t=dict(W=(.055,.055),L=(.62,.62),H=(.050,.050),daginik=.16)
    else:
        E=egri([m-n*.03,m+n*.12,m+n*.22+(0,.06,-.08),(0,1.28,.18),(0,1.27,-.25),(0,1.17,-.70),(0,1.07,-1.26)],80); R=np.interp(np.linspace(0,1,80),[0,.10,.2,.45,.7,.88,1],[.085,.085,.12,.165,.14,.105,.07]); T=np.gradient(E,axis=0)
        F=lambda p:zincir(p,E[::4],R[::4],20); q=P.reshape(-1,3); f=np.full(len(q),.5,np.float32); i=np.nonzero((q[:,1]>.45)&(np.abs(q[:,0])<.62)&(q[:,2]<1.1))[0]; f[i]=F(q[i]); g=Alan(f.reshape(P.shape[:3]),S.lo,S.dx); d=E[rng.integers(6,54,14000)]+rng.normal(0,.12,(14000,3)); d=g.otur(d,0,5); d=d[(np.abs(g.oku(d)[0])<.02)&(np.abs(d[:,0])<.3)]
        def yon(p): p_=p.reshape(-1,3); k=((p_[:,None]-E[None])**2).sum(2).argmin(1); return T[k].reshape(p.shape)
        t=dict(W=(.054,.054),L=(1.0,1.0),H=(.045,.045),daginik=.06,uc=-1.00,uc_fark=(-.02,.09),uc_grup=(.075,3,7,0,1.12),ucp=1.5,kok=.10); f=np.linspace(0,2*np.pi,40); x=np.array([1.,0,0]); y=np.cross(n,x); K.alan(Alan(zincir(q,m+n*.09+.088*(np.cos(f)[:,None]*x+np.sin(f)[:,None]*y),[.026,.026],40).reshape(P.shape[:3]).astype(np.float32),S.lo,S.dx))          # lastik
    if 'kuyruk' in A:                                         # govde uctan once biter; ucu yalniz tutamlar yapar
        j=56; f=np.full(len(q),.5,np.float32); f[i]=zincir(q[i],E[:j+1:4],np.r_[R[:j+1:4][:-4]-.012,.095,.065,.035,.012],20); K.alan(Alan(f.reshape(P.shape[:3]),S.lo,S.dx))
    else: K.alan(Alan(g.A+.012,S.lo,S.dx))
    d=g.otur(d,0,3)
    if 'kuyruk' in A: d2=g.otur(E[rng.integers(6,68,14000)]+rng.normal(0,.10,(14000,3)),0,8); d2=d2[(np.abs(g.oku(d2)[0])<.02)&(np.abs(d2[:,0])<.3)]; doldur(K,g,_Her(),yon,d2,np.ones(len(d2)),{**t,'W':(.036,.036),'L':(.6,.6),'H':(.026,.026)},rng,Y,'toka alt')          # alt kat: tutam arasi yarikta duz govde gorunmesin
    doldur(K,g,_Her(),yon,d,np.ones(len(d)),t,rng,Y,'toka')
# ------------------------------------------------------------------ KAS
KAS=dict(dogal=dict(yol=[(.105,.105),(.20,.152),(.33,.183),(.45,.165),(.585,.080)],en=[.028,.035,.031,.021,.004],kal=.009,W=.0085,L=.200,H=.010,dx=.0030,sol=.72),
 kalin=dict(yol=[(.090,.105),(.20,.158),(.33,.190),(.46,.170),(.585,.085)],en=[.040,.050,.046,.032,.012],kal=.016,W=.0105,L=.160,H=.015,dx=.0033),
 ince=dict(yol=[(.115,.118),(.20,.160),(.33,.196),(.45,.176),(.595,.078)],en=[.017,.020,.017,.0125,.0025],kal=.008,W=.0070,L=.190,H=.0065,dx=.0026,sol=.68))
def kas_sil(kafa,z=(.02,.26),x=(.05,.66)):
    """boyali kasi ten rengine cevirir (kati kasin altindan cikmasin). Yalniz 'Renk' boyasi degisir"""
    me=kafa.data; c=me.color_attributes[0]; n=len(me.vertices); C=np.empty(n*4,np.float32); c.data.foreach_get('color',C); C=C.reshape(-1,4); v=np.empty(n*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); a=np.abs(v[:,0]); m=(a>x[0])&(a<x[1])&(v[:,2]>z[0])&(v[:,2]<z[1])&(v[:,1]<-.35)
    ten=np.median(C[(a<.3)&(v[:,2]>.3)&(v[:,2]<.5)&(v[:,1]<-.5)],0); w=ss(v[:,2],z[0]+.03,z[0]+.07)*(1-ss(v[:,2],z[1]-.05,z[1]))*ss(a,x[0],x[0]+.04)*(1-ss(a,x[1]-.05,x[1]))*m; koyu=1-ss(C[:,:3].sum(1)/ten[:3].sum(),.75,.97); w=(w*koyu)[:,None]; C=C*(1-w)+ten*w; c.data.foreach_set('color',C.astype(np.float32).ravel()); me.update()
KAS_ORT=.310          # sade kafada boyali kasin ortalama |x|'i
def kas_olc(kafa):
    """boyali kasin yerinden yuzun en oranini bulur (sade kafa 1). Boyali kas yoksa 1"""
    me=kafa.data; c=next((x for x in me.color_attributes if x.domain=='POINT'),None)
    if c is None: print('KAS boya yok, en 1',flush=True); return 1.
    n=len(me.vertices); C=np.empty(n*4,np.float32); c.data.foreach_get('color',C); C=C.reshape(-1,4)[:,:3].sum(1); v=np.empty(n*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); a=np.abs(v[:,0]); on=v[:,1]<-.35
    ten=np.median(C[on&(a<.3)&(v[:,2]>.3)&(v[:,2]<.5)]); m=on&(a>.05)&(a<.62)&(v[:,2]>.085)&(v[:,2]<.24)&(C<.72*ten)
    if m.sum()<100: print('KAS boyali kas bulunamadi, en 1',flush=True); return 1.
    h,_=np.histogram(a[m],bins=57,range=(.05,.62)); x=np.linspace(.055,.615,57)[h>.10*h.max()]; r=(x.min()+x.max())/2/KAS_ORT; r=1. if abs(r-1)<.025 else float(np.clip(r,.88,1.12)); print('KAS en',round(r,3),'boya x',round(x.min(),3),round(x.max(),3),flush=True); return r
def kas_kur(kafa,tip='dogal',tohum=4,renk='koyu',oran=None,boya_sil=True,**ek):
    """iki nesne: kas_sol, kas_sag. oran: yuzun en orani, verilmezse boyali kastan olculur; sonra boyali kas silinir (kati kasin altindan cikmasin)"""
    A={**KAS[tip],**ek}; Y=_kafa(kafa); D=Y.deri; t0=time.time(); oran=oran or kas_olc(Y.o); A['yol']=[(x*oran,z) for x,z in A['yol']]
    if boya_sil and Y.o.data.color_attributes: kas_sil(Y.o)
    E=egri(np.array(A['yol'],float),70); Tt=bir(np.gradient(E,axis=0)); t=np.linspace(0,1,70); en=np.interp(t,np.linspace(0,1,len(A['en'])),A['en']); en*=ss(t,-.06,.10)**.6; R=[]
    for yan,ad in ((1,'kas_sol'),(-1,'kas_sag')):
        rng=np.random.default_rng(tohum+(yan<0)*17)          # iki kas birebir ayna degil
        def yer(p):
            q=np.stack([p[...,0]*yan,p[...,2]],-1).reshape(-1,2); k=np.empty(len(q),int)
            for a in range(0,len(q),60000): k[a:a+60000]=((q[a:a+60000,None]-E[None])**2).sum(2).argmin(1)
            d=q-E[k]; o=d[:,1]*Tt[k,0]-d[:,0]*Tt[k,1]; al=(d*Tt[k]).sum(1); return k,o,np.abs(al)*((k==0)|(k==69)),p.shape[:-1]
        class B_:
            def e(s,p): k,o,al,sh=yer(p); return (en[k]-np.hypot(o,al)).reshape(sh)
        def yon(p):                                          # ic ucta yukari, ortada yana, kuyrukta asagi; ust sira asagi, alt sira yukari egilir
            k,o,al,sh=yer(p); a=np.radians(np.interp(t[k],[0,.12,.35,.6 if 'sol' in A else .7,1],[74,42,17,1 if 'sol' in A else 4,0])-16*np.clip(o/np.maximum(en[k],.004),-1,1)*ss(t[k],.05,.35)*(1-ss(t[k],*((.45,.70) if 'sol' in A else (.6,.85))))); T=Tt[k]; u=np.stack([(np.cos(a)*T[:,0]-np.sin(a)*T[:,1])*yan,np.zeros(len(k)),np.sin(a)*T[:,0]+np.cos(a)*T[:,1]],-1); return u.reshape(*sh,3)
        dx=A['dx']; x0,x1=E[:,0].min()-.06,E[:,0].max()+.07; p=np.stack([np.linspace(x0,x1,40)*yan,np.full(40,-1.2),np.interp(np.linspace(x0,x1,40),E[:,0],E[:,1])],1)
        q=np.stack(np.meshgrid(np.linspace(x0,x1,120)*yan,np.linspace(-1.1,-.3,160),np.linspace(E[:,1].min()-.09,E[:,1].max()+.09,40),indexing='ij'),-1); f=D.oku(q)[0]<0; ilk=np.where(f.any(1),f.argmax(1),0); yy=np.linspace(-1.1,-.3,160)[ilk][f.any(1)]          # on yuzeyin derinligi
        K=Kaynak((min(x0*yan,x1*yan),yy.min()-.07,E[:,1].min()-.10),(max(x0*yan,x1*yan),yy.max()+.06,E[:,1].max()+.11),dx); F=np.asarray(D.ince(K.lo,K.n,dx),float); m=np.abs(F)<.08; P=(np.argwhere(m)+K.lo)*dx; k,o,al,_=yer(P); v=np.hypot(o,al)/np.maximum(en[k],1e-3); sol=(lambda k:1-ss(t[k],.60,.98)) if 'sol' in A else (lambda k:1.); tk=A['kal']*(en[k]/en.max())**.35*(.25+.75*sol(k))*np.maximum(1-v*v,0)**.8-.0028-.035*ss(v,.80,1.6)-.4*np.maximum(np.hypot(o,al)-en[k]-.012,0)
        K.F[m]=np.minimum(F[m]-tk,4*dx); K.F[(~m)&(F<0)]=4*dx; K.F[m]=np.maximum(K.F[m],-F[m]-.030)          # ic yuz derinin .03 altinda
        s=rng.integers(0,66,9000); r=rng.uniform(-.92,.92,9000)*en[s]; q=np.stack([(E[s,0]-Tt[s,1]*r)*yan,np.full(9000,yy.min()),E[s,1]+Tt[s,0]*r],1); q0=q.copy()
        for _ in range(40): q[:,1]+=np.maximum(D.oku(q)[0],0)*.8
        q=q[np.abs(D.oku(q)[0])<.01]; q=q[t[yer(q)[0]]<A.get('sol',.95)]; ir=(en[yer(q)[0]]/en.max())**.5*(.45+.55*sol(yer(q)[0])); doldur(K,D,B_(),yon,q,ir,dict(W=((.22 if 'sol' in A else .55)*A['W'],A['W']),L=(.85*A['L'],A['L']),H=((.12 if 'sol' in A else .4)*A['H'],A['H']),tasma=.005 if 'sol' in A else .012,kok_e=.001,on_y=9,buyuk=9,kenar_kat=.5,daginik=.025 if 'sol' in A else .07,**(dict(kok=.08,boy=.42,en=1.0) if 'sol' in A else {})),rng,Y,ad,boy=.30,en=1.25,n=22)
        o=K.bitir(ad); sac_boya(o,K,RENK.get(renk,renk),rng); R.append(o)
    print('SURE kas',tip,round(time.time()-t0,1),flush=True); return R
# ------------------------------------------------------------------ SAKAL
S_UST=[(0,-.875,-.665),(.12,-.86,-.665),(.21,-.80,-.64),(.27,-.76,-.565),(.34,-.73,-.50),(.43,-.65,-.43),(.51,-.48,-.35),(.57,-.28,-.27),(.605,-.155,-.17),(.62,-.122,-.06),(.625,-.112,-.01),(.63,-.090,.0),(.63,-.072,-.05),(.625,-.055,-.10),(.62,-.02,-.25),(.595,.01,-.38),(.57,.045,-.46)]          # iki cizgi de aciya (f) gore okunur: kulak onundeki arka kenari UST cizgi asagi inerek cizer, ALT cizgi geri donemez
S_ALT=[(0,-.38,-1.03),(.12,-.38,-1.02),(.24,-.30,-.97),(.36,-.17,-.88),(.45,-.05,-.76),(.51,.02,-.64),(.55,.04,-.50),(.55,.065,-.46)]
B_UST=[(0,-.91,-.446),(.09,-.89,-.447),(.15,-.86,-.455),(.23,-.80,-.484),(.30,-.75,-.555),(.335,-.735,-.66),(.335,-.735,-.74),(.30,-.76,-.80)]
KISA_UST=[(0,-.91,-.446),(.09,-.89,-.447),(.15,-.86,-.457),(.215,-.81,-.488),(.265,-.775,-.535),(.305,-.75,-.590),(.340,-.73,-.655)]          # iki cizgi AYNI noktada bitmeli: aralik kalirsa yanakta ince bir kil cizgisi cikar
B_ALT=[(0,-.93,-.525),(.07,-.925,-.524),(.14,-.88,-.536),(.205,-.82,-.552),(.238,-.795,-.595),(.250,-.785,-.70),(.26,-.78,-.76),(.295,-.765,-.80)]
KISA_ALT=[(0,-.93,-.525),(.07,-.925,-.524),(.14,-.88,-.536),(.19,-.83,-.555),(.235,-.795,-.578),(.275,-.77,-.605),(.31,-.75,-.632),(.340,-.73,-.655)]
S_AKIS=ta((.62,-.08,-.05,0,-.05,-1),(.55,-.2,-.40,-.02,-.25,-1),(.5,-.05,-.6,-.05,-.4,-1),(.42,-.55,-.55,-.10,-.15,-1),(.4,-.45,-.80,-.25,-.35,-1),(.27,-.76,-.62,-.03,0,-1),(.15,-.85,-.75,-.10,0,-1),(0,-.9,-.80,0,-.1,-1),(0,-.85,-1.0,0,-.2,-1),(.2,-.6,-1.05,-.15,-.8,-.5),(0,-.55,-1.05,0,-.9,-.4),(.35,-.2,-.92,-.15,-.6,-.8))
B_AKIS=ta((.01,-.92,-.45,.7,0,-.6),(.09,-.90,-.45,.8,.1,-.45),(.17,-.85,-.48,.75,.3,-.55),(.24,-.79,-.55,.35,.2,-1),(.29,-.76,-.66,.02,.05,-1))
B_SIVRI=ta((.01,-.92,-.45,.7,0,-.6),(.09,-.90,-.45,.8,.1,-.45),(.17,-.85,-.48,.75,.3,-.55),(.23,-.80,-.54,.6,.35,-.75),(.29,-.76,-.61,.5,.3,-.9),(.34,-.73,-.65,.45,.3,-.9))          # yalniz biyik: uclar dudak kosesini izleyip sivrilir
S_KAL=ta((0,-.89,-.86,.13),(0,-.87,-.70,.035),(0,-.6,-1.04,.11),(.25,-.75,-.85,.11),(.42,-.45,-.78,.085),(.5,-.05,-.62,.05),(.5,-.38,-.50,.045),(.28,-.76,-.60,.05),(.60,-.15,-.25,.022),(.62,-.08,-.05,.010),(.3,-.25,-.95,.04))
def h_cene(a,u): return yumru(a,(0,-.79,-.98),(.26,.215,.25))          # a=|x|,y,z
SAKAL=dict(kisa=dict(sakal=dict(kal=S_KAL*[1,1,1,.22],W=(.010,.018),L=(.12,.18),H=(.0045,.010),daginik=.08,tasma=.015,dx=.0043),biyik=dict(kal=.018,W=(.013,.016),L=(.10,.13),H=(.010,.013))),
 tam=dict(sakal=dict(kal=S_KAL,hacim=h_cene,merkez_kes=(0,-.80,-1.225),W=(.014,.060),L=(.17,.48),H=(.006,.036),daginik=.13,tasma=.05,dx=.0050),biyik=dict(kal=.050,W=(.015,.021),L=(.19,.27),H=(.016,.023))),
 biyik=dict(biyik=dict(ust=KISA_UST,alt_s=KISA_ALT,kal=.054,kal_n=[(0,-.92,-.45,.75),(.12,-.88,-.46,1.),(.20,-.82,-.52,.75),(.26,-.78,-.57,.36),(.31,-.75,-.62,.14),(.34,-.73,-.65,.05)],akis=B_SIVRI,kok=.25,dx=.0033,daginik=.05,en=1.1,tel=.0062,W=(.008,.020),L=(.20,.30),H=(.004,.021))))
AGIZ=(.20,-.540,.058)          # sade erkek agzi: dudak z -.691..-.558, yari en .198
def agiz_olc(kafa):
    """dudagi boyasindan bulur, agiz=(yari en, z, yari boy, alt dudak kaymasi) dondurur. Boya yoksa ya da olcu sade agza yakinsa AGIZ"""
    o=kafa.o if isinstance(kafa,Kafa) else kafa; n=len(o.data.vertices); a=next((x for x in o.data.color_attributes if x.domain=='POINT'),None)
    if a is None: print('AGIZ boya yok, sade olcu',flush=True); return AGIZ
    v=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); c=np.empty(n*4,np.float32); a.data.foreach_get('color',c); c=c.reshape(-1,4); r=c[:,0]/np.maximum(c[:,1],1e-3); x=np.abs(v[:,0])
    ten=np.median(r[(x>.38)&(x<.55)&(v[:,1]<-.3)&(v[:,2]>-.45)&(v[:,2]<-.2)]); q=(x<.36)&(v[:,1]<-.6)&(v[:,2]<-.50)&(v[:,2]>-.80)&(r>ten*1.15)
    if q.sum()<200: print('AGIZ dudak rengi bulunamadi, sade olcu',flush=True); return AGIZ
    en=float(np.percentile(x[q],98)); alt,ust=(float(i) for i in np.percentile(v[q&(x<.05),2],[1,99]))
    G=AGIZ if abs(en-.198)<.013 and abs(ust+.558)<.012 and abs(alt+.691)<.012 else (round(max(en,.17)+.002,3),round(AGIZ[1]+ust+.558-.022,3),AGIZ[2],round(alt+.691,3))          # -.022: biyik dudaga kadar iner
    print('AGIZ',G,'dudak',round(alt,3),round(ust,3),flush=True); return G
BURUN=(.18,-.420)
def burun_olc(kafa):
    """burun altini orta cizgideki basamaktan bulur: burun=(yari en, alt z). Sade burna yakinsa ya da basamak yoksa BURUN"""
    o=kafa.o if isinstance(kafa,Kafa) else kafa; v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); v=v[(np.abs(v[:,0])<.012)&(v[:,1]<-.6)&(v[:,2]>-.58)&(v[:,2]<-.32)]
    Z=np.arange(-.57,-.33,.005); y=np.array([v[np.abs(v[:,2]-z)<.006][:,1].min(initial=9) for z in Z]); k=int(np.where((Z>-.54)&(y<8),y,-9).argmax()); i=np.flatnonzero(y[k:]<y[k]-.07)
    if y[k]<-8 or not len(i): print('BURUN basamak yok, sade olcu',flush=True); return BURUN
    z=float(Z[k+i[0]]); fark=z+.435; G=BURUN if abs(fark)<.012 else (BURUN[0],round(BURUN[1]+fark,3)); print('BURUN',G,'basamak',round(z,3),flush=True); return G
def dudak_uzak(g):
    """dudak elipsine gercek uzaklik. Sakal kalinligi buna baglidir: elips orani yanagi agza yakin sanir, y=-.6 da kutle basamak yapar ve agzin yaninda cukur kalir"""
    def f(p):
        x,z=p[...,0],p[...,2]-g[1]; k=np.sqrt((x/g[0])**2+(z/g[2])**2+1e-9); return k*(k-1)/np.sqrt((x/g[0]**2)**2+(z/g[2]**2)**2+1e-6)+.5*ss(p[...,1],-.70,-.60)+9*(p[...,1]>-.6)
    return f
def sakal_kur(kafa,tip='tam',tohum=2,renk='kahve',agiz=None,burun=None,**ek):
    """agiz: (yari en, z, yari boy) dudak, verilmezse agiz_olc; burun: (yari en, alt z), verilmezse burun_olc; kil buralara girmez. ek: sakal={..} / biyik={..} ile ayar degisir"""
    T=SAKAL[tip]; Y=_kafa(kafa); D=Y.yuz; agiz=agiz or agiz_olc(Y); burun=burun or burun_olc(Y); dn=burun[1]-BURUN[1]; bust=[(x,y,z+dn*(1-float(ss(x,.16,.30)))) for x,y,z in B_UST]; dz=agiz[1]-AGIZ[1]; balt=[(x,y,z+dz*(1-float(ss(x,.20,.26)))) for x,y,z in B_ALT]; da=agiz[3] if len(agiz)>3 else 0; sust=[(x,y,z+da*(1-float(ss(x,.22,.34)))) for x,y,z in S_UST]          # biyigin alt siniri ust dudagi, sakalin ust siniri alt dudagi izler
    R=[]; t0=time.time(); c=(0,-.15,-.50)
    dudak=lambda g:lambda p:np.where(p[...,1]<-.6,(np.sqrt((p[...,0]/g[0])**2+((p[...,2]-g[1])/g[2])**2+1e-9)-1)*g[2],9.); engel=dudak(agiz) if tuple(agiz)==AGIZ else dudak_uzak(agiz); eb_=dudak((agiz[0]*.95,agiz[1]-.035,agiz[2]*.75)); engel_b=lambda p:np.minimum(eb_(p),np.where(np.abs(p[...,0])<burun[0],burun[1]-.022-p[...,2],9.))          # biyik ust dudagin kenarini orter
    for ad in ('sakal','biyik'):
        if ad not in T: continue
        A={**T[ad],**ek.get(ad,{})}; rng=np.random.default_rng(tohum+len(R)*5)
        if 'kal_n' in A and (tuple(agiz)!=AGIZ or dn):          # tek basina biyik: butun cizgiler dudagin yerine ve enine gore kayar; ust kenar ortada burun altinda kalir
            en_=agiz[0]/AGIZ[0]; kay=lambda P,u=0:[(p[0]*en_,p[1],p[2]+(dn+(dz-dn)*float(ss(p[0],.06,.26)) if u else dz),*p[3:]) for p in P]; A.update(ust=kay(A['ust'],1),alt_s=kay(A['alt_s']),kal_n=kay(A['kal_n']),akis=ta(*kay(A['akis'].tolist())))
        if ad=='sakal': B=Bolge(D,c,alt=S_ALT,ust=sust,pur=.010,engel=engel,rng=rng); kal=A['kal']; A.setdefault('akis',S_AKIS); kutu=((-.80,-1.12,-1.45),(.80,.22,.16)); yay=1.0
        else: B=Bolge(D,c,alt=A.get('alt_s',balt),ust=A.get('ust',bust),pur=.003,engel=engel_b,rng=rng,nf=541,ne=361); kal=ta(*A.get('kal_n',[(0,-.92,-.45,.75),(.12,-.88,-.46,1.),(.24,-.79,-.55,.9),(.29,-.76,-.68,.35)]))*[1,1,1,A['kal']]; A.setdefault('akis',B_AKIS); kutu=((-.46,-1.12,-.90),(.46,-.62,-.36)); yay=.35; A={**dict(dx=.0040,daginik=.10,tasma=.014,akis_sig=.07,buyuk=9,tel=.0075,oluk_k=2.4,kenar_kat=.6),**A}
        A.setdefault('akis_sig',.15); A['sim']=1; A['on_y']=9; M=taban(D,B,kal,sig=.14 if ad=='sakal' else .07,yay=yay,alt=.05,gen=.05 if ad=='sakal' else .010); G=M
        if 'hacim' in A: G=M=hacim_ekle(D,M,A['hacim'],0,.10)
        G=Alan(smin(G,D.A,.008).astype(np.float32),D.lo,D.dx); yon=akis_yap(A); K=Kaynak(*kutu,A['dx']); K.alan(Alan(M,D.lo,D.dx)); K.F=np.maximum(K.F,-.045-D.ince(K.lo,K.n,K.dx))          # ic yuz derinin .045 altinda
        v=orgu(G.A,D.lo,D.dx)[0].astype(float); v=v[np.all((v>kutu[0])&(v<kutu[1]),1)]; v=np.repeat(v,3 if ad=='sakal' else 8,0); v=v+rng.normal(0,.006,v.shape); v=v[(B.e(v)>.003)|((D.oku(v)[0]>.06)&('hacim' in A))]; v=v[rng.permutation(len(v))[:40000]]; q=kilavuz(v,kal,.14); s=ss(q,q.min()+.1*np.ptp(q),q.min()+.8*np.ptp(q)); 
        if 'hacim' in A: doldur(K,G,B,yon,v,s,{**A,**{x:tuple(np.array(A[x])*y) for x,y in zip('WLH',(.6,.75,.55))}},rng,Y,ad+' alt',boy=.45,en=1.45)          # alt kat: cene ucunda ciplak yama kalmasin
        doldur(K,G,B,yon,v,s,A,rng,Y,ad)
        if ad=='biyik': p=np.stack(np.meshgrid(*[(K.lo[i]+np.arange(K.n[i]))*K.dx for i in range(3)],indexing='ij'),-1); K.F=smax_(K.F,(.004-dudak((agiz[0]*.88,agiz[1]-.020,agiz[2]*.62))(p)).astype(np.float32),.012).astype(np.float32); del p          # dudak hep acik
        o=K.bitir(ad,[(Y.kulak_alan,.012)] if ad=='sakal' else []); sac_boya(o,K,RENK.get(renk,renk),rng); R.append(o)
    print('SURE sakal',tip,round(time.time()-t0,1),flush=True); return R

def kontrol(Y,L,gozler=(),agiz=None):
    """sac kulaga, goze, dudaga giriyor mu; kafa derisi gorunuyor mu. Hepsi 0 olmali"""
    from mathutils.bvhtree import BVHTree; r={}; agiz=agiz or (agiz_olc(Y) if any(o.name[:3]!='sac' for o in L) else AGIZ)
    for o in L:
        v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3).astype(float); d=Y.deri.oku(v)[0]; k={'kulak':int((Y.kulak_alan.oku(v)[0]<-.002).sum())}
        k['goz']=int(sum((np.linalg.norm(v-np.array(g.location),axis=1)<max(g.dimensions)/2).sum() for g in gozler)); k['dudak']=int(((((v[:,0]/agiz[0])**2+((v[:,2]-agiz[1]+.02)/(agiz[2]*.6))**2)<.8)&(v[:,1]<-.6)&(d>.004)).sum()) if o.name[:3]!='sac' else 0
        if o.name[:3]=='sac':
            S=Y.kafatasi; q=bir(np.random.default_rng(0).normal(size=(9000,3)))*.9+(0,.1,.2); q=S.otur(q,0,8); q=q[CIZGI_SON[0].e(q)>.05]; n=S.nor(q); b=BVHTree.FromPolygons(v.tolist(),[tuple(p.vertices) for p in o.data.polygons]); k['deri_acik']=sum(b.ray_cast(a.tolist(),c.tolist(),.6)[0] is None for a,c in zip(q,n)); k['deri_nokta']=len(q); k['kopuk']=len(ada_bul(Y,o)[2])
        r[o.name]=k
    print('KONTROL',r,flush=True); return r
