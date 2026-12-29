# 4 UV, bake, renk -> ag/pismis.blend. arg: boy, gorsel no
import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
from oyun import *; from tur import T as TR, AD, olculer, boya; import time, pisir as ps; from uv import *; from bak import Bak; from sahne import kure, malzeme; import sahne, form
arg=sys.argv[sys.argv.index('--')+1:]; S=TR.S; BOY=int(arg[0]); t0=time.time(); C=B+"/ag"
bpy.ops.wm.open_mainfile(filepath=C+"/ag.blend"); low0,low1=bpy.data.objects[AD+'_LOD0'],bpy.data.objects[AD+'_LOD1']; [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o not in (low0,low1)]
with bpy.data.libraries.load(B+"/ayrinti.blend") as (a,b): b.objects=['hayvan']
high=b.objects[0]; bpy.context.scene.collection.objects.link(high)
# yalniz olculer: 0 maliyetli Alan
P=olculer(); BO=boya()
n=len(high.data.vertices); v=np.empty(n*3); high.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); N=np.empty(n*3); high.data.vertex_normals.foreach_get('vector',N); N=N.reshape(-1,3); kab=np.empty(n); high.data.attributes['kabartma'].data.foreach_get('value',kab)
R=BO.renkler(v,N,kab,P); sahne.boya(high,R,.7); high.data.vertices.foreach_set('co',(v*S).ravel()); high.data.update()
# tutamlar: govdede acilan delikten cikar, yuzeye kaynar (kabuk olarak saplanirsa dikis ve baska renkte iz birakir)
TU=[(t,abs(t[0][-1,0])>.02,k) for t,k in zip(P['tutam'],P['kip'])]; govde_n=len(low0.data.vertices); FY=Form(high); tu0=tutam_kaynak(low0,TU,S,FY)
def birlestir(a,b):
    bpy.ops.object.select_all(action='DESELECT'); b.select_set(True); a.select_set(True); bpy.context.view_layer.objects.active=a; bpy.ops.object.join(); return a
birlestir(low0,tu0); s_=[]; ac(low0,cozunurluk=BOY,pay=6); s_+=uv_denetle(low0,BOY,6,resim=C+'/uv.png')
# uzak surum: govde UV'si kafesten, tutamlar aynen
g=low0.copy(); g.data=low0.data.copy(); bpy.context.scene.collection.objects.link(g); tt=low0.copy(); tt.data=low0.data.copy(); bpy.context.scene.collection.objects.link(tt)      # uzakta tutam kabuk kalir: kokunu 6 mm iceri al
for o,f in ((g,lambda i:i>=govde_n),(tt,lambda i:i<govde_n)): bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[x for x in bm.verts if f(x.index)],context='VERTS'); bm.to_mesh(o.data); bm.free()
kok_iceri(tt,.012*S); uv_tasi(g,low1); bpy.data.objects.remove(g); n1=len(low1.data.vertices); birlestir(low1,tt); low0['govde_n']=kaynat(low0,govde_n,FY); low1['govde_n']=n1
s_+=ps.hepsi(low0,high,C,AD,BOY,uzak=low1); kf=ps.kafes(low0,high); im=renk_pisir(low0,high,AD,C,BOY,kf)
# renk goruntusu: dogrusal veriyi sRGB png olarak yaz
a=np.array(im.pixels[:],dtype=np.float32).reshape(BOY,BOY,-1); ai=bpy.data.images.load(C+'/'+AD+'_ao.png'); k=np.array(ai.pixels[:],dtype=np.float32).reshape(ai.size[1],ai.size[0],-1)[...,0]; q=BOY//ai.size[0]; k=np.repeat(np.repeat(k,q,0),q,1)
lin=a[...,:3]*(.62+.38*k)[...,None]; srgb=np.where(lin<=.0031308,lin*12.92,1.055*np.maximum(lin,1e-6)**(1/2.4)-.055); rn=bpy.data.images.new(AD+'_renk',BOY,BOY); rn.pixels.foreach_set(np.dstack([srgb,np.ones((BOY,BOY))]).astype(np.float32).ravel()); rn.filepath_raw=C+'/'+AD+'_renk.png'; rn.file_format='PNG'; rn.save(); bpy.data.objects.remove(kf)
ro=lin[k>.3].mean(0); print('renk ort',ro); assert ro.max()>.02, 'renk pismedi'
# goz: az ucgenli kure + kucuk doku, iki goz tek ag
G=256; y,x=np.mgrid[0:G,0:G]; r=np.hypot(x-G/2+.5,y-G/2+.5)/(G/2); ss=sahne.ss; mx=lambda c,d,w:c*(1-w[...,None])+np.array(d)*w[...,None]
yu=y/G; c=BO.goz_rengi(x,y,r,yu,mx,ss,G)                                   # iris, bebek: tur dosyasinda
for ox,oy,rr in ((-.20,.27,.125),(.17,-.20,.055)): c=mx(c,(1,1,1),1-ss(np.hypot(x/G*2-1-ox,y/G*2-1-oy),rr*.85,rr))
sg=np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055); gi=bpy.data.images.new('Goz_renk',G,G); gi.pixels.foreach_set(np.dstack([sg,np.ones((G,G))]).astype(np.float32).ravel()); gi.filepath_raw=C+'/Goz_renk.png'; gi.file_format='PNG'; gi.save()
gc,Rg,bk=P['goz']; bm=bmesh.new(); uvl=bm.loops.layers.uv.new('UVMap')
for m in (1,-1):
    b2=bir(V3(bk)*V3(m,1,1)); u=bir(np.cross(OZ,b2)); w=np.cross(b2,u); cc=V3(gc)*V3(m,1,1); H=[]
    for i in range(1,9):
        th=i/8*np.radians(98); H.append([bm.verts.new((cc+Rg*(np.cos(th)*b2+np.sin(th)*(np.cos(f)*u+np.sin(f)*w)))*S) for f in np.arange(16)*np.pi/8])
    ust=bm.verts.new((cc+Rg*b2)*S); Uv={ust:(.5,.5)}
    for i,h in enumerate(H,1):
        for f,q in zip(np.arange(16)*np.pi/8,h): rr=min(i/8*98/75,1.35)*.5*.74/.74; Uv[q]=(.5+rr*np.cos(f)*(1),.5+rr*np.sin(f))
    F_=[(ust,H[0][j],H[0][(j+1)%16]) for j in range(16)]+[(H[i][j],H[i+1][j],H[i+1][(j+1)%16],H[i][(j+1)%16]) for i in range(7) for j in range(16)]
    for f in F_:
        q=bm.faces.new(f); q.smooth=True
        for l in q.loops: l[uvl].uv=Uv[l.vert]
