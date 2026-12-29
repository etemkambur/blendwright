"""Kaba model, malzeme, goruntu ve denetim yardimcilari (Blender arka plan).

EN: rough shapes, materials, images and mesh check (Blender background).
temiz (empty scene), nesne, kesit_govde (loft along Y), kure (sphere), uzuv (tapered limb), yassi (flat part), aynala (mirror), birlestir (join),
kopya (stage copy), puruzsuz (smooth shading), malzeme, boya (vertex colours 'Renk'), goz (eyes), kapaklar (lids), Goruntu (image sheets), denetim (check).
This Goruntu (folder; cek) is NOT the Goruntu of blendwright:retopology's goruntu.py (folder, form; tel, kiyas).
"""
import bpy, bmesh, os, numpy as np
from mathutils import Vector
from heykel import egri, plato

def temiz():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def nesne(ad,V,F):
    me=bpy.data.meshes.new(ad); me.from_pydata([tuple(map(float,v)) for v in V],[],F)
    o=bpy.data.objects.new(ad,me); bpy.context.scene.collection.objects.link(o); return o
def _kapat(o):
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def kesit_govde(ad,G,n=90,m=72):
    """Y boyunca elips kesitlerden kapali govde. G satiri: (y, z merkez, yari boy, yari en); ilk ve son satirda yari olculer 0.
    Doner: nesne, R (ara kesitler; oran sormak icin np.interp(y,R[:,0],R[:,k]))"""
    R=egri(np.asarray(G,float),n); a=np.linspace(0,2*np.pi,m,endpoint=False); k=n-2
    V=[(r[3]*np.cos(t),r[0],r[1]+r[2]*np.sin(t)) for r in R[1:-1] for t in a]+[(0,R[0,0],R[0,1]),(0,R[-1,0],R[-1,1])]
    F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(k-1) for j in range(m)]
    F+=[(k*m,(j+1)%m,j) for j in range(m)]+[(k*m+1,(k-1)*m+j,(k-1)*m+(j+1)%m) for j in range(m)]
    return _kapat(nesne(ad,V,F)),R
def kure(ad,merkez,olcu,n=48):
    """olcu: tek yaricap ya da (x,y,z) yari olculer"""
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=n//2,radius=1); s=np.ones(3)*olcu
    for v in bm.verts: v.co=Vector(np.array(v.co)*s+np.array(merkez,float))
    me=bpy.data.meshes.new(ad); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(ad,me); bpy.context.scene.collection.objects.link(o); return o
def koordinat(o,f):
    """Nesnenin noktalarina f(n x 3 dizi) uygular: duz taban, yassi alt, kaydirma"""
    a=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',a); a=np.asarray(f(a.reshape(-1,3).astype(float)))
    o.data.vertices.foreach_set('co',a.astype(np.float32).ravel()); o.data.update(); return o
def uzuv(ad,K,r,taban=None,n=40,m=72):
    """Her yone giden, uclari yuvarlak uzuv (bacak, kol, boyun, kuyruk, boynuz). K: egri noktalari, r: her noktadaki yaricap.
    taban: verilirse bu z'nin alti duzlenir (ayak tabani)"""
    K=np.asarray(K,float); r=np.asarray(r,float); Q=egri(np.c_[K,r],n); P,q=Q[:,:3],np.maximum(Q[:,3],1e-3)
    T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; a=np.radians(np.linspace(80,10,8))
    P=np.vstack([P[0]-T[0]*(q[0]*np.sin(a))[:,None],P,P[-1]+T[-1]*(q[-1]*np.sin(a[::-1]))[:,None]]); uclar=(Q[0,:3]-T[0]*q[0],Q[-1,:3]+T[-1]*q[-1])
    T=np.vstack([np.tile(T[0],(8,1)),T,np.tile(T[-1],(8,1))]); q=np.r_[q[0]*np.cos(a),q,q[-1]*np.cos(a[::-1])]
    u=np.cross(T[0],[1,0,0] if abs(T[0,0])<.8 else [0,1,0]); V=[]; f=np.linspace(0,2*np.pi,m,endpoint=False)[:,None]
    for p,t,y in zip(P,T,q):
        u=u-t*(u@t); u/=np.linalg.norm(u); V.append(p+y*(np.cos(f)*u+np.sin(f)*np.cross(t,u)))
    k=len(V); V=np.vstack(V+[uclar[0],uclar[1]]); F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(k-1) for j in range(m)]
    F+=[(k*m,(j+1)%m,j) for j in range(m)]+[(k*m+1,(k-1)*m+j,(k-1)*m+(j+1)%m) for j in range(m)]; o=_kapat(nesne(ad,V,F))
    return o if taban is None else koordinat(o,lambda x:np.c_[x[:,:2],np.maximum(x[:,2],taban)])
