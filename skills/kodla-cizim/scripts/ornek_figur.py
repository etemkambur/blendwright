"""Gesture, form, temiz çizgi yan yana. python ornek_figur.py cikti.png voksel ss   (deneme .045 1, son .03 2)"""
import sys; from cizim import *; from beden import *; from kafa import bas,oturt,bekleyen,kalin,goz_boya,yuz_boya
def poz():
    """Ağırlık ekranın solundaki bacakta (s=-1): o yanın kalçası yukarı, omuz ters."""
    i=Iskelet(leg=(8,3,-8),gogus=(-10,-5,6),bas=(-24,2,-4),kay=(-.18,0,0),kol={1:((.17,-1,.16),(.10,-1,-.34),(.2,0,-1))},el={1:((.06,-1,-.10),(-.62,0,-.78))})
    i.ayak_koy(-1,(-.22,.44,.08),(-.12,0,-1),(-.25,0,-1)); i.ayak_koy(1,(.72,.36,-.34),(.35,0,-1),(.62,0,-1))
    i.el_koy(-1,i.P((-.93,.24,-.17)),(-1,-.05,.42),((.62,-.42,-.66),(0,1,.1))); return i.taban()
def figur(i,vox=.03):
    D=[]; ELL=[]; ten=Hacim((-2.2,2,-1.5),(2.2,7.0,1.3),vox); boyun(ten,i); tis=Hacim((-2.2,3,-1.2),(2.2,7,1.2),vox); pan=Hacim((-1.6,-.1,-1.5),(1.6,5,1.2),vox); ayk=Hacim((-1.6,-.2,-1.8),(1.6,1.2,1),vox)
    govde(tis,i,.045); tis.kon(i.P((0,.34,.03)),i.P((0,-.10,.03)),.68,.755,.12,yas=.76,yon=i.Rp[2]); ten.elips(i.C((0,.55,.05)),(.5,.35,.3),i.Rc,.1); pan.elips(i.P((0,.05,.03)),(.67,.46,.44),i.Rp,.1)
    for s in (1,-1):
        kol(ten,i,s,ust=False); ten.kon(i.uz(i.om[s],i.di[s],i.Ru[s],.45),i.di[s],.15,.135,.1); ELL.append(el_ag(i,s,vox*.55,kivrim=.24 if s==1 else .26,basparmak=.45 if s==1 else .3)); kol(tis,i,s,.085,alt=False)
        bacak(pan,i,s,.035,k=.08); pan.elips(i.P((s*.29,-.20,.20)),(.34,.37,.29),i.Rp,.12); ayak(ayk,i,s,.03,True); ayk.kon(i.ab[s]+[0,.12,0],i.ab[s]+[0,-.1,0],.17,.16,.1)
        # paça: bileğe doğru bollaşan kısa koni
        a=i.uz(i.dz[s],i.ab[s],i.Rs[s],.62); b=i.uz(i.dz[s],i.ab[s],i.Rs[s],.97); pan.kon(a,b,.19,.21,.12)
    for s in (1,-1):
        a,b=i.uz(i.om[s],i.di[s],i.Ru[s],.62),i.uz(i.om[s],i.di[s],i.Ru[s],1.2); tis.kon(a+B1(b-a)*.32,b,.32,.32,k=.01,cik=True)
    tis.kes(i.P((0,-.16,0)),-i.Rp[1]); tis.kon(i.C((0,.95,-.14)),i.C((0,1.3,-.2)),.27,.40,k=.03,cik=True); pan.kes(i.P((0,.0,0)),i.Rp[1])
    # --- kıvrımlar: sıkışan yanda (yukarı kalça, s=-1) sık ve kısa; gerilen yanda uzun tek hat
    a,b,R=i.C((0,.3,0)),i.P((0,-.1,0)),i.Rc
    for yol,r in (([(.72,-100),(.80,-55),(.78,-22)],.055),([(.60,-105),(.66,-70),(.62,-40)],.045),([(.86,-95),(.93,-45),(.95,0)],.05),([(.30,62),(.48,30),(.66,-8)],.035),([(.62,95),(.70,60),(.86,20)],.04),([(.70,-120),(.80,-150),(.76,178)],.05),([(.55,120),(.68,150),(.80,175)],.045)): tis.kivrim(a,b,R,yol,r*1.35,.62,D=D)
    for s in (1,-1):
        A,B,T=i.om[s],i.di[s],i.Ru[s]; tis.kivrim(A,B,T,[(.30,-s*60),(.42,-s*10),(.40,s*35)],.055,.62,D=D); tis.kivrim(A,B,T,[(.52,-s*70),(.56,-s*20)],.045,.6,D=D)
        H_,K_,F_=i.ka[s],i.dz[s],i.ab[s]; T,S=i.Rt[s],i.Rs[s]
        for yol in ([(.10,-s*60),(.06,-s*10),(-.03,s*45)],[(.17,-s*65),(.15,-s*20),(.09,s*25)]): pan.kivrim(H_,K_,T,yol,.055,.62,D=D)
        for yol in ([(.93,-s*80),(.98,-s*35),(.95,s*10)],[(.90,s*85),(.95,s*45),(.93,s*12)],[(.94,130),(.97,180),(.94,230)]): pan.kivrim(H_,K_,T,yol,.055,.62,D=D)
        for yol,r in (([(.12,-s*85),(.09,-s*40)],.035),([(.76,-s*80),(.82,-s*20),(.78,s*45)],.045),([(.86,-s*60),(.90,s*10),(.86,s*80)],.045),([(.93,-s*90),(.96,-s*30)],.04),([(.80,120),(.86,180),(.82,240)],.045)): pan.kivrim(F_*0+K_,F_,S,yol,r*1.3,.62,D=D)
    for s in (1,-1): pan.kon(i.ab[s]+[0,-.16,0],i.ab[s]+[0,-.22,-.4],.24,.3,k=.01,cik=True)
    ayk.kes((0,0,0),(0,-1,0)); P=[ten.yumusat(.7).ag(ad='ten'),tis.yumusat(.8).ag(ad='tisort'),pan.yumusat(.8).ag(ad='pantolon'),ayk.yumusat(.7).ag(ad='ayakkabi')]
    k,d,_=bas(.014,sakal=False); k,d=oturt(k,d,i.Rh,i.F((0,-.06,.01))); D=bekleyen(D)
    # yaka ve bel dikişi
    return P+ELL+k,D+d
