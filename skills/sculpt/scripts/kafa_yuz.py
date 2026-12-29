"""Insan kafasi: oran, yuz duzlemleri, alti tip ve butun yuz. Anlatim: references/kafa.md, ornek: ornek_kafa.py
Birim: cene z=-1, tepe z=+1, on yuz -Y, X simetrik; 1 birim ~ 11,5 cm.
h,N = yuz_kur("kadin")          butun yuz, sirasi icinde; ayarlar: yuz_kur docstring
h = kafa_kur(**K1 ayarlari)     burunsuz, kulaksiz kafa + boyun + omuz baslangici
duzlemle(h,1,yum=2)             duz yuzeyli etut kafasi (Asaro)

EN: human head: proportions, face planes, six types and the whole face. Guide: references/kafa.md, example: ornek_kafa.py
Units: chin z=-1, crown z=+1, face to -Y; 1 unit ~ 11.5 cm.
h,N = yuz_kur('kadin')   whole face in the right order      h = kafa_kur(...)   head without nose and ears      duzlemle(h,1,yum=2)  flat-plane study head
"""
from burun import *; import openvdb
K1=dict(arka=.865,boyun=1,scm=1,trapez=1,girtlak=1,cene_kose=1,elmacik=1,sakak=1,kas=1,yanak=.6,gidi=0,sarkik=0,yas=0,duzlem=.35,cukur=1,bant=1)          # cukur: yanaktaki sabit cukur, 0 = dolgun yanak; bant: yas acikken boyun bantlarinin orani
def kesit_ag(G,n=140,m=140,uo=2.3,ua=2.2):
    """G satiri: z, yari en, on y, arka y, en genis yerin y'si. Kapali ag (v, ucgen, dortgen)"""
    R=egri(np.asarray(G,float),n); a=np.linspace(0,2*np.pi,m,endpoint=False); c,s=np.cos(a),np.sin(a); f=lambda q,u:np.sign(q)*np.abs(q)**(2/u); V=[]
    for z,w,on,ar,o in R: k=s<0; V.append(np.c_[np.where(k,w*f(c,uo),w*f(c,ua)),np.where(k,o+(o-on)*f(s,uo),o+(ar-o)*f(s,ua)),np.full(m,z)])
    k=len(R); V=np.concatenate(V+[[(0,(R[0,2]+R[0,3])/2,R[0,0])],[(0,(R[-1,2]+R[-1,3])/2,R[-1,0])]]); j=np.arange(m); j2=(j+1)%m; Q=np.concatenate([np.c_[i*m+j,i*m+j2,(i+1)*m+j2,(i+1)*m+j] for i in range(k-1)]); return V,np.concatenate([np.c_[np.full(m,k*m),j2,j],np.c_[np.full(m,k*m+1),(k-1)*m+j,(k-1)*m+j2]]),Q
class Hacim:
    def __init__(s,lo,hi,dx=.018,bant=16): s.lo=np.round(np.asarray(lo)/dx).astype(int); s.n=np.round(np.asarray(hi)/dx).astype(int)-s.lo+1; s.dx=dx; s.bant=bant; ax=[(s.lo[i]+np.arange(s.n[i]))*dx for i in range(3)]; s.p=np.stack(np.meshgrid(*ax,indexing='ij'),-1).reshape(-1,3); s.a=np.c_[np.abs(s.p[:,0]),s.p[:,1:]]
    def ag(s,V,T,Q):
        """kapali agdan isaretli uzaklik"""
        G=openvdb.FloatGrid.createLevelSetFromPolygons(np.asarray(V,np.float32),triangles=np.asarray(T,np.uint32),quads=np.asarray(Q,np.uint32),transform=openvdb.createLinearTransform(voxelSize=s.dx),halfWidth=float(s.bant)); A=np.empty(tuple(s.n),np.float32); G.copyToArray(A,ijk=tuple(int(i) for i in s.lo)); return A.reshape(-1).astype(float)
    def orgu(s,F): G=openvdb.FloatGrid(float(s.dx*4)); G.copyFromArray(np.clip(F.reshape(tuple(s.n)),-s.dx*4,s.dx*4).astype(np.float32)); v,q=G.convertToQuads(isovalue=0); return (v+s.lo)*s.dx,q
