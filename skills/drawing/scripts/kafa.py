"""kafa.py: Loomis oranlı baş. Yerel birim: baş boyu 1; çene y=0, tepe y=1, kulak hattı z=0, yüz -z.
bas(...) -> parçalar + yüzey çizgileri (yerel). tasi() ile iskelete oturt. Oranlar: kaş .57, göz .50, burun altı .29, ağız .19."""
import numpy as np
from form import *
from cizim import egri
def vur(h,xy,yon=(0,0,1),bas=-1.2,n=160,pay=.004,eksen=None):
    """(x,y) eğrisini önden yüze düşür -> nokta, normal. eksen='x': (z,y) eğrisini yandan (+x) düşür."""
    xy=np.asarray(xy,float); t=np.linspace(bas,.6,900)
    if eksen=='x': S=lambda a,t:np.stack([-t,np.full_like(t,a[1]),np.full_like(t,a[0])],-1)
    else: S=lambda a,t:np.stack([np.full_like(t,a[0]),np.full_like(t,a[1]),t],-1)
    P=[]
    for a in xy: q=S(a,t); d=h.alan(q); k=np.argmax(d<0) if (d<0).any() else len(t)//2; P.append(q[k])
    P=np.array(P); e=h.vox; N=np.stack([h.alan(P+np.eye(3)[k]*e)-h.alan(P-np.eye(3)[k]*e) for k in range(3)],-1); N=birim(N).astype(float); return P+N*pay,N
def bekleyen(D):
    """Hacim.kivrim'in bıraktığı (hacim, noktalar, ad) kayıtlarını yüzeye oturtup çizgiye çevirir."""
    return [(*yuzeye(d[0],d[1],pay=d[0].vox*.3),*d[2:]) if isinstance(d[0],Hacim) else d for d in D]
def yuzeye(h,P,pay=.004,tur=8):
    """Noktaları en yakın yüzeye çek -> nokta, normal. Saç teli, kıvrım, dikiş çizgisi için."""
    P=np.asarray(P,float).copy(); e=h.vox; g=lambda P:np.stack([h.alan(P+np.eye(3)[k]*e)-h.alan(P-np.eye(3)[k]*e) for k in range(3)],-1)
    for _ in range(tur): P-=birim(g(P))*np.clip(h.alan(P),-.05,.05)[:,None]
    n=birim(g(P)).astype(float); return P+n*pay,n
def telle(h,yollar,D,ad,r,adet=2,say=14):
    """Tutamların arasına ince saç çizgileri. yollar: [Nx3]; adet: iki tutam arası çizgi."""
    for A,B in zip(yollar[:-1],yollar[1:]):
        for t in r.uniform(.2,.8,adet):
            a,b=sorted(r.uniform(0,1,2)); b=min(1,max(b,a+.35)); q=A*(1-t)+B*t; x=np.linspace(0,1,len(q)); u=np.linspace(a,b,say); q=np.stack([np.interp(u,x,q[:,k]) for k in range(3)],-1); p,n=yuzeye(h,q); t_=np.diff(p,axis=0); t_=birim(t_)
            if np.linalg.norm(p-q,axis=1).max()<.07 and (t_[1:]*t_[:-1]).sum(1).min()>.75: D.append((p,n,ad))
GX,GY,GZ,GR=.158,.500,-.325,.082
def kapak(t,kac=0.):
    """Göz aralığının sınırı küre üstünde: t 0 iç köşe, 1 dış köşe -> (yan açı, üst, alt) radyan. Dış köşe 80 derece yana sarar; yandan bakışta üçgen göz buradan çıkar."""
    t=np.clip(np.asarray(t,float),0,1); a=np.radians(-46+126*t); o=-.10+.07*t; return a,o+(.40-kac)*np.sin(np.pi*t**.92)**.75,o-(.21-kac*.5)*np.sin(np.pi*t**1.05)**.8
