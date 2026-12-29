"""Insan eli. SAG el, tek kapali ag: parmaklar + avuc + bilek + kisa onkol. Bkz. references/el.md
BIRIM: cm. Sade erkek el boyu (bilek cizgisi -> orta parmak ucu) ~19. Kafa birimine cevirmek icin  KAFA=1/11.5  ile carp.
Eksen: z parmaklara dogru, +x bas parmak tarafi, +y el sirti, -y avuc; (0,0,0) bilek cizgisinin ortasi.

h = el_kur(tip, poz, **ek)   Heykel doner, ayarlar h.A icinde (tip: sade, ince, kalin, yasli; poz: rahat, yumruk, isaret; ek: E0'daki her ayar)
el_boya(h)            deri + tirnak rengi
sol_el(h)             sag eli sol ele cevirir (en son, boyadan sonra)
kirik_el(h)           50 dereceden sert kirik kenarlar: yerlerini doner, tirnak ve diger sayisini yazar
Yontem: her kemik kendi ekseninde kesitli bir parca (sirt duz, alt yastikli). Parcalar isaretli uzaklik alani olarak yumusak birlesir; parmaklar birbirine
YUMUSAK birlesmez (erimesin), aralarina en az `ara` kadar bosluk birakilir, kokte perdeyi ayri parca kurar. Kiris, damar, cizgi, tirnak da alanin icindedir.

EN: human RIGHT hand, one closed mesh (references/el.md). Units: cm (head units: multiply by 1/11.5). z towards fingers, +x thumb, +y back of hand.
h = el_kur(tip='sade', poz='rahat', ...)   Heykel, settings in h.A      el_boya(h)   colours      sol_el(h)   mirror to the left hand (last)      kirik_el(h)   sharp broken edges
"""
import sys,os; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sahne import *; from heykel import *; from hacim import smin,smax_,zincir,yumru; import openvdb
KAFA=1/11.5
PAR=('isaret','orta','yuzuk','serce')
E0=dict(olcek=1,asama=3,                                                # asama: 1 kaba, 2 form, 3 ayrinti
 # --- iskelet (cm). mcp: parmak kok bogumlarinin yeri
 mcp=[(2.72,.02,8.95),(.78,.20,9.25),(-1.18,.05,8.80),(-2.98,-.42,8.00)],
 boy=[(4.05,2.40,1.30),(4.50,2.90,1.36),(4.20,2.75,1.34),(3.35,1.95,1.18)],     # kok, orta, uc (uc: tirnak ucuna kadar olan yuvarlak haric)
 en=[1.00,1.02,.95,.84],                                                 # orta eklemde yari en
 yelpaze=[4,0,-4,-10],don=[6,0,-6,-13],                                  # acilma ve kendi ekseninde donme (derece)
 bukum=[(14,24,10),(20,30,12),(25,34,14),(30,36,14)],                    # kok, orta, uc eklem bukumu
 # --- bas parmak
 bp_kok=(2.05,-.95,1.35),bp_boy=(4.55,3.25,1.62),bp_en=1.12,bp_yon=(34,-26),bp_don=68,bp_bukum=(14,16),     # yon: yana, avuca (derece)
 # --- kutle carpanlari
 kalin=1,eklem=1,yag=1,avuc_en=1,bilek=1,tenar=1,hipotenar=1,perde=1,perde_boy=1.45,ara=.07,ulna=1,bogum=1,
 kiris=1,damar=.4,cizgi=1,bogum_cizgi=1,leke=0,tirnak=1,tirnak_boy=1,tirnak_en=1,                    # ayrinti carpanlari
 bilek_ac=.09,mont=1,kesim=-6.3)
def _cev(M,eksen,aci):
    """M satirlari (yan, sirt, boy); kendi ekseni cevresinde derece dondur"""
    k=M[eksen]; a=np.radians(aci); c,s=np.cos(a),np.sin(a); return np.array([v*c+np.cross(k,v)*s+k*(k@v)*(1-c) for v in M])
def _tablo(K,n=4000,duz=False):
    """u -> degerler, turevi surekli (Hermite). Seyrek dogru parcali tablo yuzeyde ince yatay bant birakir"""
    K=np.asarray(K,float); u,V=K[:,0],K[:,1:]; m=np.gradient(V,u,axis=0); m[-1]*=not duz; x=np.linspace(u[0],u[-1],n); i=np.clip(np.searchsorted(u,x,'right')-1,0,len(u)-2); h=(u[i+1]-u[i])[:,None]; t=(x-u[i])[:,None]/h
    return x,(2*t**3-3*t**2+1)*V[i]+(t**3-2*t**2+t)*h*m[i]+(-2*t**3+3*t**2)*V[i+1]+(t**3-t**2)*h*m[i+1]
def boru_(p,K,r,n=22):
    """puruzsuz degisken yaricapli boru: once kaba dogru parcalari, sonra gercek egri ustunde ince arama"""
    K=np.asarray(K,float); m=len(K); r=np.interp(np.linspace(0,1,m),np.linspace(0,1,len(r)),r); x,T=_tablo(np.c_[np.linspace(0,1,m),K,r],2400); al=lambda t:np.stack([np.interp(t,x,T[:,j]) for j in range(4)],1); Z=al(np.linspace(0,1,n+1)); Q,R=Z[:,:3],Z[:,3]; d=np.full(len(p),1e9); t=np.zeros(len(p))
    for i,(a,b) in enumerate(zip(Q[:-1],Q[1:])):
        e=b-a; w=np.clip(((p-a)@e)/max(e@e,1e-12),0,1); D=np.sqrt(((p-a-w[:,None]*e)**2).sum(1))-R[i]-w*(R[i+1]-R[i]); k=D<d; d[k]=D[k]; t[k]=(i+w[k])/n
    def u(t): C=al(np.clip(t,0,1)); return np.sqrt(((p-C[:,:3])**2).sum(1))-C[:,3]          # (uzaklik - yaricap) en kucuklenir; yalniz uzaklik alinirsa bukuk boruda yaricap ziplar, yuzeyde cizik kalir. Aralikta parabol: Newton bukuk boruda yakinsamayip ince cizikler birakiyordu
    for g in (.5/n,.12/n): a,b,c=u(t-g),u(t),u(t+g); t=np.clip(t+np.clip(.5*g*(a-c)/np.maximum(a-2*b+c,1e-12),-g,g),0,1)
    return u(t)
def _kesit(K,e,kal,yag,son=False):
    """K satiri: u, yari en, sirt, avuc yuksekligi. e: eklem sismesi"""
    K=np.array(K,float); uc=(np.exp(-(K[:,0]/.16)**2)+(0 if son else 1)*np.exp(-((K[:,0]-1)/.16)**2));          # son kemigin ucunda eklem yok: sismez
    K[:,1]*=1+(e-1)*.10*uc; K[:,2]*=1+(e-1)*.13*uc; K[:,1:]*=kal; K[:,3]*=1+(yag-1)*(1-.6*uc); return _tablo(K,duz=son)          # uc kapagi kemige paralel baslar: profil orada daralirken biterse parmak ucunu cepecevre ince cizgi dolanir
