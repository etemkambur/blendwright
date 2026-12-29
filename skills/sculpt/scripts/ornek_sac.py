"""Tam ornek: hazir bir kafaya sac, kas ve sakal. Is klasorune kopyala, SAC_ / KAS_ / SAKAL_ satirlarini degistir:
blender -b --factory-startup -P ornek_sac.py -- <cikti klasoru> <ad> <kafa.blend> [kayit.blend]          (~3-10 dk; ayni anda en cok uc Blender)
Kafa dosyasi: ornek_erkek_yuz.py'nin kafa.blend ya da ornek_kafa.py'nin kayit.blend ciktisi. Dosya yalniz okunur; kayit.blend ayri bir ad olmali."""
import sys,os; sys.dont_write_bytecode=True; sys.path.insert(0,(__import__('os').environ.get('BLENDWRIGHT_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/sculpt/scripts'); from sac import *
SAC_=("kisa",dict(renk="kahve"))            # daha uzun: ("uzun",dict(renk="kumral",uc=-1.60)).  Tipler: kisa, yana, uzun, dalgali, topuz, atkuyrugu; None = sacsiz. Renkler: RENK (siyah, koyu, kahve, kumral, sari, kizil, kir) ya da (r,g,b)
KAS_=("dogal",dict(renk="koyu"))            # dogal, kalin, ince; None = kafadaki boyali kas kalir
SAKAL_=None                                 # ("kisa",dict(renk="kahve")), ("tam",...) ya da yalniz biyik: ("biyik",...)
CIK,AD,KAFA,*KAYIT=sys.argv[sys.argv.index("--")+1:]; CIK,KAFA=os.path.abspath(CIK),os.path.abspath(KAFA)
if KAYIT and os.path.abspath(KAYIT[0])==KAFA: raise SystemExit("kayit dosyasi kafa dosyasiyla ayni olamaz")
[os.makedirs(os.path.dirname(os.path.abspath(x)),exist_ok=True) for x in KAYIT]
bpy.ops.wm.open_mainfile(filepath=KAFA,load_ui=False); kafa=bpy.data.objects["kafa"]; H=[o for o in bpy.data.objects if o.type=="MESH"]; uc=(SAC_ or ('',{}))[1].get('uc',-1.45); Y=Kafa(kafa,lo=(-1.2,-1.35,min(-1.75,uc-.45))); N=[]
if SAC_: N+=sac_kur(Y,SAC_[0],**SAC_[1])
if KAS_: N+=kas_kur(Y,KAS_[0],**KAS_[1])
if SAKAL_: N+=sakal_kur(Y,SAKAL_[0],**SAKAL_[1])
for o in N: denetim(o)          # her parca: parca 1, acik_kenar 0, sifir_yuz 0
kontrol(Y,N,[o for o in H if o.name.split(".")[0]=="goz"])          # deri_nokta disinda hepsi 0; sifir olmasi bitti demek degil, goruntulere bak
if KAYIT: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(KAYIT[0]),compress=True)
c=(0,0,-.05); m=.66; UZUN=bool(SAC_) and SAC[SAC_[0]].get("uc",0)<-1.2; g=Goruntu(CIK,620,660)
if UZUN: c,m=(0,0,-.22+(uc+1.45)*.5),.86-(uc+1.45)*.3          # uzun sac omza iner
UZAK=[("on",ON,c,m),("34",UCCEYREK,c,m),("34sol",(-.6,-.78,.22),c,m),("yan",YAN,c,m),("arka",(0,1,.05),c,m),("arka34",(.7,.7,.15),c,m),("ust",(0,-.02,1),(0,.05,0),m),("alt34",(.6,-.7,-.45),c,m)]
YAKIN=[("cizgi",(.25,-.95,.35),(.1,-.65,.65),.30),("sakak",(.85,-.6,.1),(.6,-.2,.15),.27),("kulak",(1,.25,.05),(.65,.2,.05),.27),("kulakarka",(.75,.8,-.1),(.6,.4,-.1),.27),("ense",(.15,1,-.15),(0,.7,-.25),.33),("tepe",(.1,.6,.9),(0,.5,.8),.36)]
if UZUN: YAKIN+=[("omuz",(.45,-.85,.35),(.45,-.1,uc+.12),.42),("uc",(.3,.95,.05),(.1,.6,uc+.15),.55),("ucalt",(.5,-.6,-.6),(.1,.2,uc),.60)]          # uclar omza batiyor mu, bustun altindan cikiyor mu
SAKALY=[("on",ON,(0,-.8,-.45),.34),("34",UCCEYREK,(.2,-.6,-.45),.36),("yan",YAN,(.4,-.4,-.5),.38),("alt",(.35,-.6,-.75),(0,-.55,-.85),.38)]
g.cek(AD+"_gri",H+N,UZAK,kolon=4)          # once gri: delik ve kask kenari renkte saklanir
if SAC_: g.cek(AD+"_yakin",H+N,YAKIN,kolon=3)
if SAKAL_: g.cek(AD+"_sakal",H+N,SAKALY,kolon=4)
if KAS_: g.cek(AD+"_kas",H+N,[("on",(.15,-1,.1),(0,-.8,.10),.36),("34",(.75,-.7,.1),(.35,-.75,.12),.20)],kolon=2)
g.cek(AD+"_renkli",H+N,[UZAK[0],UZAK[1],UZAK[3],UZAK[4]],renkli=True,kolon=4)
