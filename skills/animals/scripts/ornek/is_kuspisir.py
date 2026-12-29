# kus 2: UV, parcalari dagitip pisirme, renk, goz -> ag/kus_pismis.blend. arg: boy, gorsel no
import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
from oyun import *; import kus_tur as TR, kabuk, time, pisir as ps, sahne; from kus_tur import S,AD; from uv import *; from bak import Bak; from yuz import bos_yer, oku_im, yaz_im
arg=sys.argv[sys.argv.index('--')+1:]; BOY=int(arg[0]); no=arg[1]; t0=time.time(); C=B+'/ag'; bpy.ops.wm.open_mainfile(filepath=C+'/kus_ag.blend'); D=bpy.data.objects; l0,l1,k0,k1,yg,yk=[D[x] for x in(AD+'_LOD0',AD+'_LOD1',AD+'_kabuk0',AD+'_kabuk1','yogun_govde','yogun_kabuk')]; SO=[]
def birlestir(a,b): bpy.ops.object.select_all(action='DESELECT'); b.select_set(True); a.select_set(True); bpy.context.view_layer.objects.active=a; bpy.ops.object.join(); return a
def yalniz(o,govde):                                                          # yalniz govde ya da yalniz kabuk kalan kopya
    c=o.copy(); c.data=o.data.copy(); bpy.context.scene.collection.objects.link(c); bm=bmesh.new(); bm.from_mesh(c.data); q=bm.verts.layers.int['parca']; bmesh.ops.delete(bm,geom=[v for v in bm.verts if (v[q]==0)!=govde],context='VERTS'); bm.to_mesh(c.data); bm.free(); return c