def goz_ag(c,r,bak):
    """Göz küresi + saydam tabaka çıkıntısı: iris yandan da dar bir elips olarak görünür."""
    a=kure(c,r,48); b=kure(np.array(c)+bak*r*.54,r*.590,40); p=Parca(np.r_[a.V,b.V],np.r_[a.F,b.F+len(a.V)],np.r_[a.N,b.N],ad='goz',mat='goz'); p.bak,p.mrk,p.r,p.eps=bak,np.array(c,float),r,.004; return p
def bas(vox=.011,sakal=True,sac=True,bakis=(0,0),cene=1.,burun=1.,kas=0.,kadin=False,vk=None,goz=1.,kac=0.):
    """goz: göz büyüklüğü (stilize 1.2-1.4). kac: kapağı kıs (0 açık, .1 kısık). vk: saç/sakal voxeli. kas: + kalkık, - çatık. bakis: göz bebeği kayması (x,y)."""
    h=Hacim((-.55,-.25,-.75),(.55,1.12,.72),vox); g=.93 if kadin else 1.
    h.elips((0,.580,.070),(.375,.420,.430),None,.05)
    for s in (1,-1): h.kes((s*.342,.5,0),(s,.02,-.10),.10)
    h.elips((0,.66,-.12),(.30,.27,.27),None,.12); h.elips((0,.33,-.11),(.265*g,.36,.27),None,.10); h.elips((0,.235,-.29),(.15,.15,.115),None,.10)
    for s in (1,-1):
        h.kon((s*.225*g,.205,-.01),(s*.085*g*cene,.040,-.285),.060,.055,.10); h.kon((s*.270*g,.40,.02),(s*.225*g,.205,-.01),.06,.060,.10)      # çene kemiği
        h.elips((s*.205,.385,-.235),(.095,.075,.110),don(s*20,0,s*10),.13)                                   # elmacık
        h.kon((s*.035,.565,-.375),(s*.235,.585,-.285),.045,.040,.07)                                              # kaş kemeri
        h.elips((s*GX,GY-.005,-.445),(.098,.056,.085),don(s*14,0,0),.07,cik=True)                             # göz çukuru
        h.elips((s*.335,.50,-.16),(.05,.12,.12),None,.10,cik=True) if False else None
    h.elips((0,.055,-.315),(.115*g*cene,.070,.075),None,.09)
    for s in (1,-1): h.elips((s*.225,.275,-.175),(.055,.12,.13),None,.10)                                    # yanak dolgusu: elmacık altında ada gölge kalmasın
    for s in (1,-1): h.elips((s*.262,GY,-.375),(.062,.050*goz,.085),None,.05,cik=True)                      # göz çukurunun dış yanı: kapak yandan açıkta kalsın
    b=burun; h.kon((0,.53,-.345),(0,.335,-.385),.055,.075,.03); h.kon((0,.555,-.385),(0,.36,-.475*b**.2),.024,.036,.045); h.elips((0,.335,-.480),(.045,.040,.046),None,.03)
    for s in (1,-1): h.elips((s*.050,.318,-.430),(.030,.032,.046),None,.022); h.elips((s*.024,.288,-.462),(.014,.012,.022),None,.01,cik=True)
    # dudak
    h.zincir([(-.098,.186,-.352),(-.045,.203,-.396),(0,.198,-.405),(.045,.203,-.396),(.098,.186,-.352)],[.008,.019,.018,.019,.008],.018); h.zincir([(-.085,.176,-.352),(0,.160,-.393),(.085,.176,-.352)],[.008,.026,.008],.018)
    h.zincir([(-.105,.185,-.372),(-.05,.188,-.418),(0,.183,-.428),(.05,.188,-.418),(.105,.185,-.372)],[.004,.006,.006,.006,.004],.012,cik=True); h.elips((0,.118,-.405),(.07,.016,.02),None,.05,cik=True)
    # göz kapağı: küre kabuk; aralık küre üstünde açıyla kesilir, çizgisi de aynı sınırdan çıkar
    gr=GR*goz; gm=lambda s:np.array([s*(GX+.02*(goz-1)),GY,GZ-GR+gr])
    for s in (1,-1):
        c=gm(s); h.elips(c,gr+.010,None,.018); sl,Q=h._alt(c-gr*1.7,c+gr*1.7,0); q=Q-c; r_=np.linalg.norm(q,axis=-1)+1e-6; az=np.arctan2(s*q[...,0],-q[...,2]); el=np.arcsin(np.clip(q[...,1]/r_,-1,1)); t=(np.degrees(az)+46)/126; _,U,A=kapak(t,kac); d=gr*np.maximum(np.maximum(el-U,A-el),np.maximum(-t,t-1)*1.9); h._kat(sl,d.astype(np.float32),.003,True)
    # kulak
    for s in (1,-1):
        Q=don(s*-18,-10,0); c=np.array([s*.362,.425,.045]); h.elips(c,(.022,.125,.072),Q,.015); h.elips(c+[s*.02,.02,.0],(.018,.080,.040),Q,.012,cik=True); h.elips(c+[s*.004,-.095,-.022],(.022,.038,.032),Q,.02)
    h.yumusat(.6); ten=h.ag(ad='yuz',mat='ten'); ten.sus=[((s*.140,.440,-.390),.055) for s in (1,-1)]; P=[ten]; D=[]
    for s in (1,-1): P.append(goz_ag(gm(s),gr,birim(np.array([s*-.01+bakis[0],bakis[1],-1.])).astype(float)))
    # yüzey çizgileri: (nokta, normal, ad)
    e=lambda p:egri(p,adim=.012)
    def ek(ad,pts,h_=h): a,n=vur(h_,e(pts)); D.append((a,n,ad))
    for s in (1,-1):
        yk=lambda a,e,r:(lambda n:(gm(s)+n*np.asarray(r)[...,None],n))(np.stack([s*np.sin(a)*np.cos(e),np.sin(e),-np.cos(a)*np.cos(e)],-1)); t=np.linspace(0,1,40); a_,U,A=kapak(t,kac)
        D.append((*yk(np.r_[a_[2:],a_[-1]+.05],np.r_[U[2:],U[-1]-.03],np.r_[np.full(38,gr+.014),gr+.020]),'kapak_ust')); D.append((*yk(a_[4:],A[4:],gr+.013),'kapak_alt')); w=yk(a_[3:-2],U[3:-2]+.21*np.sin(np.pi*t[3:-2])**.5+.03,gr+.012)[0]; D.append((*yuzeye(h,w),'kapak_kiv'))
        k=kas; gy=.05*(goz-1); ek('kas',[(s*.055,.552+k*.030+gy),(s*.12,.582+k*.025+gy),(s*.19,.592+k*.015+gy),(s*.262,.562+gy)])
        ek('burun_kan',[(s*.058,.352),(s*.079,.330),(s*.074,.303),(s*.052,.297)]); ek('delik',[(s*.014,.293),(s*.028,.300),(s*.040,.294)]); ek('nazo',[(s*.092,.318),(s*.122,.262),(s*.132,.222)])
    ek('agiz',[(-.108,.184),(-.05,.190),(0,.184),(.05,.190),(.108,.184)]); ek('altdudak',[(-.045,.134),(0,.128),(.045,.134)])
    for s in (1,-1):
        a,n=vur(h,e([(-.012,.40),(-.02,.47),(.03,.525),(.085,.50),(.085,.43),(.045,.365)]),eksen='x',bas=-.6); D.append((a*[s,1,1],n*[s,1,1],'kulak'))
    vk=vk or vox*1.2
    if sac:
        n0=len(D); P+=sacli(vk,D)
        for k in range(n0,len(D)):   # tenin altında kalan saç teli alna sızmasın
            a,n,x=D[k]; m=h.alan(a)>.004; e_=np.flatnonzero(m); D[k]=(a[e_[0]:e_[-1]+1],n[e_[0]:e_[-1]+1],x) if m.sum()>4 and m[e_[0]:e_[-1]+1].all() else None
        D[:]=[d for d in D if d is not None]
    if sakal: P+=sakalli(vk,D)
    return P,D,h
