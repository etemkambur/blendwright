"""Tam ornek: insan eli. Is klasorune kopyala, TIP_, POZ_, EK ve SOL satirlarini degistir:
blender -b --factory-startup --python-exit-code 1 -P ornek_el.py -- <cikti klasoru> <ad> [kayit.blend]          (~3-5 dk; ayni anda en cok uc Blender)"""
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,(__import__('os').environ.get('KODLA_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/kodla-sculpt/scripts'); from el import *
TIP_="sade"          # sade, ince (kadin), kalin, yasli
POZ_="rahat"         # rahat, yumruk, isaret
EK=dict()            # orn. dict(olcek=1.05, tirnak_boy=1.2, damar=1); bkz. references/el.md
SOL=False            # True: sol el
CIK,AD,*KAYIT=sys.argv[sys.argv.index("--")+1:]; CIK=os.path.abspath(CIK); KAYIT=[os.path.abspath(x) for x in KAYIT]; [os.makedirs(os.path.dirname(x),exist_ok=True) for x in KAYIT]; temiz(); h=el_kur(TIP_,POZ_,**EK); c=h.A["olcek"]; kirik_el(h); denetim(h.o)
el_boya(h,DERI_TIP[TIP_]); o=sol_el(h) if SOL else h.o; x=-1 if SOL else 1
if KAYIT: bpy.ops.wm.save_as_mainfile(filepath=KAYIT[0],compress=True)          # goruntuden once: bellek yetmezse kurulan el kaybolmaz
v=h.v; b=15.2*2/np.linalg.norm(v.max(0)-v.min(0)); g=Goruntu(CIK,640,720); q=lambda L:[(a,(x*y[0],y[1],y[2]),(x*m[0]*c,m[1]*c,m[2]*c),k*c*b) for a,y,m,k in L]; C=(0,-2.4,7.2)
g.cek(AD+"_gri",[o],q(TAM),kolon=4)
Y=[("avuctan",(0,-1,.05),(.2,-3,7.2),.42),("basparmak",BP,C,.42),("34avuc",(.65,-.75,.25),C,.42),("34serce",(-.7,-.7,.25),C,.42)] if POZ_!="rahat" else YAKIN+[("parmak_avuc",(0,-1,.12),(-.2,-2,12.2),.42),("parmak_bp",BP,(0,-2.4,12.2),.42),("parmak_serce",SER,(0,-2.4,11.6),.42),("avuc_ici",AVUCTAN,(.1,-1,5),.42)]
g.cek(AD+"_yakin",[o],q(Y),kolon=4); g.cek(AD+"_renkli",[o],q([TAM[i] for i in (0,1,2,5)]),renkli=True,kolon=4)
