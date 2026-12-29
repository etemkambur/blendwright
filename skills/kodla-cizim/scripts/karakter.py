"""Yol bekçisi: aynı karakter hem turnaround'da hem konsept çiziminde. Büyük şekil: palto; orta: kürk, atkı, çizme; küçük: toka, kese."""
from malzeme import *; from beden import *; from kafa import bas,oturt,bekleyen,kalin,goz_boya,yuz_boya,yuzeye
def apoz(olcu=None):
    a=np.radians(40); u=(np.sin(a),-np.cos(a),.03); f=(np.sin(a)*.96,-np.cos(a),-.12); m=lambda v:(-v[0],v[1],v[2])
    el_=lambda s:(-s*.80,-.1,-.60)   # el sırtı yarı öne: önden dört parmak ve başparmak sayılır
    i=Iskelet(olcu=olcu,kol={1:(u,f,(.0,.2,-1)),-1:(m(u),m(f),(.0,.2,-1))},el={1:((.40,-1,-.05),el_(1)),-1:((-.40,-1,-.05),el_(-1))}); 
    for s in (1,-1): i.ayak_koy(s,(s*.52,.36*i.o['ayak'],.06),(s*.12,0,-1),(s*.18,0,-1))
    return i.taban()
def karakter(i,vox=.03,ellen=(dict(kivrim=.13,ac=.13,basparmak=.2),)*2,kvox=.014,kivrimlar=True,yuz=None):
    D=[]; P=[]; alt=np.array([-2.6,-.2,-1.9]); ust=np.array([2.6,7.4,1.6]); W=lambda a=alt,b=ust:Hacim(a,b,vox)
    dis_=lambda p:[p.V.min(0),p.V.max(0)]
    # boyun
    h=Hacim(i.boy-1.25,i.boy+1.25,vox); boyun(h,i); P.append(h.ag(ad='boyun',mat='ten'))
    # palto
    ey=min(i.dz[1][1],i.dz[-1][1]); c=W((-1.7,ey-.5,-1.6),(1.7,i.boy[1]+.8,1.5)); govde(c,i,.09,kas=.6); c.kon(i.C((0,-.5,.02)),i.P((0,.2,.03)),.60,.68,.14,yas=.76,yon=i.Rp[2])
    for s in (1,-1): m=i.uz(i.ka[s],i.dz[s],i.Rt[s],.62); c.kon(i.P((s*.18,.05,.03)),m+np.array([s*.05,0,.02]),.50,.56,.30); a=i.uz(i.om[s],i.di[s],i.Ru[s],.0); c.elips(a+[0,.04,0],(.27,.26,.29),i.Ru[s],.10)
    etek=i.uz(i.ka[1],i.dz[1],i.Rt[1],.60)*.5+i.uz(i.ka[-1],i.dz[-1],i.Rt[-1],.60)*.5
    for w,g in ((-150,.05),(-115,.05),(-78,.055),(-42,.05),(40,.055),(75,.05),(112,.055),(150,.05),(180,.05)): c.kivrim(i.P((0,.45,.03)),etek+[0,-.05,.02],i.Rp,[(.25,w*.96),(1.05,w)],g*1.6,.72,.07,D=D if kivrimlar else None,cizgi=(.45,.98))
    if kivrimlar:
        A,Bq=i.C((0,.3,.05)),i.P((0,.3,0))
        for yol in ([(.72,-95),(.86,-50),(.90,-25)],[(.70,95),(.84,55),(.90,28)],[(.55,-120),(.75,-150),(.88,-170)],[(.58,120),(.77,150),(.90,172)]): c.kivrim(A,Bq,i.Rc,yol,.055,.6,D=D)
    c.kes(etek,-i.Rp[1]); p0=i.C((0,.75,0)); ek=B1(p0-etek); nx=B1(np.cross(ek,-i.Rp[2])); nx=nx*np.sign(nx@i.Rp[0]); c.kutu(etek-i.Rp[2]*.6+ek*.12,(.10,1.0,1.0),.02,np.stack([nx,ek,np.cross(nx,ek)]),.04,cik=True)
    for s in (1,-1): q=i.uz(i.om[s],i.di[s],i.Ru[s],.16); c.kon(q+B1(i.di[s]-i.om[s])*.40,q+B1(i.di[s]-i.om[s])*1.3,.40,.45,k=.02,cik=True)
    c.kon(i.C((0,.98,-.10)),i.C((0,1.4,-.2)),.30,.42,k=.03,cik=True); P.append(c.ag(ad='palto',mat='yun'))
    yq=np.linspace(0,1,40)[:,None]; on=lambda x,t:c.cevre(i.C((0,.75,.0)),etek,i.Rp,t,[x])[0]
    D.append((c,np.array([on(3,t) for t in np.linspace(.03,.80,40)]),'dikis')); D.append((c,c.cevre(i.P((0,.45,.03)),etek+[0,.16,0],i.Rp,1.,np.linspace(8,352,120),1.6),'dikis'))
    for t in (.12,.22,.32): p=on(3,t); P.append(kure(p,.055,20,ad='dugme',mat='pirinc'))
    P.append(c.kusak(etek+[0,.10,0],i.Rp[1],.075,.018,.01).ag(ad='bordur',mat='bordur')); P.append(c.kusak(etek,nx,.115,.018,.01,kes=[(etek,i.Rp[2]),(i.C((0,.62,0)),i.Rc[1])]).ag(ad='pat',mat='bordur'))
    # kemer, çapraz kayış, toka, kese
    bl=i.P((0,.34,.02)); k=c.kusak(bl,i.Rp[1],.085,.035); P.append(k.ag(ad='kemer',mat='deri2')); p=c.yuzey(bl,-i.Rp[2])-i.Rp[2]*.05; tk=Hacim(p-.3,p+.3,.012); tk.kutu(p,(.27,.23,.05),.02,i.Rp,.01); tk.kutu(p,(.16,.12,.2),.01,i.Rp,.01,cik=True); tk.kon(p-i.Rp[0]*.1,p+i.Rp[0]*.13,.018); P.append(tk.ag(ad='toka',mat='pirinc'))
    nk=don(0,0,38)@i.Rc; k=c.kusak(i.C((.02,.05,.0)),nk[1],.075,.045,kes=[(bl,-i.Rp[1])]); P.append(k.ag(ad='kayis',mat='deri2'))
    o=c.yuzey(i.P((0,.10,.02)),np.sin(np.radians(-62))*i.Rp[0]-np.cos(np.radians(-62))*i.Rp[2]); Rk=don(-62)@i.Rp; Rk=don(62,0,0)@i.Rp if False else don(-62*-1,0,0)@i.Rp
    ks=Hacim(o-.5,o+.5,.016); ks.kutu(o,(.40,.38,.22),.07,Rk,.03); kp=Hacim(o-.5,o+.5,.016); kp.kutu(o+Rk[1]*.10-Rk[2]*.015,(.44,.22,.27),.05,Rk,.02); P+=[ks.ag(ad='kese',mat='deri'),kp.ag(ad='kesekapak',mat='deri2')]; P.append(kure(o-Rk[2]*.155+Rk[1]*.03,.032,20,ad='dugme',mat='pirinc'))
    # kollar: gömlek kolu + deri kolluk + el
    kol0=len(D)
    for s in (1,-1):
        a,d,b=i.om[s],i.di[s],i.bi[s]; T,S=i.Ru[s],i.Rf[s]; lo=np.minimum(np.minimum(a,d),b)-.45; hi=np.maximum(np.maximum(a,d),b)+.45; h=Hacim(lo,hi,vox); kol(h,i,s,.075); h.kon(i.uz(d,b,S,.05),i.uz(d,b,S,.42),.215,.235,.1)
        if kivrimlar:
            bk=B1(d-a)@B1(b-d)<.4; or_=lambda y:sum(q[0] for q in y)/len(y)   # çok bükülü dirsekte iç kıvrımlar üst üste binip karalama olur: atla
            for yol,r in (([(.40,-s*70),(.50,-s*10),(.46,s*50)],.05),([(.62,s*80),(.70,s*20),(.66,-s*40)],.045),([(.86,-s*90),(.93,-s*30),(.88,s*30)],.05),([(.93,150),(.99,190),(.93,240)],.05)):
                if not(bk and or_(yol)>.6): h.kivrim(a,d,T,yol,r,.6,D=D)
            for yol,r in (([(.10,-s*80),(.16,-s*10),(.10,s*60)],.05),([(.30,s*85),(.36,s*20),(.30,-s*50)],.045),([(.28,140),(.36,190),(.28,235)],.045)):
                if not(bk and or_(yol)<.2): h.kivrim(d,b,S,yol,r,.6,D=D)
        h.kes(i.uz(d,b,S,.52),b-d); P.append(h.ag(ad='kolluk_%d'%s,mat='keten'))
        q=Hacim(np.minimum(d,b)-.45,np.maximum(d,b)+.45,vox*.7); q.kon(i.uz(d,b,S,.40),i.uz(d,b,S,.96),.215,.135,.04); q.kes(i.uz(d,b,S,.44),d-b,.01); q.kes(i.uz(d,b,S,.93),b-d,.01); P.append(q.ag(ad='bilek_%d'%s,mat='deri'))
        for t in (.50,.87): P.append(q.kusak(i.uz(d,b,S,t),b-d,.030,.022,.01).ag(ad='serit_%d'%s,mat='deri2'))
        for t in (.60,.68,.76): D.append((q,q.cevre(d,b,S,t,np.linspace(s*20,s*100,20)),'dikis'))
        P.append(el_ag(i,s,vox*.6,ad='el_%d'%s,**ellen[0 if s==1 else 1]))
    D[kol0:]=[(*q,"kol") for q in D[kol0:]]   # dördüncü alan: kolsuz görünüşte atılır
    # pantolon ve çizme
    for s in (1,-1):
        a,d,b=i.ka[s],i.dz[s],i.ab[s]; T,S=i.Rt[s],i.Rs[s]; e=i.o['ayak']; lo=np.minimum(np.minimum(a,d),b)-[.62*e**2,.6*e,1.12*e]; hi=np.maximum(np.maximum(a,d),b)+[.62*e**2,.3,.7*e]; h=Hacim(lo,hi,vox); bacak(h,i,s,.05)
        if kivrimlar:
            for yol,r in (([(.74,-s*70),(.82,-s*10),(.78,s*50)],.055),([(.92,-s*85),(.99,-s*20),(.94,s*40)],.055),([(.90,s*85),(.94,s*30)],.05),([(.93,130),(.98,180),(.93,230)],.055)): h.kivrim(a,d,T,yol,r,.6,D=D)
            for yol,r in (([(.10,s*80),(.16,s*10),(.12,-s*60)],.055),([(.20,-s*85),(.26,-s*20)],.05)): h.kivrim(d,b,S,yol,r,.6,D=D)
        h.kes(i.uz(d,b,S,.45),b-d); h.kes(i.uz(a,d,T,.46),a-d); P.append(h.ag(ad='pantolon',mat='kaba'))
        z=Hacim(lo,hi,vox); bacak(z,i,s,.075,k=.14); z.kes(i.uz(d,b,S,.30),d-b,.01); z.kon(i.uz(d,b,S,.26),i.uz(d,b,S,.45),.31,.30,.06); z.kes(i.uz(d,b,S,.27),d-b,.02); z.kon(i.uz(d,b,S,.8),i.ab[s]+[0,-.05,0],.185,.19,.1); ayak(z,i,s,.045,True)
        if kivrimlar:
            for yol,r in (([(.78,-s*80),(.85,-s*10),(.80,s*60)],.05),([(.90,-s*70),(.96,s*0),(.90,s*70)],.05),([(.84,130),(.90,180),(.84,230)],.05)): z.kivrim(d,b,S,yol,r,.55,D=D)
        z.kes((0,0.0,0),(0,-1,0)); tb=Hacim(lo,hi,vox*.8); ayak(tb,i,s,.085,True); tb.kes(i.ab[s]*[1,0,1]+[0,.085*i.o['ayak'],0],(0,1,0)); tb.kes((0,0,0),(0,-1,0)); P.append(z.ag(ad='cizme',mat='deri')); P.append(tb.ag(ad='taban',mat='deri2')); P.append(z.kusak(i.uz(d,b,S,.33),b-d,.055,.03).ag(ad='serit',mat='deri2')); P.append(z.kusak(i.uz(d,b,S,.72),b-d,.035,.03).ag(ad='serit',mat='deri2'))
    # atkı
    h=Hacim(i.boy-[1.,.8,1.],i.boy+[1.,.7,1.],vox*.8); th=np.linspace(0,2*np.pi,30); R=i.Rc; o=i.C((0,.80,-.03))
    for dy,rx,rz,r,eg in ((-.05,.40,.36,.125,.16),(.10,.335,.31,.115,.10)): h.zincir([o+np.array([rx*np.sin(w),dy+eg*np.cos(w)*-1+.03*np.sin(3*w),-rz*np.cos(w)])@R for w in th],[r*(1+.12*np.sin(2*w+dy*9)) for w in th],.025)
    h.zincir([o+np.array(v)@R for v in ((-.10,-.20,-.40),(-.16,-.40,-.46),(-.20,-.80,-.42))],[.09,.13,.17],.03,yas=.42,yon=R[2]); h.kes(o+np.array([0,-.72,0])@R,-R[1]-R[0]*.15,.01); P.append(h.ag(ad='atki',mat='atki'))
    for w0,w1,dy in ((-70,30,-.07),(-20,80,-.02),(20,110,.10),(-100,-20,.12),(140,230,-.03),(150,250,.12)): w=np.radians(np.linspace(w0,w1,16)); q=np.array([o+np.array([.52*np.sin(x),dy-.16*np.cos(x)+.03*np.sin(x*2),-.47*np.cos(x)])@R for x in w]); D.append((h,q,'kivrim'))
    for x0 in (-.23,-.15): D.append((h,np.array([o+np.array([x0+.0*t,-.30-.40*t,-.62])@R for t in np.linspace(0,1,10)]),'kivrim'))
    # kürk: tek omuz (s=+1)
    om=i.om[1]; h=Hacim(om-[1.1,.95,1.],om+[.95,.75,1.],vox*.75); T=i.Ru[1]; h.elips(om+np.array([-.04,.05,.02]),(.40,.36,.42),T,.05); h.elips(i.C((.46,.72,.06)),(.34,.20,.36),don(0,0,-20)@R,.12); r=np.random.default_rng(2); yl=[]
    for kt,(ph,n) in enumerate(((20,9),(48,13),(76,15),(98,14))):
        for w in np.linspace(0,360,n,endpoint=False)+kt*13:
            w=np.radians(w+r.uniform(-6,6)); f=np.radians(ph+r.uniform(-5,5)); v=np.array([np.sin(f)*np.sin(w),np.cos(f),-np.sin(f)*np.cos(w)]); 
            v=v@don(0,0,-30); q=om+np.array([-.10,.08,.02])+v*[.47,.40,.44]; ak=B1(v*.55+np.array([.22,-.85,0])); L=r.uniform(.20,.30); u=np.array([q-ak*.05,q+ak*L*.5+v*.05,q+ak*L+v*.05]); h.zincir(u,[.075,.060,.010],.018); yl.append(u+v*.05)
    for u in yl[::1]: D.append((h,np.array([u[0]*(1-t)+u[2]*t for t in np.linspace(.15,.8,8)]),'tel'))
    P.append(h.ag(ad='kurk',mat='kurk'))
    u=i.o['bas']; kp,kd,_=bas(kvox/u,**dict(dict(kas=-.7),**(yuz or {}))); kp,kd=oturt(kp,kd,i.Rh,i.F((0,-.06*u,.01)),u); return P+kp,bekleyen(D)+kd