def tutam(h,p,r,k=.012): h.zincir(p,r,k)
def sacli(vox,D):
    """Geriye taranmış saç + tepe topuzu. Saç çizgisi y≈.86, şakak kısa."""
    h=Hacim((-.6,.1,-.65),(.6,1.42,.85),vox); h.elips((0,.605,.10),(.385,.430,.440),None,.03)
    for s in (1,-1): h.kes((s*.375,.6,0),(s,.05,-.05),.08)
    # yüz açıklığı
    h.elips((0,.42,-.52),(.32,.325,.40),None,.03,cik=True); h.kutu((0,.0,-.2),(1.2,.62,.62),.05,None,.04,cik=True); h.kes((0,.20,.2),(0,-1,-.15),.05)
    for s in (1,-1): h.kutu((s*.42,.38,.03),(.22,.30,.18),.05,None,.03,cik=True)
    tp=np.array([0,1.02,.27]); r=np.random.default_rng(3); on_,ark=[],[]
    for j,x in enumerate(np.linspace(-1,1,11)):
        a=x*1.15; p=[(.34*np.sin(a),.72-.04*abs(x)-.11*x*x,-.365+.25*x*x),(.36*np.sin(a),.965-.10*x*x,-.13+.12*x*x),(.27*np.sin(a),1.02-.05*x*x,.08),tp-[0,.04,.03]]
        p=[np.array(q)+r.normal(0,.006,3) for q in p]; q=np.array([np.interp(np.linspace(0,3,14),range(4),[z[k] for z in p]) for k in range(3)]).T; h.zincir(q,np.interp(np.linspace(0,1,14),[0,.15,.7,1],[.020,.046,.050,.03]),.010); on_.append(q)
    for x in np.linspace(-1,1,9):
        q=np.array([np.interp(np.linspace(0,2,10),range(3),[z[k] for z in ((.29*x,.27+.05*x*x,.36-.16*x*x),(.33*x,.62,.47-.24*x*x),tp+[0,-.05,.04])]) for k in range(3)]).T; h.zincir(q,np.interp(np.linspace(0,1,10),[0,.4,1],[.02,.048,.03]),.010); ark.append(q)
    h.kon(tp-[0,.05,.0],tp+[0,.04,.02],.075,.07,.02); 
    for a in np.linspace(0,2*np.pi,7,endpoint=False): h.elips(tp+[.055*np.cos(a),.13+.01*np.sin(a*2),.03+.06*np.sin(a)],(.075,.095,.075),don(0,np.sin(a)*20,-np.cos(a)*20),.012)
    h.yumusat(.5); telle(h,on_,D,'tel',r,2); telle(h,ark,D,'tel',r,2); p=h.ag(ad='sac',mat='sac'); p.eps=.010; b=torna(tp-[0,.02,0],(0,1,.15),[(0,.078,1),(.0,.092),(.045,.092),(.045,.078,1)],40,ad='bag',mat='deri'); return [p,b]