def govde_hacmi(A):
    H=Hacim((-1.25,-1.05,-1.80),(1.25,1.10,1.12)); a=H.a; ar=A['arka']; e=ar-.865
    kafatasi=H.ag(*kesit_ag([(-.46,.30,-.30,.42,.12),(-.40,.44,-.50,.555,.12),(-.28,.545,-.70,.70+e*.6,.13),(-.10,.615,-.79,.800+e*.9,.14),(.08,.655,-.815,.850+e,.15),(.26,.675,-.825,ar,.15),(.44,.668,-.800,ar-.012,.15),(.60,.630,-.745,ar-.065,.15),(.74,.560,-.650,ar-.155,.14),(.86,.440,-.490,ar-.29,.13),(.95,.285,-.280,ar-.46,.12),(.985,.16,-.12,ar-.58,.12),(1.0,.02,.07,ar-.72,.12)]))
    yuz=H.ag(*kesit_ag([(-1.0,.13,-.70,-.52,-.50),(-.97,.225,-.755,-.44,-.42),(-.88,.355,-.80,-.27,-.26),(-.76,.462,-.79,-.07,-.09),(-.62,.535,-.785,.10,.00),(-.45,.580,-.80,.16,.03),(-.25,.612,-.80,.22,.05),(0,.63,-.80,.30,.06),(.18,.62,-.80,.30,.06),(.26,.45,-.70,.25,.06)],uo=2.25,ua=3))
    F=smin(kafatasi,yuz,.10)
    k=A['boyun']; boyun=zincir(a,[(0,.40,-1.95),(0,.31,-1.60),(0,.195,-1.22),(0,.150,-.86),(0,.17,-.40)],[.49*k,.465*k,.445*k,.440*k,.42*k],40,olcu=(1.0,1.02,1)); taban=zincir(a,[(0,-.42,-.80),(0,-.20,-.80)],[.185,.22],4,olcu=(1.25,1,1)); F=smin(F,taban,.09); F=smin(F,boyun,.10)          # taban: dil alti
    if A['trapez']: t=A['trapez']; F=smin(F,zincir(a,[(.12,.55,-.24),(.19,.44,-.74),(.38,.42,-1.24),(.80,.38,-1.60),(1.20,.34,-1.84)],[.09*t,.13*t,.17*t,.20*t,.22*t],40),.16); F=smin(F,yumru(a,(0,.27,-2.02),(1.30,.52,.50)),.16)
    if A['scm']: m=A['scm']; F=smin(F,zincir(a,[(.40,.24,-.26),(.375,.13,-.70),(.320,-.02,-1.12),(.180,-.125,-1.48),(.06,-.165,-1.74)],[.110*m,.110*m,.098*m,.072*m,.052*m],40),.12); F=smin(F,zincir(a,[(.31,.33,-.26),(.275,.29,-.70),(.26,.26,-1.15)],[.16,.165,.17],12),.14)          # kulak arkasi: boyun yan dolgusu
    if A['girtlak']: g=A['girtlak']; F=smin(F,zincir(a,[(0,-.185,-1.10),(0,-.215,-1.20),(0,-.16,-1.40),(0,-.10,-1.7)],[.055*g,.075*g,.07*g,.08*g],16,olcu=(1.2,1,1)),.09)
    if A['cene_kose']: c=A['cene_kose']; F=smin(F,yumru(a,(.430,-.12,-.56),(.115*c,.20,.23)),.14)          # cigneme kasi
    if A['elmacik']: el=A['elmacik']; F=smin(F,zincir(a,[(.34,-.58,-.27),(.475,-.43,-.215),(.545,-.20,-.165),(.575,.02,-.135)],[.098*el,.074*el,.036*el,.022*el],30),.17)
    if A['yanak']: ya=A['yanak']; F=smin(F,yumru(a,(.33+.05*ya,-.36-.07*ya,-.47),(.17,.20,.21)),.16)          # elmacik alti dolgunlugu
    if A['gidi']: gd=A['gidi']; F=smin(F,yumru(a,(0,-.36,-.99),(.40,.33,.155*gd)),.20); F=smin(F,yumru(a,(.33,-.26,-.80),(.17*gd,.26,.20)),.22)          # gidi + cene hattini cene kosesine baglayan yag; ikisi ayri durursa yumru yumru cikar
    if A['sarkik']: sk=A['sarkik']; F=smin(F,yumru(a,(.335,-.44,-.83),(.075*sk,.13,.10)),.11)          # yasli: cene hattindan sarkan yanak
    return H,smax_(np.maximum(F,-1.72-a[:,2]),(np.sqrt((a[:,0]/1.0)**2+((a[:,1]-.24)/.66)**2)-1)*.66-np.maximum(a[:,2]+1.30,0)*2,.05)
