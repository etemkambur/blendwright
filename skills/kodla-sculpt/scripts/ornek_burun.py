"""Tam ornek: burun, kulak, agiz ve gozle butun yuz. Is klasorune kopyala, asagidaki dort satiri degistir:
blender -b --factory-startup -P ornek_burun.py -- <cikti klasoru> <ad> [kayit.blend]          (~2-5 dk; ayni anda en cok iki Blender)"""
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,(__import__('os').environ.get('KODLA_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/kodla-sculpt/scripts'); from burun import *
BURUN=("sade",dict())          # tip, ek ayarlar; bkz. references/burun.md. Yasli yuzde dordu de "yasli"
KULAK=("sade",dict())          # orn. biraz kepce: dict(don=36,y_sirt=.029)
AGIZ=("sade",dict())
GOZ=("sade",dict())
CIK,AD,*KAYIT=sys.argv[sys.argv.index("--")+1:]; CIK=os.path.abspath(CIK); KAYIT=[os.path.abspath(x) for x in KAYIT]; [os.makedirs(os.path.dirname(x),exist_ok=True) for x in KAYIT]; temiz(); h=kafa_yalin(); B=burun_kur(h,BURUN[0],**BURUN[1]); K=kulak_kur(h,KULAK[0],**KULAK[1]); A=agiz_kur(h,AGIZ[0],**AGIZ[1]); puruzsuz(h.o)          # sira sabit: burun, kulak, agiz, goz, boyalar
c=(.13,-.86,-.38); e=(0,-.90,-.24); k=(.75,.19,-.13); g=Goruntu(CIK,900,760)
YAKIN=[('altyan',(.75,-.45,-.62),c,.10),('arka',(.55,.0,-.85),(.15,-.84,-.40),.07),('kanat',(.95,-.55,-.05),c,.11),('dipten',(0,-.42,-.95),(0,-.90,-.38),.14)]
DIGER=[('agiz',UCCEYREK,(0,-.86,-.61),.20),('kulak',(1,0,0),k,.31),('kulak_on',(.8,-.75,.05),k,.31),('kulak_arka',(.45,1,.1),k,.31)]
g.cek(AD+"_gri",[h.o],[('on',ON,e,.24),('3/4',UCCEYREK,e,.24),('yan',YAN,e,.24)]+YAKIN+DIGER,kolon=4); kirik(h.o)          # once gri: dikis ve tirtik renkte saklanir, onden hic gorunmez
S,N=goz_kur(h,GOZ[0],**GOZ[1]); dudak_boya(h,A); burun_boya(h,B); kulak_boya(h,K)
g.cek(AD+"_renkli",N,[('yuz',ON,(0,0,-.12),.64),('3/4',UCCEYREK,(0,-.2,-.12),.60),('yuz_yan',YAN,(0,-.35,-.15),.60),('on',ON,e,.24),('3/4y',UCCEYREK,e,.24),('yan',YAN,e,.24)]+YAKIN[::3],renkli=True,kolon=4); denetim(h.o)
if KAYIT: bpy.ops.wm.save_as_mainfile(filepath=KAYIT[0],compress=True)