def sakalli(vox,D):
    h=Hacim((-.5,-.42,-.72),(.5,.62,.4),vox)
    for s in (1,-1):
        h.kon((s*.300,.42,-.03),(s*.245,.20,-.06),.030,.055,.05); h.kon((s*.245,.20,-.06),(s*.12,.03,-.31),.055,.075,.06)
    h.elips((0,.01,-.335),(.165,.115,.10),None,.06); h.kon((0,-.02,-.33),(0,-.20,-.35),.115,.045,.06,yas=.75)
    # tutamlar
    r=np.random.default_rng(5); yol=[]
    for x in np.linspace(-1,1,13):
        a=np.array([.30*x,.142+.12*x*x,-.385+.34*x*x]); b=np.array([.21*x,-.04+.08*x*x,-.425+.31*x*x]); c=np.array([.09*x+r.normal(0,.012),-.225+.17*x*x+r.normal(0,.012),-.385+.20*x*x]); q=np.array([np.interp(np.linspace(0,2,10),range(3),[z[k] for z in (a,b,c)]) for k in range(3)]).T; h.zincir(q,np.interp(np.linspace(0,1,10),[0,.35,1],[.022,.046,.010]),.008); yol.append(q)
    h.elips((0,.170,-.43),(.050,.014,.07),None,.012,cik=True)
    # bıyık
    for s in (1,-1): h.zincir([(s*.004,.244,-.420),(s*.05,.230,-.414),(s*.112,.188,-.378),(s*.175,.130,-.315)],[.020,.034,.028,.010],.012)
    h.yumusat(.5); telle(h,yol,D,'tel',r,2); return [h.ag(ad='sakal',mat='sac')]