# alt yuz (4. sayi) hafif DALGA olmali: en genis-en dar farki %5-7. Eklemde yaricap dusuk yazilir, cunku iki parcanin yumusak birlesimi orada ~.09 kabartir
KOK=[(0,.95,.84,.96),(.26,.955,.80,.95),(.45,.93,.77,.93),(.69,.915,.765,.955),(.87,.905,.785,.895),(1,.915,.815,.815)]
ORTA=[(0,.915,.815,.815),(.20,.92,.785,.865),(.48,.91,.72,.90),(.76,.87,.675,.845),(1,.845,.655,.765)]
UC=[(0,.845,.655,.765),(.22,.865,.615,.825),(.55,.895,.560,.852),(.80,.88,.510,.850),(1,.872,.497,.842)]
TARAK=[(0,.85,.75,.8),(.4,.86,.76,.85),(.75,.92,.80,.9),(1,.95,.84,.90)]
BKOK=[(0,.95,.84,.92),(.3,.935,.79,.97),(.6,.92,.755,.95),(.85,.925,.77,.865),(1,.935,.785,.79)]
BUC=[(0,.935,.785,.79),(.25,.96,.72,.90),(.55,1.0,.63,.98),(.8,.98,.56,.95),(1,.968,.54,.93)]
# kapali poz (yumruk, isaret): acik elin tablolari degismesin diye ayri
BKOK_K=[(0,.99,.86,.95),(.22,.94,.80,.95),(.52,.845,.715,.87),(.80,.865,.75,.82),(1,.925,.79,.79)]
BUC_K=[(0,.925,.79,.79),(.28,1.0,.735,.92),(.58,1.05,.65,1.0),(.82,1.01,.57,.96),(1,.985,.54,.93)]
def iskelet(A):
    """her parmak icin parcalar: o kok nokta, M (yan,sirt,boy) satirlari, L boy, T kesit tablosu, uc yuvarlakligi"""
    P=[]
    for i in range(4):
        w=A['en'][i]*A['kalin']; M=np.eye(3); M=_cev(M,2,-A['don'][i]); M=_cev(M,1,A['yelpaze'][i]); o=np.array(A['mcp'][i],float)*[A['avuc_en'],1,1]; L=[]
        for j,K in enumerate((KOK,ORTA,UC)):
            M=_cev(M,0,A['bukum'][i][j]); T=_kesit(K,A['eklem'],w,A['yag'],j==2); L.append(dict(o=o.copy(),M=M,L=A['boy'][i][j],T=T,c0=w*.80,c1=w*(.82,.68,.98)[j],w=w)); o=o+M[2]*A['boy'][i][j]
        P.append(L)
    a,b=np.radians(A['bp_yon']); t=np.array([np.tan(a),np.tan(b),1]); t/=np.linalg.norm(t); r=np.radians(A['bp_don']); d=np.array([np.sin(r),np.cos(r),0]); d-=t*(d@t); d/=np.linalg.norm(d); M=np.array([np.cross(d,t),d,t]); o=np.array(A['bp_kok'],float); L=[]; w=A['bp_en']*A['kalin']
    for j,K in enumerate((TARAK,BKOK_K,BUC_K) if A.get('bp_et') else (TARAK,BKOK,BUC)):
        if j: M=_cev(_cev(M,2,A.get('bp_roll',0)*(0,1)[j-1]),0,A['bp_bukum'][j-1])
        T=_kesit(K,A['eklem'],w,A['yag'],j==2); L.append(dict(o=o.copy(),M=M,L=A['bp_boy'][j],T=T,c0=w*.84,c1=w*(.86,.80,1.04)[j],w=w)); o=o+M[2]*A['bp_boy'][j]
    P.append(L)
    for i,L in enumerate(P):
        for j,B in enumerate(L): B['bas']=i==4; B['yas']=j>0; B['i']=i
    P[4][1]['yuvar']=bool(A.get('bp_et'))
    for i,L in enumerate(P): L[1]['kapali']=float(ss(A['bukum'][i][1],75,105)) if i<4 else 0.
    for i,L in enumerate(P[:4]):                                        # kapali parmak: kok ve uc kemigin avuc yuzu birbirine DEGENE kadar siser (aradaki bosluk etle dolar), degme yuzunde kesit koseli, sirtta yuvarlak
        e=L[1]['kapali']
        if e<=0: continue
        m=L[1]['M'][2]; ac=np.degrees(np.arccos(np.clip(L[0]['M'][2]@m,-1,1))); ara=L[1]['L']*np.sin(np.radians(ac)); w=L[0]['w']; pay=max(ara-1.62*w,0)*e
        for j,B in enumerate(L):
            u,T=B['T']; T=T.copy(); T[:,0]=T[:,0]*(1+(0,0,.05)[j]*e) if j!=1 else T[:,0]*(1-e)+e*w*(.93+.045*ss(u,.15,.6)-.01*ss(u,.8,1)); T[:,0]*=1+e*((-.04*ss(u,.7,1)+(.09*(1-ss(u,.45,.95)) if i==3 else .03*(1-ss(u,.45,.95)) if i==0 else 0)) if j==0 else .07*ss(u,.0,.5)*(j==2));  T[:,2]+=(pay*.56*ss(u,.05,.45),.10*w*e*np.ones(len(u)),pay*.56*(1-.35*ss(u,.6,1)))[j]; T[:,1]=T[:,1]*(1-e*(j==1))+e*(j==1)*w*(.785-.055*u) if j<2 else T[:,1]*(1+.11*e*(1-ss(u,0,.5))); B['T']=(u,T); B['ns'],B['na']=2.7-.45*e,2.15+(1.7,0,1.0)[j]*e; B['yas']=False
            B['L']=B['L']
    return P
def parca(p,B,ns=2.7,na=2.15):
    """tek kemik parcasi: (uzaklik, u). Kesit ustte duz (ns), altta yuvarlak (na)"""
    ns,na=B.get('ns',ns),B.get('na',na); F=np.full(len(p),9.); U=np.zeros(len(p)); m=B['o']+B['M'][2]*B['L']/2; k=np.nonzero(((p-m)**2).sum(1)<(B['L']/2+2.6)**2)[0]
    if not len(k): return F,U
    q=(p[k]-B['o'])@B['M'].T; x,y,z=q.T; L=B['L']; u=np.clip(z/L,0,1); dz=z-u*L; tu,tv=B['T']; ku=np.clip(.5+(u-.5)*(1+.30*np.clip(np.abs(x)/B['w'],0,1)**2),0,1) if B['yas'] else u; w,hd=(np.interp(u,tu,tv[:,j]) for j in range(2)); hp=np.interp(ku,tu,tv[:,2]);          # ku: yastigin kenari duz degil, yanlara dogru kisalir
    c=np.where(z<0,B['c0'],B['c1'])
    ust=y>0; h=np.where(ust,hd,hp); n=np.where(ust,ns,na); w=w*(1-.075*np.clip(y/h,-1,1)); ax,ay,az=np.abs(x)/w,np.abs(y)/h,np.abs(dz)/c
    s=(ax**n+ay**n)**(1/n)+1e-9; r=np.sqrt(s*s+az*az)+1e-9; gs=s/r; gx=gs*(ax/s)**(n-1)/w; gy=gs*(ay/s)**(n-1)/h; gz=az/r/c; F[k]=(r-1)/np.maximum(np.sqrt(gx*gx+gy*gy+gz*gz),.3); U[k]=u; return F,U
def parmak(p,L,k=.27):
    """zincir halinde parcalar: (uzaklik, kokten itibaren yer)"""
    f=[]; s=[]
    for j,B in enumerate(L): a,u=parca(p,B); f.append(a); s.append(j+u)
    f=np.array(f); a=np.exp(-np.minimum(f-f.min(0),4)/.12); S=(a*np.array(s)).sum(0)/a.sum(0)          # yer surekli olmali: en yakin kemige gore ziplarsa bukulu eklemin icinde birlesme genisligi de ziplar, sert kenar kalir
    e=L[1]['kapali']                                                    # 0 acik, 1 yumruk
    if e>0: return _kapali_parmak(p,L,f,e),S
    K=[]
    for j in (1,2):                                                     # genis birlesim yalniz ic (avuc) kosede; yanlarda ve sirtta dar, yoksa her eklem bogum gibi siser
        n=L[j-1]['M'][1]+L[j]['M'][1]; n/=np.linalg.norm(n); y=(p-L[j]['o'])@n/L[j]['w']; K.append(k*(1-.45*ss(y,-.55,.15)))
    F=smin(smin(f[0],f[1],K[0]),smin(f[1],f[2],K[1]),.04)
    if L[1].get('yuvar'): F=_tepe(p,L,F,((1,.80,.26,.85),(2,.78,.26,.60)))
    return F,S          # uc kemik kok kemige YUMUSAK degerse kat izi kalir; hucreden dar yarik acilirsa sert kenar olur
