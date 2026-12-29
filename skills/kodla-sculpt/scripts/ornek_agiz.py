"""Tam ornek: agiz ve dudak. blender -b --factory-startup -P ornek_agiz.py -- <cikti klasoru> <agiz tipi> <goz tipi> [kayit.blend]
Agiz tipleri: sade, dolgun, ince, genis, gulen, asik, yasli. Onayli yuzlerde goz 'sade', yasli agizda 'yasli'. Bir tip ~1,5 dk; ayni anda en cok uc tane calistir"""
import sys,os; sys.dont_write_bytecode=True; sys.path.insert(0,(__import__('os').environ.get('KODLA_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/kodla-sculpt/scripts'); from agiz import *
CIK,TIP,GOZ,*KAYIT=sys.argv[sys.argv.index("--")+1:]; CIK=os.path.abspath(CIK); KAYIT=[os.path.abspath(x) for x in KAYIT]; [os.makedirs(os.path.dirname(x),exist_ok=True) for x in KAYIT]; temiz(); h=kafa(); A=agiz_kur(h,TIP); puruzsuz(h.o)
e=(0,-.83,-.62); k=(A['en'],-.75,A['z']+A['kose_z']); g=Goruntu(CIK,900,760)
g.cek(TIP+"_gri",[h.o],[("on",ON,e,.19),("3/4",UCCEYREK,e,.19),("yan",YAN,e,.19),("kose",UCCEYREK,k,.05)])          # once gri: kose ve oluk hatasi renkte saklanir
S,N=goz_kur(h,GOZ); dudak_boya(h,A)          # sira sabit: agiz, goz, dudak boyasi
g.cek(TIP+"_renkli",N,[("yuz",ON,(0,-.3,-.22),.50),("on",ON,e,.19),("3/4",UCCEYREK,e,.19)],renkli=True,kolon=3); denetim(h.o)
if KAYIT: bpy.ops.wm.save_as_mainfile(filepath=KAYIT[0],compress=True)