def kafa_kur(vox=.011,firca=True,**ek):
    A={**K1,**ek}; H,F=govde_hacmi(A); v,q=H.orgu(F); o=nesne("kafa",v,[tuple(int(i) for i in k) for k in q]); bm=bmesh.new(); bm.from_mesh(o.data)
    if bm.calc_volume(signed=True)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces); bm.to_mesh(o.data)
    bm.free(); h=Heykel(o); h.remesh(vox); h.yumusat(w=np.ones(len(h.v)),tur=10); h.bvh=None
    if not firca: return h
    f=lambda K:h.yol([(x,0,z) for x,z in K],(0,-1,0))
    if A['sakak']: h.ciz(h.yol([(2,-.46,.24),(2,-.38,.10)],(1,0,0)),.34,-.026*A['sakak']); h.bvh=None
    h.ciz(f([(.22,.02),(.30,.0),(.37,-.05)]),.25,-.082); h.bvh=None
    kas=f([(.07,.13),(.20,.18),(.36,.195),(.50,.12),(.565,.0)]); h.kil(kas,.10,.040*A['kas'],.2,BAS); h.yumusat(PN=kas,r=.17,tur=45); h.kil(f([(0,.12)]),.13,.022*A['kas'],.1)
    h.kil(f([(.24,-.30),(.40,-.265),(.52,-.17)]),.24,.016*A['elmacik'],.0,BAS); h.ciz(f([(.44,-.56)]),.22,-.022*A['cukur'])
    h.ciz(f([(0,-.56)]),.30,.045); h.bvh=None; h.ciz(f([(0,-.87)]),.17,.035); h.bvh=None
    h.yumusat(w=np.ones(len(h.v)),tur=8); q=np.c_[np.abs(h.v[:,0]),h.v[:,1:]]; h.yumusat(w=(1-ss(np.linalg.norm((q-(.32,-.75,.02))/(.42,.4,.40),axis=1),.6,1)),tur=22); h.yumusat(w=(1-ss(np.linalg.norm((q-(.10,-.80,-.14))/(.13,.2,.20),axis=1),.6,1)),tur=30); h.bvh=None
    if A['duzlem']: duzlemle(h,A['duzlem'],yum=70,sac=.35)
    if A['yas']: yas_cizgi(h,A['yas'],A['bant'])
    return h
