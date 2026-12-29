"""Erkek yuzu ornegi. blender -b --factory-startup -P ornek_erkek_yuz.py -- <cikti klasoru>   (~2-3 dk)
Kopyala, GOVDE ve GOZ satirlarini degistir. Cikti: kafa.blend, gri.png, renkli.png, goz.png"""
import sys,os; sys.dont_write_bytecode=True; sys.path.insert(0,os.environ['BLENDWRIGHT_SKILLS'] + '/sculpt/scripts' if os.environ.get('BLENDWRIGHT_SKILLS') else os.path.dirname(os.path.abspath(__file__)))
from erkek_yuz import *
cik=os.path.abspath(sys.argv[sys.argv.index('--')+1]); os.makedirs(cik,exist_ok=True)
GOVDE_EK={}          # or. dict(sakal=.2, burun=dict(kemer=.02), parca=dict(elmacik=.03)) ; adlar references/kafa.md
GOZ_EK={}            # or. dict(iris=(.06,.16,.22))
temiz(); o,N,c=erkek_yuz(GOVDE_EK,GOZ_EK)
r=denetim(o); assert r['parca']==1 and r['acik_kenar']==0,r
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(cik,'kafa.blend'),compress=False)
g=Goruntu(cik); g.cek('gri',N,[(x[0],x[1],(0,0,-.22) if x[0]!='ust' else x[2],.82) for x in GRI_ACI],kolon=4); g.cek('renkli',N,[(x[0],x[1],(0,0,-.10),.72) for x in RENK_ACI],renkli=True)
g.cek('goz',N,[('iki',(0,-1,.02),(0,-.75,c[2]),.26),('34',(.6,-.78,.05),(c[0]*.6,-.75,c[2]),.20)],renkli=True); print('BITTI',cik,flush=True)
