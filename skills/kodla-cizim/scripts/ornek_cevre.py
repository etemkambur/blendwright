"""Ön, orta, arka planlı çevre taslağı. python ornek_cevre.py cikti.png ss   (ss=1 16 sn, 2 60 sn)"""
import sys; from malzeme import *; from scipy.spatial import ConvexHull
def yol_x(z): return -1.2+2.6*np.sin((z-2)/9.5)*np.clip(z/26,.25,1)+np.clip((z-14)/20,0,1)*5.2
def yuk(x,z):
    """Arazi: göz hizası altında, yanlarda ve arkada yükselen sırt. Yol hafif oyuk."""
    d=x-yol_x(z); n=np.sin(x*.31+z*.17)*.25+np.sin(x*.13-z*.23+1)*.4+np.sin(x*.9+z*.7)*.06; h=n*ss(1.2,6,np.abs(d))+.05*np.abs(d).clip(0,14)*ss(2,12,np.abs(d))+2.6*ss(20,40,z); return h-.12*(1-ss(.7,1.7,np.abs(d)))
def arazi():
    zz=np.concatenate([np.linspace(1.2,14,150),np.linspace(14.2,60,150)]); u=np.linspace(-1,1,260); X=u[None]*(4+zz[:,None]*1.1); Z=np.repeat(zz[:,None],260,1); Y=yuk(X,Z); V=np.stack([X,Y,Z],-1).reshape(-1,3); e=.05; N=np.stack([-(yuk(X+e,Z)-yuk(X-e,Z))/2/e,np.ones_like(X),-(yuk(X,Z+e)-yuk(X,Z-e))/2/e],-1).reshape(-1,3)
    i,j=np.meshgrid(np.arange(299),np.arange(259),indexing='ij'); a=(i*260+j).ravel(); return Parca(V,np.concatenate([np.c_[a,a+1,a+260],np.c_[a+1,a+261,a+260]]),N,ad='arazi')
def kaya(r,c,b):
    """Bozuk kutu: rastgele noktaların dış bükey örtüsü, düz yüzlü."""
    p=r.uniform(-1,1,(14,3)); p=p/np.abs(p).max(1)[:,None]**.7*np.array(b); h=ConvexHull(p); T=p[h.simplices]; n=h.equations[:,:3]; return Parca(T.reshape(-1,3)+c,np.arange(len(T)*3).reshape(-1,3),np.repeat(n,3,0),ad='kaya')
def cam(tohum,boy=8.,vox=.13):
    r=np.random.default_rng(tohum); h=Hacim((-2.6,-.3,-2.6),(2.6,boy+.6,2.6),vox)
    for k in range(9):
        t=k/8; y=1.3+t*(boy-1.7); R=(1-t)**.85*1.95+.18
        for w in np.linspace(0,2*np.pi,8,endpoint=False)+k*.5: L=R*r.uniform(.72,1.12); h.kon((0,y+.55,0),(L*np.cos(w),y-.30*L-.05,L*np.sin(w)),.30*(1-t*.6),.13,.10)
    h.kon((0,1,0),(0,boy,0),.25,.05,.1); h.D+=((g3(np.stack(np.meshgrid(*[np.arange(n)*vox for n in h.n],indexing='ij'),-1).reshape(-1,3),.32,tohum,2)-.5)*.22).reshape(h.D.shape).astype(np.float32); return [h.ag(ad='cam'),tup([(0,-.5,0),(.05,.8,0),(0,1.8,0)],[.24,.17,.14],12,ad='govde')]