def yassi(ad,A,B,C,E,bombe=0,t0=.12,t1=.075,n=40):
    """Yassi parca (yuzgec, kulak, yaprak). Kok kenari A-B, uc kenari C-E, bombe ucu disari sisirir, t0/t1 yari kalinlik.
    Doner: nesne, P(u,v) yuzey noktasi (u kok->uc, v A->B), dis yon, yuz normali"""
    A,B,C,E=(np.array(p,float) for p in (A,B,C,E)); ort=(C+E)/2-(A+B)/2; nn=np.cross(ort,B-A); nn/=np.linalg.norm(nn); d=ort/np.linalg.norm(ort)
    P=lambda u,v:(A+(B-A)*v)+((C+(E-C)*v+d*bombe*(1-(2*v-1)**2))-(A+(B-A)*v))*u
    L=np.linspace(0,1,n); K=np.array([[P(u,v) for v in L] for u in L]); U,W=np.meshgrid(L,L,indexing='ij'); f=lambda x:np.sqrt(np.clip(x,0,1))
    k=((t0*(1-U)+t1*U)*f(1-np.abs(2*W-1)**5)*f(1-U**9)*f(1-(1-U)**20))[...,None]
    q=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(n-1) for j in range(n-1)]
    return _kapat(nesne(ad,np.vstack([(K+nn*k).reshape(-1,3),(K-nn*k).reshape(-1,3)]),q+[tuple(x+n*n for x in y[::-1]) for y in q])),P,d,nn
def aynala(o):
    k=o.copy(); k.data=o.data.copy(); bpy.context.scene.collection.objects.link(k)
    c=np.empty(len(k.data.vertices)*3,np.float32); k.data.vertices.foreach_get('co',c); c[::3]*=-1; k.data.vertices.foreach_set('co',c); k.data.flip_normals(); return k
def birlestir(L,ad):
    """L[-1] ana parca olur. Ardindan Heykel(o).remesh(voxel) ile tek ag yap."""
    bpy.ops.object.select_all(action='DESELECT')
    for o in L: o.select_set(True)
    bpy.context.view_layer.objects.active=L[-1]; bpy.ops.object.join(); L[-1].name=ad; return L[-1]
def kopya(h,ad):
    """Asama kaydi"""
    h.nor(); o=h.o.copy(); o.data=h.o.data.copy(); o.name=ad; bpy.context.scene.collection.objects.link(o); return o
def puruzsuz(o): o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool)); o.data.update()
def malzeme(ad,renk=(.6,.6,.6),puruz=.35,nitelik=None):
    m=bpy.data.materials.new(ad); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Roughness'].default_value=puruz; m.diffuse_color=(*renk,1)
    if nitelik: c=m.node_tree.nodes.new('ShaderNodeVertexColor'); c.layer_name=nitelik; m.node_tree.links.new(c.outputs[0],b.inputs['Base Color'])
    return m
def boya(o,C,puruz=.33):
    """C: nokta basina dogrusal RGB. Son remesh'ten SONRA cagir."""
    a=o.data.color_attributes.new("Renk",'FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[C,np.ones(len(C))].astype(np.float32).ravel())
    o.data.materials.clear(); o.data.materials.append(malzeme(o.name,puruz=puruz,nitelik="Renk"))
ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))       # yumusak gecis: a'da 0, b'de 1
mix=lambda c,d,w:c*(1-w[:,None])+np.array(d)*w[:,None]                 # boya: c rengine w agirligiyla d
def boru(v,Q,rad,sim=True):
    """Boynuz, diken, kemik boyama: her noktanin egriye uzakligi / yaricap (1 = yuzey) ve egri boyunca yeri 0..1"""
    ax=np.c_[np.abs(v[:,0]),v[:,1:]] if sim else v; Q=np.asarray(Q,float); rad=np.broadcast_to(np.asarray(rad,float),len(Q)); d=np.empty(len(ax)); k=np.empty(len(ax),int)
    for a in range(0,len(ax),40000): D=((ax[a:a+40000,None]-Q[None])**2).sum(2); k[a:a+40000]=D.argmin(1); d[a:a+40000]=np.sqrt(D.min(1))
    return d/rad[k],k/(len(Q)-1)