# ---- yuz duzlemleri (Asaro): adlari belli yuz noktalarindan duz kenarli kafes; kafa bu kafese dogru cekilir
NOKTA=dict(tepe=(0,.05,1.),on_tepe=(0,-.45,.80),alin=(0,-.76,.46),kas_arasi=(0,-.86,.12),burun_koku=(0,-.80,-.03),burun_alti=(0,-.83,-.43),dudak=(0,-.85,-.60),cene_ustu=(0,-.80,-.77),cene_on=(0,-.84,-.89),cene_alti=(0,-.75,-1.),girtlak=(0,-.36,-.97),arka_tepe=(0,.60,.80),arka=(0,.86,.33),ense=(0,.72,-.18),
 on_tepe_y=(.27,-.44,.78),alin_y=(.27,-.74,.46),sakak_ust=(.49,-.52,.50),kas=(.24,-.84,.16),kas_uc=(.53,-.62,.12),tepe_y=(.46,.05,.84),sakak=(.655,-.12,.38),yan_arka=(.56,.50,.58),kulak_ustu=(.67,.22,.14),arka_y=(.36,.78,.24),ense_y=(.40,.62,-.20),
 goz_ic=(.13,-.77,-.03),goz_ust=(.25,-.74,.065),goz_ust_dis=(.44,-.66,.045),goz_orta=(.33,-.70,-.07),goz_dis=(.53,-.55,-.05),goz_alt=(.32,-.70,-.17),elmacik=(.37,-.66,-.25),elmacik_yan=(.56,-.36,-.17),elmacik_kulak=(.60,.02,-.12),burun_yan=(.16,-.79,-.30),kanat=(.21,-.77,-.46),
 agiz_kose=(.29,-.71,-.63),cene_yan=(.17,-.79,-.89),cene_alt_y=(.17,-.70,-.985),cene_orta=(.37,-.46,-.79),cene_kose=(.48,-.08,-.62),alt_y=(.20,-.32,-.94),kulak_alti=(.52,.12,-.38),yanak=(.50,-.38,-.50))
MRK=np.array((0,-.05,-.05))          # butun noktalar bu merkezden disari bakar
def kafes(h,nokta=None):
    """nokta yerleri kafanin yuzeyine merkezden isinla oturur; ucgenleme kendiliginden (yonlerin disbukey zarfi)"""
    P=np.array(list((nokta or NOKTA).values()),float); P=np.concatenate([P,P[P[:,0]>0]*(-1,1,1)]); Y=P-MRK; Y/=np.linalg.norm(Y,axis=1)[:,None]; t=BVHTree.FromPolygons(h.v.tolist(),[q.vertices[:] for q in h.o.data.polygons]); V=[]
    for y in Y:
        q=t.ray_cast(Vector(MRK+y*2.5),Vector(-y),2.5)[0]; V.append(q[:])
    bm=bmesh.new(); L=[bm.verts.new(y) for y in Y]; bm.verts.index_update(); bmesh.ops.convex_hull(bm,input=L); bm.normal_update(); T=[]
    for f in bm.faces: k=[v.index for v in f.verts]; T.append(k if f.normal.dot(f.calc_center_median())>0 else k[::-1])
    bm.free(); return np.array(V),T
def duzlemle(h,guc=.4,yum=8,nokta=None,boyun=True,sac=1):
    """guc 0-1 (1 = tam duzlemli etut kafasi). yum: kenar yumusakligi. boyun: boyunu disarida birak. sac: kafatasindaki etkinin orani (canli yuzde az)"""
    V,T=kafes(h,nokta); t=BVHTree.FromPolygons(V.tolist(),[tuple(k) for k in T]); r=h.v-MRK; n=np.linalg.norm(r,axis=1); y=r/n[:,None]; w=np.ones(len(n))
    if boyun: w=ss(h.v[:,2]-np.interp(h.v[:,1],[-.9,-.55,-.25,0,.3,.9],[-1.3,-1.2,-1.02,-.74,-.46,-.24]),0,.16)
    d=np.zeros(len(n))
    for i in np.nonzero(w>0)[0]:
        q=t.ray_cast(Vector(MRK),Vector(y[i]),3)
        if q[0] is not None: d[i]=np.clip(q[3]-n[i],-.12,.12)
    d*=w*(1-(1-sac)*np.maximum(ss(h.v[:,2],.30,.62),ss(h.v[:,1],-.25,.25))); a,b=h.e.T
    for _ in range(yum): d=.5*d+.5*(np.bincount(a,d[b],len(d))+np.bincount(b,d[a],len(d)))/h.der
    h.v+=y*(d*guc)[:,None]; h.nor(); h.bvh=None; return V,T
