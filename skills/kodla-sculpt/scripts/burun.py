"""Burun araclari. Tipler: TIPLER_BURUN; ayar anlamlari: references/burun.md. Kafa birimi goz_cevresi ile ayni: cene z=-1, tepe z=+1, on yuz -Y, X simetrik (1 birim ~ 11,5 cm).

h = kafa_yalin()               taslak burnu ve kulagi olmayan kafa
B = burun_kur(h, tip, **ek)    burnu hacim olarak kurar (sirt, uc, kanat, orta direk, oyuk delik), kafayla kaynatir. EN ONCE cagir: burun, kulak, agiz, goz, boyalar
burun_boya(h, B)               goz_kur'dan SONRA: delik ici koyulasir ve matlasir
kirik(o)                       burun cevresindeki 50 dereceden sert kirik kenar sayisi; 0 olmali

EN: nose; settings: references/burun.md. Same head units as goz_cevresi.
h = kafa_yalin()   draft head without nose and ears     B = burun_kur(h, tip='sade', ...)   call FIRST of all     burun_boya(h, B)   AFTER goz_kur
kirik(o)   number of sharp broken edges around the nose (must be 0)
"""
import sys,os,inspect; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kulak import *; import goz_cevresi as _gm
# kok: gozlerin arasindaki cukur; kemik/bel: sirtin yari eni (kum saati); uc: ucun one cikintisi; taban: burun altinin dudakla bulustugu yer. Hepsi kafa birimi
B0=dict(kok_z=.035,kok=.848,kok_en=.056,kemik=.060,bel=.050,sirt_uc=.060,dik=2.1,kemer=0,cukur=0,
        uc=1.000,uc_z=-.326,uc_en=.053,uc_boy=.056,uc_cift=.022,uc_yum=.075,alt=.056,
        kanat_en=.146,kanat_z=-.364,kanat_boy=.055,kanat_kal=.033,kanat_uz=.070,kanat_don=36,kanat_egim=14,kanat_y=.030,kanat_yat=26,oluk=.054,dolgu=.026,yay=.18,dip=.050,yanak=.060,et=.034,pinar=.010,kok_dik=1.35,sirt_yuv=2.1,
        taban=.850,taban_z=-.421,direk=.024,delik=1,delik_z=0,delik_yum=.034)
def kafa_yalin(vox=.011):
    """taslak burun ve kulak ile onlar icin acilmis oyuklar olmadan ayni kafa"""
    s=inspect.getsource(_gm.kafa); a=s.index('    L+=[uzuv("burun"'); b=s.index('    for s in (1,-1)'); s=s[:a]+s[b:]; a=s.index('    for s in (1,-1)'); s=s[:a]+s[s.index('\n',a)+1:]
    i=s.index('    h.kivrim(f([(.085,-.26)'); s=s[:i]+s[s.index('\n',i)+1:]; oy='h.ciz(h.yol([(2,.11,-.08),(2,.13,-.14)],(1,0,0)),.085,-.045);'; assert oy in s; s=s.replace(oy+' ','')
    assert not any(k in s for k in ('burun','kanat','kulak')),s; g=dict(vars(_gm)); exec(s,g); return g['kafa'](vox)
def yuz_alani(h):
    """burunsuz yuzun one cikintisi H(x,z), izgarada duzlestirilmis"""
    from mathutils.bvhtree import BVHTree
    T=BVHTree.FromPolygons([tuple(v) for v in h.v],[tuple(p.vertices) for p in h.o.data.polygons]); X=np.linspace(-.45,.45,91); Z=np.linspace(-.62,.34,97); H=np.array([[-(T.ray_cast(Vector((x,-3,z)),Vector((0,1,0)))[0] or Vector((0,-.7,0))).y for z in Z] for x in X])
    k=np.exp(-.5*(np.arange(-5,6)/1.8)**2); k/=k.sum(); f=lambda A:np.apply_along_axis(lambda a:np.convolve(np.pad(a,5,'edge'),k,'valid'),0,A); H=f(f(H).T).T
    H=(H+H[::-1])/2
    def al(x,z):
        u=np.clip((x-X[0])/(X[1]-X[0]),0,len(X)-1.001); w=np.clip((z-Z[0])/(Z[1]-Z[0]),0,len(Z)-1.001); i,j=u.astype(int),w.astype(int); a,b=u-i,w-j; return (H[i,j]*(1-a)+H[i+1,j]*a)*(1-b)+(H[i,j+1]*(1-a)+H[i+1,j+1]*a)*b
    return al
