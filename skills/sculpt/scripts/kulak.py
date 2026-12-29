"""Kulak araclari. Tipler: TIPLER_KULAK; ayar anlamlari: references/kulak.md. Kafa birimi goz_cevresi ile ayni: cene z=-1, tepe z=+1, on yuz -Y (1 birim ~ 11,5 cm).

h = kafa_kulaksiz()              taslak kulagi olmayan kafa
A = kulak_kur(h, tip, **ek)      iki kulagi kurar ve kafayla birlestirir. agiz_kur ve goz_kur'dan ONCE cagir
kulak_boya(h, A)                 goz_kur'dan SONRA
Yerel eksen: u arkaya, v yukari, w kafadan disari.

EN: ears; settings: references/kulak.md. Same head units as goz_cevresi.
h = kafa_kulaksiz()   draft head without ears     A = kulak_kur(h, tip='sade', ...)   call BEFORE agiz_kur and goz_kur     kulak_boya(h, A)   AFTER goz_kur
"""
import sys,os,inspect; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from agiz import *; from hacim import *; import goz_cevresi as _gm; from mathutils.bvhtree import BVHTree
K0=dict(yer_y=.045,yer_z=-.135,boy=1,en=1,don=25,egim=11,gom=.024,yaslan=.55,     # yer: on kokun y'si ve kulak ortasinin z'si; don: arkasi kafadan ne kadar acilir; egim: ust taraf arkaya
        kalin=.032,ice=.008,kepce=.082,y_sirt=.034,oluk=.018,ucgen=.026,kivrim=.0235,kivrim_w=.014,tragus=1,lob=0,lob_yapisik=0,sivri=0,delik=1)
DIS=[(.040,.06),(.056,.145),(.092,.224),(.156,.273),(.228,.262),(.288,.205),(.314,.120),(.310,.020),(.284,-.075),(.240,-.158),(.188,-.218),(.130,-.262),(.078,-.268),(.044,-.240),(.028,-.185),(.020,-.10),(.026,-.02)]
KIV=[(.140,.020),(.090,.026),(.052,.060),(.052,.135),(.088,.212),(.152,.250),(.220,.236),(.270,.185),(.292,.112),(.288,.020),(.264,-.068),(.222,-.145),(.176,-.196)]     # dis kenar kivrimi: kepcenin icinden dogar, tepeden doner, memeye iner
SIRT=[(.118,-.158),(.158,-.140),(.196,-.082),(.212,-.010),(.206,.055),(.186,.105)]; UST=[(.186,.105),(.176,.150),(.158,.192)]; ALT=[(.186,.105),(.150,.112),(.108,.098),(.074,.082)]
KANAL=np.array([(.080,-.058,-.040),(.073,-.058,-.092),(.044,-.055,-.126),(-.010,-.052,-.146)])          # delik iceri ve ONE gider, agzi tragusun arkasina saklanir
def kafa_kulaksiz(vox=.011):
    """kafa() ile ayni, taslak kulak ve onun icin acilmis oyuk yok"""
    s=inspect.getsource(_gm.kafa); kl=',koordinat(kure("kulak"'; i=s.index(kl); j=s.index('\n',i); assert s[j-1]==']'; s=s[:i]+s[j-1:]
    oy='h.ciz(h.yol([(2,.11,-.08),(2,.13,-.14)],(1,0,0)),.085,-.045);'; assert oy in s; s=s.replace(oy+' ',''); g=dict(vars(_gm)); exec(s,g); return g['kafa'](vox)
def _seg(q,K,n=40,r=None):
    """2B egriye uzaklik ve egri boyunca oran"""
    Q=egri(np.asarray(K,float),n); d=np.full(len(q),9.); T=np.zeros(len(q)); m=len(Q)-1
    for i,(a,b) in enumerate(zip(Q[:-1],Q[1:])):
        e=b-a; t=np.clip(((q-a)@e)/max(e@e,1e-12),0,1); D=np.linalg.norm(q-a-t[:,None]*e,axis=1); k=D<d; d[k]=D[k]; T[k]=(i+t[k])/m
    return d,T
def _cokgen(q,K,n=90):
    P=egri(np.array(list(K)+[K[0]],float),n); d,_=_seg_ham(q,P); ic=np.zeros(len(q),bool)
    for a,b in zip(P[:-1],P[1:]):
        k=(a[1]>q[:,1])!=(b[1]>q[:,1]); 
        if k.any(): ic[k]^=q[k,0]<(b[0]-a[0])*(q[k,1]-a[1])/(b[1]-a[1])+a[0]
    return np.where(ic,-d,d)
