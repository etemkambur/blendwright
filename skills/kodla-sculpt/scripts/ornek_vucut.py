"""Tam ornek: vucut (kafa ve el yok). Is klasorune kopyala, TIP ve EK satirlarini degistir:
blender -b --factory-startup --python-exit-code 1 -P ornek_vucut.py -- <cikti klasoru> <ad> [kayit.blend]          (~2-5 dk; ayni anda en cok iki Blender)"""
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,(__import__('os').environ.get('KODLA_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/kodla-sculpt/scripts'); import bpy; from vucut import *; from sahne import temiz, Goruntu, denetim, ON, UCCEYREK, YAN
TIP="sade"          # sade, kasli, ince, kilolu, kadin, yasli; bkz. references/vucut.md
EK=dict()           # orn. dict(boy=1.68, kalca=1.10, bel=.90)
M=4                 # 4 son is (~.5 milyon nokta), 3 deneme, 5 cok yakin plan (~.9 milyon)
CIK,AD,*KAYIT=sys.argv[sys.argv.index("--")+1:]; CIK=os.path.abspath(CIK); KAYIT=[os.path.abspath(x) for x in KAYIT]; [os.makedirs(os.path.dirname(x),exist_ok=True) for x in KAYIT]; temiz(); h=vucut_kur(TIP,M,ad="vucut_"+AD,**EK); o=h.o; s=h.A["boy"]/1.80
print("AYAR",{k:v for k,v in h.A.items() if v!=B0[k]},flush=True); denetim(o); L=kirik(o,50,False); print("KIRIK",len(L),L[:6],"(en cok birkac, yalniz ayak parmagi arasinda, z<.02)",flush=True)
if KAYIT: bpy.ops.wm.save_as_mainfile(filepath=KAYIT[0],compress=True)          # goruntuden once: bellek yetmezse kurulan vucut kaybolmaz
P=lambda *q: tuple(c*s for c in q); g=Goruntu(CIK,620,1000); c=P(0,0,.775); k=.86*s; A34,ARKA=(.6,.78,.15),(0,1,.02); GENEL=[("on",ON,c,k),("34",UCCEYREK,c,k),("yan",YAN,c,k),("a34",A34,c,k),("arka",ARKA,c,k)]
g.cek(AD+"_gri",[o],GENEL,kolon=5); g.sc.render.resolution_x=g.sc.render.resolution_y=700
G,O,D,F,K=P(0,-.03,1.32),P(.17,0,1.37),P(.108,0,.50),P(.12,-.06,.05),P(0,0,.88); q=lambda ad,yon,c,k: (ad,yon,c,k*s)
g.cek(AD+"_yakin",[o],[q("govde_on",ON,G,.34),q("govde_34",UCCEYREK,G,.34),q("govde_arka",ARKA,G,.34),q("koltuk_on",(.25,-.9,-.15),O,.20),q("koltuk_alt",(.25,-.6,-.75),O,.22),q("koltuk_arka",(.3,.9,-.1),O,.22),q("kasik_on",ON,K,.24),q("kalca_a34",A34,K,.28),q("kasik_alt",(.3,-.5,-.7),K,.24),q("diz",(.4,-1,.05),D,.18),q("ayak_34",(.7,-.7,.4),F,.17),q("ayak_ust",(.05,-.35,1),F,.17)],kolon=4)
g.sc.render.resolution_x,g.sc.render.resolution_y=620,1000; vucut_boya(h); g.cek(AD+"_renkli",[o],GENEL[:4],renkli=True,kolon=4)          # boya: ten + duz sort, yalniz onizleme