def yanak_eti(h,A):
    """burnun oturacagi et: burun yanindaki yanak geri kacmasin, burun yuzun icinden ciksin"""
    x,z=np.abs(h.v[:,0]),h.v[:,2]; g=np.exp(-((x-.245)/.100)**2-((z+.265)/np.where(z>-.265,.115,.135))**2)*(h.v[:,1]<-.35); h.v[:,1]-=A['et']*g; h.v[:,1]+=A['pinar']*np.exp(-((x-.125)/.045)**2-((z+.015)/.075)**2)*(h.v[:,1]<-.5); h.nor(); h.bvh=None          # pinar: burun koku ile goz pinari arasindaki cukur
def dondur(p,c,yan,egim,yat=0):
    """parcayi z (yan) ve x (egim) ekseninde cevirip kendi eksenine alir (derece)"""
    a,b=np.radians(yan),np.radians(egim); q=p-np.asarray(c,float); g=np.radians(yat); q=np.c_[q[:,0]*np.cos(g)+q[:,2]*np.sin(g),q[:,1],q[:,2]*np.cos(g)-q[:,0]*np.sin(g)]; x=q[:,0]*np.cos(a)-q[:,1]*np.sin(a); y=q[:,0]*np.sin(a)+q[:,1]*np.cos(a); return np.c_[x,y*np.cos(b)-q[:,2]*np.sin(b),y*np.sin(b)+q[:,2]*np.cos(b)]
def sirt_cizgisi(z,A):
    """yandan burun sirti: kokten uca"""
    t=(A['kok_z']-z)/(A['kok_z']-A['uc_z']); son=A['uc']-.010; P=A['kok']+(son-A['kok'])*np.interp(t,*egri(np.array([(-.6,-.60),(-.3,-.16),(0,0),(.18,.10),(.40,.36),(.65,.69),(.88,.945),(1.05,1.03),(1.3,1.05)]),120).T); return P+A['kemer']*np.exp(-((t-.40)/.23)**2)-A['cukur']*np.exp(-((t-.62)/.22)**2),t