bm.normal_update(); me=bpy.data.meshes.new('Goz'); bm.to_mesh(me); bm.free(); go=bpy.data.objects.new(AD+'_Goz',me); bpy.context.scene.collection.objects.link(go)
def mal(ad,renk,normal=None,puruz=.8):
    m=bpy.data.materials.new(ad); m.use_nodes=True; t=m.node_tree; b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED'); i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(renk); t.links.new(i.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=puruz
    if normal: i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(normal); i.image.colorspace_settings.name='Non-Color'; nm=t.nodes.new('ShaderNodeNormalMap'); t.links.new(i.outputs[0],nm.inputs['Color']); t.links.new(nm.outputs[0],b.inputs['Normal'])
    return m
M=mal(AD,C+'/'+AD+'_renk.png',C+'/'+AD+'_normal.png'); [ (o.data.materials.clear(),o.data.materials.append(M)) for o in (low0,low1)]; go.data.materials.append(mal(AD+'Goz',C+'/Goz_renk.png',puruz=.12))
for o in (low0,low1,go): print('UCGEN',o.name,sum(len(p.vertices)-2 for p in o.data.polygons))
high.name='yogun'; bpy.ops.wm.save_as_mainfile(filepath=C+"/pismis.blend"); print('pisti',time.time()-t0)
g=Bak(B+"/gorsel",orta=V3(TR.ORTA)*S,gen=TR.GEN*S); O=V3(TR.YUZ)*S; g.kadraj['yuz']=((.6,-1,.15),O,TR.YUZ_GEN*S); g.kadraj['yuzon']=((0,-1,.02),O,TR.YUZ_GEN*S)
g.tablo('b_'+arg[1],[[('yan','renk'),('uc','renk'),('on','renk'),('uca','renk')],[('yuz','renk'),('yuzon','renk'),('ust','renk'),('yan','siluet')]],[low0,go]); g.tablo('byogun_'+arg[1],[[('uc','renk'),('yuz','renk')]],[high,go]); g.tablo('blod1_'+arg[1],[[('uc','renk'),('yuz','renk')]],[low1,go]); print('SORUN',s_,'sure',time.time()-t0)
