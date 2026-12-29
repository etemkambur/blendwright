"""Insan gozu araclari. Kafa birimi: cene z=-1, tepe z=+1, on yuz -Y, X simetrik.

S,N = goz_kur(h, tip, iris)       HEPSI BIR ARADA: yer, siklastirma, kapak, boya, goz. Tipler: TIPLER. N = cekilecek nesneler

o = kafa(vox)                     yer ve oran icin sade kafa (alin, kas, burun, dudak, cene, kulak, boyun)
c,R,yan = goz_yeri(h)             goz merkezi, yaricap, disa donme acisi (basin ortasi, 5 goz eni, kas-elmacik hatti)
siklastir(h, merkezler, r, kat)   yalniz goz cevresinde agi siklastirir (Simplify / dyntopo karsiligi)
insan_gozu(c, R, iris)            goz kureleri
B = goz_cevresi(h, c, R, yan, **B0)  goz kuresini kille ort, badem oy, kapagi kureye sar. Boya icin alan dizileri doner

EN: human eye and a plain head. Units: chin z=-1, crown z=+1, face to -Y.
S,N = goz_kur(h, tip, iris)   all in one: place, densify, lids, paint, eyeballs (types: TIPLER; N = objects to render)
o = kafa(vox)   plain head      c,R,yan = goz_yeri(h)   eye centre, radius, outward angle
"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from heykel import *; from sahne import *
BAS=lambda t:np.sin(np.pi*np.clip(t,0,1))**.8

def _kesitler(ad,G,n=120,m=120,us=2.25):
    """G satiri: z, yari en, on y (eksi), arka y"""
    R=egri(np.asarray(G,float),n); a=np.linspace(0,2*np.pi,m,endpoint=False); c,s=np.cos(a),np.sin(a); f=lambda q:np.sign(q)*np.abs(q)**(2/us); V=[]
    for z,w,on,ar in R: o=.06 if on<-.3 else (on+ar)/2; V+=[(w*f(x),o+(o-on)*f(y) if y<0 else o+(ar-o)*f(y),z) for x,y in zip(c,s)]
    k=len(R); V+=[(0,(R[0,2]+R[0,3])/2,R[0,0]),(0,(R[-1,2]+R[-1,3])/2,R[-1,0])]
    F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(k-1) for j in range(m)]+[(k*m,(j+1)%m,j) for j in range(m)]+[(k*m+1,(k-1)*m+j,(k-1)*m+(j+1)%m) for j in range(m)]
    o=nesne(ad,V,F); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def kafa(vox=.011):
    b=_kesitler("kafa",[(-1.0,.14,-.70,-.42),(-.97,.25,-.755,-.25),(-.86,.385,-.80,-.02),(-.70,.49,-.785,.22),(-.50,.56,-.80,.42),(-.25,.61,-.80,.64),(0,.655,-.80,.84),(.25,.675,-.835,.93),(.50,.655,-.79,.93),(.70,.585,-.68,.84),(.86,.44,-.48,.66),(.96,.25,-.22,.42),(1.0,.08,-.02,.20)])
    L=[uzuv("boyun",[(0,.08,-1.55),(0,.15,-1.25),(0,.25,-.8),(0,.36,-.35),(0,.38,-.1)],[.50,.46,.44,.42,.38])]
    L+=[uzuv("burun",[(0,-.745,.08),(0,-.82,-.08),(0,-.89,-.24),(0,-.905,-.315)],[.080,.084,.094,.090]),uzuv("burun2",[(0,-.74,-.12),(0,-.79,-.26),(0,-.83,-.35)],[.11,.13,.10])]
    for s in (1,-1): L+=[kure("kanat",(s*.086,-.850,-.335),(.056,.075,.052)),koordinat(kure("kulak",(0,0,0),(.040,.115,.18)),lambda a,s=s:np.c_[(a[:,0]+a[:,1]*.42)*s+s*.675,a[:,1]+.14+a[:,2]*.18,a[:,2]-.12])]
    o=birlestir(L+[b],"kafa"); h=Heykel(o); h.remesh(vox); h.yumusat(w=np.ones(len(h.v)),tur=14)
    f=lambda K:h.yol([(x,0,z) for x,z in K],(0,-1,0)); 
    h.ciz(f([(.22,.02),(.30,.0),(.37,-.05)]),.25,-.082); h.bvh=None                           # goz cukuru: disa ve asagi dogru oval
    kas=f([(.07,.13),(.20,.18),(.36,.195),(.50,.12),(.565,.0)]); h.kil(kas,.10,.040,.2,BAS); h.yumusat(PN=kas,r=.17,tur=45); h.kil(f([(0,.12)]),.13,.022,.1)      # kas kemeri, kaslarin arasi
    h.kil(f([(.24,-.30),(.40,-.265),(.54,-.17),(.62,-.06)]),.21,.026,.0,BAS); h.ciz(f([(.44,-.56)]),.24,-.035)   # elmacik, yanak cukuru
    h.ciz(f([(0,-.56)]),.30,.045); h.bvh=None; h.ciz(f([(0,-.87)]),.17,.035)
    h.kil(f([(-.17,-.575),(-.06,-.53),(0,-.54),(.06,-.53),(.17,-.575)]),.055,.022,.2,BAS); h.kil(f([(-.14,-.60),(0,-.625),(.14,-.60)]),.062,.026,.2,BAS); h.yumusat(w=np.ones(len(h.v)),tur=6); h.bvh=None
    h.cizgi(f([(-.20,-.578),(-.09,-.572),(0,-.582),(.09,-.572),(.20,-.578)]),.040,.026,bas=BAS); h.kivrim(f([(-.10,-.70),(0,-.71),(.10,-.70)]),.08,.018,bas=BAS)
    h.kivrim(f([(.085,-.26),(.150,-.30),(.165,-.36),(.13,-.40)]),.045,.018,bas=BAS); h.ciz(h.yol([(.045,-.90,-.6)],(0,-.35,-1)),.032,-.035)
    h.ciz(h.yol([(2,.11,-.08),(2,.13,-.14)],(1,0,0)),.085,-.045); h.yumusat(w=np.ones(len(h.v)),tur=4)
    q=np.c_[np.abs(h.v[:,0]),h.v[:,1:]]; h.yumusat(w=(1-ss(np.linalg.norm((q-(.32,-.75,.02))/(.42,.4,.40),axis=1),.6,1)),tur=22); h.yumusat(w=(1-ss(np.linalg.norm((q-(.10,-.80,-.14))/(.13,.2,.20),axis=1),.6,1)),tur=30); h.bvh=None; return h
def goz_yeri(h,x=.275,z=-.005,R=.105,yan=14):
    """Bas eni 5 goz; iki goz arasi bir goz. Goz onu, kas ile elmacigi birlestiren hattin biraz gerisinde"""
    P,_=h.yol([(x+.02,0,.17)],(0,-1,0)); Q,_=h.yol([(x+.02,0,-.25)],(0,-1,0)); h.bvh=None; on=.45*P[0][1]+.55*Q[0][1]+.035; return np.array([x,on+R,z]),R,np.radians(yan)
def siklastir(h,merkezler,r,kat=3,son=.62):
    """son: en sik halkanin yaricapi. Acik gozde .74: sinir ic koseyi kesmesin, kestigi yerde kapakta centik kaliyor"""
    h.nor(); bm=bmesh.new(); bm.from_mesh(h.o.data)
    for k in range(kat):
        bm.verts.ensure_lookup_table(); v=np.array([x.co[:] for x in bm.verts]); q=r*(1.12,1.0,son)[k]; m=np.zeros(len(v),bool)
        for c in merkezler: m|=np.linalg.norm(v-c,axis=1)<q
        bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if m[e.verts[0].index] and m[e.verts[1].index]],cuts=1,use_grid_fill=True)
    bm.to_mesh(h.o.data); bm.free(); h.m=np.zeros(0); h.oku(); w=np.zeros(len(h.v))
    for c in merkezler: w=np.maximum(w,1-ss(np.linalg.norm(h.v-c,axis=1)/r,.95,1.15))
    h.yumusat(w=w,tur=70)                                                                    # bolunen ag voxel basamagini tasir; once sil
def golge_ince(o=None):
    """goz aki ustundeki kapak golgesi tirtikli cikmasin; Goruntu isiklari kurunca kendiliginden calisir"""
    e=bpy.context.scene.eevee
    for a,d in (('shadow_ray_count',4),('shadow_step_count',12),('taa_render_samples',64),('taa_samples',32)):
        if hasattr(e,a): setattr(e,a,d)
    for l in bpy.data.lights:
        for a,d in (('shadow_maximum_resolution',.0003),('shadow_filter_radius',2.),('use_shadow_jitter',True)):
            if hasattr(l,a): setattr(l,a,d)
GOZ_ISIGI=1300
_isik0=Goruntu._isik
def _isik(s,c,R):
    _isik0(s,c,R); al=bpy.data.collections.get('goz_isigi_alir')
    if not al or not len(al.objects): golge_ince(); return          # acik goz yoksa goz isigi da yok: alicisi bos isik butun yuzu parlatir
    f=R/1.9; l=bpy.data.lights.new("goz_isigi",'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=1.5*f,2.0*f; l.energy=GOZ_ISIGI*f*f; l.diffuse_factor=0; l.use_shadow=False; o=bpy.data.objects.new("goz_isigi",l); s.sc.collection.objects.link(o)      # yalniz korneada pencere gibi parlar, teni aydinlatmaz
    p=Vector((2.0,-5.4,2.3)); o.location=p*f+c; o.rotation_euler=(-p).to_track_quat('-Z','Y').to_euler(); s.isik.append(o); o.light_linking.receiver_collection=al; hr=bpy.data.collections.get('isik_haric')
    for q in s.isik[:-1]: hr and setattr(q.light_linking,'receiver_collection',hr)          # kornea yalniz goz isigini yansitir; digerleri kapak golgesinde bolunup leke yapiyordu
    golge_ince()
Goruntu._isik=_isik
AK,AK_PEMBE=(.66,.62,.58),(.60,.33,.28)                                                          # goz aki; koseye dogru pembelesir
def teget(U,V):
    """goz akinin koselere uzanan yuzeyi: kureden teget ayrilir. Goz disa donuk durdugu icin ic tarafta daha gec ayrilir, yoksa irisi orter"""
    r=np.maximum(np.hypot(U,V),1e-6); a=.68+.12*ss(-U/r,-.2,.6); z=np.sqrt(1-a*a); return np.where(r<a,np.sqrt(np.maximum(1-r*r,0)),z-(r-a)*a/z)
KD,KR=.46,.65                                                                                  # kornea: merkezi one kaymis kucuk kure (goz yaricapina oran)
def smax(a,b,k): h=np.clip(.5+.5*(a-b)/k,0,1); return b*(1-h)+a*h+k*h*(1-h)
def _disk(ad,r,fi,P,C):
    """kutupsal ag: P(r,fi)->xyz, C(r,fi)->rgb veya rgba"""
    A,B=np.meshgrid(r,fi,indexing='ij'); v=P(A,B).reshape(-1,3); n,m=len(r),len(fi); a=np.arange(n*m).reshape(n,m); b=np.roll(a,-1,1); F=np.stack([a[:-1],a[1:],b[1:],b[:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new(ad); me.from_pydata(v.tolist(),[],F.tolist()); o=bpy.data.objects.new(ad,me); bpy.context.scene.collection.objects.link(o); c=C(A,B).reshape(n*m,-1); boya(o,c[:,:3],.25); 
    if c.shape[1]==4: k=np.c_[c].astype(np.float32); me.color_attributes['Renk'].data.foreach_set('color',k.ravel())
    puruzsuz(o); return o
def _telcik(fi,tohum,lo,hi,n=26):
    g=np.random.default_rng(tohum); return sum(np.cos(k*fi+p)*a for k,p,a in zip(g.integers(lo,hi,n),g.uniform(0,6.28,n),g.uniform(.5,1,n)))/np.sqrt(n*.3)
def _damarlar(tohum=5):
    """koselerden irise kivrilarak giden, arada catallanan ince damar noktalari (x,y,kalinlik,koyuluk)"""
    g=np.random.default_rng(tohum); Q=[]
    def yol(p,a,L,kal,koyu,derin):
        n=int(L/.006); eg=g.normal(0,.012)
        for q in range(n):
            a+=g.normal(0,.11)+eg; p=p+.006*np.array([np.cos(a),np.sin(a)]); t=q/n; Q.append((*p,kal*(1-.5*t),koyu*(1-t)**.6))
            if derin and g.random()<.045: yol(p,a+g.choice([-1,1])*g.uniform(.4,.8),L*(1-t)*.6,kal*.7,koyu*(1-t)**.6*.8,derin-1)
    for s,n in ((-1,7),(1,8)):
        for y0 in np.linspace(-.36,.26,n): yol(np.array([s*g.uniform(1.0,1.12),y0+g.normal(0,.03)]),np.pi*(s>0)+g.normal(0,.22),g.uniform(.30,.55),g.uniform(.0045,.008),g.uniform(.5,1),2)
    return np.array(Q)
_DH=[]
def _damar_harita(e=.002):
    """damarlar bir kez goruntuye basilir, sonra oradan okunur (nokta nokta uzaklik hesabi dakikalar suruyordu)"""
    if not _DH:
        M=np.zeros((800,1350)); a=np.arange(-9,10)
        for x,y,k,d in _damarlar():
            u,v=(x+1.35)/e,(y+.8)/e; I,J=int(u)+a,int(v)+a
            if I[0]<0 or J[0]<0 or I[-1]>=1350 or J[-1]>=800: continue
            s=np.exp(-(((I-u)[None]**2+(J-v)[:,None]**2)*e*e/k**2))*d; B=M[J[0]:J[-1]+1,I[0]:I[-1]+1]; np.maximum(B,s,out=B)
        _DH.append(M)
    return _DH[0]
def ak_renk(X,Y,damar=.5):
    """goz aki rengi, onden izdusum (goz yaricapi=1): hem kure hem kose tabani bunu kullanir, aralarinda dikis gorunmez"""
    C=np.tile(np.array(AK),(len(X),1)); C=mix(C,AK_PEMBE,.55*ss(X,.72,1.22)+.75*ss(-X,.62,1.05)); M=_damar_harita(); u,v=np.clip((X+1.35)/.002,0,1348.9),np.clip((Y+.8)/.002,0,798.9); i,j=u.astype(int),v.astype(int); a,b=u-i,v-j
    d=M[j,i]*(1-a)*(1-b)+M[j,i+1]*a*(1-b)+M[j+1,i]*(1-a)*b+M[j+1,i+1]*a*b
    return mix(C,(.52,.12,.09),damar*d)*(1-.45*ss(Y,.10,.44))[:,None]
def insan_gozu(c,R,iris=(.10,.055,.025),aci=.49,tohum=1,yan=np.radians(14),cevre=None):
    """cevre: goz_cevresi'nin dondurdugu alanlar; ic kose yuzeyi oradan gelir. Gercek yapi: goz aki, hemen arkasindan onu izleyen iris, onde saydam kabarik kornea (isik kirildigi icin gercek iris yandan boyle one kaymis gorunur). Parilti boya degil, isigin korneadaki yansimasi; kamerayla birlikte kayar"""
    Rg=R*.985; fi=np.linspace(0,2*np.pi,640,endpoint=False); yon=lambda t,f,r:np.stack([np.sin(t)*np.cos(f)*r,np.sin(t)*np.sin(f)*r,np.cos(t)*r],-1)*Rg
    prof=lambda t:np.where(t<.8,smax(np.ones_like(t),KD*np.cos(t)+np.sqrt(np.maximum(KR**2-(KD*np.sin(t))**2,0)),.02),1.)
    sin=aci+.05; golge=lambda y:(1-.45*ss(y,.10,.44))[...,None]
    def ak(t,f): x,y=(np.sin(t)*np.cos(f)).ravel(),(np.sin(t)*np.sin(f)).ravel(); C=ak_renk(np.where(t.ravel()<1.7,x,9),y); C=mix(C,(.34,.33,.35),.45*(1-ss(t.ravel(),aci+.03,aci+.15))); return mix(C,np.array(iris)*.10+.003,1-ss(t.ravel(),aci-.035,aci+.065)).reshape(*t.shape,3)      # iris siniri yumusak: koyu halka goz akinin icine erir
    def ir(r,f):
        q=r/(np.sin(aci)*1.06); X=f+.05*np.sin(q*9+3*np.sin(f*3)); a=_telcik(X,tohum,18,60); b=_telcik(X+.02*np.sin(q*17),tohum+1,50,150); hal=.48+.025*_telcik(f,tohum+2,3,14)      # hal: bebek cevresindeki tirtikli halka
        ton=.95+.26*a*ss(q,.44,.62)+.22*b*ss(q,.40,.55); ton=ton*(1+.55*np.exp(-((q-hal-.03)/.055)**2))*(1-.30*np.exp(-((q-hal-.13)/.05)**2)); k=np.array(iris,float); C=(k*1.25+.004)*np.clip(ton,.18,2.4)[...,None]; ic_=(1-ss(q,hal,hal+.10))[...,None]; C=C*(1-ic_)+C*np.array([1.35,1.05,.8])*ic_
        C=C*(1-.95*ss(q,.66,.93)[...,None]); C=C*(ss(q,.365,.405))[...,None]+.0015; return C*golge(r*np.sin(f))
    def kor(t,f): return np.concatenate([np.ones((*t.shape,3)),(1-ss(t,aci,sin+.07))[...,None]],-1)          # alfa: yansimanin gucu, kenarda soner
    KY=(cevre or {}).get('K'); cy,sy=np.cos(yan),np.sin(yan)
    def onden(U,V):      # goz aki: iris deliginden kapaklarin altina ve koselere kadar TEK yuzey; ust uste binen parcalarin kenari gri gorunumde halka gibi seciliyordu
        F=KY(U,V) if KY else teget(U,V); P=np.stack([U*cy+F*sy,V,F*cy-U*sy],-1); n=np.linalg.norm(P,axis=-1); return P*prof(np.arccos(np.clip(P[...,2]/n,-1,1)))[...,None]
    def aki(s,f):
        a=aci-.045; x,z=np.sin(a)*np.cos(f),np.cos(a); return x*cy-z*sy+(1.75*np.cos(f)-x*cy+z*sy)*s,np.sin(a)*np.sin(f)+(1.75-np.sin(a))*np.sin(f)*s
    def kr(s,f):
        U,V=aki(s,f); P=onden(U,V); T_=np.arccos(np.clip(P[...,2]/np.linalg.norm(P,axis=-1),-1,1)); C=ak(T_,np.arctan2(P[...,1],P[...,0])).reshape(-1,3) if not KY else None
        if KY: C=ak_renk(P[...,0].ravel(),P[...,1].ravel()); q=T_.ravel(); C=mix(C,(.34,.33,.35),.45*(1-ss(q,aci+.03,aci+.15))); C=mix(C,np.array(iris)*.10+.003,1-ss(q,aci-.035,aci+.065)); u_,v_=U.ravel(),V.ravel(); C=mix(C,(.56,.25,.21),ss(-(u_-KY.kay),1.0,1.24)*.9); C=mix(C,(.60,.20,.165),.9*KY.et(u_,v_))
        return C.reshape(*s.shape,3)
    kd=lambda t:1.0025-.0045*ss(t,aci-.10,sin+.07)          # kornea kenari goz akinin altina yumusakca girer, basamak birakmaz
    G=[_disk("goz",np.linspace(.70,3.1,90),fi,lambda t,f:yon(t,f,.96),ak),_disk("iris",np.linspace(.002,.525,72),fi,lambda r,f:np.stack([r*np.cos(f),r*np.sin(f),KD+np.sqrt(KR**2-r*r)-.02-.035*np.clip(1-(r/.5)**2,0,1)],-1)*Rg,ir),_disk("kornea",np.linspace(.002,sin+.07,64),fi,lambda t,f:yon(t,f,prof(t)*kd(t)),kor),_disk("goz_aki",np.linspace(0,1,260)**1.35,fi,lambda s,f:onden(*aki(s,f))*Rg,kr)]
    al=bpy.data.collections.get("goz_isigi_alir") or bpy.data.collections.new("goz_isigi_alir"); hr=bpy.data.collections.get("isik_haric") or bpy.data.collections.new("isik_haric")
    m=G[2].data.materials[0]; N=m.node_tree; b=next(x for x in N.nodes if x.type=='BSDF_PRINCIPLED'); at=next(x for x in N.nodes if x.type=='VERTEX_COLOR'); cik=next(x for x in N.nodes if x.type=='OUTPUT_MATERIAL'); yeni=N.nodes.new; bag=N.links.new
    s2,tr,gl,lw,cr=[yeni('ShaderNode'+k) for k in ('MixShader','BsdfTransparent','BsdfAnisotropic','LayerWeight','Math')]; lw.inputs[0].default_value=.12; gl.inputs['Roughness'].default_value=.16; cr.operation='MULTIPLY'; N.nodes.remove(b)
    bag(lw.outputs['Fresnel'],cr.inputs[0]); bag(at.outputs['Alpha'],cr.inputs[1]); mn=yeni('ShaderNodeMath'); mn.operation='MINIMUM'; mn.inputs[1].default_value=.25; bag(cr.outputs[0],mn.inputs[0]); bag(mn.outputs[0],s2.inputs[0]); bag(tr.outputs[0],s2.inputs[1]); bag(gl.outputs[0],s2.inputs[2]); bag(s2.outputs[0],cik.inputs[0])
    if hasattr(m,'surface_render_method'): m.surface_render_method='BLENDED'
    G[2].visible_shadow=False; next(x for x in G[1].data.materials[0].node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs['Roughness'].default_value=.6
    L=[]
    for s in (1,-1):
        for o in G: q=o if s==1 else o.copy(); s==1 or bpy.context.scene.collection.objects.link(q); q.location=np.asarray(c)*[s,1,1]; q.rotation_euler=(np.pi/2,0,0); q.scale=(s,1,1); q.visible_shadow=o.visible_shadow; L.append(q); o is G[2] and (al.objects.link(q),hr.objects.link(q))
    for q in hr.collection_objects: q.light_linking.link_state='EXCLUDE'
    return L
# Olculerin hepsi goz yaricapina oran
B0=dict(ust=[(-1.30,-.20),(-1.02,.00),(-.55,.29),(-.05,.40),(.45,.36),(.92,.19),(1.27,.01)],alt=[(-1.30,-.20),(-1.02,-.27),(-.55,-.43),(0,-.55),(.50,-.50),(.95,-.24),(1.27,.01)],
 acik=1,egim=0,kalin_ust=.17,kalin_alt=.045,katlanti=.30,kat_der=.075,yag=.10,torba=.04,sarkma=0,dolgu=.97,ust_dolgu=.50,yumusat=90,duz=.07,kat_son=(.7,1.9),kat_koru=(.8,1.8),kat_gen=.05,ic_kose=1,kose_sig=.5,kenar_tur=3,kenar_sik=(.14,.085),kenar_yum=0,dis_yum=(1.18,1.40),et_yum=.09,kuyruk_yum=1,etek=.68,ic_uz=.05,dis_dar=.23,ak_kose=1,yas=.07,pinar=(.50,.92,1.25,.12))
def izgara(x,y,q,sig,n=200,L=3.2):
    """dagitik (x,y,q) noktalarindan suzulmus yukseklik alani: donen fonksiyon istenen yerde okur"""
    G=2*L/n; kon=lambda x,y:(np.clip((x+L)/G-.5,0,n-1.001),np.clip((y+L)/G-.5,0,n-1.001)); a,b=kon(x,y); i=np.rint(a).astype(int)*n+np.rint(b).astype(int); s=np.bincount(i,minlength=n*n).astype(float); z=np.bincount(i,q,n*n)/np.maximum(s,1); s=(s>0).astype(float)
    r=int(3*sig/G)+1; k=np.exp(-.5*(np.arange(-r,r+1)*G/sig)**2); f=lambda M:np.apply_along_axis(np.convolve,1,np.apply_along_axis(np.convolve,0,M.reshape(n,n),k,'same'),k,'same'); Z=f(z*s)/np.maximum(f(s),1e-9)
    def oku(x,y): a,b=kon(x,y); i,j=a.astype(int),b.astype(int); u,v=a-i,b-j; return Z[i,j]*(1-u)*(1-v)+Z[i+1,j]*u*(1-v)+Z[i,j+1]*(1-u)*v+Z[i+1,j+1]*u*v
    return oku
def kose_yuzeyi(S,egim=0,kay=0,uc=.05,ramp=.42,et=.022,kivrim=.004,k=.24):
    """goz akindan ic kosenin ucuna tek parca yuzey: kureden ayrilir, dibe inmeden kapaga (S) dogru hafif bir rampayla cikar. uc: kose ucunda kapaktan derinlik. Goz pinari eti ve yarim ay kivrim ustunde hafif kabartidir"""
    def K(U,V):
        y=V-egim*U; A=U-kay; t=1.5+A; d=uc+ramp*.75/(.75-kay)*.5*(t+np.sqrt(t*t+.01)); T=teget(U,V); return T+(smax(T,S(U,y)-d,k)-T)*ss(-U,.72,.94)+et*K.et(U,V)+kivrim*np.exp(-((A+1.05+.5*(y+.13)**2)/.08)**2)
    K.kay=kay; K.et=lambda U,V:np.exp(-(((U-kay+1.31)/.135)**2+((V-egim*U+.165-.25*(U-kay+1.31))/.075)**2)); return K
def yuzey_duzle(x,y,q,sig=.12,n=200,L=3.2):
    """yukseklik alanini duzgun izgarada suzer: sik/seyrek ag gecisindeki tarak izi agi yumusatmakla gitmez, bitmis yuzeyde boyle silinir"""
    return izgara(x,y,q,sig,n,L)(x,y)
# Kapali goz acik gozun kapatilmisi degildir: kas gevser, katlanti acilir, kapak tek parca bir kubbe olur; keskin tek yer iki kapagin birlestigi cizgi
KAPALI=dict(kalin_alt=.12,ic_uz=0,dis_dar=0,ak_kose=0,yas=.14,cizgi=[(-1.30,-.22),(-1.0,-.255),(-.5,-.33),(0,-.385),(.5,-.375),(.95,-.29),(1.27,-.17)],kat_der=0,katlanti=.86,yag=0,torba=0,ust_dolgu=.62,kaynak=.35,kalin_ust=.13,yay=.5,duz=.10,dudak=.030,oluk=.055,yumusat=120)
def esnet(x,B):
    """goz enini iki kosenden ayarlar: ic kose buruna dogru uzar (ic_uz), dis kose iceri cekilir (dis_dar)"""
    if B['ic_uz']: x=np.where(x<-.45,-.45+(x+.45)*.85/(.85+B['ic_uz']),x)
    if not B['dis_dar']: return x
    u=1.27-B['dis_dar']; b=-.25; p=np.clip((x-b)/(u-b),0,None); return x+B['dis_dar']*np.where(p<1,p*p,2*p-1)          # yumusak esner; tek noktada kirilirsa kapak cizgisi orada koseli gorunur
def kenar_siklastir(h,c,R,yan,B,en=.15):
    """kapak kenari boyunca agi bir kat daha boler: kenar cizgisi agin satirlarini capraz kestigi yerde centik birakiyordu"""
    f=np.array([np.sin(yan),-np.cos(yan),0]); u=np.array([np.cos(yan),np.sin(yan),0])
    def uzak(v):
        a=(np.c_[np.abs(v[:,0]),v[:,1:]]-c)/R; x,F=a@u,a@f; y=a[:,2]-B['egim']*x; x=esnet(x,B); e=lambda K:np.interp(x,*egri(np.asarray(K,float),160).T); a0=np.interp(x,[-1.30,1.27],[-.20,.01]); wu=a0+(e(B['ust'])-a0)*B['acik']; wl=a0+(e(B['alt'])-a0)*(.35+.65*B['acik'])
        return np.where((x>-1.60)&(x<1.62)&(F>0),np.minimum(np.abs(y-wu),np.abs(y-wl)),9.)
    m=uzak(h.v)<en; bm=bmesh.new(); bm.from_mesh(h.o.data); bm.verts.ensure_lookup_table()
    bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if m[e.verts[0].index] and m[e.verts[1].index]],cuts=1,use_grid_fill=True); bm.to_mesh(h.o.data); bm.free(); h.m=np.zeros(0); h.oku()
    h.nor(); h.bvh=None
