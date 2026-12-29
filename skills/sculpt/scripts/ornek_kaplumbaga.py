"""Tam ornek: stilize deniz kaplumbagasi (sculpt + boya). Kullanim: blender -b --factory-startup -P ornek_kaplumbaga.py -- <cikti klasoru>
EN: full example: a stylised sea turtle with a tiled (scute) shell, cellular skin scales, eyes and vertex paint.
Cikti / output: kaplumbaga.blend ('kaplumbaga' nesnesi: blendwright:retopology ornek_kaplumbaga_oyun.py'nin girdisi / input of the game-mesh example;
'govde_yalin': yuzgecsiz kopya / copy without flippers), gri.png, renk.png, yuz.png, asama_*.png.
Birim / units: metre; kabuk boyu / shell length 1.0, bas / head -Y, yukari / up +Z.
Sinir / limits: onaylanmadi, stilize / not approved by a user, stylised: karin duz, on kenar plakalari sade / plain belly and front rim plates."""
import bpy,sys,os,numpy as np
sys.dont_write_bytecode=True
sys.path.insert(0,(os.environ.get('BLENDWRIGHT_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/sculpt/scripts'); from heykel import *; from sahne import *; from sahne import _kapat
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
CIK=os.path.abspath(sys.argv[sys.argv.index("--")+1]); os.makedirs(CIK,exist_ok=True); temiz()
UP=(0,0,1)
def pala(ad,K,w,th,n=40,m=64):
    """yassi uzuv: egri boyunca elips kesitler, yuvarlak uclar. K: egri, w: yari en, th: yari kalinlik
    EN: flat limb: elliptic sections along curve K, half widths w, half thickness th, rounded ends"""
    Q=egri(np.c_[np.asarray(K,float),w,th],n); P,w,th=Q[:,:3],Q[:,3],Q[:,4]
    T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]
    a=np.radians(np.linspace(78,12,6))
    P=np.vstack([P[0]-T[0]*(th[0]*np.sin(a))[:,None],P,P[-1]+T[-1]*(w[-1]*np.sin(a[::-1]))[:,None]])
    T=np.vstack([np.tile(T[0],(6,1)),T,np.tile(T[-1],(6,1))]); w=np.r_[w[0]*np.cos(a),w,w[-1]*np.cos(a[::-1])]; th=np.r_[th[0]*np.cos(a),th,th[-1]*np.cos(a[::-1])]
    f=np.linspace(0,2*np.pi,m,endpoint=False)[:,None]; V=[]
    for p,t,x,y in zip(P,T,w,th):
        s=np.cross(t,UP); s/=np.linalg.norm(s); u=np.cross(s,t); V.append(p+np.cos(f)*s*x+np.sin(f)*u*y)
    k=len(V); V=np.vstack(V+[P[0]-T[0]*.004,P[-1]+T[-1]*.004])
    F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(k-1) for j in range(m)]
    F+=[(k*m,(j+1)%m,j) for j in range(m)]+[(k*m+1,(k-1)*m+j,(k-1)*m+(j+1)%m) for j in range(m)]
    return _kapat(nesne(ad,V,F))
