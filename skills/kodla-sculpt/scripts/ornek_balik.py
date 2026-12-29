"""Tam ornek: stilize balik. Kullanim: blender -b --factory-startup -P ornek_balik.py -- <cikti klasoru>"""
import bpy,sys,os,numpy as np
sys.path.insert(0,(__import__('os').environ.get('KODLA_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/kodla-sculpt/scripts'); from heykel import *; from sahne import *
CIK=os.path.abspath(sys.argv[sys.argv.index("--")+1]); temiz(); rng=np.random.default_rng(3); X=(1,0,0)
# h.incel=False yalniz bu ornek icin: onaylanan balik, baski firca boyuna baglanmadan once yapildi. Yeni iste yazma.
uc=lambda t:np.sin(np.pi*np.clip(t,.04,.96))**.5       # kalem baskisi: iki ucta azalir
# 1 KABA MODEL. Bas -Y'ye bakar, yukari +Z. Govde boyu 2,8.
govde,R=kesit_govde("govde",[(-1.32,-.20,0,0),(-1.29,-.20,.15,.15),(-1.18,-.19,.29,.28),(-.98,-.14,.45,.41),(-.68,-.05,.63,.56),(-.32,.02,.77,.67),(.05,.05,.83,.72),(.40,.05,.80,.69),(.70,.05,.68,.57),(.93,.05,.50,.40),(1.10,.05,.33,.24),(1.25,.05,.22,.14),(1.42,.05,.16,.10),(1.50,.05,0,0)])
kuy,kP,kd,kn=yassi("kuyruk",(0,1.12,.20),(0,1.12,-.10),(0,2.22,.84),(0,2.22,-.70),.10,.13)
sirt,sP,sd,sn=yassi("sirt",(0,-.62,.50),(0,.74,.50),(0,.06,1.20),(0,1.02,1.02),.07,.14)
gog,gP,gd,gn=yassi("gogus",(.42,-.12,-.40),(.38,.34,-.42),(1.06,.10,-1.20),(.96,1.12,-1.00),.10,.13)
balik=birlestir([kuy,sirt,gog,aynala(gog),govde],"balik"); h=Heykel(balik); h.incel=False; h.remesh(.022); asama=[kopya(h,"1_kaba")]
# 2 ORAN: yuzgec uclarini az cek, aralarini az it, birlesimleri erit
for P,d,ucl,cuk,g in ((kP,kd,(.03,.5,.97),(.27,.73),.95),(sP,sd,(.06,.47,.88),(.27,.68),.62),(gP,gd,(.05,.5,.95),(.28,.72),.62)):
    for v in ucl: h.cek(P(1,v),d*.17*g,.27*g)
    for v in cuk: h.cek(P(1,v),-d*.15*g,.26*g)
h.yumusat((0,1.22,.05),.38,18); h.yumusat((.47,.12,-.52),.42,14)
for y in np.linspace(-.35,.75,6): h.yumusat((0,y,.80),.24,8)
h.remesh(.013); h.yumusat(w=np.clip(np.maximum.reduce([(h.v[:,1]-1.5)*3,(h.v[:,2]-.95)*5,(-h.v[:,2]-.82)*5]),0,1),tur=8); asama.append(kopya(h,"2_oran"))
# 3 IKINCIL: goz cukuru (once hafif kabart, sonra oy), agiz
gP0,_=h.yol([(.62,-.80,.20)]); gN=np.array([[.80,-.52,.30]])/np.linalg.norm([.80,-.52,.30]); goz=(gP0,gN)
h.kil(goz,.40,.035,.55); h.yumusat(gP0[0],.45,6); h.kil(goz,.33,-.17,.62); h.yumusat(gP0[0],.42,10)
agiz=h.yol([(0,-1.5,-.36),(.16,-1.45,-.355),(.31,-1.25,-.32),(.43,-1.02,-.235)])
ust=h.yol([(0,-1.5,-.27),(.16,-1.45,-.265),(.31,-1.25,-.225),(.40,-1.04,-.16)]); alt=h.yol([(0,-1.5,-.46),(.15,-1.4,-.455),(.28,-1.2,-.43)])
h.kil(ust,.13,.016,.1); h.kil(alt,.12,.010,.1); h.yumusat(PN=ust,r=.16,tur=6); h.yumusat(PN=alt,r=.16,tur=6); h.remesh(.011)
h.cizgi(agiz,.085,.062,.40,lambda t:np.clip((1-t)*5,0,1)**.5); h.cizgi(agiz,.05,.022,.35,lambda t:np.clip((1-t)*5,0,1))
kose=h.yol([(.415,-1.03,-.175),(.455,-.985,-.225),(.455,-.985,-.29)]); h.cizgi(kose,.055,.020,.25,lambda t:np.sin(np.pi*np.clip(t,.05,.95))); h.yumusat(PN=agiz,r=.10,tur=2); asama.append(kopya(h,"3_yuz"))
# 4 AYRINTI: solungac, pul, yuzgec cizgisi
h.remesh(.0085)
sol=h.yol([(3,-.36,.42),(3,-.22,.22),(3,-.17,-.02),(3,-.22,-.26),(3,-.35,-.44)],X)
h.kil(sol,.085,.035,.25,uc); h.yumusat(PN=sol,r=.11,tur=4); h.cizgi(sol,.05,-.018,.4,uc)
h.cizgi(h.yol([(3,-.29,.42),(3,-.15,.22),(3,-.10,-.02),(3,-.15,-.26),(3,-.28,-.44)],X),.06,.03,.3,uc)
pul=[];kenar=[]
for i in range(7):                                     # sira sira, tek siralar yarim adim kayik, kuyruga dogru kuculur
    y=.02+i*.145; k=1-.045*i; zc,hh=(np.interp(y,R[:,0],R[:,j]) for j in (1,2))
    for j in range(-4,5):
        z=(j+.5*(i%2))*.205*k
        if abs(z)<.70*hh and not (z<-.18 and y<.55):
            yy,zz,r=y+rng.normal(0,.005),zc+z+rng.normal(0,.005),.150*k*rng.uniform(.96,1.05); c=h.yol([(3,yy,zz)],X)
            if len(c[0]): pul.append((c,r)); kenar.append(h.yol([(3,yy+r*1.02*np.cos(a),zz+r*1.02*np.sin(a)) for a in np.radians(np.linspace(-78,78,9))],X))
H=h.ortustur(pul,.030)
w=np.zeros(len(h.v))
for k in kenar: i,t,*_=h._alan(k,.10); w[i]=np.maximum(w[i],yumusak(t))
h.yumusat(w=w,tur=2)
for k in kenar: h.cizgi(k,.034,.008,.2,lambda t:np.sin(np.pi*np.clip(t,.05,.95))**.6)
h.bvh=None
def damar(P,nn,vs,r,der,u0,u1):
    for v in vs:
        for s in (1,-1):
            if abs(nn[0])>.99 and s*nn[0]<0: continue  # orta duzlemdeki parcada diger yuzu simetri yapar
            uz=u1-(.10 if int(round(v*100))%2 else 0)
            h.cizgi(h.yol([P(u,.5+(v-.5)*(.80+.2*u)) for u in np.linspace(u0,uz,6)],nn*s),r,der,.3,lambda t:np.clip(t*5,0,1)*np.clip((1-t)*2.2,0,1))
damar(kP,kn,(.08,.20,.33,.45,.56,.68,.81,.92),.048,.030,.22,.93); damar(sP,sn,(.12,.27,.42,.57,.72,.86),.045,.026,.48,.93); damar(gP,gn,(.10,.24,.39,.53,.67,.80,.91),.046,.028,.38,.93); asama.append(kopya(h,"4_detay"))
# 5 GOZ (ayri nesne) ve BOYA
gz=kure("goz",(0,0,0),.305,96); a=np.empty(len(gz.data.vertices)*3,np.float32); gz.data.vertices.foreach_get('co',a); a=a.reshape(-1,3); q=np.arccos(np.clip(a[:,2]/.305,-1,1))
a*=(1+.092*plato(q/.62,.86))[:,None]; gz.data.vertices.foreach_set('co',a.ravel()); gz.data.materials.append(malzeme("beyaz",(.9,.9,.9),.08)); gz.data.materials.append(malzeme("siyah",(.004,.004,.004),.08))
for f in gz.data.polygons: f.material_index=int(np.arccos(min(1,f.center.normalized().z))<.42)
puruzsuz(gz); bak=Vector((.42,-.88,.10)).normalized(); gz.location=gP0[0]-gN[0]*.17; g2=gz.copy(); bpy.context.scene.collection.objects.link(g2); g2.location.x*=-1
gz.rotation_euler=bak.to_track_quat('Z','Y').to_euler(); g2.rotation_euler=Vector((-bak.x,bak.y,bak.z)).to_track_quat('Z','Y').to_euler()
v=h.v; ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); mix=lambda c,d,w:c*(1-w[:,None])+np.array(d)*w[:,None]
KIR,TUR,SAR=(.62,.018,.008),(.85,.17,.010),(.95,.46,.03); zc,hz,hx=(np.interp(v[:,1],R[:,0],R[:,k]) for k in (1,2,3))
dis=np.sqrt((v[:,0]/np.maximum(hx,.05))**2+((v[:,2]-zc)/np.maximum(hz,.05))**2); yz=np.maximum(ss(dis,1.12,1.55)*ss(v[:,1],-.62,-.35)*(v[:,1]<1.2),ss(v[:,1],1.3,2.0))
C=np.tile(KIR,(len(v),1)); C=mix(C,TUR,ss(-v[:,2],.30,.62)*.75*(1-yz)); C=mix(C,TUR,ss(yz,0,.6)); C=mix(C,SAR,ss(yz,.55,1)*.8); C=mix(C,TUR,np.clip(H/.030,0,1)**1.6*.8)
boya(balik,C)
for o in asama+[balik]: puruzsuz(o)
# 6 GORUNTU ve DENETIM
g=Goruntu(CIK); yakin=("yakin",(.70,-.70,.16),(.35,-.70,0),.42)
for o in asama: g.cek("asama_"+o.name,[o],[("a",UCCEYREK),("b",YAN)])
A=[("ucceyrek",UCCEYREK),("yan",YAN),("on",ON),yakin]; g.cek("gri",[asama[-1],gz,g2],A); g.cek("renk",[balik,gz,g2],A,renkli=True); denetim(balik)
for i,o in enumerate(asama): o.location.x=-(4-i)*3.2; o.hide_render=True
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(CIK,"balik.blend"))