def _cokgen(x,y,V):
    """disbukey cokgene isaretli uzaklik (2B)"""
    V=np.asarray(V,float); a=(V[:,0]*np.roll(V[:,1],-1)-V[:,1]*np.roll(V[:,0],-1)).sum(); V=V if a>0 else V[::-1]; d=np.full(len(x),1e9); ic=np.full(len(x),-1e9)
    for a,b in zip(V,np.roll(V,-1,0)):
        e=b-a; l=np.hypot(*e); px,py=x-a[0],y-a[1]; t=np.clip((px*e[0]+py*e[1])/l**2,0,1); d=np.minimum(d,np.hypot(px-t*e[0],py-t*e[1])); ic=smax_(ic,(px*e[1]-py*e[0])/l,.55)          # yumusak: kose ortaylari dolguda yildiz gibi kat izi birakmasin
    return np.where(ic<0,ic,d)
def _tepe(p,L,F,E):
    """bukulu eklemin disini kubbeyle yuvarlar: ortada tek tepe, yanlara ve boya dogru alcalir. E: (eklem, yukseklik, yanlara egim, yumusaklik), w cinsinden"""
    for j,h,c,k in E:
        w=L[j]['w']; n=L[j-1]['M'][2]-L[j]['M'][2]; n/=np.linalg.norm(n); x=L[j]['M'][0]-n*(L[j]['M'][0]@n); x/=np.linalg.norm(x); q=p-L[j]['o']; t=q@np.cross(n,x); X=np.minimum(np.abs(q@x)/w,1.6); T=np.minimum(np.abs(t)/w,2.); F=smax_(F,q@n-(h-c*X*X-.10*T*T)*w,k*w)
    return F
def _kapali_parmak(p,L,f,e):
    """yumruktaki parmak: uc kemik etle birbirine dayanir. Aradaki et (dolgu) kemiklerin yaniyla AYNI hizada, yoksa kare cerceve icinde cukur kalir; ustune tek egri kivrim acilir"""
    B=L[0]; w=B['w']; q=_yerel(p,B); al=lambda o:((o-B['o'])@B['M'].T)[1:]; Z=al(L[1]['o']); D=al(L[2]['o']); U=al(L[2]['o']+L[2]['M'][2]*(L[2]['L']+.25*w)); yz=q[:,1:]
    c=_cokgen(q[:,1],q[:,2],[(-1.35*w,-.12*B['L']),(0,.05*B['L']),Z,D,U]); b=np.abs(q[:,0])-((.945 if B['i']<3 else .975)-.17*ss(c/w,-.75,.05))*w; a=c-.05*w; r=.12*w; cek=np.minimum(np.maximum(a+r,b+r),0)+np.hypot(np.maximum(a+r,0),np.maximum(b+r,0))-r
    K=[]
    for j in (1,2):
        n=L[j-1]['M'][1]+L[j]['M'][1]; n/=np.linalg.norm(n); y=(p-L[j]['o'])@n/w; K.append(.26*(1-.55*ss(y,-.5,.1)))
    F=smin(smin(f[0],f[1],K[0]),smin(f[1],f[2],K[1]),.09); F=smin(F,cek,.10*w)
    F=_tepe(p,L,F,((1,.76,.42,.76),(2,.68,.34,.72)))
    # kivrim: avuctan baslar, kok ile uc kemik arasinda ilerler, orta kemigin onunde uc yastigin cevresinden asagi doner
    G=np.array([(U[0]*.86,.24*B['L']),(U[0]*.62,.32*B['L']),(U[0]*.50,.46*B['L']),(U[0]*.465,.62*B['L']),(U[0]*.49,.79*B['L']),(U[0]*.57,.95*B['L'])]); d,t=egri_uzak(np.c_[np.zeros(len(p)),yz],np.c_[np.zeros(40),egri(np.c_[np.zeros(6),G],40)[:,1:]])
    son=ss(t,.10,.50)*(1-ss(t,.62,1.)); return F+e*w*ss(np.abs(q[:,0])/w,.45,.80)*(son*(.072*np.exp(-(d/(.100*w))**2)+.045*np.exp(-(d/(.28*w))**2))-.060*np.exp(-((yz-(D*.45+U*.55))**2).sum(1)/(.62*w)**2))
def _yb(p,B,c,r):
    """kemik ekseninde yumru"""
    return yumru((p-B['o'])@B['M'].T,c,r)
AVUC=[(-9.,.10,3.55,2.55,2.75,0),(-6.,.10,3.35,2.30,2.45,0),(-3.2,.08,3.02,1.95,2.10,0),(-1.2,.05,2.86,1.72,1.82,0),(0,.05,2.80,1.60,1.72,.01),(1.4,.08,3.00,1.52,1.72,.025),(3.6,-.03,3.45,1.44,1.46,.042),(6.0,-.08,3.80,1.32,1.22,.050),(8.0,-.06,3.84,1.20,1.12,.052),(9.5,-.05,3.66,1.10,1.05,.052),(11,-.05,3.6,1.0,1.0,.052)]
_AT=_tablo(AVUC)
def govde(p,A,P):
    """onkol + bilek + avuc: tek kesitli govde, ustune tarak kemikleri ve yastiklar"""
    x,y,z=p.T; tz,tv=_AT; cx,w,hd,hp,ark=(np.interp(z,tz,tv[:,j]) for j in range(5)); bl=1+(A['bilek']-1)*(1-ss(z,1,5)); av=1+(A['avuc_en']-1)*ss(z,0,4); w=w*bl*av; hd=hd*bl; hp=hp*bl
    M=np.array([B[0]['o'] for B in P[:4]]); son=np.interp(x,M[::-1,0],M[::-1,2])-1.55; X=x-cx; Y=y+A['bilek_ac']*np.minimum(z-.5,0)*ss(-z,-.5,3)+ark*(X/av)**2; ust=Y>0; dz=np.maximum(z-son-1.0*ss(-Y,.0,1.0),0); h=np.where(ust,hd,hp); n=np.where(ust,2.5,2.3); ax,ay,az=np.abs(X)/w,np.abs(Y)/h,dz/2.1; s=(ax**n+ay**n)**(1/n)+1e-9; r=np.sqrt(s*s+az*az)+1e-9; gs=s/r; gx=gs*(ax/s)**(n-1)/w+2*ark*np.abs(X)*gs*(ay/s)**(n-1)/h*.5; gy=gs*(ay/s)**(n-1)/h; F=(r-1)/np.maximum(np.sqrt(gx*gx+gy*gy+(az/r/2.1)**2),.12)
    ek=lambda F,K,r,k: smin(F,_z(p,K,r),k)
    for i in range(4):                                                  # tarak kemikleri + bogum basi
        o=M[i]; b=np.array([(.95,.35,-.30,-.95)[i],.42,1.6]); r=A['en'][i]*A['kalin']; F=ek(F,[b,(b+o)/2+[0,.24,0],o+[0,.14,-.45]],[.55,.62*r,.74*r],.60); e=ss(A['bukum'][i][0],36,78); F=smin(F,_y(p,o+[0,.25-.15*e,-.05-.24*e],((.66+.12*e)*r,(.71+.02*e)*r*A['bogum'],(1.15-.27*e)*r)),.56)          # yumrukta (e=1) kisa ve yuvarlak: uzun yumru sivri cikar
    q=[L[0] for L in P[:4]]; m=A['mont']; F=ek(F,[M[0]+[.22,-.34,-1.5]]+[B['o']+B['M'][2]*1.08-B['M'][1]*(.40*m) for B in q]+[M[3]+[-.05,-.34,-1.5]],[.62*q[0]['w']]+[.62*B['w'] for B in q]+[.62*q[3]['w']],.80)          # parmak diplerindeki enine yastik
    F=ek(F,[(1.7,-.1,3.2),(2.35,-.12,5.2),(2.72*A['avuc_en'],-.10,7.4),M[0]-[0,.13,.25]],[.70,.90,.92,.84],.80)          # isaret taraginin yani: ilk sirt kasi
    BM=P[4][0]; T1=P[4][1]['o']; t=A['tenar']; e=-BM['M'][1]          # e: bas parmagin avuc yuzu
    F=ek(F,[(.75,-.35,-.1),(1.35,-.80,1.3),(1.95,-1.18,2.6),BM['o']+BM['M'][2]*3.0+e*.30+[-.15,0,0],T1+e*.16-BM['M'][2]*.2],[.95*t,1.35*t,1.52*t,1.30*t,.92*t],1.15)
    t=A['hipotenar']; F=ek(F,[(-1.35,-.35,-.2),(-1.75,-.55,1.6),(-2.05,-.62,3.4),(-2.25,-.62,5.2),(-2.45,-.62,7.0)],[1.0*t,1.36*t,1.44*t,1.30*t,1.0*t],1.35)
    u=A['ulna']; F=smin(F,_y(p,(-1.60*A['bilek'],.69*A['bilek'],-1.60),(.98,.45+.31*u,1.45)),1.0)          # ulna basi
    return F