def kule():
    P=[]; P.append(torna((0,-1.5,0),(0,1,0),[(0,2.75),(1.7,2.45,1),(1.85,2.30,1),(7.4,1.95,1),(7.4,0)],80,ad='tas')); P.append(torna((0,5.75,0),(0,1,0),[(0,1.9,1),(.0,2.5,1),(.22,2.55,1),(.22,2.35,1),(1.55,2.35,1),(1.55,2.5,1),(1.72,2.5,1),(1.72,0)],12,ad='tahta')); P.append(torna((0,7.35,0),(0,1,0),[(0,0),(0,2.95,1),(.12,2.95,1),(1.6,1.55),(3.6,.10),(3.75,0)],12,ad='cati'))
    for w in range(12): a=2*np.pi*w/12; P.append(silindir((2.0*np.cos(a),4.9,2.0*np.sin(a)),(2.42*np.cos(a),5.8,2.42*np.sin(a)),.10,.10,10,ad='tahta'))
    for w in (-1.95,-1.35,-.75): P.append(kutu((2.33*np.cos(w),6.65,2.33*np.sin(w)),(.42,.62,.3),don(-90-np.degrees(w)),ad='karanlik'))
    a=-1.72; P.append(kutu((2.30*np.cos(a),1.15,2.30*np.sin(a)),(1.0,2.0,.35),don(-90-np.degrees(a)),ad='kapi')); P.append(kutu((2.32*np.cos(a),2.25,2.32*np.sin(a)),(1.35,.26,.5),don(-90-np.degrees(a)),ad='tas2')); 
    for a,y in ((-1.2,3.6),(-2.05,4.3)): P.append(kutu((2.06*np.cos(a),y,2.06*np.sin(a)),(.28,.8,.3),don(-90-np.degrees(a)),ad='pencere'))
    P.append(silindir((0,11.,0),(0,12.6,0),.05,.03,8,ad='tahta')); b=egri([(0,12.5,1),(.7,12.42),(1.5,12.5,1),(1.15,12.2,1),(1.5,11.9,1),(.7,11.85),(0,11.9,1)],True,.06); P.append(levha(b,.03,ad='bayrak')); return P
def yurur():
    from karakter import karakter,Iskelet
    i=Iskelet(leg=(4,4,0),gogus=(-5,-6,0),bas=(0,4,0),bacak={1:((.03,-1,-.42),(.02,-1,.16),(.1,0,-1)),-1:((-.03,-1,.22),(-.02,-1,.52),(-.1,0,-1))},kol={1:((.16,-1,.30),(.05,-1,-.10),(.2,0,-1)),-1:((-.16,-1,-.25),(-.05,-1,-.75),(-.2,0,-1))}).taban(); return karakter(i,.06,kvox=.03,kivrimlar=False)[0]