TARIF=dict(bordur=kumas('#8f7748','#3f3233',doku=.05),yun=kumas('#5f7873','#2a3842'),keten=kumas('#c9b897','#75655c',doku=.04),kaba=kumas('#6a6156','#362f37'),atki=kumas('#a3432f','#561f24',doku=.05),deri=deri('#634536',ol=.05),deri2=deri('#432b23',ol=.05,asinma=.3),pirinc=metal(.12,0,'#e8b45a',gok=(44,12,88),yer=(24,55,42),leke=.3,ol=.1),kurk=sac('#857662',.18,tel=(.05,.3,.05)),sac=sac('#4d3022',.28,tel=(.016,.35,.016)),ten=ten('#b68c72'),goz=lambda c:np.ones((len(c.N),3))*.8)
CIZGI=dict(kivrim=.34,dikis=.22)
def kare(P,D,K,L,s_,B0=2.6,yk=.5,g_yari=1600,cizgi=True):
    """Tek görünüş: (renk HxWx3, maske, hatlar). L: ekran ışığı."""
    B=sahne(P,K,s_); Lw=np.array(L,float)*[1,1,-1]@K.R; ga=golge(B,Lw,g_yari,pay=.03); a=ao(B,.25)*(.5+.5*ao(B,.07)); y=yuz_boya(B,np.zeros_like(B['N'])); C=boya_sahne(B,L,TARIF,ga,a,y); goz_boya(B,C); hh=hatlar(B,eps=.035,enaz=8,detay=D); return B,C,hh