def _seg_ham(q,Q):
    d=np.full(len(q),9.)
    for a,b in zip(Q[:-1],Q[1:]): e=b-a; t=np.clip(((q-a)@e)/max(e@e,1e-12),0,1); d=np.minimum(d,np.linalg.norm(q-a-t[:,None]*e,axis=1))
    return d,None
def yan_alani(h):
    """kulaksiz kafanin yan cikintisi X(y,z), duzlestirilmis"""
    T=BVHTree.FromPolygons([tuple(v) for v in h.v],[tuple(p.vertices) for p in h.o.data.polygons]); Y=np.linspace(-.35,.65,81); Z=np.linspace(-.72,.45,95); H=np.array([[(T.ray_cast(Vector((3,y,z)),Vector((-1,0,0)))[0] or Vector((.3,0,0))).x for z in Z] for y in Y])
    k=np.exp(-.5*(np.arange(-5,6)/1.6)**2); k/=k.sum(); f=lambda A:np.apply_along_axis(lambda a:np.convolve(np.pad(a,5,'edge'),k,'valid'),0,A); H=f(f(H).T).T
    def al(y,z):
        u=np.clip((y-Y[0])/(Y[1]-Y[0]),0,len(Y)-1.001); w=np.clip((z-Z[0])/(Z[1]-Z[0]),0,len(Z)-1.001); i,j=u.astype(int),w.astype(int); a,b=u-i,w-j; return (H[i,j]*(1-a)+H[i+1,j]*a)*(1-b)+(H[i,j+1]*(1-a)+H[i+1,j+1]*a)*b
    return al
def _egriler(A):
    def w(K):
        K=np.array(K,float); u,v=K.T; s=ss(v,.06,.27); K=K+A['sivri']*np.c_[.10*s,.24*s*np.exp(-((u-.19)/.085)**2)]; a=ss(-v,.13,.27); K[:,1]-=A['lob']*a
        o=ss(-v,.17,.25)*(1-ss(u,.03,.11)); K[:,0]-=A['lob_yapisik']*.05*o; return K*[A['en'],1]
    return {k:w(v) for k,v in dict(dis=DIS,kiv=KIV,sirt=SIRT,ust=UST,alt=ALT).items()}
def _yerel(p,A,X):
    O=np.array([float(X(np.array([A['yer_y']]),np.array([A['yer_z']]))[0])-A['gom'],A['yer_y'],A['yer_z']]); q=p-O; a,b=np.radians(A['don']),np.radians(A['egim']); y=q[:,1]*np.cos(b)-q[:,2]*np.sin(b); z=q[:,1]*np.sin(b)+q[:,2]*np.cos(b); x=q[:,0]
    # yan gorunumde ust arkaya yatar (egim), sonra on kok ekseninde disari acilir (don)
    if 'kok' not in A: v=np.linspace(-.5,.5,41); A['kok']=(v,X(A['yer_y']+.03+v*np.sin(b),A['yer_z']+v*np.cos(b))-X(np.array([A['yer_y']+.03]),np.array([A['yer_z']]))[0]); k=np.abs(v)<.34; A['kok']=(v,np.polyval(np.polyfit(v[k],A['kok'][1][k],2),np.clip(v,-.34,.34)))          # yumusak egri: kafanin ufak dalgasi kulak kenarina gecmez
    x=x-np.interp(z,*A['kok'])*(1-(1-A['yaslan'])*ss(y,.06,.32))          # on kenar kafaya her yukseklikte ayni derinlikte gomulur: meme yanaga oturur
    return np.c_[y*np.cos(a)+x*np.sin(a),z,x*np.cos(a)-y*np.sin(a)]/A['boy']
def _boyuna(Q,m,k): return np.c_[Q[:,0],m+(Q[:,1]-m)*k,Q[:,2]]          # k<1: hacmi dikeyde uzatir (yuvarlak -> oval)
def tek_parca(v,q):
    """yalniz en buyuk parca kalir; alanin kenarinda kopan kirintilar atilir"""
    e=np.arange(len(v))
    while True:
        m=e[q].min(1); y=e.copy(); np.minimum.at(y,q.ravel(),np.repeat(m,4)); y=y[y]
        if (y==e).all(): break
        e=y
    k=e==np.bincount(e).argmax(); n=np.cumsum(k)-1; return v[k],n[q[k[q[:,0]]]]
