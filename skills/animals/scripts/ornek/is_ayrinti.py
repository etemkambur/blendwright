# 2 sculpt + kurk -> ayrinti.blend. arg: gorsel adi
import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
from form import *; import time; from sahne import *; from bak import Bak; from kurk import *; from tur import T as TR
a=sys.argv[sys.argv.index('--')+1:]; t0=time.time(); bpy.ops.wm.open_mainfile(filepath=B+"/form.blend"); o=tek_parca(bpy.data.objects['hayvan']); disa_cevir(o.data); h=Heykel(o); rng=np.random.default_rng(5)
h.yumusat(w=np.ones(len(h.v)),tur=3)
TR.yuz(h); KY=TR.KY                                             # agiz, burun, yumusatma; kurk yon kilavuzu: tur dosyasinda
kp=[k[0] for k in KY]; ky=[k[1] for k in KY]
PR=dict(p.split('=') for p in a[1:]); pf=lambda k,d:float(PR.get(k,d))
H=np.zeros(len(h.v)); n=0
for maske,L,oran,ara,yuk,oyn in TR.KURK:
    isler=dok(h,aday(h,maske,rng,5000),kp,ky,lambda v:np.full(len(v),L),rng,oran=pf('oran',oran),ara=pf('ara',ara),oynat=pf('oynat',oyn)); H=np.maximum(H,tutam_bas(h,isler,yuk)); n+=len(isler)
print('tutam',n); h.yumusat(w=(H>0)*1.,tur=2)
o.data.attributes.new('kabartma','FLOAT','POINT').data.foreach_set('value',H.astype(np.float32)); h.nor()
gz=goz(TR.GOZ['c'],TR.GOZ['R'],TR.GOZ['bak'],**TR.GOZ_ON)
bpy.ops.wm.save_as_mainfile(filepath=B+"/ayrinti.blend"); print('ayrinti',time.time()-t0)
O=V3(TR.YUZ); g=Bak(B+"/gorsel",orta=TR.ORTA,gen=TR.GEN); g.kadraj['yuz']=((.6,-1,.15),O,TR.YUZ_GEN); g.kadraj['yuzon']=((0,-1,.02),O,TR.YUZ_GEN); g.kadraj['yuzyan']=((1,-.05,.02),O,TR.YUZ_GEN); g.kadraj['sirt']=((.7,.6,1),V3(0,.2,.9),1.1); g.kadraj['gogus']=((.7,-1,-.1),V3(0,-.2,.8),.8)
g.tablo(a[0],[[('yan','gri'),('uc','gri'),('on','gri'),('uca','gri')],[('yuzyan','gri'),('yuz','gri'),('sirt','gri'),('gogus','gri')]],[o]+gz)