def _kirp(p,c,R): return np.nonzero(((p-c)**2).sum(1)<R*R)[0]
def _z(p,K,r):
    K=np.asarray(K,float); c=K.mean(0); k=_kirp(p,c,np.linalg.norm(K-c,axis=1).max()+max(r)+1.7); F=np.full(len(p),9.)          # pay (1.7) en buyuk birlesim k'sindan (1.35) buyuk olmali; yoksa alan atlar, yuzeyde ince cizik kalir
    if len(k): F[k]=boru_(p[k],K,r)
    return F
def _y(p,c,r):
    k=_kirp(p,np.asarray(c,float),max(r)+1.7); F=np.full(len(p),9.)
    if len(k): F[k]=yumru(p[k],c,r)
    return F
def perdeler(p,A,P):
    """parmak aralarindaki deri: sirtta bogumdan asagi iner, avuc tarafinda daha ileride biter"""
    F=np.full(len(p),9.); g=A['perde_boy']; q=A['perde']
    for i in range(3):
        a,b=P[i][0],P[i+1][0]; o=(a['o']+b['o'])/2; t=a['M'][2]+b['M'][2]; t/=np.linalg.norm(t); d=a['M'][1]+b['M'][1]; d/=np.linalg.norm(d); F=smin(F,_z(p,[o-d*.10,o+t*.80-d*.20,o+t*g-d*.24],[.74*q,.66*q,.40*q]),.15)
    return F
def bas_perde(p,A,P):
    """bas parmak ile isaret arasindaki ucgen deri + ilk sirt kasi"""
    F=np.full(len(p),9.); B=P[4][0]; c=P[0][0]['o']; b=np.array([1.4,.1,2.2])
    for s,r in ((.35,.80),(.52,.76),(.68,.68),(.82,.58),(.95,.46)): F=smin(F,_z(p,[B['o']+B['M'][2]*B['L']*s,(B['o']+B['M'][2]*B['L']*s+b+(c-b)*(s*.95))/2-[.10,.05,.18],b+(c-b)*(s*.95)+[.15,-.25,0]],[r*.85,r,r*.95]),.45)
    return F
def _yerel(p,B): return (p-B['o'])@B['M'].T
def _oluk(d,s,h): return h*(np.exp(-(d/s)**2)-.12*np.exp(-(d/(3*s))**2))          # yumusak kivrim: ortasi coker, iki yani hafif kabarir
def eklem_cizgi(p,f,L,A,bas):
    """eklem kivrimlari: avuc yuzunde ince, duzensiz, yanlara varmadan sonen cizgi; sirtta kisa enine burusuk"""
    D=np.zeros(len(p)); y0=f<.6
    for j in (1,2):
        B0_,B=L[j-1],L[j]; k=np.nonzero(y0&(((p-B['o'])**2).sum(1)<3.4))[0]
        if not len(k): continue
        q=p[k]-B['o']; t=B0_['M'][2]+B['M'][2]; t/=np.linalg.norm(t); u=B['M'][0]; n=np.cross(t,u); w=B['w']; z=q@t; x=q@u/w; y=q@n/w; kp=L[1]['kapali']; al=ss(-y,.12,.60)*(1-kp); us=ss(y,.12,.55)*np.exp(-(np.abs(x)/.66)**4)*(1-.6*kp); e=0; r=np.random.default_rng(31*B['i']+7*j)
        for c,h,g in (((-.03,.030,.088),(.24,.015,.070)) if j==1 else ((.02,.017,.085),)) if not bas else (((-.02,.036,.095),(.25,.016,.075)) if j==2 else ((.08,.010,.10),)):          # her parmakta baska egim, dalga, derinlik
            a=r.uniform(-1,1,6); zz=z-(c+.05*a[0]+.07*a[1]*x+(.05+.05*a[2])*x*x+.022*np.sin(5.5*x+3*a[3])+.012*np.sin(13*x+3*a[4]))*w; o=.14*a[5]; e=e+_oluk(zz,g*w,h)*al*np.exp(-(np.abs(x-o)/(.66 if c<.1 else .48))**4)*(.80+.20*np.sin(4.3*x+4*a[2]))
        z=z+(.035*np.sin(9*w+j)*x+.02*np.sin(4*x+j))*w
        for c,h in (((-.30,.020),(-.10,.028),(.10,.028),(.29,.020)) if (j==1 or bas) else ((-.12,.020),(.07,.024))): e=e+_oluk(z-c*w*(1-.45*x*x)-.02*np.sin(5*x+9*c),.062*w,h*A['bogum_cizgi'])*us*((.75 if j==2 else .40) if bas else .95)
        D[k]+=e*A['cizgi']*w
    return f+D
def tirnak_yeri(q,B,A):
    """q uc kemigin ekseninde. Doner: tirnak ustune gore yukseklik, cevre uzakligi, boyuna oran"""
    w=B['w']; tam=B['L']+B['c1']; x,y,z=q.T; z1=tam*(.955+.03*(A['tirnak_boy']-1))-.36*x*x/w; z0=tam*(.955-.555); hw=(.66 if B['bas'] else .625)*w*A['tirnak_en']; t=(z-z0)/(tam*.555); hd=np.interp(z0,B['T'][0]*B['L'],B['T'][1][:,1]) if z0<B['L'] else B['T'][1][-1,1]
    yn=hd-.050*w+(-.215*t+.13*t*(1-t)-.05*np.maximum(t-.6,0)**2)*w-x*x/(2*.98*w); hl=(z1-z0)/2; a=np.abs(x); b=z-(z0+z1)/2; r=np.where(b<0,.82*hw,.48*hw); qx=a-hw*(1+.03*np.clip(b/hl,-1,1))+r; qy=np.abs(b)-hl+r; D2=np.minimum(np.maximum(qx,qy),0)+np.hypot(np.maximum(qx,0),np.maximum(qy,0))-r
    return y-yn,D2,t
