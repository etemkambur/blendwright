# 1 form: SDF -> form.blend + siluet sayfasi. arg: voksel (ayrintili), voksel (sade; 0 = yalniz bak, kaydetme), gorsel adi
import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
from form import *; import time; from sahne import *; from tur import T as TR; from bak import Bak
a=sys.argv[sys.argv.index('--')+1:]; t0=time.time(); temiz(); o=tek_parca(TR.kur(float(a[0])).ag('hayvan')); denetim(o)
if float(a[1])>0: s_=tek_parca(TR.kur(float(a[1]),False).ag('sade')); denetim(s_); bpy.ops.wm.save_as_mainfile(filepath=B+"/form.blend",compress=False)
gz=goz(TR.GOZ['c'],TR.GOZ['R'],TR.GOZ['bak'],**TR.GOZ_ON); print('form',time.time()-t0)
G=Bak(B+"/gorsel",orta=TR.ORTA,gen=TR.GEN); O=V3(TR.YUZ); G.kadraj['yuz']=((.6,-1,.15),O,TR.YUZ_GEN); G.kadraj['yuzon']=((0,-1,.02),O,TR.YUZ_GEN); G.kadraj['yuzyan']=((1,-.05,.02),O,TR.YUZ_GEN)
G.tablo(a[2] if len(a)>2 else 'f1',[[('yan','siluet'),('on','siluet'),('uc','siluet'),('uca','siluet')],[('yan','gri'),('on','gri'),('uc','gri'),('uca','gri')],[('yuz','gri'),('yuzon','gri'),('yuzyan','gri'),('alt','gri')]],[o]+gz)