def yas_cizgi(h,g=1.,bant=1.):
    """alin cizgileri, kas arasi, goz kenari ve boyun bantlari; g: guc. burun/goz kurulmadan ONCE"""
    v=h.v; ax,z=np.abs(v[:,0]),v[:,2]; on=ss(-v[:,1],.25,.5); G=lambda t,s:np.exp(-(t/s)**2); d=np.zeros(len(v))
    for k,(z0,en,q) in enumerate([(.335,.40,.8),(.415,.44,1.),(.500,.40,.9),(.580,.30,.5)]):
        zc=z0+.030*np.cos(ax*7.2+k*.5)*ss(ax,.02,.2)-.05*ax*ax+.006*np.sin(v[:,0]*17+k*2.1); m=(1-ss(ax,en*.6,en))*(.75+.25*np.sin(v[:,0]*9+k)); d+=q*m*(-.0085*G(z-zc,.017)+.0055*G(z-zc-.042,.026))
    d-=.010*G(ax-(.050+.05*(z-.12)),.015)*ss(z,.03,.09)*(1-ss(z,.17,.25))
    for eg_ in (-.55,-.10,.35): t=ax-.485; d-=.0065*G(z-(-.01+eg_*t*1.0+.02*eg_),.011)*ss(t,.0,.03)*(1-ss(t,.07,.13))
    h.v+=h.n*(d*on*g)[:,None]
    b=ss(-z,1.04,1.16)*(1-ss(-z,1.45,1.62))*ss(-v[:,1],-.05,.10); h.v+=h.n*(.016*g*bant*b*G(ax-(.105-.03*(z+1.2)),.030))[:,None]; h.nor(); h.bvh=None
def agiza_hazirla(h,tip='sade',**ek):
    """agiz_kur yuzeyi sabit derinlige getirir; yanak o sinirda farkliysa agzin yaninda kanca gibi basamak kalir. Farki sinirda olcup disariya dogru genis eritir. agiz_kur'dan ONCE"""
    A={**A0,**TIPLER_AGIZ[tip],**ek,'cizgi':0}; ta=np.linspace(-np.pi,np.pi,97); ex,ez=.43*.74*np.sin(ta),A['z']+.32*.74*np.cos(ta); t=BVHTree.FromPolygons(h.v.tolist(),[q.vertices[:] for q in h.o.data.polygons]); q=np.array([-t.ray_cast(Vector((x,-2,z)),Vector((0,1,0)))[0][1] for x,z in zip(ex,ez)]); D=alan(ex,ez,A)-q
    for _ in range(6): D=.5*D+.25*(np.r_[D[-2],D[:-1]]+np.r_[D[1:],D[1]])
    v=h.v; x,z=v[:,0]/.43,(v[:,2]-A['z'])/.32; r=np.hypot(x,z); w=(1-ss(r,.85,2.1))*ss(-v[:,2],.36,.50)*(1-ss(v[:,1],-.45,-.05))*(1-ss(-v[:,2],.90,1.02)); h.v[:,1]-=np.interp(np.arctan2(x,z),ta,D)*w; h.nor(); h.bvh=None; return D
def _bulan(P,W,sig,adim):
    n=int(3*sig/adim); g=np.exp(-.5*(np.arange(-n,n+1)*adim/sig)**2); k=lambda M:np.apply_along_axis(lambda r:np.convolve(np.pad(r,n,mode='edge'),g,'valid'),1,np.apply_along_axis(lambda r:np.convolve(np.pad(r,n,mode='edge'),g,'valid'),0,M)); return k(P*W)/np.maximum(k(W),1e-9)
