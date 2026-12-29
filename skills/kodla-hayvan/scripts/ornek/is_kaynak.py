import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
from oyun import *; from tur import T as TR, AD, olculer; from goruntu import Goruntu; import form
S=TR.S; C=B+"/ag"; bpy.ops.wm.open_mainfile(filepath=C+"/ag.blend"); low=bpy.data.objects[AD+'_LOD0']; [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o!=low]
with bpy.data.libraries.load(B+"/ayrinti.blend") as (a,b): b.objects=['hayvan']
high=b.objects[0]; bpy.context.scene.collection.objects.link(high); n=len(high.data.vertices); v=np.empty(n*3); high.data.vertices.foreach_get('co',v); high.data.vertices.foreach_set('co',v*S); high.data.update()
P=olculer()
F=Form(high); T=[(t,abs(t[0][-1,0])>.02,k) for t,k in zip(P['tutam'],P['kip'])]; gn=len(low.data.vertices); u0=sum(len(p.vertices)-2 for p in low.data.polygons)
t=tutam_kaynak(low,T,S,F); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True); low.select_set(True); bpy.context.view_layer.objects.active=low; bpy.ops.object.join(); kaynat(low,gn,F); print('UCGEN',u0,'->',sum(len(p.vertices)-2 for p in low.data.polygons))
bpy.ops.wm.save_as_mainfile(filepath=C+"/t_kaynak.blend",copy=True)
g=Goruntu(C,high); O=V3(TR.YUZ)*S; YA=TR.J['ar'][0][1]; g.kadraj.update(yuz=((.6,-1,.15),O,.42),yuzon=((0,-1,.02),O,.42),yanak=((1,-.5,.1),V3(.22,-.26,1.11)*S,.25),cene=((.6,-1,-.5),V3(.12,-.28,.95)*S,.25),gogus=((.3,-1,-.1),V3(0,-.2,.75)*S,.32),but=((1,.6,.1),V3(.1,YA+.07,.55)*S,.3),dirsek=((1,.6,0),V3(.1,0,.5)*S,.25),arkay=((.8,.8,.3),V3(.2,-.2,1.1)*S,.3))
g.tel(low,'t_tel','yuz','yuzon','yanak','cene','gogus','but','dirsek','arkay',kol=4)
