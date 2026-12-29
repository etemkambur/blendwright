"""Tıknaz demirci, turnaround: yeni kıyafet (önlük, sıvalı yen, kemer, askı) ve kendi ölçüsü nasıl kurulur. python ornek_demirci.py cikti.png voksel ss   (deneme .05 1, son .035 2: ~70 sn)"""
import sys; sys.dont_write_bytecode=True
from karakter import *
A=lambda *q:np.array(q,float)
OLCU=dict(omuz=1.12,kalca=.47,gog=1.32,bel=1.42,leg=1.28,kol=1.42,bacak=1.28,el=1.78,parmak=1.30,ayak=1.42,bas=1.62,govdeb=.92,kolb=.92,bacakb=.56)
YUZ=dict(goz=1.25,burun=1.5,cene=1.2,kas=-.6)
def duzlem(a,b,c): n=np.cross(b-a,c-a); return n/np.linalg.norm(n)
def sakal_buyuk(vox,D):
    """Bas yerelinde: gogse inen genis sakal + biyik."""
    h=Hacim((-.6,-.85,-.85),(.6,.62,.4),vox)
    for s in (1,-1):
        h.kon((s*.305,.46,-.03),(s*.265,.22,-.06),.030,.065,.05); h.kon((s*.265,.22,-.06),(s*.17,-.02,-.30),.075,.12,.07)
    h.elips((0,-.02,-.35),(.25,.17,.13),None,.06); h.kon((0,-.08,-.37),(0,-.40,-.42),.20,.10,.08,yas=.62)
    r=np.random.default_rng(5); yol=[]
    for x in np.linspace(-1,1,13):
        a=A(.30*x,.142+.14*x*x,-.395+.34*x*x); b=A(.31*x,-.12+.10*x*x,-.485+.26*x*x); c=A(.15*x+r.normal(0,.012),-.58+.30*x*x+r.normal(0,.015),-.455+.14*x*x); q=yum3([a,b,c],12); h.zincir(q,np.interp(np.linspace(0,1,12),[0,.4,1],[.024,.058,.012]),.010); yol.append(q)
    h.elips((0,.168,-.43),(.055,.014,.08),None,.012,cik=True)
    for s in (1,-1): h.zincir([(s*.004,.248,-.430),(s*.06,.232,-.430),(s*.14,.180,-.405),(s*.225,.10,-.36),(s*.27,.10,-.33)],[.026,.044,.042,.026,.010],.012)
    h.yumusat(.5); from kafa import telle; telle(h,yol,D,'tel',r,2); return h.ag(ad='sakal',mat='sac')