# ---- 1 KABA / ROUGH: parcalar ayri, sonra birlestir + remesh / separate parts, then join + remesh. HS: kafa buyutme / head scale
shell,_=kesit_govde("shell",[(-.50,.01,0,0),(-.47,.02,.07,.19),(-.38,.035,.13,.31),(-.22,.04,.18,.39),(-.02,.04,.20,.41),(.18,.035,.18,.38),(.34,.025,.13,.29),(.46,.01,.07,.16),(.52,.0,0,0)])
koordinat(shell,lambda a:np.c_[a[:,:2],np.where(a[:,2]<.0,a[:,2]*.25,a[:,2])])
belly,_=kesit_govde("belly",[(-.54,-.005,0,0),(-.50,-.01,.065,.11),(-.38,-.03,.085,.24),(-.20,-.04,.090,.32),(.02,-.04,.092,.34),(.22,-.04,.088,.31),(.38,-.035,.070,.22),(.48,-.025,.045,.10),(.54,-.02,0,0)])
HS=1.16; PV=np.array((0,-.62,.035))
def H_(p): return tuple(PV+(np.asarray(p,float)-PV)*HS)
neck=uzuv("neck",[(0,-.40,-.02),(0,-.53,.005),(0,-.63,.04)],[.11,.092,.09])
head=kure("head",H_((0,-.665,.055)),(.128*HS,.145*HS,.118*HS),96)
snout=kure("snout",H_((0,-.755,.030)),(.082*HS,.078*HS,.064*HS),64)
tail=uzuv("tail",[(0,.45,-.03),(0,.55,-.035),(0,.63,-.045)],[.055,.035,.016])
SHELLT=BVHTree.FromPolygons([tuple(v.co) for v in shell.data.vertices],[tuple(f.vertices) for f in shell.data.polygons])
body=birlestir([belly,neck,head,snout,tail,shell],"body"); hb=Heykel(body); hb.remesh(.009); hb.yumusat(w=np.ones(len(hb.v)),tur=3)
# boyun ve burun birlesimini erit / melt the neck and snout joints
hb.yumusat((0,-.54,.0),.09,20); hb.yumusat((0,-.73,.04),.07,10)
yalin=kopya(hb,"govde_yalin")       # yuzgecsiz govde: retopoloji halkalari buna isin atar / no flippers: the retopo rings ray this copy
FRONT=dict(K=[(.20,-.355,-.055),(.40,-.385,-.060),(.56,-.345,-.070),(.70,-.235,-.082),(.81,-.075,-.092)],w=[.075,.082,.108,.088,.040],th=[.048,.038,.032,.029,.027])
REAR=dict(K=[(.17,.335,-.055),(.32,.405,-.066),(.43,.505,-.078),(.50,.615,-.088)],w=[.062,.068,.094,.050],th=[.043,.033,.029,.027])
ff=pala("ff",**FRONT); rf=pala("rf",**REAR)
obj=birlestir([ff,aynala(ff),rf,aynala(rf),body],"kaplumbaga"); h=Heykel(obj); h.remesh(.008)
for c,r in (((.34,-.37,-.055),.075),((.28,.39,-.06),.065)): h.yumusat(c,r,10)
h.yumusat(w=np.ones(len(h.v)),tur=3); stages=[kopya(h,"1_rough")]
# ---- 2 KABUK / SHELL: plakalar ustten gorunuste cizgi listesi olarak (x>=0; fircalar aynalar)
# EN: tiled plates = a list of border polylines drawn in plan view (x>=0, the brushes mirror them), then cast down onto the dome
def outline(y):   # kabugun yari eni / half width of the shell
    return np.interp(y,[-.50,-.47,-.38,-.22,-.02,.18,.34,.46,.52],[0,.19,.31,.39,.41,.38,.29,.16,0])
def inner(y): return np.interp(y,[-.405,-.36,-.22,-.02,.18,.34,.42],[0,.20,.305,.325,.295,.20,0])
ys=np.linspace(-.405,.42,40)
LINES=[[(inner(y),y) for y in ys]]                                   # kenar halkasi / marginal ring
vb=[-.385,-.245,-.085,.085,.245,.385]; vm=[(a+b)/2 for a,b in zip(vb,vb[1:])]; vx=[.105,.145,.155,.140,.095]
side=[(.065,vb[0])]
for k in range(5): side+=[(vx[k],vm[k]),(.075,vb[k+1])]
for a,b in zip(side,side[1:]): LINES.append([a,b])
for y in vb: LINES.append([(0,y),(.075 if y not in (vb[0],vb[-1]) else .065,y)])
for k in (1,2,3):
    y0=vm[k]; y1=y0+(y0*.22); LINES.append([(vx[k],y0),((vx[k]+inner(y1))/2,(y0+y1)/2+.006),(inner(y1),y1)])
# on ve arka uctaki orta ek / middle joint at front and rear
LINES+=[[(0,-.405),(0,-.50)],[(0,.42),(0,.52)]]
for y in (-.43,-.37,-.29,-.20,-.10,.005,.11,.21,.30,.38):   # kenar plakasi ayraclari / marginal dividers
    yo=y*1.10 if abs(y)<.4 else y*1.06
    xi=inner(y*.93); LINES.append([(max(xi,0),y*.93),(outline(yo)*1.02,yo)])