def C_(*d): return lambda c:rampa(c.isik*(.62+.38*c.ao),d)
if __name__=='__main__':
    ad,s_=cikti('f_cevre.png',1); W,H=1600,900; K=Kam(W,H,(0,1.65,0),(0,1.65,10),fov=62,kay=(0,.10*H)); r=np.random.default_rng(8); L3=np.array([-.80,.62,-.42]); Le=ekranL(K,L3)
    koy=lambda P,x,z,k=1.,yaw=0,dy=0:[p.tasi(don(yaw),(x,yuk(np.array(x),np.array(z))+dy,z),k) for p in P]
    P=[arazi()]; KU=koy(kule(),7.8,32,.93,0,0); P+=KU; cs=[cam(q) for q in (1,2,3)]
    AG=[(-7.5,17,1.05),(-10.5,22,1.2),(-6.3,25,.9),(-13,29,1.3),(-9,33,1.1),(-15,38,1.2),(14.5,27,1.15),(17.5,33,1.3),(13.4,37,1.),(20,41,1.2),(11.8,42,.9),(-3.5,40,.9),(-1,44,1.),(3,46,.85),(-19,33,1.2),(24,37,1.2)]
    for n,(x,z,k) in enumerate(AG): P+=koy(cs[n%3],x,z,k*r.uniform(.9,1.1),r.uniform(0,360),-.1)
    for x,z,b in ((1.9,5.6,(.62,.42,.5)),(2.8,6.3,(.38,.26,.34)),(-3.1,8.6,(.8,.55,.6)),(4.4,12,(.9,.7,.8)),(10.6,26.5,(1.1,.8,.9)),(3.4,23,(.7,.4,.6)),(-5,13,(.5,.35,.5))): P.append(kaya(r,(x,float(yuk(np.array(x),np.array(z)))+b[1]*.35,z),b))
    zf=10.5; FG=koy(yurur(),float(yol_x(np.array(zf)))+.1,zf,1.8/7.5,180,.1); P+=FG
    B=sahne(P,K,s_); g=golge(B,L3,3000,pay=.06,yum=1.); az=ao(B,.7,32); D=B['z']
    # kadraj dışındaki ağacın gölgesi: ön planı karartır, gözü ortaya iter
    q=gurultu(H*s_,W*s_,120*s_,21,3,(2.2,1)); on=ss(7.6,5.6,np.where(np.isfinite(D),D,99)+(q-.5)*3.2); g=g*(1-on*.95)
    c_cim=C_((0,'#2f3f33'),(.38,'#3f5038'),(.62,'#8f9a4a'),(1,'#b9b45e'))
    def yer(c):
        x,z=c.W[:,0],c.W[:,2]; d=np.abs(x-yol_x(z)); n=g3(c.W,.5,3,3); n2=g3(c.W,3.,4,2); m=1-ss(.75,1.15,d+(n-.5)*.9); A=c_cim(c)*(.82+.36*n2)[:,None]*(.9+.2*n)[:,None]; Y=rampa(c.isik*(.6+.4*c.ao),[(0,'#4a4152'),(.38,'#5f5563'),(.62,'#b99a74'),(1,'#e2c79a')])*(.88+.24*n)[:,None]; return mix(A,Y,m[:,None])
    def tas(c):
        q=c.p; o=q.V.mean(0); a=np.arctan2(c.W[:,2]-o[2],c.W[:,0]-o[0])*2.3; y=c.W[:,1]; s=np.floor(y/.42); bx=a/.75+.5*(s%2)+.13*np.sin(s*7); f=np.minimum(np.abs((y/.42)%1-.5),np.abs(bx%1-.5)*1.7); k=np.sin(np.floor(bx)*12.9+s*78.2)*43758.5%1; C=rampa(c.isik*(.6+.4*c.ao),[(0,'#2a2a3c'),(.38,'#3c3b52'),(.62,'#776a60'),(1,'#a08e78')])*(.84+.30*k)[:,None]; return C*(1-.38*ss(.40,.47,f))[:,None]
    T=dict(arazi=yer,tas=tas,tas2=C_((0,'#34344a'),(.38,'#48465a'),(.62,'#8a7d70'),(1,'#b5a48c')),tahta=C_((0,'#241a22'),(.38,'#382728'),(.62,'#684830'),(1,'#8d6844')),cati=lambda c:C_((0,'#2a1d2e'),(.38,'#452833'),(.62,'#96402f'),(1,'#c0603c'))(c)*(.86+.28*g3(c.W,(.35,.2,.35),2,2))[:,None]*(1-.22*ss(.38,.48,np.abs((c.W[:,1]/.45)%1-.5)))[:,None],karanlik=lambda c:np.ones((len(c.N),3))*rk('#1c1720'),pencere=lambda c:np.ones((len(c.N),3))*rk('#e9a94e'),kapi=C_((0,'#231a20'),(.38,'#38262a'),(.62,'#6b452f'),(1,'#8a5f3e')),bayrak=C_((0,'#6a2430'),(.38,'#8a2c35'),(.62,'#c8432f'),(1,'#e0603c')),cam=lambda c:C_((0,'#1b2b30'),(.38,'#27403a'),(.62,'#5c7a45'),(1,'#93a552'))(c)*(.8+.4*g3(c.W,.35,5,2))[:,None],govde=C_((0,'#241c22'),(.38,'#3a2b2c'),(.62,'#6d4f3a'),(1,'#8c6a4c')),kaya=lambda c:rampa(np.clip(c.isik*(.6+.4*c.ao)-.16*(c.isik>.5)*ss(.75,.2,c.N[:,1]),0,1),[(0,'#343446'),(.38,'#53516a'),(.55,'#8a8078'),(.72,'#b3a690'),(1,'#e2d4b6')])*(.80+.4*g3(c.W,.22,31,3))[:,None]*(1-.35*ss(.80,.84,g3(c.W,(.5,.09,.5),33,2)))[:,None])
    import karakter; T.update(karakter.TARIF); C=boya_sahne(B,Le,T,g,az)
    # hava: uzaklık arttıkça siyah taban yükselir
    yy,xx=np.mgrid[0:H*s_,0:W*s_]/s_; uf=K.ufuk(); gok=rampa(np.clip(yy/uf,0,1),[(0,'#5d8fc4'),(.45,'#9dbbd6'),(.80,'#e3d9c4'),(1,'#f3e2bf')]); par=np.exp(-((xx-W*.60)**2/(2*(W*.22)**2)+(yy-uf*.85)**2/(2*(H*.22)**2))); gok=mix(gok,rk('#fff0cf'),par*.75)
    a=.72*(1-np.exp(-np.clip(np.where(np.isfinite(D),D,0)-13,0,None)/34)); sis=mix(rk('#aebfd4'),rk('#ead9bd'),par*.8); C=mix(C,sis,a)
    # uzak dağlar: 2B sırtlar
    t=Tuval(W,H,s_,'#000'); t.a[:]=gok; bl=gurultu(H*s_,W*s_,170*s_,4,4,(3,1)); t.boya(ss(.56,.80,bl)*ss(uf*.95,uf*.2,yy),'#f6eddc',.75); t.boya(ss(.62,.85,np.roll(bl,-10*s_,0))*ss(uf*.95,uf*.2,yy),'#94a5bd',.35)
    for k,(taban,gen,renk,sr) in enumerate(((.50,.30,'#a9b9d0',3),(.40,.22,'#8ea2bd',5),(.27,.16,'#75899f',9))):
        x=np.linspace(0,W,500); q=np.random.default_rng(sr); h_=sum(np.abs(np.sin(x/W*np.pi*f+q.random()*6))**1.3*g_ for f,g_ in ((1.6,.55),(3.7,.28),(8.3,.11),(19,.04))); y=uf-H*(taban*.35+gen*h_)+(40 if k==2 else 0); y+=np.interp(np.abs(x-W*.60),[0,W*.3],[H*.10,0]); m=t.maske(np.r_[np.c_[x,y],[[W,H],[0,H]]]); 
        rg=np.repeat(rk(renk)[None,None],1,0); gn=gurultu(H*s_,W*s_,60*s_,sr,4,(1,1.6)); C_d=mix(rk(renk),rk('#e2d5c4'),ss(.52,.62,gn)*.38*(1-k*.2)); C_d=mix(C_d,rk('#d9d3c6'),ss(-60,80,yy-uf+60)*.7); t.boya(m,C_d.astype(np.float32))
    m=ndi.gaussian_filter(B['var']*1.,.6*s_); t.boya(m,C)
    im=t.a.copy(); r1=ressam(im,((30*s_,.6),(15*s_,.6),(7*s_,.6)),oynama=.035,esik=.012,kil=.65); ağ=sec(B,'cam')*1.; yp=np.random.default_rng(1).uniform(-1.2,.5,im.shape[:2]); r2=ressam(im,((13*s_,.75),(7*s_,.8)),yon=yp,oynama=.10,esik=-1,uzun=1.9,maske=ndi.maximum_filter(ağ,5*s_)); ma=ndi.gaussian_filter(ndi.maximum_filter(ağ,3*s_),1.5*s_)[...,None]; ince=ndi.gaussian_filter(sec(B,lambda p:p.ad not in('arazi','cam','kaya'))*1.,1.2*s_)[...,None]
    son=r1*(1-ma)+r2*ma; son=son*(1-.72*ince)+im*.72*ince; t.a=son.astype(np.float32)
    # çimen: gölge sınırı, yol kenarı, kaya dibi (eşit serpme yok)
    ar=sec(B,'arazi'); x_,z_=B['W'][...,0],B['W'][...,2]; dy=np.abs(np.abs(x_-yol_x(z_))-1.0); gs=ndi.gaussian_gradient_magnitude(g,3*s_); kd=ndi.maximum_filter((~ar&B['var']).astype(np.uint8),int(14*s_)); og=.06+ss(.004,.03,gs)+1.2*(dy<.35)+.8*kd; og=og*ar*(np.abs(x_-yol_x(z_))>.8)*(D<24); pr=(og/np.maximum(D,2)**.6); pr=pr/pr.sum(); id_=np.random.default_rng(5).choice(pr.size,3600,p=pr.ravel()); iy,ix=np.unravel_index(id_,pr.shape); sr=np.argsort(-D[iy,ix]); rr=np.random.default_rng(6); G=[[],[],[]]
    for k in sr:
        y0,x0=iy[k]/s_,ix[k]/s_; b=W*.62*rr.uniform(.12,.30)/D[iy[k],ix[k]]*1.5; e=rr.normal(0,.35)*b; c=0 if g[iy[k],ix[k]]<.5 else rr.integers(1,3); G[c].append((np.array([[x0,y0+1],[x0+e*.35,y0-b*.6],[x0+e,y0-b]]),max(1.,b*.10),dict(giris=.0,cikis=.9)))
    adl={p.ad for p in FG}; fm=1-ndi.gaussian_filter(sec(B,lambda p:p.ad in adl)*1.,.6*s_)   # arkadaki ot figürün önüne geçmesin
    for q,c in zip(G,('#33463a','#98a04a','#c4c069')): t.cizgiler(q,c,.7,kes=fm)
    # ön çerçeve: koyu dal ve yaprak, konuyu kapatmaz
    M=t.bos(); rr=np.random.default_rng(12)
    def dal(p,w):
        p=egri(p,adim=4); t.vurus_m(M,p,np.linspace(w,2,len(p)),giris=0,cikis=0)
        for q in range(24,len(p),4):   # yaprak kümeleri: dal boyunca dolgun, uçta seyrek
            yg=9*(1-.45*q/len(p))
            for _ in range(int(yg)): a_=rr.uniform(.2,2.9); b=rr.uniform(16,32); u=p[q]+rr.normal(0,1,2)*[20,15]+[0,8]; v=np.array([np.cos(a_),np.sin(a_)*.8+.25]); t.vurus_m(M,np.array([u,u+v*b*.5+[1,-1],u+v*b]),lambda s,b=b:b*.46*np.sin(np.pi*np.clip(s*1.02,0,1))**.8,giris=0,cikis=0)
    t.vurus_m(M,egri([(40,960),(66,700),(48,420),(80,180),(60,-40)],adim=5),(lambda s:122-46*s+5*np.sin(s*23)+3*np.sin(s*61)),giris=0,cikis=0)
    for p,w in (([(70,250),(190,150),(330,110),(470,120)],20),([(70,120),(220,50),(400,20),(620,30)],18),([(60,360),(150,300),(240,290)],12),([(1620,-20),(1500,40),(1400,50)],12)): dal(p,w)
    for x0 in np.r_[rr.uniform(-20,420,46),rr.uniform(1330,1640,30)]: b=rr.uniform(50,130)*(1-.4*min(abs(x0-0),abs(x0-W))/400); e=rr.normal(0,.35)*b; t.vurus_m(M,np.array([[x0,H+10],[x0+e*.3,H-b*.55],[x0+e,H-b]]),lambda s:13*(1-s)**.7,giris=0,cikis=0)
    kb=gurultu(H*s_,W*s_,16*s_,9,3,(1,5)); t.boya(M,'#1d2128',.97); t.boya(M*ss(.55,.8,kb)*(xx<135),'#3d3d42',.7); ışık=ndi.gaussian_filter(M,2*s_); t.boya(M*np.clip(np.roll(ışık,(3*s_,3*s_),(0,1))*-1+ışık,0,1)*2,'#5d6a4a',.7)
    t.kaydet(ad); im=t.son(); denetim(im); kucuk(im,ad.replace('.png','_kucuk.png'))
    for n,mm in (('ön',M>.5),('orta',B['var']&(D<34)&(M<.5)),('arka',~B['var']&(M<.5))): print(n,'L ortanca',np.median(degerL(t.a[mm])).round())