def demirci(i,vox):
    P=[]; D=[]; DK=[]; DKOL=[]; W=lambda a,b:Hacim(a,b,vox); o_=i.o
    # boyun
    h=Hacim(i.boy-1.4,i.boy+1.4,vox); boyun(h,i,.10); P.append(h.ag(ad='boyun',mat='ten'))
    # gomlek govdesi: gobekli
    g=W((-2.,i.pel[1]-1.2,-1.8),(2.,i.boy[1]+.9,1.6)); govde(g,i,.07,kas=.7); g.elips(i.P(A(0,.42,-.22)),(.74,.60,.60),None,.22)
    for s in (1,-1): a=i.om[s]; g.elips(a+[0,.02,0],A(.34,.33,.36),i.Ru[s],.12)
    for yol,r in (([(.45,-120),(.62,-150),(.78,-172)],.06),([(.45,120),(.62,150),(.78,172)],.06),([(.80,-120),(.86,-165)],.05),([(.80,120),(.86,165)],.05)): g.kivrim(i.C(A(0,.3,.05)),i.P(A(0,.1,0)),i.Rc,yol,r,.6,D=D)
    ku=g.D.copy(); g.kes(i.P(A(0,.29,0)),-i.Rp[1]); g.kon(i.C(A(0,.80,-.10)),i.C(A(0,1.35,-.22)),.34,.50,k=.03,cik=True)
    P.append(g.ag(ad='gomlek',mat='keten')); g.D=ku
    # onluk: gogusluk (govde kabugu) + etek (ici bos)
    bel=i.P(A(0,.36,0)); ust=i.C(A(0,.42,0)); dz=min(i.dz[1][1],i.dz[-1][1])
    gb=g.kusak((ust+bel)/2,(0,1,0),np.linalg.norm(ust-bel)/2+.05,.075,.02,kes=[((0,0,-.10),(0,0,1))]+[((s*.50,ust[1],0),B1(A(s,.22,0))) for s in (1,-1)]); P.append(gb.ag(ad='onluk',mat='onluk'))
    alt=dz-.42; e=W((-1.9,alt-.4,-1.9),(1.9,bel[1]+.6,1.7)); 
    def etek(h,k):
        h.kon((0,bel[1]+.1,-.06),(0,alt-.3,-.12),1.06-k,1.17-k,.02,yas=.82); h.elips(i.P(A(0,.34,-.22)),A(.95,.55,.72)-k,None,.15); return h
    etek(e,0)
    for w,r in ((-52,.07),(-24,.06),(14,.06),(44,.07)): e.kivrim((0,bel[1]-.1,-.1),(0,alt,-.12),np.eye(3),[(.25,w*.9),(1.02,w)],r,.6,.08,D=DK,cizgi=(.35,.97))
    ici=etek(W((-1.9,alt-.4,-1.9),(1.9,bel[1]+.6,1.7)),.12); e.D=np.maximum(e.D,-ici.D); e.kes((0,alt,0),(0,-1,0)); e.kes((0,bel[1]+.02,0),(0,1,0)); e.kes((0,0,.12),(0,-.12,1),.01)
    P.append(e.ag(ad='onluk',mat='onluk')); D+=DK
    q=[]   # dikis: dis yuzey (ici bos kabukta disaridan iceri isin)
    for w in np.radians(np.linspace(-80,80,100)):
        d=A(np.sin(w),0,-np.cos(w)); s0=A(0,alt+.09,-.1)+d*1.7; q.append(ilk(e,s0,-d))
    D.append((e,A(*q),'dikis'))
    # onluk cebi
    c=ilk(e,A(-.36,bel[1]-.72,-3.),A(0,0,1)); cp=Hacim(c-.6,c+.6,vox*.6); cp.kutu(c,(.60,.46,.20),.05,don(16,0,0),.02); P.append(cp.ag(ad='cep',mat='deri2'))
    # kemer (onluk bagi) ve toka
    bg=Hacim.__new__(Hacim); bg.o,bg.vox,bg.n=g.o,g.vox,g.n; bg.D=np.minimum(g.D,gb.D); gob=etek(Hacim(g.o,g.o+(g.n-1)*g.vox,g.vox),0); gob.kes((0,0,.12),(0,-.12,1),.01); bg.D=np.minimum(bg.D,gob.D[:g.n[0],:g.n[1],:g.n[2]]); bg.yumusat(1.2)
    km=bg.kusak(bel,(0,1,0),.10,.05); P.append(km.ag(ad='kemer',mat='deri2'))
    p=ilk(km,bel+A(0,0,-3.),A(0,0,1)); tk=Hacim(p-.4,p+.4,.014); tk.kutu(p,(.36,.31,.08),.04,None,.01); tk.kutu(p,(.21,.16,.3),.02,None,.01,cik=True); tk.kon(p-[.13,0,.02],p+[.13,0,-.02],.022); P.append(tk.ag(ad='toka',mat='pirinc'))
    # capraz askilar: gogusluk kosesinden omuz ustunden arkada karsi bele
    for s in (1,-1):
        F_,S_,Bk=A(s*.42,ust[1]-.02,-.6),A(s*.46,i.C(A(0,.95,0))[1],.08),A(-s*.38,bel[1]+.05,.7); n=duzlem(F_,S_,Bk)
        a=g.kusak(S_,n,.085,.055+.012*(s>0),kes=[(bel,(0,-1,0))]); a.kutu((0,ust[1]-1.55,-1.0),(4,3.,2.12),.02,None,.01,cik=True); a.kutu((-s*1.05,i.boy[1],-1.0),(1.9,4,2.1),.02,None,.01,cik=True); P.append(a.ag(ad='aski%d'%(s>0),mat='deri2'))
        q=ilk(gb,A(s*.40,ust[1]-.13,-3.),A(0,0,1)); P.append((kure(q,.062,28,ad='dugme',mat='pirinc')))
    # kollar: sivali yen + ciplak on kol + iri el
    for s in (1,-1):
        a,d,b=i.om[s],i.di[s],i.bi[s]; T,S=i.Ru[s],i.Rf[s]; lo=np.minimum(np.minimum(a,d),b)-.6; hi=np.maximum(np.maximum(a,d),b)+.6
        t=Hacim(lo,hi,vox*.8); kol(t,i,s,.02,ust=False); t.kon(i.uz(a,d,T,.6),d,.20,.22,.12); t.elips(i.uz(d,b,S,.33),A(.255,.36,.25),S,.12); t.kes(i.uz(a,d,T,.55),a-d); P.append(t.ag(ad='onkol_%d'%s,mat='ten'))
        h=Hacim(lo,hi,vox); kol(h,i,s,.10,alt=False)
        for yol,r in (([(.30,-s*70),(.42,-s*10),(.36,s*50)],.055),([(.55,s*80),(.64,s*20),(.58,-s*40)],.05),([(.50,140),(.60,190),(.52,240)],.055)): h.kivrim(a,d,T,yol,r,.6,D=DKOL)
        h.kes(i.uz(a,d,T,.84),d-a); P.append(h.ag(ad='yen_%d'%s,mat='keten')); P.append(h.kusak(i.uz(a,d,T,.80),d-a,.10,.055,.04).ag(ad='kivrik_%d'%s,mat='keten2'))
        q=Hacim(np.minimum(d,b)-.5,np.maximum(d,b)+.5,vox*.7); kol(q,i,s,.05,ust=False); q.kon(i.uz(d,b,S,.62),i.uz(d,b,S,1.08),.235,.25,.08); q.kes(i.uz(d,b,S,.66),d-b,.01); q.kes(i.uz(d,b,S,1.07),b-d,.01); P.append(q.ag(ad='bilek_%d'%s,mat='deri2'))
        P.append(el_ag(i,s,vox*.5,ad='el_%d'%s,kivrim=.16,ac=.12,basparmak=.25))
    # pantolon + cizme
    for s in (1,-1):
        a,d,b=i.ka[s],i.dz[s],i.ab[s]; T,S=i.Rt[s],i.Rs[s]; e_=o_['ayak']; lo=np.minimum(np.minimum(a,d),b)-[.62*e_**2,.6*e_,1.15*e_]; hi=np.maximum(np.maximum(a,d),b)+[.62*e_**2,.4,.7*e_]
        h=Hacim(lo,hi,vox); bacak(h,i,s,.07)
        for yol,r in (([(.90,130),(.97,180),(.90,230)],.055),([(.60,120),(.68,180),(.62,235)],.055)): h.kivrim(a,d,T,yol,r,.6,D=D)
        h.kes(i.uz(d,b,S,.45),b-d); P.append(h.ag(ad='pantolon',mat='kaba'))
        z=Hacim(lo,hi,vox); bacak(z,i,s,.09,k=.14); z.kes(i.uz(d,b,S,.22),d-b,.01); z.kon(i.uz(d,b,S,.20),i.uz(d,b,S,.45),.37,.35,.06); z.kes(i.uz(d,b,S,.20),d-b,.02); z.kon(i.uz(d,b,S,.75),b+[0,-.05,0],.25,.26,.1); ayak(z,i,s,.05,True)
        for yol,r in (([(.80,-s*80),(.88,-s*10),(.82,s*60)],.05),([(.84,130),(.90,180),(.84,230)],.05)): z.kivrim(d,b,S,yol,r,.55,D=D)
        z.kes((0,0,0),(0,-1,0)); tb=Hacim(lo,hi,vox*.8); ayak(tb,i,s,.10,True); tb.kes((0,.11*e_,0),(0,1,0)); tb.kes((0,0,0),(0,-1,0)); P+=[z.ag(ad='cizme',mat='deri'),tb.ag(ad='taban',mat='deri2'),z.kusak(i.uz(d,b,S,.28),b-d,.075,.035).ag(ad='serit',mat='deri2')]
    # asimetrik: kemerde cekic (karakterin solu)
    c=A(1.02,bel[1],.10); r=ilk(bg,A(3.,bel[1],.10),A(-1,0,0)); c=r+A(.12,0,0); P.append((silindir(c+[0,.12,0],c+[.10,-1.05,0],.045,.055,32,ad='sap',mat='ahsap'))); P.append(kutu(c+A(-.01,.20,0),(.17,.19,.50),ad='cekic',mat='demir')); hk=torna(c+[0,.0,0],(0,1,0),[(0,.06,1),(0,.095,1),(.07,.095,1),(.07,.06,1)],32,ad='halka',mat='pirinc'); P.append(hk)
    # bas: kel, iri sakal, deri alinlik
    u=o_['bas']; kd=[]; kp,kd,hb=bas(vox*.5/u,sakal=False,sac=False,**YUZ); kp.append(sakal_buyuk(vox*.55/u,kd)); n_=don(0,-9,0)[1]; kp.append(hb.kusak((0,.735,0),n_,.048,.022,.008).ag(ad='alinlik',mat='deri2'))
    kp,kd=oturt(kp,kd,i.Rh,i.F((0,-.06*u,.01)),u); return P+kp,bekleyen(D)+kd,bekleyen(DKOL)
