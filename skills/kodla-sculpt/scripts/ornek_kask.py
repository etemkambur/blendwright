"""Tam ornek: hazir kafaya kask. kabuk + panel + oluk + serit. Is klasorune kopyala, cokgenleri degistir:
blender -b --factory-startup -P ornek_kask.py -- <cikti klasoru> <ad> <kafa.blend> [kayit.blend]          (~1-3 dk; ayni anda en cok iki Blender)
Kafa dosyasi: ornek_kafa.py'nin kayit.blend ciktisi. Yalniz okunur; kayit.blend ayri bir ad olmali."""
import sys,os; sys.dont_write_bytecode=True; sys.path.insert(0,(__import__('os').environ.get('KODLA_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/kodla-sculpt/scripts'); from arac import *
CIK,AD,KAFA,*KAYIT=sys.argv[sys.argv.index("--")+1:]; CIK,KAFA=os.path.abspath(CIK),os.path.abspath(KAFA)
if KAYIT and os.path.abspath(KAYIT[0])==KAFA: raise SystemExit("kayit dosyasi kafa dosyasiyla ayni olamaz")
[os.makedirs(os.path.dirname(os.path.abspath(x)),exist_ok=True) for x in KAYIT]
bpy.ops.wm.open_mainfile(filepath=KAFA,load_ui=False); o=bpy.data.objects["kafa"]; H=[x for x in bpy.data.objects if x.type=="MESH"]; o.modifiers.clear(); h=Heykel(o)
if len(h.v)>600000: h=Heykel(kopya(h,"olcu")); h.remesh(.012)          # yogun kafada olcu icin seyrek kopya; asil kafaya dokunulmaz
VOX=.009; ic=(0,.05,.1)          # ic: kabugun ortasi; panel/oluk/dis_yol yalniz DISA bakan yuze islesin
P=lambda *q:[(0,y,z) for y,z in q]; Y=(1,0,0)          # yandan cizilen cokgen: (y,z)
# 1 bicim: kaskin kapladigi yer. Arka alt kenar enseye saplanmasin diye z=-.30'da biter
A=cokgen_alan(P((-3,.33),(-.52,.33),(-.47,-.05),(-.50,-.52),(-.20,-.66),(.12,-.50),(.30,-.36),(3,-.30),(3,3),(-3,3)),Y)
k=kabuk(h,A,kalin=.055,aralik=.045,dx=.011,pah=.016,yum=.10,taban=lambda p:yumru(p,(.56,.17,-.10),(.27,.40,.45)),ad="kask")          # yum: burun ve kulak kabuga cikmasin; taban: kulagin ustune dolgu
k.remesh(VOX); k.yumusat(w=np.ones(len(k.v)),tur=6)
# 2 buyuk parcalar, sonra oluklar
oluk(k,lambda p:A(p)-.062,.032,.016,ic)          # kenar seridi: sinirdan .062 iceride
tepe=bant_alan(dis_yol(k,P((-.80,.62),(-.45,1.12),(.15,1.22),(.75,.98),(1.0,.40)),ic)[0],.085); panel(k,tepe,.045,.035,ic); oluk(k,lambda p:tepe(p)+.016,.028,.012,ic)          # tepe ibigi
panel(k,cokgen_alan(P((-.36,-.16),(-.38,-.43),(-.19,-.53),(-.10,-.44),(-.13,-.16)),Y),.022,.035,ic)          # yanak plakasi
t=np.linspace(0,2*np.pi,40,endpoint=False); oluk(k,cokgen_alan([(0,.17+.20*np.cos(x),-.09+.22*np.sin(x)) for x in t],Y),.032,.018,ic)          # kulak kapagi
panel(k,cokgen_alan(P((-.42,.50),(.10,.50),(.55,.30),(.60,.62),(.15,.88),(-.35,.80)),Y),-.022,.035,ic)          # gomuk yan panel
# 3 son ag, denetim
k.remesh(VOX); k.yumusat(w=np.ones(len(k.v)),tur=3); denetim(k.o)
b=BVHTree.FromObject(h.o,bpy.context.evaluated_depsgraph_get())
def icinde(p):          # uc yone isin, tek sayida kesen cogunluksa iceride; en yakin yuzun yonune bakmak kulak kenarinda yanilir
    say=0
    for y in ((.31,.2,.93),(-.7,.6,.38),(.1,-.97,.2)):
        y=Vector(y).normalized(); q=Vector(p); n=0
        while (r:=b.ray_cast(q,y))[0] is not None: n+=1; q=r[0]+y*1e-5
        say+=n%2
    return say>=2
V=k.v[::7]; print("KASK kafanin icinde",sum(icinde(p) for p in V),"nokta, en yakin",round(min(b.find_nearest(Vector(p))[3] for p in V),3))          # 0 nokta; en yakin ~aralik
puruzsuz(k.o); m=malzeme("celik",(.30,.33,.38),.32); next(x for x in m.node_tree.nodes if x.type=="BSDF_PRINCIPLED").inputs["Metallic"].default_value=.85; k.o.data.materials.clear(); k.o.data.materials.append(m)
if h.o is not o: bpy.data.objects.remove(h.o)
if KAYIT: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(KAYIT[0]),compress=True)
c=(0,.05,.05); X=[("34",UCCEYREK,c,.8),("on",ON,c,.8),("yan",YAN,c,.8),("arka",(.6,.75,.3),c,.8)]; g=Goruntu(CIK,620,660)
g.cek(AD+"_gri",H+[k.o],X,kolon=4); g.cek(AD+"_ic",[k.o],[("alt34",(.5,-.6,-.6)),("34",UCCEYREK)],kolon=2); g.cek(AD+"_renkli",H+[k.o],X[:3],renkli=True,kolon=3)