def _harita(A,E,e=.0016):
    """dis yuz S, arka yuz B ve kenar uzakligi; (u,v) izgarasinda bir kez hesaplanir"""
    U=np.arange(-.12,.56,e); V=np.arange(-.62,.62,e); g=np.stack(np.meshgrid(U,V,indexing='ij'),-1); uv=g.reshape(-1,2); u=uv[:,0]/A['en']; v=uv[:,1]; d1,t1=_seg(uv,E['sirt']); d2,_=_seg(uv,E['ust']); d3,_=_seg(uv,E['alt']); dk,_=_seg(uv,E['kiv'])
    r=np.sqrt(((u-.126-.10*np.maximum(v+.03,0))/.074)**2+((v+.030)/.108)**2); cuk=1-ss(r,.42,1.14); ard=1-ss(r,.10,1.65)          # kepce cukuru; arkadaki karsiligi daha genis ve yumusak
    kr=lambda d,w:np.exp(-(d/w)**2); a,b,c=kr(d1,.036)*(.45+.55*ss(t1,0,.35)),kr(d2,.034)*.70,kr(d3,.027)*.80; sirt=(a**4+b**4+c**4)**.25          # Y kabartisi: kollar yumusakca birlesir
    uc=np.exp(-((u-.128)/.038)**2-((v-.150)/.038)**2); kan=np.exp(-(np.maximum(dk-.032,0)/.022)**2)*ss(u,.12,.24)*(1-ss(-v,.10,.19))
    S=.004-A['kepce']*cuk+A['y_sirt']*sirt-A['ucgen']*uc-A['oluk']*kan+.014*ss(-v,.17,.23); B=.004-A['kalin']-.85*A['kepce']*ard; sh=g.shape[:2]; S=S.reshape(sh); B=B.reshape(sh); D=(_cokgen(uv,E['dis'])+A['ice']).reshape(sh)
    eg=lambda M:np.sqrt(1+np.gradient(M,e,axis=0)**2+np.gradient(M,e,axis=1)**2); M=np.stack([S,B,D,eg(S),eg(B),((r-1.02)*.080).reshape(sh),dk.reshape(sh)],-1)
    def al(q): x=np.clip((q[:,0]-U[0])/e,0,len(U)-1.001); y=np.clip((q[:,1]-V[0])/e,0,len(V)-1.001); i,j=x.astype(int),y.astype(int); a,b=(x-i)[:,None],(y-j)[:,None]; return ((M[i,j]*(1-a)+M[i+1,j]*a)*(1-b)+(M[i,j+1]*(1-a)+M[i+1,j+1]*a)*b).T
    return al