def tirnak(p,f,B,A):
    k=np.nonzero(f<.6)[0]; q=_yerel(p[k],B); y=(q[:,1]>-.35*B['w'])&(q[:,2]>-.2); k=k[y]; q=q[y]
    if not len(k): return f
    w=B['w']; h,D2,t=tirnak_yeri(q,B,A); g=f[k]; kiv=1-ss(t,.60,.92); g=g-.026*w*np.exp(-((D2-.10*w)/(.13*w))**2)*kiv*ss(q[:,1],0,.25*w)
    g=smax_(g,-smax_(D2,-h,.05*w),.075*w)                              # deri tirnagin ustunde acilir
    al=(.30-.215*ss(t,.70,.97))*w; plaka=smax_(smax_(h,-al-h,.03*w),D2-.035*w,.05*w); f=f.copy(); f[k]=smin(g,plaka,.035*w); return f
def yuzey(f,K,yon,git=6.):
    """noktalari yon tarafindan alana dogru yurut: egriyi yuzeye oturtur"""
    y=np.asarray(yon,float); y=y/np.linalg.norm(y); p=np.asarray(K,float)+y*git
    for _ in range(90): p=p-y*(np.clip(f(p),-.4,.8)*.75)[:,None]
    return p
def egri_uzak(p,Q):
    """yuzeye oturmus egriye uzaklik ve egri boyunca oran"""
    d=np.full(len(p),9.); T=np.zeros(len(p)); m=len(Q)-1
    for i,(a,b) in enumerate(zip(Q[:-1],Q[1:])):
        e=b-a; t=np.clip(((p-a)@e)/max(e@e,1e-12),0,1); D=np.linalg.norm(p-a-t[:,None]*e,axis=1); k=D<d; d[k]=D[k]; T[k]=(i+t[k])/m
    return d,T
def izler(A,P,f,tam):
    """yuzeye oturan izler: (egri, genislik, yukseklik; eksi = kivrim, uc sonumu)"""
    L=[]; U=(0,1,0); av=A['avuc_en']          # f: orta ve uc kemikleri GIZLI el; yumrukta avuc cizgisi onde duran basparmaga ve parmak uclarina cizilmesin
    def ek(K,yon,s,h,bas=(.15,.15),n=34,tur='',git=6.):
        if h: K=np.array(K,float); K[:,0]*=av if K[:,2].mean()>2 else 1; Q=egri(K,n); a=np.linspace(0,1,len(Q)); a=a[:,None]*[1,0,1]; g=9*len(L); Q=Q+(.045*np.sin(11*a+g)+.03*np.sin(23*a+2*g+[0,0,2]))*[1,0,1]*(tur=='avuc')*(n>40)+.03*np.sin(4*a+g)*[1,0,1]*(tur=='avuc'); L.append((egri(yuzey(tam if tur=='bas' else f,Q,yon,git),n),s,h,bas,tur))
    M=[B[0]['o'] for B in P]
    for i in range(4):                                                  # el sirti kirisleri
        m=M[i]; b=(1.0,.45,.0,-.55)[i]; ek([(b*.8,0,-.2),(b+(m[0]-b)*.30,0,2.6),(b+(m[0]-b)*.68,0,5.8),(m[0],0,m[2]-.3)],U,.25,.055*A['kiris']*(1,1,.95,.8)[i],(.38,.10))
    B=P[4]; ek([(1.75,.0,-.9),B[0]['o']+B[0]['M'][1]*.4+[.15,.2,.5],B[0]['o']+B[0]['M'][2]*2.5,B[1]['o'],B[1]['o']+B[1]['M'][2]*1.5],B[0]['M'][1]*.75+np.array([0,.55,0]),.20,.055*A['kiris'],(.30,.25),tur='bas')
    for K in ([(1.72,0,8.0),(1.50,0,6.7),(1.22,0,5.2),(1.40,0,3.6),(1.85,0,1.9),(1.80,0,.2),(1.45,0,-1.6),(1.70,0,-3.6),(1.35,0,-6)],[(-.22,0,7.8),(-.42,0,6.5),(-.92,0,5.2),(-1.08,0,3.6),(-.70,0,1.7),(-.85,0,-.2),(-.30,0,-2.0),(-.62,0,-3.9),(-.25,0,-6)],[(1.52,0,-1.4),(1.0,0,-2.3),(.45,0,-2.9),(.1,0,-4.2),(.3,0,-5.8)],[(-2.15,0,7.3),(-1.95,0,6.2),(-1.40,0,5.3),(-.95,0,4.4)],[(1.22,0,5.2),(.65,0,4.55),(-.05,0,4.75),(-.55,0,5.75)]): ek(K,U,.15,.040*(A['damar'] if len(K)>5 or K[0][0]<-2 else max(A['damar']-.6,0)),(.18,.35),50,'damar')          # enine damar yalniz belirgin damarli elde
    V=(0,-1,0); c=A['cizgi']; ks=2 if A.get('bp_et') else 0          # ks: kapali pozda cizgi bas parmak perdesine tasmasin
                                              # avuc cizgileri
    ek([(3.30,0,6.95),(2.45,0,6.62),(1.45,0,5.80),(.72,0,4.55),(.38,0,3.1),(.46,0,1.6),(.72,0,.75)][ks:],V,.100,-.070*c,(.12,.45),60,'avuc')
    ek([(3.05,0,6.90),(2.1,0,6.72),(.85,0,6.15),(-.5,0,5.30),(-1.6,0,4.25),(-2.2,0,3.4)][ks:],V,.092,-.054*c,(.14,.60),50,'avuc')
    ek([(-3.6,0,6.25),(-2.6,0,6.62),(-1.3,0,6.98),(0,0,7.32),(.95,0,7.95),(1.45,0,8.9)],V,.096,-.060*c,(.22,.50),50,'avuc')
    ek([(-2.5,0,.02),(-1.2,0,-.08),(.2,0,-.05),(1.5,0,.04),(2.4,0,.25)],V,.11,-.042*c,(.3,.3),tur='avuc'); ek([(-1.9,0,-.95),(-.6,0,-.80),(.7,0,-.62),(1.7,0,-.52)],V,.11,-.022*c,(.35,.35),tur='avuc')
    for K,h in (([(.05,0,1.9),(-.10,0,3.4),(.02,0,4.9),(.25,0,6.1)],.020),([(-1.05,0,5.05),(-.75,0,6.1),(-.55,0,7.0)],.013),([(-2.9,0,5.55),(-2.0,0,5.72),(-1.2,0,5.60)],.014),([(-3.1,0,4.5),(-2.4,0,4.62),(-1.8,0,4.40)],.011),([(1.05,0,4.0),(1.75,0,4.35),(2.45,0,4.95)],.013),([(.95,0,2.6),(1.6,0,3.15),(2.2,0,3.45)],.011),([(1.95,0,7.35),(1.35,0,7.05),(.65,0,7.02)],.013),([(-1.75,0,7.55),(-1.1,0,7.75),(-.4,0,7.72)],.011)): ek(K,V,.075,-h*c,(.45,.45),24,'avuc')          # silik ikincil cizgiler
    ek([(.05,0,-6),(.12,0,-3),(.25,0,-.6)],V,.24,.040*A['kiris'],(.4,.3)); ek([(1.15,0,-5.5),(1.2,0,-3),(1.45,0,-.8)],V,.26,.030*A['kiris'],(.45,.3))          # bilek ici kirisler
    for i in range(4):                                                  # parmak dibi kivrimi; bukulu parmakta katin icinde kalir, cizilmez (ucu avuca tasip V iz birakiyordu)
        B=P[i][0]; w=B['w']; z=B['L']*(.425,.43,.43,.45)[i]; a=np.random.default_rng(i+3).uniform(-1,1,3); e=1-ss(A['bukum'][i][0],40,65)
        for dz,h in ((0,.032),(.26,.011 if i in (1,2) else 0)): ek([B['o']+B['M'][0]*x*w+B['M'][2]*(z+dz+.10*x*x+.05*a[0]*x+.03*np.sin(6*x+3*a[1])) for x in (-.62,-.32,0,.32,.62)],-B['M'][1],.10,-h*c*e,(.40,.40),16,'avuc',1.3)
    return L
