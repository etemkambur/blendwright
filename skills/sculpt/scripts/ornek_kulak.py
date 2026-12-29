"""Tam ornek: kulak. blender -b --factory-startup -P ornek_kulak.py -- <cikti klasoru> <kulak tipi> <goz tipi> [kayit.blend]
Kulak tipleri: sade, kepce, kucuk, buyuk, yapisik, yasli, sivri. Yasli kulakta goz ve agiz da 'yasli'. Bir tip ~3 dk; ayni anda en cok iki tane calistir"""
import sys,os; sys.dont_write_bytecode=True; sys.path.insert(0,(__import__('os').environ.get('BLENDWRIGHT_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/sculpt/scripts'); from kulak import *
CIK,TIP,GOZ,*KAYIT=sys.argv[sys.argv.index("--")+1:]; CIK=os.path.abspath(CIK); KAYIT=[os.path.abspath(x) for x in KAYIT]; [os.makedirs(os.path.dirname(x),exist_ok=True) for x in KAYIT]; temiz(); h=kafa_kulaksiz(); K=kulak_kur(h,TIP); A=agiz_kur(h,'yasli' if TIP=='yasli' else 'sade'); puruzsuz(h.o)          # sira sabit: kulak, agiz, goz, boyalar
c=(.75,.19,-.13+.05*(TIP=='sivri')-.03*(TIP=='yasli')); r=.31+.05*(TIP in('sivri','buyuk','yasli')); YAKIN=[('yan',(1,0,0),c,r),('34on',(.8,-.75,.05),c,r),('arka',(.45,1,.1),c,r)]; g=Goruntu(CIK,900,760)
g.cek(TIP+"_gri",[h.o],YAKIN,kolon=3)          # once gri: tirtik ve dikis renkte saklanir
S,N=goz_kur(h,GOZ); dudak_boya(h,A); kulak_boya(h,K)
g.cek(TIP+"_renkli",N,[("yuz",ON,(0,0,-.12),.66),("3/4",UCCEYREK,(0,-.1,-.12),.66),("yuz_yan",YAN,(0,-.15,-.15),.70)]+YAKIN,renkli=True,kolon=3); denetim(h.o)
if KAYIT: bpy.ops.wm.save_as_mainfile(filepath=KAYIT[0],compress=True)