def kapaklar(merkez,R,N,ust=.54,alt=-.63,kalin=1):
    """Goz kuresine oturan ust ve alt kapak borusu. N: goz cukurunun yuzey normali. ust/alt: aciklik (R'ye oran; ust kucuk = yari kapali).
    Kullanim: L=kapaklar(c,R,N); h.ekle(L+[aynala(x) for x in L],voxel)"""
    c=np.asarray(merkez,float); N=np.asarray(N,float)/np.linalg.norm(N); u=np.cross([0,0,1],N); u/=np.linalg.norm(u); w=np.cross(N,u); L=[]
    for ad,P,r,ek in (("kapak_ust",[(-.84,-.22),(-.59,ust*.52),(-.06,ust),(.47,ust*.85),(.84,.015)],(.147,.188,.212,.194,.132),.035),("kapak_alt",[(-.84,-.22),(-.47,alt*.86),(.06,alt),(.53,alt*.70),(.84,.015)],(.147,.160,.165,.153,.132),.012)):
        L.append(uzuv(ad,[c+R*(u*a+w*b+N*np.sqrt(max((1+ek)**2-a*a-b*b,0))) for a,b in P],np.array(r)*R*kalin))
    return L
def goz(konum,R,bak,iris=.7,kabarik=.06,parilti=True,cift=True,renk=None,dikey=False):
    """Goz kuresi + kabarik siyah iris + isik noktasi. konum: kure merkezi, bak: bakis yonu, iris: yari aci (radyan; .4 kucuk, .9 sevimli).
    cift: -X tarafina aynasini koyar. Ayri nesneler doner; govdeye birlestirme, Goruntu.cek listesine ekle.
    renk: iris rengi (dogrusal RGB); verilmezse duz siyah. dikey: kedi/surungen gozbebegi. Iki goz ayni mesh'i paylasir."""
    L=[]; konum=np.asarray(konum,float); bak=np.asarray(bak,float); bak/=np.linalg.norm(bak)
    ana=koordinat(kure("goz",(0,0,0),R,96 if renk is None else 320),lambda a:a*(1+kabarik*plato(np.arccos(np.clip(a[:,2]/R,-1,1))/(iris*1.05),.90))[:,None])
    for ad,c in (("beyaz",(.9,.9,.9)),("siyah",(.005,.005,.005))): ana.data.materials.append(malzeme(ad,c,.08))
    for f in ana.data.polygons: f.material_index=int(np.arccos(min(1,f.center.normalized().z))<iris)
    if renk is not None:
        a=np.empty(len(ana.data.vertices)*3,np.float32); ana.data.vertices.foreach_get('co',a); a=a.reshape(-1,3); a=a/np.linalg.norm(a,axis=1)[:,None]; q=np.arccos(np.clip(a[:,2],-1,1))/iris; k=np.array(renk,float)
        c=np.tile((.85,.84,.80),(len(a),1)); c=mix(c,k*.10,1-ss(q,1,1.05)); c=mix(c,k,1-ss(q,.80,.95)); c=mix(c,np.minimum(k*1.6+.03,1),(1-ss(q,.35,.8))*.7)
        g=np.hypot(a[:,0]/(.25*iris),a[:,1]/(.68*iris)) if dikey else q/.48; boya(ana,mix(c,(.004,)*3,1-ss(g,.9,1.08)),.08)
    puruzsuz(ana)
    for s in ((1,-1) if cift else (1,)):
        g=ana if s==1 else ana.copy()
        if s==-1: bpy.context.scene.collection.objects.link(g)
        m=np.array([s,1,1]); g.location=konum*m; g.rotation_euler=Vector(bak*m).to_track_quat('Z','Y').to_euler(); L.append(g)
        if parilti:
            yan=np.cross(bak*m,[0,0,1]); y=bak*m+.42*iris*np.array([0,0,1.])-.22*iris*yan; y=Vector(y).normalized()
            p=kure("parilti",(0,0,0),(R*.22,R*.22,R*.07),32); p.location=g.location+y*R*(1+kabarik*.8); p.rotation_euler=y.to_track_quat('Z','Y').to_euler()
            p.data.materials.append(malzeme("parilti",(1,1,1),.2)); puruzsuz(p); L.append(p)
    return L