def iz_uygula(p,F,L,kapi):
    """kapi: 1 govde, 0 orta/uc kemik; avuca degen parmaga avuc cizgisi basilmaz"""
    k0=np.nonzero(np.abs(F)<.6)[0]; q=p[k0]; kapi=kapi[k0]; E=.008*_benek(q,1.8,11)          # cok hafif dalga: yuzey plastik durmasin
    for Q,s,h,bas,tur in L:
        r=3.2*s*(2.7 if h<0 else 1); i=np.nonzero(np.all((q>Q.min(0)-r)&(q<Q.max(0)+r),axis=1))[0]
        if not len(i): continue
        d,t=egri_uzak(q[i],Q); a=9*Q[0,0]+5*Q[0,2]; sn=s*(1+.28*np.sin(7*t+a)) if tur=='avuc' else s; b=ss(t,0,bas[0])*(1-ss(t,1-bas[1],1)); E[i]+=(_oluk(d,sn,-h)*(1 if tur!='avuc' else .74+.20*np.sin(9*t+1.7*a)+.12*np.sin(21*t+a)) if h<0 else -h*np.exp(-(d/s)**2)*(.76+.24*np.sin(11*t+3*Q[0,0]) if tur=='damar' else 1))*b*(1 if tur=='bas' else kapi[i])
    F=F.copy(); F[k0]+=E; return F
def alan(p,A,P):
    G=smin(govde(p,A,P),bas_perde(p,A,P),.55); G=smin(G,yumru(p,*A['bp_et']),.7) if A.get('bp_et') else G
    for c,r in A.get('yum',()): G=smin(G,yumru(p,c,r),.75)          # yumrukta topuk ve bas parmak yastigi parmak uclarinin cevresinde kabarir
    if A.get('bp_et'): B=P[4][1]; y=np.array([-.45,0,.9]); y=y-B['M'][2]*(y@B['M'][2]); y/=np.linalg.norm(y); G=smin(G,_z(p,[(2.3,-1.1,5.7)]+[B['o']+B['M'][2]*B['L']*u+y*B['w']*v for u,v in A['bp_dolgu']],[.90,.78,.62,.42]),.55)
    W=perdeler(p,A,P);          # yumrukta basparmakla isaret arasinda toplanan et: arkadan bakinca bosluk kalmasin
    R=[parmak(p,L) for L in P]; f=[r[0] for r in R]
    if A['asama']>2: f=[eklem_cizgi(p,f[i],P[i],A,i==4) for i in range(5)]
    if A['asama']>2 and A['tirnak']: f=[tirnak(p,f[i],P[i][2],A) for i in range(5)]
    S=[r[1] for r in R]; g=A['ara']
    if A.get('kisa'): f=[np.where(S[i]>1,9.,f[i]) for i in range(5)]
    kb=[P[i][1]['kapali'] for i in range(4)]+[1. if A.get('bp_et') else 0.]; ck=lambda i,j:min(kb[i],kb[j])          # ck: iki kapali parmak birbirine DAYANIR (duz degme yuzu + kivrim), aralik kalmaz
    n=[np.maximum.reduce([smax_(f[i],(f[i]-f[j])/2+g-(g+.05)*ck(i,j),.24-.10*ck(i,j)) for j in range(5) if j!=i]) for i in range(5)]          # komsu parmaklar arasinda hep bosluk
    kp=[P[i][1]['kapali']*ss(S[i],1.2,1.7) for i in range(4)]+[(1-ss(S[4],1.80,2.10))*(1 if A.get('bp_et') else 0)]; n=[smax_(n[i],-G+2*g-9*(1-ss(S[i],1.0 if i<4 else 1.1,1.35))-3*kp[i],.16) for i in range(5)]          # orta ve uc kemik avuca erimez, dayaninca yassilir
    F=smin(G,W,.35); z=[S[i]*A['boy'][i][0]*(S[i]<1)+9*(S[i]>=1) for i in range(4)]; N=n[0]; a=[np.exp(-np.minimum(n[i]-np.minimum.reduce(n[:4]),3)/.10) for i in range(4)]
    kk=sum(a[i]*(.05+.20*kp[i]+(.32*np.maximum(kp[i],(i==3)*P[i][1]['kapali']*ss(-((p-P[i][0]['o'])@P[i][0]['M'][1])/P[i][0]['w'],.35,1.0)*ss((p-P[i][0]['o'])@P[i][0]['M'][2],.9,1.7))*ss((p-P[i][0]['o'])@P[i][0]['M'][0]/P[i][0]['w']*(1 if i==0 else -1),.2,.75) if i in (0,3) else 0)+(.40-.24*ss((p-P[i][0]['o'])@P[i][0]['M'][1]/P[i][0]['w'],.15,.75))*(1-ss(z[i],.5,3.2))) for i in range(4))/sum(a); kn=.02+.24*(1-ss(sum(a[i]*np.minimum(z[i],4) for i in range(4))/sum(a),1.2,2.5))
    for i in (1,2,3): N=smin(N,n[i],kn+.16*ck(i-1,i))                                 # kokte komsularin birlesme cizgisi de yumusak
    F=smin(F,N,kk); k=.05+.60*(1-ss(S[4],.70,1.85))+.14*kp[4]*ss(S[4],1.2,1.7); F=smin(F,n[4],k)
    if A.get('iz') and A['asama']>2: u=np.minimum.reduce([np.where(S[i]>(1.05 if i<4 else 1.4),n[i],9.) for i in range(5)]); v=np.minimum.reduce([G]+[np.where(S[i]>(1.05 if i<4 else 1.4),9.,n[i]) for i in range(5)]); F=iz_uygula(p,F,A['iz'],ss(u-v,-.04,.06))
    return smax_(F,A['kesim']-p[:,2],.16)
def ag_kur(f,lo,hi,dx):
    """once seyrek izgara, sonra yalniz yuzeye yakin noktalar"""
    lo=np.asarray(lo,float); n=(np.ceil((np.asarray(hi)-lo)/dx/4).astype(int)*4+1); m=(n-1)//4+1; ax=[lo[i]+4*dx*np.arange(m[i]) for i in range(3)]; g=np.stack(np.meshgrid(*ax,indexing='ij'),-1).reshape(-1,3); C=f(g).reshape(m); buy=lambda A:np.repeat(np.repeat(np.repeat(A,4,0),4,1),4,2)[2:2+n[0],2:2+n[1],2:2+n[2]]
    D=np.clip(buy(C),-4*dx,4*dx).astype(np.float32); I=np.argwhere(buy(np.abs(C)<4*dx*2.4)); V=np.empty(len(I),np.float32)
    for a in range(0,len(I),400000): V[a:a+400000]=f(lo+I[a:a+400000]*dx)
    D[tuple(I.T)]=np.clip(V,-4*dx,4*dx); G=openvdb.FloatGrid(float(dx*4)); G.copyFromArray(D); v,q=G.convertToQuads(isovalue=0); n0=len(v); v,q=tek_parca(v*dx+lo,q.astype(np.int64)); print('kirinti',n0-len(v)); return v,q