def goz_cevresi(h,c,R,yan,**B):
    kapali=B.get('acik',1)<=0; B={**B0,**(KAPALI if kapali else {}),**B}
    for en in B['kenar_sik'] if not kapali else (): kenar_siklastir(h,c,R,yan,B,en)
    v=h.v; ax=np.c_[np.abs(v[:,0]),v[:,1:]]; sg=np.where(v[:,0]<0,-1,1); f=np.array([np.sin(yan),-np.cos(yan),0]); u=np.array([np.cos(yan),np.sin(yan),0]); w=np.array([0,0,1.])
    d=(ax-c)/R; U,W,F=d@u,d@w,d@f; i=np.nonzero((np.hypot(U,W)<3.0)&(F>-1.6)&((h.n*np.c_[sg,np.ones(len(v)),np.ones(len(v))])@f>0))[0]; x,y,q=U[i],W[i],F[i]; y=y-B['egim']*x
    xg=x; x=esnet(x,B)          # ic kose buruna dogru uzar; asagidaki butun maskeler bu esnetilmis x'i kullanir
    e=lambda K,ek=0:np.interp(x,*egri(np.asarray(K,float),160).T); a0=np.interp(x,[-1.30,1.27],[-.20,.01]); wu=a0+(e(B['ust'])-a0)*B['acik']; wl=a0+(e(B['alt'])-a0)*(.35+.65*B['acik'] if B['acik']>0 else 0)
    if kapali: wu=wl=e(B['cizgi'])
    kes=(wu,wl)
    if not kapali:      # acikligi keskin cizgi keser; cevredeki et ayni cizginin yumusatilmisini izler, yoksa kapak cizgilerinin birlestigi yerde tende dik kenar kalir
        gx=np.linspace(-2.2,2.2,441); ag=np.exp(-.5*(np.arange(-40,41)*.01/B['et_yum'])**2); ag/=ag.sum(); o_=np.argsort(x,kind='stable'); yum=lambda w:np.interp(x,gx,np.convolve(np.pad(np.interp(gx,x[o_],w[o_]),40,'edge'),ag,'valid')); wu,wl=yum(wu),yum(wl)
    yan_ic=ss(x,-1.35,-.85)*(1-ss(x,1.10,1.45))                                                  # goz eninin disinda etki soner
    kal=np.where(y>(wu+wl)/2,B['kalin_ust'],B['kalin_alt']); kal=B['kalin_alt']+(B['kalin_ust']-B['kalin_alt'])*ss(y-(wu+wl)/2,-.12,.12)
    if not kapali: so=ss(x,1.05,1.65)*B['kuyruk_yum']; kal=kal*(1-so)+(.5*B['kalin_ust']+.5*B['kalin_alt'])*so          # dis kosenin otesinde iki kapagin kalinligi birbirine erir; yoksa goz kuyrugunda yatay basamak kalir
    ro=xg*xg+y*y; kab=np.where(ro<(1+kal)**2,np.sqrt(np.maximum((1+kal)**2-ro,0)),-3); kab=1+kal-B['yay']*ro if kapali else kab
    if B['etek'] and not kapali: rr=np.sqrt(ro); r0=B['etek']*(1+kal); kab=np.where(rr>r0,np.sqrt((1+kal)**2-r0**2)-(rr-r0)*r0/np.sqrt((1+kal)**2-r0**2),kab)      # kabuk kenarda dik inmez, teget olarak uzar (hep kurenin disinda)
    if not kapali: kab=np.where(ro<KR**2,smax(kab,KD+np.sqrt(np.maximum(KR**2-ro,0))+.05,.06),kab)          # kapak korneanin kabarikligini da orter
    k=B.get('kaynak',.32); hh=np.clip(.5+.5*(kab-q)/k,0,1); S=q*(1-hh)+kab*hh+k*hh*(1-hh)       # kapak kureye sarilir
    S=np.where(kab<-2,q,S); g=lambda t,s:np.exp(-(t/s)**2)
    du=y-wu; dl=wl-y; dol=B['dolgu']-.30*x*x-.13*np.maximum(dl,0); kk=.42; hh=np.clip(.5+.5*(dol-S)/kk,0,1); D=S*(1-hh)+dol*hh+kk*hh*(1-hh); S=S+(D-S)*ss(dl,-.06,.20)*(1-ss(np.abs(x-.1),1.15,2.5))*(1-ss(dl,.5,2.6))      # goz alti dolgusu: kapak torba gibi sarkmaz
    dol=B['dolgu']-.36*x*x; kk=.30; hh=np.clip(.5+.5*(dol-S)/kk,0,1); D=S*(1-hh)+dol*hh+kk*hh*(1-hh); S=S+(D-S)*ss(x,.75,1.45)*(1-ss(x,1.6,2.6))*(1-ss(np.abs(y),.35,1.4))      # dis kose: alt ve ust dolgu arasinda dil kalmaz
    gen=.18+.35*ss(x,.1,.9)+.9*ss(np.abs(x),.75,1.5); kt=B['katlanti']*np.interp(x,[-1.3,-.8,0,.8,1.5],[.55,.85,1,1.05,1.15]); 
    yag=B['yag']*np.interp(x,[-1.4,-.7,0,.7,1.4,2.1],[.10,.45,.85,1.10,.75,.0]); du2=du-kt; dol=B['ust_dolgu']-.28*x*x-.05*np.maximum(du2,0); kk=.25; hh=np.clip(.5+.5*(dol-S)/kk,0,1); D=S*(1-hh)+dol*hh+kk*hh*(1-hh); S=S+(D-S)*ss(du2,0,.30)*ss(x,-1.7,-.4)*(1-ss(x,1.3,2.5))*(1-ss(du2,.7,1.8))
    S+=yag*ss(du,kt-.01,kt-.01+gen)*(1-ss(du,kt+.30,kt+1.45))           # kas alti yagi: disa dogru dolar, ice dogru cukur kalir
    S+=B['sarkma']*g(du-kt-.16,.24)*ss(x,-.9,.3)*(1-ss(x,1.5,2.2)); S-=B['kat_der']*g(du-kt,.17 if kapali else .085+B['kat_gen']*ss(x,.1,1.1))*ss(x,-1.35,-.75)*(1-ss(x,*B['kat_son'])); S-=(0 if kapali else .012)*g(dl-.40,.20)*yan_ic                                 # kapak katlantisi, alt kapak kivrimi
    S+=B['torba']*g(dl-.72,.30)*g(x-.1,.9)
    kuyruk=.01-.42*(x-1.20); S-=(0 if kapali else .009)*g(y-kuyruk,.13)*ss(x,1.05,1.22)*(1-ss(x,1.35,1.85))                                                               # ust kapak dis kosede altin ustune biner
    wu,wl=kes; du=y-wu; dl=wl-y
    ic=np.minimum(np.where(du<0,-du/.075,0),np.where(dl<0,-dl/B['yas'],0)) if B['acik']>0 else np.zeros(len(x)); oy=ss(ic,0,1)*(x>-1.30)*(x<1.27); taban=S-.30*(1-B['kose_sig']*ss(x,.90,1.25))                  # ust kenar dik, alt kenar yatik (yas cizgisi gorunur)
    et=g(np.hypot((x+1.10)/1.3,(y+.155)/.8),.085); taban+=.15*et                                                                              # goz pinari eti
    if B['ak_kose']:      # dis kose: taban goz akinin devami, pembe cukur kalmaz
        K=kose_yuzeyi(izgara(xg,y,S,.07),B['egim'],.25-B['ic_uz'],**B.get('kose',{})); taban=np.minimum(taban,K(xg,W[i])-.07+.05*ss(-xg,1.3,1.5)); et=K.et(xg,W[i])          # ten tabani goz aki yuzeyinin hep arkasinda: acikliktan yalniz tek parca yuzey gorunur
    if kapali: uc=ss(x,-1.32,-.95)*(1-ss(x,1.0,1.36)); S+=uc*(B['dudak']*ss(y-wu,-.03,.03)*(1-ss(y-wu,.05,.45))-B['oluk']*g(y-wu+.01,.038))      # ust kapak alttan bir tik onde, arada ince oluk
    Sy=S*(1-oy)+taban*oy; m=1-ss(np.hypot(x,y),2.2,3.0); yeni=q+(Sy-q)*m; dv=f*((yeni-q)*R)[:,None]; dv[:,0]*=sg[i]; h.v[i]+=dv; h.nor(); h.bvh=None
    al=lambda z,b=0:(lambda A:(A.__setitem__(i,z),A)[1])(np.full(len(v),float(b))); w1=al((1-ss(np.hypot(x,y),1.7,2.3))); h.yumusat(w=w1 if kapali else w1*al(ss(np.minimum(np.abs(du),np.abs(dl)),.09,.15)),tur=B['kenar_tur'],guc=.4)          # acik gozde kenar formulden gelir; yumusatma duzensiz agda centik uzatiyordu
    if not kapali and B['kenar_yum']: h.yumusat(w=al(1-ss(np.minimum(np.abs(du),np.abs(dl)),.08,.14))*al((x>-1.42)&(x<1.38)),tur=B['kenar_yum'],guc=.4)
    kenar=np.minimum(np.abs(du),np.abs(dl)); kenar=kenar if kapali else np.hypot(kenar,np.maximum(np.maximum(-1.30-x,x-1.27),0)); kose=ss(x,*((1.18,1.40) if kapali else B['dis_yum'])); kose=np.maximum(kose,1-ss(x,*((-1.42,-1.24) if kapali else (-1.50,-1.36)))) if kapali or B['ic_kose'] else kose; uzak=np.maximum(ss(kenar,.05,.28)*((du>0)|(dl>0)),kose); kat=(0 if kapali else .93)*(1-ss(np.abs(du-kt-.04),.12,.30))*(1-ss(x,*B['kat_koru']))*((du>0) if kapali else ss(du,0,.10)*ss(x,-1.45,-1.15))      # kapak kenari ve katlantinin ortasi keskin kalir, gerisi erir
    h.yumusat(w=al(uzak*(1-kat)*(1-ss(np.hypot(x,y),2.0,2.9))),tur=B['yumusat'],guc=.5)
    if B['duz']>0:
        z=((np.c_[np.abs(h.v[i,0]),h.v[i,1:]]-c)/R); zx,zy,zq=z@u,z@w,z@f; dis=oy<=0; dz=(izgara(zx[dis],zy[dis],zq[dis],B['duz'])(zx,zy)-zq)          # goz acikligi suzgece girmez: ucurum izgarada basamaklanip kapak kenarina centik atiyordu
        dz=dz*uzak*(1-kat)*(1-ss(np.hypot(zx,zy),1.35,2.0)); dv=f*(dz*R)[:,None]; dv[:,0]*=sg[i]; h.v[i]+=dv; h.nor(); h.bvh=None
    return dict(ak=B['ak_kose'],K=K if B['ak_kose'] else None,px=al(((ax-c)/R)[i,0]),py=al(((ax-c)/R)[i,2]),U=al(x) if B['ic_uz'] or B['dis_dar'] else U,W=W-B['egim']*U,oy=al(oy),et=al(et*oy),du=al(du,9),dl=al(dl,9),kt=al(kt),kapali=kapali,m=al(m),yan=al(yan_ic))