UCCEYREK,YAN,ON,ARKA,UST=(.60,-.78,.22),(1,0,.02),(0,-1,.02),(-.6,.78,.3),(.05,-.2,1)
class Goruntu:
    """g=Goruntu(klasor); g.cek('gri',[o],[('ucceyrek',UCCEYREK),('yakin',UCCEYREK,(x,y,z),.4)],renkli=False)
    acilar: (ad, yon[, hedef, buyuklugun kac kati gorunsun]). Hepsi tek tabloda <ad>.png olur."""
    def __init__(s,klasor,en=720,boy=560):
        s.k=klasor=os.path.abspath(klasor); os.makedirs(klasor,exist_ok=True); sc=s.sc=bpy.context.scene
        s.cam=bpy.data.objects.new("kam",bpy.data.cameras.new("kam")); sc.collection.objects.link(s.cam); sc.camera=s.cam; s.cam.data.lens=70; s.cam.data.clip_end=1000
        w=bpy.data.worlds.new("d"); sc.world=w; w.use_nodes=True; next(x for x in w.node_tree.nodes if x.type=='BACKGROUND').inputs[0].default_value=(.25,.27,.30,1)
        sc.view_settings.view_transform='Standard'; sc.render.resolution_x,sc.render.resolution_y=en,boy; sc.render.image_settings.file_format='PNG'; s.isik=[]
    def _isik(s,c,R):
        for p,e,b in (((4,-5,5),500,3),((-5,-3,2),180,4),((0,6,4),350,3)):
            l=bpy.data.lights.new("isik",'AREA'); f=R/1.9; l.energy=e*f*f; l.size=b*f; o=bpy.data.objects.new("isik",l); s.sc.collection.objects.link(o)
            o.location=Vector(p)*f+c; o.rotation_euler=(-Vector(p)).to_track_quat('-Z','Y').to_euler(); s.isik.append(o)
    def cek(s,ad,nesneler,acilar,renkli=False,kolon=2):
        sc=s.sc; bpy.context.view_layer.update(); K=np.array([o.matrix_world@Vector(b) for o in nesneler for b in o.bound_box]); c=Vector((K.min(0)+K.max(0))/2); R=float(np.linalg.norm(K.max(0)-K.min(0))/2)
        if renkli:
            if not s.isik: s._isik(c,R)
            for e in ('BLENDER_EEVEE','BLENDER_EEVEE_NEXT'):
                try: sc.render.engine=e; break
                except TypeError: pass
        else:
            sc.render.engine='BLENDER_WORKBENCH'; h=sc.display.shading; h.light='STUDIO'; h.color_type='SINGLE'; h.single_color=(.62,.62,.62); h.show_cavity=True; h.cavity_type='BOTH'
        gorunur={o:o.hide_render for o in sc.objects if o.type=='MESH'}
        for o in gorunur: o.hide_render=o not in nesneler
        I=[]
        for a in acilar:
            hd=Vector(a[2]) if len(a)>2 else c; kat=a[3] if len(a)>3 else 1; y=Vector(a[1]).normalized()
            s.cam.location=hd+y*(R*kat/np.sin(np.radians(11.3))*.90); s.cam.rotation_euler=(-y).to_track_quat('-Z','Y').to_euler(); s.cam.data.clip_start=R*.02
            f=os.path.join(s.k,"_t%d.png"%os.getpid()); sc.render.filepath=f; bpy.ops.render.render(write_still=True)
            im=bpy.data.images.load(f,check_existing=False); x=np.empty(len(im.pixels),np.float32); im.pixels.foreach_get(x); I.append(x.reshape(im.size[1],im.size[0],4)[::-1]); bpy.data.images.remove(im); os.remove(f)
        while len(I)%kolon: I.append(np.zeros_like(I[0])+[.1,.1,.1,1])
        S=np.vstack([np.hstack(I[i:i+kolon]) for i in range(0,len(I),kolon)])[::-1]
        im=bpy.data.images.new(ad,S.shape[1],S.shape[0]); im.pixels.foreach_set(S.astype(np.float32).ravel()); im.filepath_raw=os.path.join(s.k,ad+".png"); im.file_format='PNG'; im.save(); bpy.data.images.remove(im)
        for o,v in gorunur.items(): o.hide_render=v
def denetim(o):
    """Tek parca mi, acik kenar var mi"""
    n=len(o.data.vertices); e=np.empty(len(o.data.edges)*2,np.int32); o.data.edges.foreach_get('vertices',e); a,b=e.reshape(-1,2).T; L=np.arange(n)
    while True:                                        # en kucuk etiket yayilimi
        y=L.copy(); m=np.minimum(L[a],L[b]); np.minimum.at(y,a,m); np.minimum.at(y,b,m); y=y[y]
        if (y==L).all(): break
        L=y
    bm=bmesh.new(); bm.from_mesh(o.data); r=dict(nokta=n,parca=len(np.unique(L)),acik_kenar=sum(not x.is_manifold for x in bm.edges),sifir_yuz=sum(f.calc_area()<1e-12 for f in bm.faces)); bm.free()
    print("DENETIM",o.name,r,flush=True); return r