def tek_parca(v,q):
    e=np.arange(len(v))
    while True:
        m=e[q].min(1); y=e.copy(); np.minimum.at(y,q.ravel(),np.repeat(m,4)); y=y[y]
        if (y==e).all(): break
        e=y
    k=e==np.bincount(e).argmax(); n=np.cumsum(k)-1; return v[k],n[q[k[q[:,0]]]]
def bol(v,q):
    """her dortgeni dorde boler"""
    e=np.sort(np.concatenate([q[:,[i,(i+1)%4]] for i in range(4)]),1); key=e[:,0]*len(v)+e[:,1]; u,ters=np.unique(key,return_inverse=True); a,b=u//len(v),u%len(v); m=len(q); E=ters.reshape(4,m).T+len(v); c=np.arange(m)+len(v)+len(u)
    return np.r_[v,(v[a]+v[b])/2,v[q].mean(1)],np.concatenate([np.c_[q[:,i],E[:,i],c,E[:,(i+3)%4]] for i in range(4)])
def komsuluk(q,n):
    a=np.concatenate([q[:,i] for i in range(4)]+[q[:,(i+1)%4] for i in range(4)]); b=np.concatenate([q[:,(i+1)%4] for i in range(4)]+[q[:,i] for i in range(4)]); s=np.bincount(a,minlength=n)
    return lambda V:np.stack([np.bincount(a,V[b,c],n) for c in range(3)],1)/s[:,None]
def oturt(v,f,n=1,adim=.05):
    for _ in range(n):
        d=f(v); g=np.stack([(f(v+e)-d)/.002 for e in np.eye(3)*.002],1); v=v-(np.clip(d/np.maximum((g*g).sum(1),.25),-adim,adim))[:,None]*g
    return v
def sirala(f,b=250000): return lambda p:np.concatenate([f(p[a:a+b]) for a in range(0,len(p),b)])
def sik(h,sec):
    """secili bolgeyi (nokta maskesi) bir kat sikilastirir"""
    m=sec(h.v); bm=bmesh.new(); bm.from_mesh(h.o.data); bm.verts.ensure_lookup_table(); bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if m[e.verts[0].index] and m[e.verts[1].index]],cuts=1,use_grid_fill=True); bmesh.ops.triangulate(bm,faces=[y for y in bm.faces if len(y.verts)>4]); bm.to_mesh(h.o.data); bm.free(); h.m=np.zeros(0); h.oku()
def tirnak_yakin(v,A,pay=.30):
    m=np.zeros(len(v),bool)
    for L in A['P']:
        B=L[2]; q=_yerel(v,B); h,D2,t=tirnak_yeri(q,B,A); m|=(D2<pay*B['w'])&(np.abs(h)<.5*B['w'])&(q[:,1]>-.3*B['w'])
    return m
def el_kur(tip='sade',poz='rahat',dx=.075,bolme=1,ince=2,**ek):
    A={**E0,**TIPLER_EL[tip],**POZ[poz],**ek}; P=iskelet(A); A['P']=P; A['iz']=None; A['iz']=izler(A,P,lambda p:alan(p,{**A,'kisa':1},P),lambda p:alan(p,A,P)) if A['asama']>2 else None; f=sirala(lambda p:alan(p,A,P)); K=np.array([B['o']+B['M'][2]*B['L']*t for L in P for B in L for t in (0,1)]); lo=np.minimum(K.min(0)-1.6,(-5.2,-4,A['kesim']-.5)); hi=np.maximum(K.max(0)+1.6,(5,3.2,0))
    v,q=ag_kur(f,lo,hi,dx)
    for t in range(bolme+1):
        if t: v,q=bol(v,q)
        kom=komsuluk(q,len(v))
        for _ in range(2): v=v*.4+kom(v)*.6; v=oturt(v,f)
    v=oturt(v,f); A['sapma']=float(np.abs(f(v)).max()); a,b,c,d=(v[q[:,i]] for i in range(4)); hac=(a*np.cross(b,c)+a*np.cross(c,d)).sum()/6
    if hac<0: q=q[:,::-1]
    o=nesne("el_"+tip,v*A['olcek'],[tuple(k) for k in q.tolist()]); h=Heykel(o,sim=False); h.A=A; c=A['olcek']
    for t in range(ince if A['asama']>2 and A['tirnak'] else 0):          # tirnak kenari ince: yalniz orada sikilastir
        sik(h,lambda v:tirnak_yakin(v/c,A,.32-.16*t)); w=tirnak_yakin(h.v/c,A,.30-.16*t); i=np.nonzero(w)[0]
        for _ in range(3): h.yumusat(w=w*1.,tur=2,guc=.5); h.v[i]=oturt(h.v[i]/c,f)*c
        h.v[i]=oturt(h.v[i]/c,f)*c; h.nor()
    v=h.v; puruzsuz(o); print('EL',tip,len(v),'nokta, hacim %.0f cm3, en buyuk sapma %.4f'%(abs(hac)*A['olcek']**3,A['sapma']),flush=True); return h
TIPLER_EL=dict(sade={},
 ince=dict(olcek=.89,kalin=.85,avuc_en=.88,boy=[(4.30,2.62,1.42),(4.78,3.14,1.48),(4.46,2.98,1.46),(3.56,2.14,1.30)],bp_boy=(4.5,3.35,1.72),bp_en=1.06,eklem=.55,bilek=.86,bogum=.82,ulna=.25,kiris=.32,damar=0,bogum_cizgi=.55,cizgi=.85,tirnak_boy=1.14,tirnak_en=.95,tenar=.93,hipotenar=.92,mont=.95),
 kalin=dict(olcek=1.05,kalin=1.15,avuc_en=1.11,eklem=.9,bilek=1.13,ulna=1.35,tenar=1.09,hipotenar=1.09,yag=1.02,mont=1.08,perde=1.10,kiris=.45,damar=.25,tirnak_en=1.03,tirnak_boy=.92,yelpaze=[6,1,-5,-12]),
 yasli=dict(olcek=.98,kalin=.93,eklem=1.55,yag=.86,bogum=1.12,ulna=1.12,tenar=.90,hipotenar=.92,kiris=2.0,damar=1.9,bogum_cizgi=1.7,cizgi=1.25,leke=1,bukum=[(18,30,12),(23,36,14),(28,40,16),(33,42,16)]))
_KAPALI=[(86,108,68),(88,110,68),(89,109,68),(90,107,68)]
_YUM=[((-2.05,-1.45,4.1),(1.6,1.45,2.7)),((-.3,-1.6,4.8),(1.7,1.05,1.6)),((-3.02,-1.35,6.9),(.62,.75,1.25))]          # topuk, avuc ortasi, serce ucu ile avuc kenari arasi
POZ=dict(rahat={},
 yumruk=dict(yelpaze=[1,0,-1,-3],don=[3,0,-4,-9],bukum=_KAPALI,yum=_YUM,bp_et=((2.55,-1.25,5.9),(.95,1.15,1.15)),bp_dolgu=((.10,.62),(.38,.60),(.62,.50)),bp_roll=-17.9,bp_yon=(26.7,-21.7),bp_don=64.6,bp_bukum=(44.3,78.7)),
 isaret=dict(yelpaze=[2,0,-1,-3],don=[3,0,-4,-9],bukum=[(4,8,4)]+_KAPALI[1:],yum=_YUM+[((1.62,-1.75,6.45),(.72,.95,.95))],bp_et=((2.55,-1.25,5.9),(.95,1.15,1.15)),bp_dolgu=((.10,.62),(.38,.60),(.62,.50)),bp_roll=-19.9,bp_yon=(13.9,-24.1),bp_don=68.6,bp_bukum=(46.1,64.7)))