def alan_kulak(p,A,X,E,ayri=False):
    """kulagin isaretli uzaklik alani (kafayla kaynasmis). ayri=True: (kaynasmis, yalniz kulak)"""
    y,z=p[:,1],p[:,2]; hy=(X(y+.01,z)-X(y-.01,z))/.02; hz=(X(y,z+.01)-X(y,z-.01))/.02; yan=(p[:,0]-X(y,z))/np.sqrt(1+hy**2+hz**2)
    q=_yerel(p,A,X); K=np.full(len(p),9.); k=(q[:,0]>-.11)&(q[:,0]<.55)&(np.abs(q[:,1])<.61)&(np.abs(q[:,2])<.26); Q=q[k]; w=Q[:,2]; S,B,D,gS,gB,R,dk=E['harita'](Q); hava=np.full(len(p),9.); hava[k]=np.maximum((S-w)/gS,R)*A['boy']; yan=smax_(yan,-hava,.014)          # kepce cukuru kafanin icine de girer
    f=smax_((w-S)/gS,(B-w)/gB,.012); f=smax_(f,D,.024)
    r=A['kivrim']; C=E['kiv']; n=len(C); wk=np.interp(np.linspace(0,1,n),[0,.10,.22,.34,.60,.85,1],[-.066,-.036,-.006,.008,A['kivrim_w'],.010,-.002]); dip=E['harita'](np.c_[C,wk])[0]; wk[:3]=[dip[0]-.004,dip[1]-.001,wk[2]]          # kivrimin ucu kepcenin tabanina yatar
    tup=np.full(len(Q),9.); n_=dk<.075; tup[n_]=zincir(Q[n_],np.c_[C,wk],[r*.28,r*.70,r*.95,r*1.05,r*.95,r*.80,r*.55],84); f=smin(f,tup,.022)
    f=smin(f,yumru(Q,(.082*A['en'],-.222-A['lob']*.72,-.004),(.050*A['en'],.046+A['lob']*.45,.024)),.030)            # meme
    dn=np.radians(A['don']); ic_=lambda o,b,v:(o*np.sin(dn)+b*np.cos(dn),v,o*np.cos(dn)-b*np.sin(dn))          # kafaya gore yer: kulak ne kadar acilirsa acilsin dolgu duz iceri gider
    f=smin(f,zincir(_boyuna(Q,-.050,.5),np.array([(.098,-.056,-.142),ic_(-.129,.126,-.054),ic_(-.190,.089,-.05)])*[A['en'],1,1],[.042,.040,.036],10),.042)          # kepcenin dibini kafaya baglayan doku; delik bunun icinden gecer
    if A['tragus']:          # deligin onundeki cikinti: arka kenari disari kalkik kapakcik; altinda centik, karsisinda ters cikinti
        c,sn=np.cos(.55),np.sin(.55); t=Q-[.052*A['en'],-.060,.003]; f=smin(f,yumru(np.c_[t[:,0]*c+t[:,2]*sn,t[:,1],t[:,2]*c-t[:,0]*sn],(0,0,0),(.036,.050,.0115*A['tragus'])),.032); f=smin(f,yumru(Q,(.134*A['en'],-.146,.000),(.032,.022,.020)),.022)
    K[k]=f*A['boy']; F=smin(K,yan,.020+.028*(1-ss(q[:,0],.0,.08+.06*ss(-q[:,1],.12,.22)))*(1-ss(q[:,1],.10,.20)))
    kn=np.full(len(p),9.)
    if A['delik']: kn[k]=zincir(_boyuna(Q,-.057,.80),KANAL*[A['en'],1,1],[.023,.021,.018,.014],18)*A['boy']; F=smax_(F,-kn,.040); hava=np.minimum(hava,kn)
    K=np.minimum(K,hava); A['hava']=hava; A['kn']=kn
    return (F,K) if ayri else F