nl=[len(x.data.vertices) for x in (l0,l1)]; birlestir(l0,k0); ac(l0,cozunurluk=BOY,pay=6); SO+=uv_denetle(l0,BOY,6,resim=C+'/uv.png')
g=yalniz(l0,True); uv_tasi(g,l1); D.remove(g); birlestir(l1,k1); kabuk.uv_ver(l0,l1); birlestir(yg,yk); yg.name='yogun'
# dagitma: parcalar pisirirken birbirine isin atmasin (kanat altinda govde, tuy altinda tuy)
n=len(TR.parcalar())+1; G=np.array([(i%4,(i//4)%4,i//16) for i in range(n)],float)*.62*S*np.array([1.6,2.,2.4]); G[0]=0; G[1:]+=np.array([1.2,0,0])*S
for o in (l0,l1,yg): kabuk.dagit(o,G)
SO+=ps.hepsi(l0,yg,C,AD,BOY,uzak=l1); kf=ps.kafes(l0,yg); im=renk_pisir(l0,yg,AD,C,BOY,kf); D.remove(kf)
for o in (l0,l1,yg): kabuk.dagit(o,-G)
a=np.array(im.pixels[:],dtype=np.float32).reshape(BOY,BOY,-1); k=oku_im(C+'/'+AD+'_ao.png',veri=True)[...,0]; q=BOY//k.shape[0]; k=np.repeat(np.repeat(k,q,0),q,1); lin=a[...,:3]*(.62+.38*k)[...,None]
srgb=np.where(lin<=.0031308,lin*12.92,1.055*np.maximum(lin,1e-6)**(1/2.4)-.055); m=int(BOY*.045); x0,y0=bos_yer(l0,BOY,m,6); kare=(x0/BOY,y0/BOY,m/BOY); print('kapak karesi',kare)
# goz yuvasinin ici koyu: kose arasindan govde rengi (turuncu) gorunmesin
mk=np.zeros((BOY,BOY),bool); uv_=l0.data.uv_layers.active.data; yy,xx=np.mgrid[0:BOY,0:BOY]+.5
for p in l0.data.polygons:
    if l0.data.attributes['yuva'].data[p.index].value:
        P=np.array([uv_[i].uv[:] for i in p.loop_indices])*BOY; a0,b0=np.maximum(P.min(0).astype(int)-1,0); a1,b1=P.max(0).astype(int)+2; X_,Y_=xx[b0:b1,a0:a1],yy[b0:b1,a0:a1]
        for i in range(1,len(P)-1): c_=[(v[0]-u[0])*(Y_-u[1])-(v[1]-u[1])*(X_-u[0]) for u,v in ((P[0],P[i]),(P[i],P[i+1]),(P[i+1],P[0]))]; mk[b0:b1,a0:a1]|=np.all([c>=0 for c in c_],0)|np.all([c<=0 for c in c_],0)
for _ in range(5): mk[1:]|=mk[:-1]; mk[:-1]|=mk[1:]; mk[:,1:]|=mk[:,:-1]; mk[:,:-1]|=mk[:,1:]
print('yuva pikseli',mk.sum()); srgb[mk]=1.055*np.array((.010,.008,.008))**(1/2.4)-.055
# goz kapagi karesi: duz renk, kenarinda koyu serit
vv=np.linspace(0,1,m)[:,None]; kr=np.where((np.arange(m)<m//2)[None,:,None],TR.KAP,TR.KAP2)*(1-.65*(vv[:,:,None]<.09));                       # sol yari ust kapak (mavi), sag yari alt kapak (yuzun turuncusu)
srgb[y0:y0+m,x0:x0+m]=1.055*kr**(1/2.4)-.055
def yaz(ad,X): r=bpy.data.images.new(ad,X.shape[1],X.shape[0]); r.pixels.foreach_set(np.dstack([X,np.ones(X.shape[:2])]).astype(np.float32).ravel()); r.filepath_raw=C+'/'+ad+'.png'; r.file_format='PNG'; r.save()
yaz(AD+'_renk',srgb); print('renk ort',lin[k>.3].mean(0)); l0['kapak_kare']=list(kare)
nr=oku_im(C+'/'+AD+'_normal.png',veri=True)[y0:y0+m,x0:x0+m,:3]; print('kapak karesinde normal sapmasi',np.abs(nr-[.5,.5,1]).max())
# goz: koyu, iki parilti
G_=256; y,x=np.mgrid[0:G_,0:G_]; r=np.hypot(x-G_/2+.5,y-G_/2+.5)/(G_/2); ss=sahne.ss; mx=lambda c,d,w:c*(1-w[...,None])+np.array(d)*w[...,None]; c=np.tile(np.array((.006,.006,.008)),(G_,G_,1)); c=mx(c,(.05,.028,.016),ss(r,.45,.66)*(1-ss(r,.70,.80))*ss(y/G_,.75,.2))
for ox,oy,rr in ((-.20,.24,.13),): c=mx(c,(1,1,1),1-ss(np.hypot(x/G_*2-1-ox,y/G_*2-1-oy),rr*.85,rr))
yaz('Goz_renk',np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055))
gc,Rg,bk=V3(TR.GOZ['c']),TR.GOZ['R'],TR.GOZ['bak']; bm=bmesh.new(); uvl=bm.loops.layers.uv.new('UVMap'); A=np.arange(16)*np.pi/8
for s in (1,-1):
    b=bir(V3(bk)*V3(s,1,1)); u=bir(np.cross(OZ,b)); w=np.cross(b,u); cc=gc*V3(s,1,1); Uv={}; H=[]
    for i in range(1,9): th=i/8*np.radians(98); h=[bm.verts.new((cc+Rg*(np.cos(th)*b+np.sin(th)*(np.cos(f)*u+np.sin(f)*w)))*S) for f in A]; rr=min(i/8*98/75,1.35)*.5; [Uv.__setitem__(q,(.5+rr*np.cos(f),.5+rr*np.sin(f))) for f,q in zip(A,h)]; H.append(h)
    t=bm.verts.new((cc+Rg*b)*S); Uv[t]=(.5,.5)
    for f in [(t,H[0][j],H[0][(j+1)%16]) for j in range(16)]+[(H[i][j],H[i+1][j],H[i+1][(j+1)%16],H[i][(j+1)%16]) for i in range(7) for j in range(16)]:
        q=bm.faces.new(f); q.smooth=True
        for l in q.loops: l[uvl].uv=Uv[l.vert]
bm.normal_update(); me=bpy.data.meshes.new('Goz'); bm.to_mesh(me); bm.free(); go=D.new(AD+'_Goz',me); bpy.context.scene.collection.objects.link(go)
def mal(ad,renk,normal=None,puruz=.8):
    m=bpy.data.materials.new(ad); m.use_nodes=True; t=m.node_tree; b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED'); i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(renk); t.links.new(i.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=puruz
    if normal: i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(normal); i.image.colorspace_settings.name='Non-Color'; nm=t.nodes.new('ShaderNodeNormalMap'); t.links.new(i.outputs[0],nm.inputs['Color']); t.links.new(nm.outputs[0],b.inputs['Normal'])
    return m
M=mal(AD,C+'/'+AD+'_renk.png',C+'/'+AD+'_normal.png',.72)
for o in (l0,l1): o.data.materials.clear(); o.data.materials.append(M); [setattr(p,'material_index',0) for p in o.data.polygons]
go.data.materials.append(mal(AD+'Goz',C+'/Goz_renk.png',puruz=.12)); D.remove(yg)
for o in (l0,l1,go): bm=bmesh.new(); bm.from_mesh(o.data); print('UCGEN',o.name,sum(len(p.vertices)-2 for p in o.data.polygons),'acik',sum(len(e.link_faces)!=2 for e in bm.edges),'ters',sum(not e.is_contiguous for e in bm.edges if len(e.link_faces)==2)); bm.free()
bpy.ops.wm.save_as_mainfile(filepath=C+'/kus_pismis.blend',copy=True)
g=Bak(B+'/gorsel',orta=V3(TR.ORTA)*S,gen=1.75*S,px=520); g.kadraj['yuz']=((.8,-1,.12),V3(0,-.25,1.0)*S,.85*S); g.kadraj['kanat']=((1,.35,.3),V3(.2,.25,.6)*S,1.05*S)
g.tablo('k_pis_'+no,[[('yan','renk'),('uc','renk'),('on','renk'),('uca','renk')],[('yuz','renk'),('kanat','renk'),('ust','renk'),('yan','siluet')]],[l0,go]); g.tablo('k_pis1_'+no,[[('uc','renk'),('yuz','renk')]],[l1,go]); print('KUSPISIR',SO or 'SORUN YOK',time.time()-t0)
