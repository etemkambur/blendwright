"""Tam ornek: insan gozu. blender -b --factory-startup -P ornek_goz.py -- <cikti klasoru> <tip> [kayit.blend]
Tipler: sade, genis, ortulu, yasli, kizgin, iri, kapali. Bir tip ~40 sn; ayni anda en cok uc tane calistir"""
import sys,os; sys.dont_write_bytecode=True; sys.path.insert(0,(__import__('os').environ.get('KODLA_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/kodla-sculpt/scripts'); from goz_cevresi import *
CIK,TIP,*KAYIT=sys.argv[sys.argv.index("--")+1:]; CIK=os.path.abspath(CIK); KAYIT=[os.path.abspath(x) for x in KAYIT]; [os.makedirs(os.path.dirname(x),exist_ok=True) for x in KAYIT]; temiz(); h=kafa()
S,N=goz_kur(h,TIP); c,R=S['c'],S['R']; e=(c[0],c[1]-R,c[2]); ic=(c[0]-R,c[1]-R*.75,c[2]-R*.1); dis=(c[0]+R*1.15,c[1]-R*.5,c[2])
g=Goruntu(CIK,900,760)
g.cek(TIP+"_gri",N,[("on",ON,e,.17),("3/4",UCCEYREK,e,.17),("ic kose",(.05,-1,.05),ic,.045),("dis kose",(.05,-1,.05),dis,.045)])          # renkli goruntu form hatasini saklar: once griye bak
g.cek(TIP+"_renkli",N,[("yuz",ON,(0,0,-.12),.64),("on",ON,e,.17)],renkli=True); denetim(h.o)
if KAYIT: bpy.ops.wm.save_as_mainfile(filepath=KAYIT[0],compress=True)