O=(.6,-1.2,6.0)
SIRT,AVUCTAN,BP,SER,UCTAN=(0,1,0),(0,-1,0),(1,0,0),(-1,0,0),(.0,-.02,1)
TAM=[('sirt',SIRT,O,.82),('avuc',AVUCTAN,O,.82),('basparmak',BP,O,.82),('serce',SER,O,.82),('uctan',UCTAN,(.6,-2.2,8),.44),('34sirt',(.65,.75,.25),O,.82),('34avuc',(.65,-.75,.25),O,.82),('34serce',(-.7,.7,.2),O,.82)]
def _uc(i,A=None): A=A or E0; B=iskelet({**A})[i][2]; return B['o']+B['M'][2]*B['L']*.7,B['M']
def _yk():
    o,M=_uc(1); o2,M2=_uc(4); return [('perde_sirt',(.15,.75,.65),(.7,0,10.2),.24),('perde_avuc',(.1,-1,.35),(-.2,-.8,10.2),.28),('perde_uc',(0,.15,1),(0,-.5,9.6),.26),('bas_kok',(.75,-.55,.35),(2.7,-1.6,4.6),.32),('bas_kok_sirt',(.6,.75,.35),(2.8,-.8,5.2),.32),('tirnak',tuple(M[1]*.95+M[2]*.35+M[0]*.25),tuple(o),.12),('tirnak_yan',tuple(M[0]+M[1]*.35),tuple(o),.12),('tirnak_bas',tuple(M2[1]+M2[2]*.4),tuple(o2),.14)]
YAKIN=_yk()

def kirik_el(h,aci=50):
    """komsu iki yuzun `aci` dereceden sert kirildigi kenarlar: {bolge: sayi}, noktalar. Tirnak kenari disinda ~0 olmali"""
    me=h.o.data; bm=bmesh.new(); bm.from_mesh(me); M=np.array([list((e.verts[0].co+e.verts[1].co)/2) for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle(0)>np.radians(aci)]).reshape(-1,3); bm.free(); t=tirnak_yakin(M/h.A['olcek'],h.A,.25) if len(M) else np.zeros(0,bool); D=M[~t]
    print('KIRIK tirnak',int(t.sum()),'diger',len(D),'yerler',np.round(D[::max(1,len(D)//8)],1).tolist(),flush=True); return D

def sol_el(h):
    """aynalar: sol el. En son cagir; sonra h ile sekil ya da boya isi yapma, h.A sag ele aittir"""
    from mathutils import Matrix; me=h.o.data; me.transform(Matrix.Scale(-1,4,(1,0,0))); me.flip_normals(); me.update(); h.o.name=h.o.name.replace('el_','sol_el_',1); return h.o

DERI=(.56,.305,.205)
DERI_TIP=dict(sade=DERI,ince=(.66,.385,.275),kalin=(.47,.235,.150),yasli=(.60,.355,.255))
def _benek(p,s,tohum=3):
    """yumusak dusuk frekansli dalga, -1..1"""
    r=np.random.default_rng(tohum); return sum(np.sin(p@(r.normal(size=3)*s)+r.uniform(0,6.3)) for _ in range(7))/4
def el_boya(h,deri=DERI,puruz=.46):
    """deri: avuc pembe, eklem ve parmak ucu kizil, kivrim koyu, damar mavimsi; tirnak pembe-parlak, dipte ay, ucta beyaz"""
    A=h.A; P=A['P']; p=h.v/A['olcek']; N=h.n; n=len(p); en=np.full(n,9.); S=np.zeros(n); Dn=N[:,1].copy(); kim=np.full(n,-1); w=ss(p[:,2],-1,1)
    for i,L in enumerate(P):
        f=np.full(n,9.)
        for j,B in enumerate(L): g,u=parca(p,B); y=(g<en)&(g<.35); en[y]=g[y]; S[y]=j+u[y]; kim[y]=i; Dn[y]=N[y]@B['M'][1]
    ham={**A,'asama':2}; q=sirala(lambda x:alan(x,ham,P))(p); av=ss(-Dn,-.15,.55)*w; sirt=1-av; C=np.tile(np.array(deri,float),(n,1)); C*=(1+.045*_benek(p,1.6)+.03*_benek(p,5,8))[:,None]
    C=mix(C,np.array(deri)*(1.20,1.12,1.12),av*.75); kiz=np.array(deri)*(1.12,.70,.66); bp=kim==4
    uc=np.where(kim>=0,ss(S,2.35,2.95),0)*(1-.8*np.array([L[1]['kapali'] for L in P]+[0.])[kim]); C=mix(C,kiz,uc*(.35+.35*av)); ek=np.zeros(n)
    for L in P:
        for j,B in enumerate(L): r=B['w']*(1.05 if j else 1.25); ek=np.maximum(ek,np.exp(-(((p-B['o']-B['M'][1]*B['w']*.7)**2).sum(1)/r**2)*1.5))
    C=mix(C,kiz,ek*sirt*.55*w); o=np.exp(-(((p-(1.9,-2.3,2.8))/(1.7,1.4,2.2))**2).sum(1))+np.exp(-(((p-(-2.3,-1.9,3.2))/(1.2,1.4,2.8))**2).sum(1)); C=mix(C,kiz,np.clip(o,0,1)*.40*av)
    C=mix(C,np.array(deri)*(.62,.40,.36),ss(-q,.012,.075)*.75)                                         # kivrim dibi
    for Q,s,hh,bas,tur in A['iz'] or []:
        if tur=='damar': k=np.nonzero(np.all((p>Q.min(0)-.5)&(p<Q.max(0)+.5),axis=1))[0]; d,t=egri_uzak(p[k],Q); C[k]=mix(C[k],np.array(deri)*(.74,.88,1.05),np.exp(-(d/.23)**2)*ss(t,0,.12)*(1-ss(t,.9,1))*min(.85,.22+.28*A['damar']))
    if A['leke']:
        r=np.random.default_rng(7)
        for _ in range(int(17*A['leke'])):
            c=np.array([r.uniform(-3.6,2.8),1.2,r.uniform(-4.5,9)]); b=r.uniform(.09,.27); C=mix(C,np.array(deri)*(.60,.46,.38),(1-ss(np.hypot(p[:,0]-c[0],p[:,2]-c[2])+.05*_benek(p,9,5),b*.4,b*1.5))*sirt*.42*(N[:,1]>0))
    R=np.full(n,puruz)
    for i,L in enumerate(P):
        B=L[2]; x=_yerel(p,B); hh,D2,t=tirnak_yeri(x,B,A); k=(np.abs(hh)<.12*B['w'])*(1-ss(D2,-.03*B['w'],.03*B['w']))*(x[:,1]>0); C=mix(C,np.array(deri)*(1.18,1.05,1.10)+(.03,.02,.02),k*.9); ay=1-ss(t+.35*(x[:,0]/B['w'])**2,.15,.24); C=mix(C,np.array(deri)*(1.34,1.42,1.55),k*ay*.45); C=mix(C,(.74,.64,.52),k*ss(t-.0+.02*np.sin(3*x[:,0]),.885,.93)); R=R*(1-k)+.24*k
    C=np.clip(C,.01,.95); boya(h.o,C,puruz); a=h.o.data.attributes.new('Puruz','FLOAT','POINT'); a.data.foreach_set('value',R.astype(np.float32)); T=h.o.data.materials[0].node_tree; q=T.nodes.new('ShaderNodeAttribute'); q.attribute_name='Puruz'; T.links.new(q.outputs['Fac'],next(x for x in T.nodes if x.type=='BSDF_PRINCIPLED').inputs['Roughness'])