if __name__=='__main__':
    ad,vox,s_=cikti('b_figur.png',.045,1); i=poz(); P,D=figur(i,vox); W,H=1500,1150; t=Tuval(W,H,s_,'#f6f3ec'); L=(-.5,.7,.5); T0=-14
    for n in range(3):
        g=np.array([0,-.3,-24.])@don(T0); K=Kam(W,H,g+[0,3.9,0],(0,3.9,0),fov=20,kay=((n-1)*480,-8)); K.f=131*24; q=lambda *p:K.iz(np.array(p))[:,:2]
        if n==0:   # gesture: 7 çizgi
            Y=[(egri(q(i.kafa+[0,.9,0],i.boy,i.gog,i.bel,i.pel,(i.pel+i.dz[-1])/2,i.dz[-1],i.ab[-1],i.ab[-1]+[0,-.3,0])),9)]
            for s in (1,-1):
                Y+=[(egri(q(i.om[s],(i.om[s]+i.di[s])/2+i.Ru[s][0]*s*.10,i.di[s],(i.di[s]+i.bi[s])/2-i.Rf[s][0]*s*.05,i.bi[s],i.bi[s]-i.Re[s][1]*.6)),6)]
            Y+=[(egri(q(i.ka[1],(i.ka[1]+i.dz[1])/2+i.Rt[1][0]*.12-i.Rt[1][2]*.1,i.dz[1],(i.dz[1]+i.ab[1])/2+i.Rs[1][2]*.12,i.ab[1],i.ab[1]-i.Ra[1][2]*.75-[0,.3,0])),6)]
            t.cizgiler(Y,'#2b2a33',.9,kalem=.5,giris=.08,cikis=.3); t.cizgiler([(q(i.om[-1]+(i.om[-1]-i.om[1])*.15,i.om[1]+(i.om[1]-i.om[-1])*.15),5),(q(i.ka[-1]+(i.ka[-1]-i.ka[1])*.35,i.ka[1]+(i.ka[1]-i.ka[-1])*.35),5)],'#c2523a',.9,kalem=.4,giris=.1,cikis=.1)
            th=np.linspace(0,6.3,60); c=q(i.F((0,.47,0)))[0]; t.cizgiler([(c+np.c_[54*np.cos(th),68*np.sin(th)],3.5)],'#2b2a33',.8,kalem=.5,giris=0,cikis=0); continue
        if n==1:   # form: giysisiz kütleler, kesit halkaları
            h=Hacim((-2.2,-.2,-1.8),(2.2,8.2,1.3),.045); govde(h,i); boyun(h,i)
            for s in (1,-1): bacak(h,i,s); kol(h,i,s); el(h,i,s,kivrim=.3); ayak(h,i,s,.02,True)
            h.elips(i.F((0,.52,.08)),(.37,.42,.43),i.Rh,.05); h.elips(i.F((0,.25,-.12)),(.25,.32,.28),i.Rh,.1); B=sahne([h.ag()],K,s_); Dk=[]
            from kafa import yuzeye
            def hal(o,R,rx=1.2): a=np.linspace(-np.pi*.98,np.pi*.98,70); pts=np.array([h.yuzey(o,np.sin(w)*R[0]-np.cos(w)*R[2],rx) for w in a]); Dk.append((*yuzeye(h,pts,.01),'k'))
            for y in (.12,-.35): hal(i.C((0,y,0)),i.Rc,.72 if y>.2 else .9)
            for y in (.25,-.02): hal(i.P((0,y,0)),i.Rp)
            for s in (1,-1):
                for a,b,R,ts in ((i.ka[s],i.dz[s],i.Rt[s],(.3,.6,.9)),(i.dz[s],i.ab[s],i.Rs[s],(.12,.4,.75)),(i.om[s],i.di[s],i.Ru[s],(.4,.75)),(i.di[s],i.bi[s],i.Rf[s],(.2,.6,.92))):
                    for u in ts: hal(a+(b-a)*u,R,.42)
            nd=isikT(B['N'],L); t.boya(B['var']*1.,np.stack([.66+.30*nd]*3,-1)*rk('#e9eef4')); H_=hatlar(B,eps=.05,enaz=14,detay=Dk); t.cizgiler(agirlik([x for x in H_ if x['tur']!='k'],3.2,isik=(-.5,.8)),'#4a5568'); t.cizgiler(agirlik([x for x in H_ if x['tur']=='k'],3.2,kademe=dict(k=.45)),'#2f7fb5',.8)
            continue
        B=sahne(P,K,s_); nd=isikT(B['N'],L,golge(B,(np.array([-.5,.7,-.5])@np.eye(3)))); C=np.stack([.60+.38*nd]*3,-1)*rk('#fff6ec'); C[sec(B,'pantolon')]*=.80; C[sec(B,'sac')]*=.45; C[sec(B,'ayakkabi')]*=.55; goz_boya(B,C,'#777777'); t.boya(B['var']*1.,C)
        t.cizgiler(agirlik(hatlar(B,eps=.05,enaz=12,detay=D),4.2,isik=(-.5,.8),isik_guc=.5,kademe=kalin(.55,kivrim=.42)))
    for n,x in enumerate(('1 gesture','2 form','3 temiz çizim')): t.yazi((W/2+(n-1)*480,H-52),x,26,'#555',orta=True)
    t.kaydet(ad)