h.remesh(.0065)
def poly(P,n=60):
    P=np.asarray(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; u=np.linspace(0,s[-1],n); return np.c_[np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])]
D=[poly(L,int(np.linalg.norm(np.diff(np.asarray(L,float),axis=0),axis=1).sum()/.012)+3) for L in LINES]
# once plaka kubbesi (ciz), sonra cizgi: genis, yumusat, dar / first a dome per plate, then the border: wide, smooth, narrow
centers=[(0,m,.085) for m in vm]+[(.225,-.255,.085),(.245,-.095,.095),(.240,.085,.095),(.195,.255,.085)]
for x,y,r in centers:
    pn=h.yol([(x,y,.6)],(0,0,1)); h.ciz(pn,r*1.15,.016)
# oluklar / grooves
def draw(r,d,sik):
    for L in D:
        pn=h.yol([(x,y,.6) for x,y in L],(0,0,1),adim=.006)
        if len(pn[0]): h.cizgi(pn,r,d,sik)
h.bvh=None; draw(.028,.010,.25); h.yumusat(w=(h.v[:,2]>.0).astype(float),tur=2); h.bvh=None; draw(.012,.006,.2)
stages.append(kopya(h,"2_shell"))
# ---- 3 YUZ / FACE
EYE=np.array(H_((.092,-.718,.092))); look=np.array((.62,-.76,.14)); look/=np.linalg.norm(look); ER=.052
h.bvh=None
es=h.yol([EYE+look*.2],tuple(look)); S,N=es[0][0],es[1][0]
h.ciz(es,.062,-.016); h.yumusat(S,.07,3)
EC=S-N*ER*.55
h.bvh=None
brow=h.yol([H_(p) for p in ((.045,-.78,.135),(.095,-.745,.150),(.135,-.69,.135))],adim=.006)
h.kil(brow,.028,.010,.2,lambda t:np.sin(np.pi*np.clip(t,.05,.95))); h.yumusat(PN=brow,r=.035,tur=5)
h.bvh=None
MOUTH=[H_(p) for p in ((0,-.836,.010),(.032,-.828,.006),(.064,-.805,.008),(.094,-.768,.020),(.112,-.720,.044))]
h.remesh(.0055); h.bvh=None
mouth=h.yol(MOUTH,None,adim=.005)
up=lambda t:np.clip((1-t)*3,0,1)**.5
h.cizgi(mouth,.024,.010,.2,up); h.yumusat(PN=mouth,r=.012,tur=2); h.bvh=None; h.cizgi(h.yol(MOUTH,None,adim=.003),.010,.004,.1,up)
nos=h.yol([(.026,-.95,.062)],(0,-1,0)); h.ciz(nos,.011,-.006)
# ---- 4 DERI PULU / SKIN SCALES: hucresel (Worley) desen, kenarlar iceri / cellular pattern, borders pushed in
def cells(v,size,seed):
    r=np.random.default_rng(seed); key=np.floor(v/size).astype(int); d1=np.full(len(v),9.); d2=d1.copy(); idv=np.zeros(len(v))
    off=r.random((4096,3)); tone=r.random(4096)
    for dx in (-1,0,1):
        for dy in (-1,0,1):
            for dz in (-1,0,1):
                k=key+(dx,dy,dz); hsh=((k[:,0]*73856093)^(k[:,1]*19349663)^(k[:,2]*83492791))%4096
                p=(k+.15+.7*off[hsh])*size; d=np.linalg.norm(v-p,axis=1); nearer=d<d1
                d2=np.where(nearer,d1,np.minimum(d2,d)); idv=np.where(nearer,tone[hsh],idv); d1=np.minimum(d1,d)
    return (d2-d1)/size,idv
h.remesh(.0055)
v=h.v; av=np.c_[np.abs(v[:,0]),v[:,1:]]
def path_d(K):
    E=egri(K,80); T=KDTree(len(E)); [T.insert(p,i) for i,p in enumerate(E)]; T.balance(); return np.array([T.find(p)[2] for p in av])
