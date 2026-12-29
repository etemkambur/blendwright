# 8 mp4. arg: Yuru|Kos, tur
import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
import bpy, math, os, numpy as np; from mathutils import Vector; from tur import T as TR, AD as TA; k_=TR.S/.5; HD=Vector(TR.ORTA)*TR.S; HD.z*=.95; HD.y*=.75; UZ=2.7*TR.GEN*TR.S
C=B+"/ag"; bpy.ops.wm.open_mainfile(filepath=C+"/yuru.blend"); D=bpy.data.objects; sc=bpy.context.scene; o,go,arm=D[TA+'_LOD0'],D[TA+'_Goz'],D[TA+'_Iskelet']; D[TA+'_LOD1'].hide_render=True
for x in list(D):
    if x.type in('LIGHT','CAMERA'): D.remove(x)
AD=next((x for x in ('Yuru','Kos') if x in sys.argv),'Yuru'); CIK=B+dict(Yuru='/yuruyus.mp4',Kos='/kosu.mp4')[AD]; ac=bpy.data.actions[AD]; arm.animation_data.action=ac; arm.animation_data.action_slot=ac.slots[0]; N=int(ac.frame_range[1]); hiz=ac['hiz_m_sn']; TUR=int(sys.argv[-1]) if sys.argv[-1].isdigit() else 5; T=N*TUR
from bpy_extras import anim_utils
for fc in anim_utils.action_get_channelbag_for_slot(ac,ac.slots[0]).fcurves: fc.modifiers.new('CYCLES')
kok=D.new('kok',None); sc.collection.objects.link(kok); arm.parent=kok; go.parent=go.parent or arm
kam=D.new('k',bpy.data.cameras.new('k')); sc.collection.objects.link(kam); sc.camera=kam; kam.data.lens=60; kam.parent=kok
for f in (0,T): kok.location=(0,-hiz*f/30,0); kok.keyframe_insert('location',frame=f)
for f,a in ((0,-6),(T*.45,-6),(T*.75,-48),(T,-48)):
    a=math.radians(a); kam.location=(UZ*math.cos(a),HD.y+UZ*math.sin(a),1.5*TR.S); kam.rotation_euler=(HD-kam.location).to_track_quat('-Z','Y').to_euler(); kam.keyframe_insert('location',frame=f); kam.keyframe_insert('rotation_euler',frame=f)
for q in (kok,):
    for fc in anim_utils.action_get_channelbag_for_slot(q.animation_data.action,q.animation_data.action_slot).fcurves:
        for k in fc.keyframe_points: k.interpolation='LINEAR'
def mal(ad,c):
    m=bpy.data.materials.new(ad); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.9; return m
V=[];F=[];M=[]
for i in range(-12,60):
    y=(.25-.25*i)*k_; n=len(V); V+=[(-4,y,0),(4,y,0),(4,y-.25*k_,0),(-4,y-.25*k_,0)]; F.append((n,n+3,n+2,n+1)); M.append(i%2)
me=bpy.data.meshes.new('z'); me.from_pydata(V,[],F); me.flip_normals() if me.polygons[0].normal.z<0 else None; z=D.new('z',me); sc.collection.objects.link(z); me.materials.append(mal('z0',(.20,.27,.17))); me.materials.append(mal('z1',(.17,.235,.145))); me.polygons.foreach_set('material_index',M)
for g,e,a in (((50,0,50),2.6,8),((65,0,-60),.8,30),((-60,0,170),1.6,15)): l=bpy.data.lights.new('l','SUN'); l.energy=e; l.angle=math.radians(a); q=D.new('l',l); q.rotation_euler=[math.radians(v) for v in g]; sc.collection.objects.link(q)
w=sc.world or bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; next(x for x in w.node_tree.nodes if x.type=='BACKGROUND').inputs[0].default_value=(.30,.36,.42,1)
sc.render.engine='BLENDER_EEVEE'; sc.eevee.taa_render_samples=12; sc.view_settings.view_transform='Standard'; sc.render.resolution_x,sc.render.resolution_y=800,560; sc.render.resolution_percentage=100; sc.render.fps=30; sc.frame_start,sc.frame_end=0,T-1
s=sc.render.image_settings
try: s.media_type='VIDEO'
except Exception: pass
s.file_format='FFMPEG'; sc.render.ffmpeg.format='MPEG4'; sc.render.ffmpeg.codec='H264'; sc.render.ffmpeg.constant_rate_factor='HIGH'; sc.render.filepath=CIK; bpy.ops.render.render(animation=True); print('video',T,'kare',os.path.getsize(CIK)//1024,'KB')