def oturt(P,D,R,t,olcek=1.):
    Q=[]
    for p in P:
        q=p.tasi(R,t,olcek)
        if hasattr(p,'bak'): q.bak=p.bak@R; q.mrk=p.mrk*olcek@R+t; q.r=p.r*olcek
        Q.append(q)
    return Q,[(a*olcek@R+t,n@R,ad) for a,n,ad in D]
KALIN=dict(kapak_ust=lambda s:1.25*np.interp(s,[0,.15,.75,1],[.35,.8,1,.35]),kapak_alt=.38,kapak_kiv=.25,kas=lambda s:2.7*np.interp(s,[0,.12,.6,1],[.35,1,.8,.1]),burun_kan=.38,delik=.55,nazo=.16,agiz=.5,altdudak=.2,kulak=.22,tel=.24,parmak=.52,bogum=.26,tirnak=.20)
def yuz_boya(B,C,ten='#b68c72',yanak='#a56a57',dudak='#8f5b50',alin='#bd9a80'):
    """Yüz bölgeleri: yanak-burun-kulak kızıl, dudak koyu, alın okra. T = yerel konum."""
    from cizim import rk
    m=sec(B,'yuz'); T=B['T'][m]; g=lambda c,r:np.exp(-(((T-np.array(c))/r)**2).sum(1)); x=np.abs(T[:,0]); T=np.c_[x,T[:,1:]]; k=np.broadcast_to(rk(ten),(m.sum(),3)).copy()
    def kar(c,w): k[:]=k*(1-w[:,None])+rk(c)*w[:,None]
    kar(alin,.7*ss(.58,.75,T[:,1])); kar(yanak,.65*g((.20,.36,-.27),(.10,.08,.2))); kar(yanak,.6*g((0,.33,-.49),(.055,.05,.08))); kar(yanak,.6*ss(.33,.37,x)*(T[:,1]<.6)); kar('#8d5a4c',.45*g((.158,.50,-.36),(.10,.055,.2)))
    kar(dudak,.85*((x<.105*(1-((T[:,1]-.184)/.040)**2))&(np.abs(T[:,1]-.182)<.036)&(T[:,2]<-.3))); C[m]=k; return C
def goz_boya(B,C,iris='#6b5a3e',ak='#d6cbbd'):
    """Göz küresinde ak, iris, bebek, üst kapak gölgesi. C yerinde değişir."""
    from cizim import rk
    for no,p in enumerate(B['P']):
        if p.ad!='goz': continue
        m=B['id']==no; d=(B['W'][m]-p.mrk)/p.r; v=np.ravel(B['kam'].bak(p.mrk[None])); v=v-p.bak*(v@p.bak); bk=birim(p.bak+.34*v*(v@v))   # yandan bakışta iris göze hafif döner: çizer hilesi, küçük boyda iris kaybolmaz
        q=d@bk; e=np.linalg.norm(d-q[:,None]*bk,axis=1); yk=d[:,1]-q*bk[1]; k=np.broadcast_to(rk(ak),(m.sum(),3)).copy(); o=q>.7
        k[o&(e<.44)]=rk(iris)*.5; x=o&(e<.385); k[x]=rk(iris)*(1.05-.9*yk[x])[:,None].clip(.6,1.5); k[o&(e<.20)]=.04
        k=k*(1-.45*ss(.10,.26,yk))[:,None]; k[o&(np.hypot(e*0+yk-.15,(d@np.cross(bk,[0,1.,0]))-.13)<.075)]=.96; C[m]=k
def kalin(k=1.,**ek):
    """Yüz çizgisi kademelerini baş küçüldükçe k ile kıs."""
    return {**{a:(v*k if not callable(v) else (lambda s,v=v:v(s)*k)) for a,v in KALIN.items()},**ek}
