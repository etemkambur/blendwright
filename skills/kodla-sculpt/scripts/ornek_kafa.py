"""Tam ornek: oranli kafa + burun, kulak, agiz, goz = butun yuz. Is klasorune kopyala, TIP ve EK satirlarini degistir:
blender -b --factory-startup -P ornek_kafa.py -- <cikti klasoru> <ad> [kayit.blend]          (~3-7 dk; ayni anda en cok iki Blender)"""
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,(__import__('os').environ.get('KODLA_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/kodla-sculpt/scripts'); from kafa_yuz import *
TIP="erkek"          # erkek, koseli, kadin, yuvarlak, uzun, yasli; bkz. references/kafa.md. "etut" = duz yuzeyli calisma kafasi
EK=dict()            # orn. dict(burun=("kemerli",dict(kemer=.020)), kafa=dict(yanak=.9), sekil=dict(cene=1.05), iris=(.06,.16,.22))
CIK,AD,*KAYIT=sys.argv[sys.argv.index("--")+1:]; CIK=os.path.abspath(CIK); KAYIT=[os.path.abspath(x) for x in KAYIT]; [os.makedirs(os.path.dirname(x),exist_ok=True) for x in KAYIT]; temiz(); g=Goruntu(CIK,760,860)
if TIP=="etut": h=kafa_kur(duzlem=0); duzlemle(h,1,yum=2); N=[h.o]; puruzsuz(h.o)
else: h,N=yuz_kur(TIP,**EK)
if KAYIT: bpy.ops.wm.save_as_mainfile(filepath=KAYIT[0],compress=True)          # goruntuden once: bellek yetmezse kurulan yuz kaybolmaz
g.cek(AD+"_gri",[h.o],GRI_ACI,kolon=4)          # once gri: form hatasi renkte saklanir
if TIP!="etut":
    G=(.20,-.75,.02); g.cek(AD+"_renkli",N,RENK_ACI+[('goz',ON,G,.14),('goz34',UCCEYREK,G,.14),('agiz34',UCCEYREK,(0,-.80,-.55),.26),('burun_alt',(.75,-.45,-.62),(.13,-.86,-.38),.12),('burun_yan',(-1,-.25,-.05),(-.12,-.86,-.36),.16),('agiz_alttan',(0,-.75,-.66),(0,-.85,-.60),.17)],renkli=True,kolon=4)
denetim(h.o)
if TIP!="etut":          # agiz cizgisinde ters donmus yuz = yirtik gorunumu
    m=h.o.data; n=len(m.polygons); c=np.empty(n*3,np.float32); r=c.copy(); m.polygons.foreach_get('center',c); m.polygons.foreach_get('normal',r); c=c.reshape(-1,3); r=r.reshape(-1,3)
    print('DUDAK ters',int(((np.abs(c[:,0])<.26)&(c[:,1]<-.62)&(np.abs(c[:,2]+.612)<.12)&(r[:,1]>.2)).sum()),'(0 olmali)',flush=True)
