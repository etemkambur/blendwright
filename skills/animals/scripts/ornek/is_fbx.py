# 7 Unity FBX + dokular -> cikti/, geri okuma
import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
from rig import *; import shutil; from tur import AD
C=B+"/ag"; U=B+"/cikti"; os.makedirs(U,exist_ok=True); bpy.ops.wm.open_mainfile(filepath=C+("/yuz.blend" if os.path.exists(C+"/yuz.blend") else "/yuru.blend")); D=bpy.data.objects; o,o1,go,arm=[D[x] for x in(AD+'_LOD0',AD+'_LOD1',AD+'_Goz',AD+'_Iskelet')]; sc=bpy.context.scene; sc.render.fps=30; OL={}
for f in(AD+'_renk',AD+'_normal',AD+'_ao','Goz_renk'): shutil.copy(C+'/'+f+'.png',U)
for x in (o,o1,go): x.hide_render=False
def agiz_once(yol):
    """Agiz kapaliyken alt ve ust dudak noktalari ust uste: Unity eslemesi karisir (sahte 78 mm). Ilk olculen kare agiz acik olsun."""
    import json; J=json.load(open(yol)); s=[2,0,1,3]; J['klipler']=[dict(ad='',bas=0,kare=[J['kare'][i] for i in s],P=[J['P'][i] for i in s])]; J.pop('durus',None); json.dump(J,open(yol,'w'))
for a,ad in [(a,AD+'_'+a) for a in('Yuru','Kos','Yuz') if a in bpy.data.actions]:
    ac=bpy.data.actions[a]; arm.animation_data.action=ac; arm.animation_data.action_slot=ac.slots[0]; sc.frame_start,sc.frame_end=0,int(ac.frame_range[1]); fbx(U+'/'+ad+'.fbx',arm,[o,o1,go]); k=[0,12,32,60] if a=='Yuz' else [0,5,9]; unity_kontrol(U+'/'+ad+'_kontrol.json',o,ad+'.fbx',k); agiz_once(U+'/'+ad+'_kontrol.json') if a=='Yuz' else None; OL[ad]=[(f,(sc.frame_set(f),al(o))[1]) for f in k]; print(ad,'hiz %.3f m/sn'%ac.get('hiz_m_sn',0),'kare',sc.frame_end)
bpy.ops.wm.save_as_mainfile(filepath=U+'/'+AD+'.blend',copy=True)
# geri okuma: FBX'teki deri, Blender'daki ile ayni mi
for ad,L in OL.items():
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps=30; bpy.ops.import_scene.fbx(filepath=U+'/'+ad+'.fbx',anim_offset=0.); D=bpy.data.objects; q=D[AD+'_LOD0']; r=[]
    for f,P in L:
        bpy.context.scene.frame_set(f); e=q.evaluated_get(bpy.context.evaluated_depsgraph_get()); m=e.to_mesh(); R=np.array([e.matrix_world@v.co for v in m.vertices]); e.to_mesh_clear(); r.append(1000*np.abs(R-P).max() if len(R)==len(P) else -1)
    print('geri okuma',ad,'en cok fark mm',np.round(r,3),'kemik',len(next(x for x in D if x.type=='ARMATURE').data.bones),'malzeme',[m.name for m in q.data.materials])