def yanak_erit(h,A,guc=1.,sig=.060,adim=.0125):
    """agiz bolgesinin yanakla bulustugu yerdeki kanca gibi kivrimi siler: yuzun cevresini dolanan yaricap haritasini genis bulanikla yeniden okur, cene hattinin altina inmez. agiz_kur'dan SONRA. Gulen agizda guc'u dusur"""
    v=h.v; ax=np.abs(v[:,0]); yy=v[:,1]+.10; ro=np.hypot(ax,yy); hat=np.interp(v[:,1],[-.80,-.55,-.10,0],[-.97,-.90,-.66,-.60]); nr=(h.n[:,0]*v[:,0]+h.n[:,1]*yy)/np.maximum(ro,1e-6)          # merkez ekseni x=0,y=-.10
    i=np.nonzero((v[:,1]<.02)&(v[:,2]>hat)&(v[:,2]<-.08)&(nr>.1)&(ro>.3))[0]; u=np.arctan2(ax[i],-yy[i])*.62; zz=v[i,2]+1.0; nx,nz=int(1.1/adim)+1,int(.94/adim)+1; k=np.clip(np.rint(u/adim).astype(int),0,nx-1)*nz+np.clip(np.rint(zz/adim).astype(int),0,nz-1)
    W=np.bincount(k,minlength=nx*nz).astype(float); Y=np.bincount(k,ro[i],nx*nz)/np.maximum(W,1); W=(W>0).astype(float).reshape(nx,nz); Y=Y.reshape(nx,nz); B=_bulan(Y,W,sig,adim); B=2*B-_bulan(B,W,sig,adim)          # ikinci bulanik: egriligin icine cokmesini geri alir
    x,z=u/adim,zz/adim; a,b=np.clip(x.astype(int),0,nx-2),np.clip(z.astype(int),0,nz-2); fx,fz=np.clip(x-a,0,1),np.clip(z-b,0,1); R=(B[a,b]*(1-fz)+B[a,b+1]*fz)*(1-fx)+(B[a+1,b]*(1-fz)+B[a+1,b+1]*fz)*fx
    r=np.hypot(ax[i]/.43,(v[i,2]-A['z'])/.34); w=guc*ss(r,.60,.80)*(1-ss(r,1.12,1.60))*ss(ax[i],A['en']*1.12,A['en']*1.12+.09)*ss(-v[i,2],.38,.50)*ss(v[i,2]-hat[i],.05,.17)*ss(nr[i],.10,.25); d=(R-ro[i])*w; h.v[i,0]+=d*v[i,0]/ro[i]; h.v[i,1]+=d*yy[i]/ro[i]; h.nor(); h.bvh=None
# ---- yuz sekli: her sey kurulup boyandiktan SONRA kafa + goz nesnelerini birlikte bukerek baska insan yapar
W0=dict(alin=1,orta=1,alt=1,en=1,elma=1,cene=1,cene_ucu=1,cene_ileri=0,kas_ileri=0,alin_egim=0,goz=1,goz_ara=0,goz_z=0,burun=1,agiz=1)
def _egim_z(z,A):
    """uc parcanin boyunu degistiren tekduze z donusumu; kas (.14) sabit"""
    Z=np.linspace(-2.2,1.3,1401); s=1+(A['alin']-1)*ss(Z,.16,.34)+(A['orta']-1)*ss(Z,-.47,-.36)*(1-ss(Z,.06,.16))+(A['alt']-1)*ss(Z,-1.04,-.94)*(1-ss(Z,-.50,-.39)); Y=np.concatenate([[0],np.cumsum((s[1:]+s[:-1])/2*np.diff(Z))]); Y+=.14-np.interp(.14,Z,Y); return np.interp(z,Z,Y)