ilk=lambda h,o,d,uz=4.,n=1600:h.yuzey(o,d,uz,n,True)
TARIF.update(keten=kumas('#c9b48c','#6d5650',doku=.04),keten2=kumas('#dbc9a4','#7a6460',doku=.04),kaba=kumas('#4d5566','#262a3a'),onluk=deri('#8a5232',ol=.06,asinma=.6),deri=deri('#4f3a30',ol=.05),deri2=deri('#3b2620',ol=.05,asinma=.3),sac=sac('#a04a22',.28,tel=(.016,.35,.016)),demir=metal(.22,.4,'#c5ccd6',leke=.6,ol=.12),ahsap=ahsap('#a98660','#54362a',olcek=(.05,.6,.05)))
def satirlar(i):
    u=i.o['bas']; F=lambda y:float(i.F((0,(y-.06)*u,0))[1]); return {'tepe':F(1.),'kaş':F(.57),'burun altı':F(.29),'çene':F(0),'omuz':i.om[1][1],'dirsek':i.di[1][1],'kemer':i.P((0,.36,0))[1],'bilek':i.bi[1][1],'diz':i.dz[1][1],'önlük ucu':min(i.dz[1][1],i.dz[-1][1])-.42,'ayak bileği':i.ab[1][1],'zemin':0.}