dff=path_d(FRONT["K"]); drf=path_d(REAR["K"])
carap=(np.abs(av[:,0])<outline(av[:,1])*1.015)&(v[:,2]>.004)&(av[:,1]>-.50)&(av[:,1]<.52)
flip=(~carap)&(((dff<.13)&(av[:,0]>.34))|((drf<.11)&(av[:,0]>.27)))
headm=ss(-v[:,1],.55,.62)
edge,tone=cells(av,.052,7); edge2,tone2=cells(av,.050,9)
fw=flip*ss(av[:,0],.30,.42)
hw=headm*ss(v[:,2],.075,.115)*ss(np.linalg.norm(av-EC,axis=1),.055,.08)
g=(1-ss(edge,0,.16))*fw+(1-ss(edge2,0,.18))*hw
h.v-=h.n*(g*.0035)[:,None]; h.nor(); stages.append(kopya(h,"3_detail"))
# ---- 5 BOYA / PAINT: son remesh'ten sonra; kabuk rengi plaka sinirina uzakliga bagli / after the last remesh; shell colour follows the distance to the borders
v=h.v; av=np.c_[np.abs(v[:,0]),v[:,1:]]
T2=KDTree(sum(len(L) for L in D)); i=0
for L in D:
    for x,y in L: T2.insert((x,y,0),i); i+=1
T2.balance(); dl=np.array([T2.find((p[0],p[1],0))[2] for p in av])
sd=np.array([SHELLT.find_nearest(Vector(p))[3] for p in v]); carw=ss(v[:,2],-.012,.002)*(1-ss(sd,.016,.024))
SKIN=np.array((.10,.36,.24)); CREAM=np.array((.66,.52,.25))
C=np.tile(SKIN,(len(v),1))
C=mix(C,CREAM,ss(-v[:,2],.035,.085)*(1-ss(av[:,0],.36,.45)))
C=mix(C,CREAM,headm*ss(-v[:,2],-.035,.005))
C=mix(C,(.035,.17,.12),fw*ss(edge,.05,.2)*(v[:,2]>-.085)*(.55+.45*tone))
C=mix(C,(.50,.55,.28),fw*(1-ss(edge,.03,.14)))
C=mix(C,(.035,.17,.12),hw*ss(edge2,.05,.2))
# kabuk rengi / shell colour
marg=(av[:,0]>inner(av[:,1]))
shellC=np.tile((.085,.028,.008),(len(v),1))
shellC=mix(shellC,(.36,.13,.018),ss(dl,.007,.020))
shellC=mix(shellC,(.74,.36,.045),ss(dl,.024,.075))
ring=np.exp(-((dl-.026)/.0035)**2); shellC=mix(shellC,(.14,.05,.01),ring*.7)
shellC=mix(shellC,(.42,.19,.03),marg*ss(dl,.008,.022))
C=C*(1-carw[:,None])+shellC*carw[:,None]
m=h.yol(MOUTH,None,adim=.005)
C=mix(C,(.03,.07,.05),h.maske([m],.011)*.9)
ch=np.exp(-(np.linalg.norm(av-np.array(H_((.108,-.742,.040))),axis=1)/.028)**2); C=mix(C,(.75,.25,.18),ch*.6)
boya(obj,np.clip(C,0,1),.42)
for o in stages+[obj,yalin]: puruzsuz(o)
# ---- 6 GOZ, GORUNTU, DENETIM / EYES, IMAGES, CHECK
eyes=goz(EC,ER,look,iris=.82,renk=(.22,.10,.015),parilti=True,cift=True)
obj['goz']=[float(x) for x in np.r_[EC,look,ER]]      # oyun gozu icin yer, yon, yaricap / eye centre, gaze, radius for the game eyes
denetim(obj)
g_=Goruntu(CIK,720,560); T_=(0,0,.02)
V=[("ucceyrek",UCCEYREK,T_,.66),("yan",YAN,T_,.66),("on",ON,T_,.66),("ust",(0,-.001,1),(0,-.03,0),.86)]
for o in stages: g_.cek("asama_"+o.name,[o],V)
g_.cek("gri",[obj]+eyes,V); g_.cek("renk",[obj]+eyes,V,renkli=True)
g_.cek("yuz",[obj]+eyes,[("a",(.55,-.8,.25),(0,-.70,.05),.3),("b",(.05,-1,.08),(0,-.70,.05),.3)],renkli=True)
for o in stages+[yalin]: o.hide_render=True; o.hide_set(True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(CIK,"kaplumbaga.blend"))