TIPLER_KULAK=dict(sade={},kepce=dict(don=46,boy=1.04,y_sirt=.024),kucuk=dict(boy=.86,en=.96),buyuk=dict(boy=1.15,lob=.02),yapisik=dict(lob_yapisik=1,lob=-.012),yasli=dict(boy=1.10,lob=.055,oluk=.022,kivrim=.022),sivri=dict(sivri=1,boy=1.0,don=30,egim=16,lob=-.01))
def kulak_kur(h,tip='sade',**ek):
    A={**K0,**TIPLER_KULAK[tip],**ek}; X=yan_alani(h); E=_egriler(A); E['harita']=_harita(A,E); f=lambda p:alan_kulak(p,A,X,E); b=A['boy']; lo=np.array([.34,A['yer_y']-.17,A['yer_z']-.40*b-max(A['lob'],0)]); hi=np.array([1.02+.1*A['sivri'],A['yer_y']+.52*b+.12*A['sivri'],A['yer_z']+.40*b+.26*A['sivri']]); ort,ya=(lo+hi)/2,(hi-lo)/2
    def kutu(p): q=np.abs(p-ort)-ya+.012; return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)
    def g(p): F,K=alan_kulak(p,A,X,E,True); return np.maximum(np.maximum(F+.030*ss(K,.035,.065),K-.085),kutu(p))          # kulaktan uzaklasinca yuzun icine gomulup biter
    def oy(p): alan_kulak(p,A,X,E); return np.maximum(np.minimum(A['hava'],9)-.012,kutu(p)+.012)          # kafadan once bu bosluk cikarilir, yoksa birlesimde cukuru kafa doldurur
    vo,qo=tek_parca(*alandan_ag(oy,lo,hi,.008))
    v,q=tek_parca(*alandan_ag(g,lo,hi,A.get('izgara',.0042)))
    a_,b_=np.r_[q[:,0],q[:,1],q[:,2],q[:,3]],np.r_[q[:,1],q[:,2],q[:,3],q[:,0]]; say=np.bincount(a_,minlength=len(v))+np.bincount(b_,minlength=len(v)); komsu=lambda V:np.stack([np.bincount(a_,V[b_,c],len(v))+np.bincount(b_,V[a_,c],len(v)) for c in range(3)],1)/say[:,None]
    ici=v[:,0]>lo[0]+.05
    for t in range(4):          # ag once kendi icinde duzgunlesir, sonra istenen bicime geri oturur: tirtik kalmaz, bicim bozulmaz
        if t<3: v=np.where(ici[:,None],v*.4+komsu(v)*.6,v); v=np.where(ici[:,None],v*.5+komsu(v)*.5,v)
        for _ in range(1+3*(t==3)): d=g(v); k=np.nonzero((np.abs(d)<.02)&(np.abs(d)>1e-5)&ici)[0]; d=d[k]; G=np.stack([(g(v[k]+e)-d)/.0006 for e in np.eye(3)*.0006],1); v[k]-=(np.clip(d/np.maximum((G*G).sum(1),.3),-.006,.006))[:,None]*G
    def birlestir(v,q,islem):
        V=np.r_[v,v*[-1,1,1]]; n=len(v); Q=[tuple(int(i) for i in k) for k in q]; o=nesne("kulaklar",V,Q+[tuple(i+n for i in k[::-1]) for k in Q]); bm=bmesh.new(); bm.from_mesh(o.data)
        if bm.calc_volume(signed=True)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
        bm.to_mesh(o.data); bm.free(); M=h.o.modifiers.new('k','BOOLEAN'); M.object=o; M.operation=islem; M.solver=A.get('cozucu','MANIFOLD'); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(h.o.evaluated_get(bpy.context.evaluated_depsgraph_get())); h.o.modifiers.clear(); ad=h.o.data.name; h.o.data=me; bpy.data.objects.remove(o); me.name=ad; return me
    birlestir(vo,qo,'DIFFERENCE'); me=birlestir(v,q,'UNION')
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-6); bmesh.ops.triangulate(bm,faces=[y for y in bm.faces if len(y.verts)>4]); bm.to_mesh(me); bm.free(); h.m=np.zeros(0); h.oku(); h.nor()
    sag=lambda v:np.c_[np.abs(v[:,0]),v[:,1:]]; a=sag(h.v); K=np.full(len(a),9.); y=np.nonzero(kutu(a)<0)[0]; K[y]=alan_kulak(a[y],A,X,E,True)[1]; kn=np.full(len(a),9.); kn[y]=A['kn']; w=(1-ss(K,.075,.10))*ss(K,.022,.038); h.yumusat(w=w,tur=6,guc=.5); h.yumusat(w=1-ss(np.abs(kn),.004,.020),tur=14,guc=.5)          # delik agzi yumusak;          # dikis
    a=sag(h.v); i=np.nonzero(K<.020)[0]; s=np.abs(f(a[i])); A['sapma']=(float(s.max()),float((s>.004).mean())); print('BICIM',tip,'en buyuk sapma %.4f, .004 ustu oran %.4f'%A['sapma']); h.bvh=None; A.update(X=X,E=E); return A

def kulak_boya(h,A,kizil=(.50,.17,.12),ic=(.030,.009,.007)):
    """kenar ve meme pembe, kepce ici koyu kizil, delik karanlik. goz_kur'dan sonra"""
    a=h.o.data.color_attributes['Renk']; C=np.empty(len(h.v)*4,np.float32); a.data.foreach_get('color',C); C=C.reshape(-1,4); p=np.c_[np.abs(h.v[:,0]),h.v[:,1:]]; q=_yerel(p,A,A['X']); i=np.nonzero((p[:,0]>.35)&(q[:,0]>-.1)&(q[:,0]<.5)&(np.abs(q[:,1])<.5)&(np.abs(q[:,2])<.24))[0]
    F,K=alan_kulak(p[i],A,A['X'],A['E'],True); hv=A['hava']; Q=q[i]; S,_,_,_,_,R,_=A['E']['harita'](Q); w=Q[:,2]; on=ss(w-S,-.034,-.012); c=C[i,:3].astype(float); g=1-ss(K,.004,.045)
    kn=zincir(_boyuna(Q,-.057,.80),KANAL*[A['en'],1,1],[.023,.021,.018,.014],18)
    kiv,_=_seg(Q[:,:2],A['E']['kiv']); mem=np.exp(-((Q[:,1]+.235+A['lob']*.7)/.055)**2-((Q[:,0]/A['en']-.09)/.07)**2)
    c=mix(c,kizil,g*(.22+.30*np.exp(-(kiv/.028)**2)*(w>-.03)+.26*mem)); c=mix(c,(.30,.105,.075),g*on*(1-ss(R,-.045,.004))*.55); c=mix(c,ic,(1-ss(kn,-.004,.026))*.97); C[i,:3]=np.clip(c,0,1); a.data.foreach_set('color',C.ravel())