def buk(p,A,c):
    p=p.copy(); yan=np.where(p[:,0]<0,-1,1); p[:,0]=np.abs(p[:,0])
    def olcek(p,m,r,k,ic,dis): u=np.linalg.norm((p-m)/r,axis=1); return p+(p-np.asarray(m))*((k-1)*(1-ss(u,ic,dis)))[:,None]
    if A['burun']!=1: p=olcek(p,(0,-.84,-.20),(.30,.32,.36),A['burun'],.45,1.15)
    if A['agiz']!=1: p=olcek(p,(0,-.84,-.61),(.38,.30,.24),A['agiz'],.45,1.15)
    if A['goz']!=1: p=olcek(p,c,(1,1,1),A['goz'],.17,.36)
    if A['goz_ara'] or A['goz_z']: u=1-ss(np.linalg.norm(p-c,axis=1),.17,.40); p[:,0]+=A['goz_ara']*u; p[:,2]+=A['goz_z']*u
    x,y,z=p.T; on=1-ss(y,.12,.50); boy=ss(z,-1.12,-.95); sx=1+(A['en']-1)*boy+(A['elma']-1)*np.exp(-((z+.20)/.24)**2)*on+(A['cene']-1)*np.exp(-((z+.70)/.26)**2)*on*ss(z,-1.10,-.90)+(A['cene_ucu']-1)*np.exp(-((z+.95)/.14)**2)*(1-ss(y,-.55,-.20)); X=x*sx
    Y=y-A['cene_ileri']*np.exp(-((z+.92)/.17)**2)*(1-ss(y,-.62,-.15))-A['kas_ileri']*np.exp(-((z-.15)/.10)**2)*(1-ss(y,-.70,-.35))*(1-ss(x,.42,.62))+A['alin_egim']*ss(z,.18,.80)*(1-ss(y,-.45,.35)); return np.c_[X*yan,Y,_egim_z(z,A)]
def yuz_sekli(N,c,**ek):
    """N: goz_kur'un dondurdugu liste (ya da yalniz [h.o]); c: S['c']"""
    A={**W0,**ek}; c=np.array([abs(c[0]),c[1],c[2]]); bpy.context.view_layer.update(); biten=set()          # guncellenmezse gozlerin yeri bos kalir, deri egilir goz egilmez
    for o in N:
        me=o.data
        if me.name in biten: continue          # iki goz ayni agi paylasir: bir kez egilir, aynasi kendiliginden uyar
        biten.add(me.name); v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); M=np.array(o.matrix_world); v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]; v=buk(v.astype(float),A,c); I=np.linalg.inv(M); me.vertices.foreach_set('co',(v@I[:3,:3].T+I[:3,3]).astype(np.float32).ravel()); me.update()
# tip -> kafa, burun, kulak, agiz, goz, sekil, boya
TIPLER_KAFA=dict(
 erkek=dict(),
 koseli=dict(kafa=dict(boyun=1.06,scm=1.05,trapez=1.12,cene_kose=1.25,kas=1.35,elmacik=1.1,duzlem=.6),burun=('kemerli',{}),agiz=('ince',{}),goz=('kizgin',{}),sekil=dict(cene=1.07,cene_ucu=1.16,cene_ileri=.02,alt=1.05,kas_ileri=.012)),
 kadin=dict(kafa=dict(arka=.85,boyun=.90,scm=.34,trapez=.80,girtlak=.5,cene_kose=.6,kas=.25,elmacik=.8,yanak=1.25,sakak=.6,duzlem=.12),burun=('ince',{}),kulak=('kucuk',{}),agiz=('dolgun',{}),goz=('genis',dict()),sekil=dict(cene=.90,cene_ucu=.82,alt=.93,goz=1.10,burun=.82,agiz=.95,alin_egim=-.02),kas_en=.72),
 yuvarlak=dict(kafa=dict(boyun=1.10,scm=.25,trapez=1.10,girtlak=0,cene_kose=.75,yanak=1.45,gidi=1.0,elmacik=.75,sakak=.4,kas=.6,duzlem=.08),burun=('yuvarlak',{}),goz=('sade',{}),sekil=dict(en=1.05,elma=1.06,cene=1.05,alt=.94,goz=.95)),
 uzun=dict(kafa=dict(boyun=.92,cene_kose=.8,yanak=.85,elmacik=1.05,duzlem=.45),burun=('kartal',{}),agiz=('genis',{}),goz=('ortulu',{}),sekil=dict(en=.94,alin=1.03,orta=1.05,alt=1.10,cene=.95,cene_ucu=.95)),
 yasli=dict(kafa=dict(boyun=.92,scm=1.15,trapez=.9,girtlak=1.15,yanak=.45,elmacik=1.2,sakak=1.7,sarkik=1.0,yas=1.,duzlem=.4),burun=('yasli',{}),kulak=('yasli',{}),agiz=('yasli',{}),goz=('yasli',{}),sekil=dict(alt=.95,cene=1.02),kas_renk=(.20,.18,.165),kas_en=.9))