if __name__=='__main__':
    ad,vox,s_=cikti('demirci.png',.05,1); i=apoz(OLCU); d=satirlar(i); n=i.boyu(); print('baş boyu',round(n,2),{k:round(v,2) for k,v in d.items()}); P,D,DKOL=demirci(i,vox); L=(-.45,.52,.72)
    en=max(p.V[:,0].max() for p in P); OL=1250/d['tepe']; YE=int(en*OL); print('yarı en',en,'px/birim',OL); ks=[p for p in P if not(p.ad.endswith('_1') or p.ad.endswith('_-1'))]; dr=max(np.abs(p.V[:,2]).max() for p in P)*OL
    x1=170+YE; x2=x1+YE+40+int(dr); x3=x2+int(2*dr)+30; x4=x3+int(dr)+40+YE; W,H=x4+YE+90,1480; Y0=H-70; t=Tuval(W,H,1,'#d9d5cd'); yp=lambda y:Y0-y*OL; dz=dict(giris=0,cikis=0)
    t.cizgiler([(A([140,yp(y)],[W-30,yp(y)]),2.2 if k in('tepe','zemin') else 1.1,dz) for k,y in d.items()],'#7fa3b8',.9); u=i.o['bas']
    son=-99
    for k,y in sorted(d.items(),key=lambda q:-q[1]): yy=max(yp(y)-11,son+19); son=yy; t.yazi((14,yy),k,16,'#3f5a68')
    MK={}
    for x,yaw,cx in (('Önden',0,x1),('Yandan',90,x2),('Yandan, kolsuz',90,x3),('Arkadan',180,x4)):
        Pk=ks if 'kolsuz' in x else P; g=A(0,0,-20.)@don(yaw); K=Kam(W,H,g,(0,0,0),olcek=OL,kay=(cx-W/2,Y0-H/2)); Dk=D if 'kolsuz' in x else D+DKOL
        gn=int((dr if yaw==90 else YE)+14); T0=t; t,K=pencere(T0,K,int(cx)-gn,60,2*gn,H-60,s_); B,C,hh=kare(Pk,Dk,K,L,s_); t.boya(B['var']*1.,C); m_=[h for h in hh if h['no']>=0 and Pk[h['no']].mat in('pirinc','demir','onluk')]; t.cizgiler(kenar_isigi(m_,L[:2],3,k=.3),'#e9c9a0',.5,kes=B['var']*1.); ka=[h for h in hh if h['tur']=='kas']; hh=[h for h in hh if h['tur']!='kas']; t.cizgiler(agirlik(ka,3.4,kademe=dict(kas=lambda s:5.2*np.interp(s,[0,.12,.6,1],[.5,1,.8,.15]))),'#6b2c17') if ka else None; t.cizgiler(agirlik(hh,3.4,isik=(-.5,.8),kademe=kalin(.95,kas=lambda s:5.2*np.interp(s,[0,.12,.6,1],[.5,1,.8,.15]),**CIZGI)),'#1f1a20'); yapistir(T0,t,int(cx)-gn,60); t=T0; t.yazi((cx,14),x,28,'#3a3a3a',orta=True); r=np.where(B['var'].any(1))[0]; print(x,'satır',60+r.min()/s_,60+r.max()/s_); MK[x]=B['var']
    t.kaydet(ad); a,b=MK['Önden'],MK['Arkadan']; u_,v_=a,b[:,::-1]; print('ayna IoU',round((u_&v_).sum()/(u_|v_).sum(),4)); denetim(t.son()); kucuk(t.son(),ad.replace('.png','_kucuk.png'),300)