def ten_boya(h,B,c,ten=(.50,.265,.17),kizil=(.46,.15,.105),koyu=(.20,.085,.055),kas=(.045,.026,.018),kas_en=1,kirpik=.9,kas_yol=None):
    v=h.v; C=np.tile(np.array(ten),(len(v),1)); a=np.c_[np.abs(v[:,0]),v[:,1:]]; g=lambda p,r:np.exp(-(np.linalg.norm(a-p,axis=1)/r)**2)
    C=mix(C,kizil,np.clip(g((0,-1.03,-.33),.16)*.45+g((.36,-.72,-.32),.22)*.30+g((.72,.14,-.1),.2)*.4,0,1)); on=v[:,1]<-.5
    C=mix(C,(.40,.115,.095),on*(1-ss(np.hypot(a[:,0]/.215,(a[:,2]+.578)/.075),.72,1.02))*.75)                                                         # dudak
    yk=B['m']>0; g1=lambda t,s:np.exp(-(t/s)**2); C=mix(C,kizil,yk*B['yan']*(.45*g1(B['du']-.12,.3)+.40*g1(B['dl']-.2,.3))); C=mix(C,koyu,(0 if B['kapali'] else 1)*yk*B['yan']*(.34*g1(B['du']-B['kt'],.10)*(1-ss(B['U'],.4,1.2))+.07*g1(B['dl']-.4,.30)))
    if B['ak']:
        x=B['U']; ti=np.nonzero(B['oy']>0)[0]; tb=C.copy(); tb[ti]=ak_renk(B['px'][ti],B['py'][ti])*(1-.26*(1-ss(-B['px'][ti],.84,1.12)))[:,None]; tb=mix(tb,(.56,.25,.21),1-ss(x,-1.02,-.80)); tb=mix(tb,(.50,.22,.18),ss(x,1.14,1.27)); tb=mix(tb,(.20,.075,.06),ss(B['du'],-.18,-.10)); C=C*(1-B['oy'][:,None])+tb*B['oy'][:,None]; C=mix(C,(.60,.20,.165),np.clip(B['et']*1.3,0,1)); su=yk*(B['yan']>.02)*ss(-B['dl'],-.035,.0)*(B['du']<0)*ss(x,-1.31,-1.22)*(1-ss(x,1.18,1.27)); C=mix(C,(.60,.27,.22),su*(1-B['oy'])*.8)
    else: C=mix(C,(.50,.17,.14),B['oy']); C=mix(C,(.55,.13,.11),B['et'])
    kd=.82*g1(B['du']+.012,.040)*ss(B['U'],-1.15,-.55)*(1-ss(B['U'],1.0,1.3)) if B['kapali'] else B['yan']*ss(B['du'],-.13,-.07)*(1-ss(B['du'],-.01,.045))*ss(B['U'],-1.05,-.7); C=mix(C,(.02,.012,.01),kirpik*yk*kd)                  # kirpik dibi koyu
    K=egri(np.array(kas_yol or [(.10,.125),(.20,.160),(.34,.185),(.46,.155),(.555,.085)]),80); D=((a[:,None,[0,2]]-K[None])**2).sum(2); k=D.argmin(1); t=k/79; en=np.interp(t,[0,.15,.5,1],[.024,.032,.026,.007])*kas_en
    C=mix(C,kas,on*(1-ss(np.sqrt(D.min(1))/en,.45,1.25))*(.85-.55*ss(t,.75,1))); boya(h.o,np.clip(C,0,1),.5)
    if B['ak']: p=(.5-.38*np.clip(np.maximum(su,B['oy']*ss(-B['du'],.13,.20)),0,1)).astype(np.float32); h.o.data.attributes.new('Puruz','FLOAT','POINT').data.foreach_set('value',p); N=h.o.data.materials[0].node_tree; q=N.nodes.new('ShaderNodeAttribute'); q.attribute_name='Puruz'; N.links.new(q.outputs['Fac'],next(x for x in N.nodes if x.type=='BSDF_PRINCIPLED').inputs['Roughness'])      # yas cizgisi ve goz pinari islak parlar