def sifir_temizle(o,esik=2e-12,tur=8):
    """Cokmus (alani sifir) yuzlerin noktalarini komsu ortalamasina ceker; nokta sayisi ve boya degismez. Donen: ilk bulunan sayi"""
    me=o.data; n=len(me.vertices); e=np.empty(len(me.edges)*2,np.int32); me.edges.foreach_get('vertices',e); e=e.reshape(-1,2); ilk=None
    for k in range(tur):
        al=np.empty(len(me.polygons),np.float32); me.polygons.foreach_get('area',al); kotu=np.flatnonzero(al<esik); ilk=len(kotu) if ilk is None else ilk
        if not len(kotu): break
        m=np.zeros(n,bool)
        for i in kotu: m[list(me.polygons[int(i)].vertices)]=True
        for _ in range(k): m[e[m[e].any(1)].ravel()]=True          # tutmazsa halka halka genisle
        v=np.empty(n*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); E=e[m[e].any(1)]; t=np.zeros((n,3)); c=np.zeros(n)
        for x,y in ((0,1),(1,0)): np.add.at(t,E[:,x],v[E[:,y]]); np.add.at(c,E[:,x],1)
        v[m]=(t[m]/c[m,None]).astype(np.float32); me.vertices.foreach_set('co',v.ravel()); me.update()
    print('PROFIL sifir yuz',ilk,'kalan',len(kotu)); return ilk
def yuz_kur(tip='erkek',kafa={},burun=None,kulak=None,agiz=None,goz=None,sekil={},iris=None,erit=None,**boya):
    """Bastan sona bir insan yuzu; kendi kafasini kurar, once temiz() cagir. Donen: h (Heykel), N (kafa + goz nesneleri).
    burun/kulak/agiz/goz: "tip" | ("tip",{ayar}) | {ayar} (yalniz dict verilirse tipin kendi parcasina eklenir). kafa: K1 ayarlari, sekil: W0 ayarlari, boya: ten_boya ayarlari (ten, kas, kas_en ...)"""
    T=TIPLER_KAFA[tip]
    def al(k,y): t,a=T.get(k,('sade',{})); return (t,{**a,**y}) if isinstance(y,dict) else (y,{}) if isinstance(y,str) else tuple(y) if y else (t,a)
    b,k,a,g=al('burun',burun),al('kulak',kulak),al('agiz',agiz),al('goz',goz); by={'kas_en':T.get('kas_en',1),**({'kas':T['kas_renk']} if 'kas_renk' in T else {}),**boya}
    h=kafa_kur(**{**T.get('kafa',{}),**kafa}); agiza_hazirla(h,a[0],**a[1]); B=burun_kur(h,b[0],**b[1]); K=kulak_kur(h,k[0],**k[1]); A=agiz_kur(h,a[0],**a[1]); yanak_erit(h,A,T.get('erit',1) if erit is None else erit)
    S,N=goz_kur(h,g[0],iris=iris,boyali=False,**g[1]); ten_boya(h,S,S['c'],**by); dudak_boya(h,A); burun_boya(h,B); kulak_boya(h,K); kirik(h.o)
    yuz_sekli(N,S['c'],**{**T.get('sekil',{}),**sekil}); sifir_temizle(h.o); h.oku(); h.nor(); puruzsuz(h.o); return h,N
C0=(0,0,-.36); GRI_ACI=[('on',ON,C0,.70),('34',UCCEYREK,C0,.70),('yan',YAN,C0,.70),('arka',(0,1,.05),C0,.70),('arka34',(.7,.7,.15),C0,.70),('ust',(0,-.02,1),(0,.1,0),.72),('alt34',(.6,-.7,-.45),C0,.70),('34alcak',(.75,-.65,0),C0,.70)]
C1=(0,0,-.16); RENK_ACI=[('on',ON,C1,.52),('34',UCCEYREK,C1,.52),('yan',YAN,C1,.52),('alt34',(.6,-.7,-.45),C1,.52)]