def alan_burun(p,A,H,ham=False):
    """burnun isaretli uzaklik alani; H: yuz. Once kama (sirt + yan duvar + alt duzlem), sonra uc ve kanat bu kamanin sismesi"""
    a=np.c_[np.abs(p[:,0]),p[:,1:]]; x,y,z=a.T; hx=(H(p[:,0]+.01,z)-H(p[:,0]-.01,z))/.02; hz=(H(p[:,0],z+.01)-H(p[:,0],z-.01))/.02; yuz=(-y-H(p[:,0],z))/np.sqrt(1+hx**2+hz**2)
    P,t=sirt_cizgisi(z,A); w=np.interp(t,*egri(np.array([(-.5,A['kok_en']*1.6),(0,A['kok_en']),(.40,A['kemik']),(.68,A['bel']),(.95,A['sirt_uc']),(1.3,A['sirt_uc'])]),120).T); dik=A['dik']*(1-A['yay']*ss(-z,.10,.25)*(1-ss(-z,.25,.36)))*(1+(A['kok_dik']-1)*ss(z,-.17,-.03)*(1-ss(z,.05,.14))); u=A['sirt_yuv']; r=(x**u+w**u)**(1/u); kama=(-y-(P-dik*(r-w)-4.5*np.maximum(x-.125,0)**2))/np.sqrt(1+(dik*(x/r)**(u-1))**2+.18)          # sirtin ustu duzce, kenari yuvarlak
    uz,uy,tz,ty=A['uc_z'],A['uc'],A['taban_z'],A['taban']; n=np.array([-((uz-A['alt'])-tz),-((uy-.045)-ty)]); n/=np.hypot(*n); alt=(y+ty)*n[0]+(z-tz-.45*np.sqrt(np.maximum(x-.03,0)**2+.0004)+.009)*n[1]; kama=smax_(kama,alt,.035)
    R=np.array([A['uc_en'],.062,A['uc_boy']]); c=A['uc_cift']; u=lambda s:yumru(p,(s*c,-(uy-R[1]),uz),R); uc=smin(u(1),u(-1),.03); uc=smin(uc,yumru(p,(0,-(uy-.075),uz-A['alt']*.62),(.036,.052,.038)),.04)
    F=smin(kama,uc,A['uc_yum'])
    k=(A['kanat_kal'],A['kanat_uz'],A['kanat_boy']); q=dondur(a,(A['kanat_en']-k[0]*1.03,-(ty+A['kanat_y']),A['kanat_z']),A['kanat_don'],A['kanat_egim'],A['kanat_yat']); F=smin(F,yumru(q,(0,0,0),k),A['oluk'])
    dol=zincir(a,[(A['uc_en']*.55,-(uy-.075),uz-.012),((A['uc_en']+A['kanat_en'])*.41,-(uy*.40+ty*.60+.022),(uz+A['kanat_z'])/2-.004),(A['kanat_en']-k[0]*1.15,-(ty+.045),A['kanat_z']+.004)],[.036,A['dolgu'],k[0]*.80],30); F=smin(F,dol,.040)          # uc ile kanat arasindaki yumusak doku: uc top gorunumunu bu kapatir
    d=A['direk']; direk=zincir(a,[(0,-(uy-.070),uz-A['alt']*.95),(0,-(uy*.52+ty*.48),(uz-A['alt'])*.50+tz*.50+.010),(0,-(ty+.014),tz+.010),(0,-(ty-.03),tz-.006)],[d*1.15,d*.88,d*1.0,d*1.25],44); F=smin(F,direk,.030)
    F=smin(F,yuz,(A['dip']+(A['yanak']-A['dip'])*ss(z,-.35,-.17)+.012*(1-ss(x,.04,.09)))*(1-.80*ss(z,-.01,.14)))          # yan duvar yanaga yumusak iner, kanadin dibinde oluk kalir
    if A['delik'] and not ham: F=smax_(F,-delik(a,A),.024)
    return F
def delik(a,A):
    """burun deligi: one ve ice bakan egik fasulye, yukari dogru daralan oyuk"""
    uz,uy,tz,ty=A['uc_z'],A['uc'],A['taban_z'],A['taban']; k=A['delik']; xa=A['kanat_en']-A['kanat_kal']*1.42; on=np.array([.034,-(uy*.60+ty*.40),uz*.42+tz*.58]); ar=np.array([xa,-(ty+.036),tz+.004]); or_=(on+ar)/2+[.004,0,-.004]; z=np.array([0,0,A['delik_z']])
    agiz=zincir(a,[on+z,or_+z,ar+z],[.013*k,.020*k,.018*k],40); ic=zincir(a,[or_+z+[-.002,0,.004],or_+[-.008,-.004,.040],or_+[-.015,.010,.066],or_+[-.018,.030,.086]],[.020*k,.0205*k,.0195*k,.0175*k],44); return smin(agiz,ic,A['delik_yum'])
TIPLER_BURUN=dict(sade={},
 kemerli=dict(kemer=.024,kok=.852,uc=1.005,kemik=.066),
 kartal=dict(kemer=.020,kok=.856,uc_z=-.350,uc=1.004,alt=.050,taban_z=-.414,uc_en=.048,kanat_z=-.366),
 kalkik=dict(cukur=.014,uc_z=-.304,uc=.985,alt=.058,kemik=.055,bel=.046,sirt_uc=.056,uc_en=.050,kanat_en=.138,delik=.95,vox=.008),
 genis=dict(kanat_en=.170,kanat_kal=.034,kanat_uz=.072,kanat_boy=.066,kanat_z=-.360,kanat_egim=10,kanat_don=42,kanat_yat=36,dolgu=.028,oluk=.068,dip=.066,yay=.28,kok_en=.064,kemik=.072,bel=.064,sirt_uc=.078,uc_en=.066,uc_boy=.062,uc_cift=.024,uc=.984,uc_z=-.330,kok=.838,delik=1.05),
 ince=dict(kanat_en=.128,kanat_kal=.029,kanat_boy=.050,kok_en=.050,kemik=.051,bel=.042,sirt_uc=.050,uc_en=.043,uc_cift=.018,uc=.992,direk=.021,delik=.82,vox=.008),          # dar delikte kaynatma agi ince olmali: kaba ag oyugun dibinde katlanir
 yuvarlak=dict(uc_en=.068,uc_boy=.066,uc_cift=.024,uc=.995,kanat_en=.160,sirt_uc=.074,cukur=.008,alt=.060,dip=.060),
 yasli=dict(uc_z=-.350,uc=1.012,kemer=.012,kanat_boy=.060,kanat_en=.154,uc_en=.060,uc_boy=.060,taban_z=-.416,bel=.050,delik=1.08,dip=.060))