# tip -> (goz yaricapi, orta cizgiden uzaklik, goz_cevresi ayarlari, iris rengi)
TIPLER=dict(sade=(.105,.275,{},(.10,.055,.025)),genis=(.105,.275,dict(katlanti=.44,yag=.08,acik=1.22),(.06,.16,.22)),
 ortulu=(.105,.275,dict(katlanti=.05,kat_der=.02,yag=.21,sarkma=.03,egim=.10,acik=.80,ust_dolgu=.92),(.05,.022,.012)),
 yasli=(.105,.275,dict(sarkma=.15,egim=-.10,torba=.15,acik=.80,katlanti=.20,yag=.16,ust_dolgu=.80),(.14,.17,.13)),
 kizgin=(.105,.275,dict(acik=.68,yag=.24,katlanti=.16,egim=.09,sarkma=.03,ust_dolgu=.95),(.10,.055,.025)),
 iri=(.140,.300,dict(acik=1.35,katlanti=.34,yag=.08),(.05,.16,.06)),kapali=(.105,.275,dict(acik=0),None))
def goz_kur(h,tip='sade',iris=None,boyali=True,yer={},**ek):
    """h: Heykel (kafa() ya da ayni birimde kendi kafan). yer: goz_yeri'ne gider (x,z,R,yan). ek: tipin ayarlarini degistirir. Donen: S (alanlar), N (kafa + goz nesneleri)"""
    R,x,B,I=TIPLER[tip]; B={**B,**ek}; c,R,yan=goz_yeri(h,**{'x':x,'R':R,**yer}); acik=B.get('acik',1)>0
    siklastir(h,[c,c*[-1,1,1]],R*2.6,son=.74 if acik else .62); S=goz_cevresi(h,c,R,yan,**B); S['c'],S['R']=c,R          # acik ve kapali goz ayri siklik ister
    if boyali: ten_boya(h,S,c)
    puruzsuz(h.o); return S,[h.o]+(insan_gozu(c,R,iris or I or (.10,.055,.025),yan=yan,cevre=S) if acik else [])
