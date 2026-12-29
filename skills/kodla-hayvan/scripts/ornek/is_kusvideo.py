# kus 5: tek mp4: bekle, sek, yuru, kalk, uc, kon, bekle -> kus.mp4. Klipler art arda tek 'Film' hareketine yazilir
import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
import bpy, math; from mathutils import Vector; from kus_tur import S,AD
bpy.ops.wm.open_mainfile(filepath=B+'/ag/kus_hareket.blend'); D=bpy.data.objects; sc=bpy.context.scene; arm=D[AD+'_Iskelet']; D[AD+'_LOD1'].hide_render=True
for x in list(D):
    if x.type in('LIGHT','CAMERA'): D.remove(x)
# akis: (hareket, tekrar, kare basina ilerleme H). Her kare klipten okunur, karakterin toplam yolu Root'a eklenir
AKIS=[('Bekle',1,0.),('Sek',1,0.),('Yuru',4,.19/12),('Kalk',1,0.),('Cirp',4,.075),('Kon',1,0.),('Bekle',.45,0.)]; F=[]; yol=Vector((0,0,0)); bas={}
def oku(ad,k):
    a=bpy.data.actions[ad]; arm.animation_data.action=a; arm.animation_data.action_slot=a.slots[0]; sc.frame_set(k); return {b.name:b.matrix_basis.copy() for b in arm.pose.bones}
RB=arm.data.bones['Root'].matrix_local.to_3x3()
for ad,tk,hz in AKIS:
    n=int(bpy.data.actions[ad].frame_range[1]); L=[oku(ad,k) for k in range(n+1)]; bas.setdefault(ad,len(F)); kk=RB@L[0]['Root'].translation; y0=yol.copy(); y0.z=0. if ad=='Kon' else y0.z; N=int(round(n*tk))
    for i in range(N):
        q={a:m.copy() for a,m in L[i%n].items()}; p=y0+Vector((0,-hz*S*i,0)); q['Root'].translation=RB.inverted()@(RB@q['Root'].translation+p); F.append((q,RB@q['Root'].translation))
    yol=y0+Vector((0,-hz*S*N,0))+(RB@L[-1]['Root'].translation if tk==1 else Vector((0,0,0)))
T=len(F); arm.animation_data.action=None; act=bpy.data.actions.new('Film'); arm.animation_data.action=act
for fr,(q,_) in enumerate(F):
    for b in arm.pose.bones:
        if b.name in q: b.rotation_mode='QUATERNION'; b.matrix_basis=q[b.name]; b.keyframe_insert('rotation_quaternion',frame=fr); (None if b.bone.use_connect else b.keyframe_insert('location',frame=fr))
# birlesme: ardisik iki karede Root sicramasi
sic=max((F[i+1][1]-F[i][1]).length for i in range(T-1))/S; print('film',T,'kare, Root kare basina en cok %.3f H'%sic); assert sic<.13
import numpy as np
R_=np.array([p for _,p in F]); w_=np.ones(25)/25; Y_=np.array([np.convolve(np.pad(R_[:,c],12,mode='edge'),w_,'valid') for c in range(3)]).T                      # kamera kusu yumusak izler
cam=D.new('k',bpy.data.cameras.new('k')); sc.collection.objects.link(cam); cam.data.lens=60; sc.camera=cam
for fr in range(T):
    u=fr/T; a=math.radians(38+34*math.sin(math.pi*u)); z=Y_[fr][2]/S; uz=4.3+1.2*min(z,1); h=Vector(Y_[fr])+Vector((0,.05,.62))*S; cam.location=h+Vector((uz*S*math.sin(a),-uz*S*math.cos(a),(.72-.35*min(z,1))*S)); cam.rotation_euler=(h-cam.location).to_track_quat('-Z','Y').to_euler(); cam.keyframe_insert('location',frame=fr); cam.keyframe_insert('rotation_euler',frame=fr)
me=bpy.data.meshes.new('z'); me.from_pydata([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[],[(0,1,2,3)]); z=D.new('z',me); sc.collection.objects.link(z); m=bpy.data.materials.new('z'); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); ch=m.node_tree.nodes.new('ShaderNodeTexChecker'); ch.inputs['Scale'].default_value=1/(.5*S); ch.inputs['Color1'].default_value=(.24,.30,.20,1); ch.inputs['Color2'].default_value=(.205,.265,.17,1); gx=m.node_tree.nodes.new('ShaderNodeNewGeometry'); m.node_tree.links.new(gx.outputs['Position'],ch.inputs['Vector']); m.node_tree.links.new(ch.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.95; me.materials.append(m)
for g,e,a in (((50,0,50),2.6,8),((65,0,-60),.8,30),((-60,0,170),1.4,15)): l=bpy.data.lights.new('l','SUN'); l.energy=e; l.angle=math.radians(a); q=D.new('l',l); q.rotation_euler=[math.radians(v) for v in g]; sc.collection.objects.link(q)
w=sc.world or bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; next(x for x in w.node_tree.nodes if x.type=='BACKGROUND').inputs[0].default_value=(.36,.43,.50,1)
sc.render.engine='BLENDER_EEVEE'; sc.eevee.taa_render_samples=12; sc.view_settings.view_transform='Standard'; sc.render.resolution_x,sc.render.resolution_y=800,600; sc.render.resolution_percentage=100; sc.render.fps=30; sc.frame_start,sc.frame_end=0,T-1; s=sc.render.image_settings
s.file_format='PNG'
for i,fr in enumerate((bas['Yuru']+6,bas['Kalk']+5,bas['Kalk']+13,bas['Cirp']+3,bas['Kon']+20,bas['Kon']+28)): sc.frame_set(fr); sc.render.filepath=B+'/gorsel/_v%d.png'%i; bpy.ops.render.render(write_still=True)
try: s.media_type='VIDEO'
except Exception: pass
s.file_format='FFMPEG'; sc.render.ffmpeg.format='MPEG4'; sc.render.ffmpeg.codec='H264'; sc.render.ffmpeg.constant_rate_factor='HIGH'; sc.render.filepath=B+'/kus.mp4'; bpy.ops.render.render(animation=True); print('video',T,'kare',os.path.getsize(B+'/kus.mp4')//1024,'KB')