def koru(p,A):
    """1: yuz, 0: burun. Yalniz konuma bakar (normale degil): agiz adimi kanadin onunu itip arkasini birakirsa kanat dibinde tirtikli dikis kalir"""
    x,z=np.abs(p[:,0]),p[:,2]; return 1-ss(-p[:,1]-A['H'](p[:,0],z),.002,.016)*ss(z,-.480,-.440)*(1-ss(x,.26,.32))
def tek_kalsin(h):
    """delik icinde kopup kalan kabarcigi atar; yalniz en buyuk parca kalir"""
    bm=bmesh.new(); bm.from_mesh(h.o.data); kalan=set(bm.verts); P=[]
    while kalan:
        y=[kalan.pop()]; k=list(y)
        while y:
            for e in y.pop().link_edges:
                for w in e.verts:
                    if w in kalan: kalan.discard(w); y.append(w); k.append(w)
        P.append(k)
    P.sort(key=len); at=[w for k in P[:-1] for w in k]; assert len(at)<.01*len(bm.verts),'buyuk parca kopuk'
    if at: bmesh.ops.delete(bm,geom=at,context='VERTS'); bm.to_mesh(h.o.data); h.m=np.zeros(0); h.oku(); h.nor()
    bm.free()
def burun_kur(h,tip='sade',vox=None,**ek):
    A={**B0,**TIPLER_BURUN[tip],**ek}; vox=vox or A.get('vox',.0105); yanak_eti(h,A); H=yuz_alani(h); f=lambda p:alan_burun(p,A,H); lo,hi=np.array([-.34,-1.12,-.56]),np.array([.34,-.60,.22])
    def kutu(p): q=np.abs(p-(lo+hi)/2)-(hi-lo)/2+.02; return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)
    olc=lambda v:((np.abs(v[:,0])/(.25+.07*(1-ss(v[:,2],-.32,-.12))))**4+(np.abs(v[:,2]+.16)/.345)**4)**.25          # 1 = burun bolgesinin siniri; kanat ve kok tamamen icinde kalmali
    v,q=alandan_ag(lambda p:np.maximum(f(p)+.04*ss(olc(p),A.get('kirp',.80),A.get('kirp',.80)+.16),kutu(p)),lo,hi,A.get('izgara',.007)); o=nesne("burun",v,[tuple(int(i) for i in k) for k in q]); bm=bmesh.new(); bm.from_mesh(o.data)
    if bm.calc_volume(signed=True)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces); bm.to_mesh(o.data)
    bm.free(); x,z=h.v[:,0],h.v[:,2]; h.v[:,1]+=.12*np.exp(-(x/.115)**4-((z+.335)/.085)**4)*(h.v[:,1]<-.62); h.nor(); h.bvh=None          # once bosluk: kafanin eti deligin dibini doldurmasin (burun hacmi burayi zaten kapatir)
    h.ekle([o],vox); tek_kalsin(h)
    mas=lambda v:(1-ss(olc(v),.95,1.14))*(v[:,1]<-.62)
    yakin=lambda v,r:np.maximum(np.abs(v[:,0])/r[0],np.abs(v[:,2]-r[2])/r[1])<1
    def otur(w,n,gev=0):
        for t in range(n):
            i=np.nonzero(w>0)[0]; d=f(h.v[i]); k=np.abs(d)>1e-5; i,d=i[k],d[k]; p=h.v[i]; g=np.stack([(f(p+e)-d)/.0008 for e in np.eye(3)*.0008],1); h.v[i]-=(np.clip(d/np.maximum((g*g).sum(1),.25),-.02,.02)*w[i])[:,None]*g; h.nor()
            if gev and t<n-1: h.yumusat(w=w*.8,tur=gev,guc=.4)
    otur(mas(h.v),3,2)
    # son kat (None) yalniz delik kenarinda
    for r in ((.25,.34,-.15),(.23,.13,-.365),None):
        m=(np.abs(h.v[:,0])<r[0])&(np.abs(h.v[:,2]-r[2])<r[1])&(h.v[:,1]<-.70) if r else (lambda i,m:(m.__setitem__(i,np.abs(delik(np.c_[np.abs(h.v[i,0]),h.v[i,1:]],A))<.018),m)[1])(np.nonzero((np.abs(h.v[:,0])<.24)&(h.v[:,1]<-.80)&(np.abs(h.v[:,2]+.37)<.11))[0],np.zeros(len(h.v),bool)); bm=bmesh.new(); bm.from_mesh(h.o.data); bm.verts.ensure_lookup_table(); bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if m[e.verts[0].index] and m[e.verts[1].index]],cuts=1,use_grid_fill=True); bm.to_mesh(h.o.data); bm.free(); h.m=np.zeros(0); h.oku(); h.nor(); otur(mas(h.v),3,2)
    w=mas(h.v); i=np.nonzero(w>.99)[0]; s=np.abs(f(h.v[i])); A['sapma']=(float(s.max()),float((s>.003).mean())); print('BICIM',tip,'en buyuk sapma %.4f, .003 ustu oran %.4f'%A['sapma'])          # ag, istenen bicime oturdu mu (delinme/kesilme burada yakalanir)
    h.nor(); h.bvh=None; A['H']=H; h.koru=lambda p:koru(p,A); h.bolme=lambda v:(v[:,2]>-.425)&(v[:,1]<-.86); return A          # agiz adimi burna dokunmaz, zaten sik olan burnu bir daha bolmez
def delik_mat(o,w):
    """w (nokta basina 0-1): delik ici parlamaz; yoksa oyugun kenari alttan bakinca ince parlak halka gibi gorunur"""
    a=o.data.attributes.get('Parlak') or o.data.attributes.new('Parlak','FLOAT','POINT'); a.data.foreach_set('value',(.5*(1-w)).astype(np.float32)); N=o.data.materials[0].node_tree
    if any(x.type=='ATTRIBUTE' and x.attribute_name=='Parlak' for x in N.nodes): return
    q=N.nodes.new('ShaderNodeAttribute'); q.attribute_name='Parlak'; N.links.new(q.outputs['Fac'],next(x for x in N.nodes if x.type=='BSDF_PRINCIPLED').inputs['Specular IOR Level'])
def burun_boya(h,A,ic=(.045,.014,.011)):
    a=h.o.data.color_attributes['Renk']; C=np.empty(len(h.v)*4,np.float32); a.data.foreach_get('color',C); C=C.reshape(-1,4); v=h.v; i=np.nonzero((np.abs(v[:,0])<.2)&(v[:,1]<-.78)&(v[:,2]>-.47)&(v[:,2]<-.22))[0]; p=np.c_[np.abs(v[i,0]),v[i,1:]]
    d=alan_burun(v[i],A,A['H'],ham=True); w=ss(-d,.004,.030)*(delik(p,A)<.012); c=C[i,:3].astype(float); c=mix(c,(.30,.085,.065),ss(-d,-.001,.010)*(delik(p,A)<.014)*.6); c=mix(c,ic,w); C[i,:3]=np.clip(c,0,1); a.data.foreach_set('color',C.ravel()); W=np.zeros(len(v)); W[i]=ss(w,.05,.7); delik_mat(h.o,W)
def kirik(o):
    """burun cevresinde komsu iki yuzun 50 dereceden sert kirildigi kenar sayisi: yirtik dikis ve katlanan delik dibi parca/acik kenar sayiminda gorunmez, burada gorunur"""
    bm=bmesh.new(); bm.from_mesh(o.data); n=0
    for e in bm.edges:
        c=(e.verts[0].co+e.verts[1].co)/2; n+=abs(c.x)<.26 and c.y<-.74 and -.47<c.z<-.24 and len(e.link_faces)==2 and e.calc_face_angle(0)>.87
    bm.free(); print('KIRIK',n); return n
