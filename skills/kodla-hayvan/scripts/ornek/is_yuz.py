# 6b yuz: agiz yarigi, cene, goz kapagi -> ag/yuz.blend. Girdi ag/yuru.blend (yoksa ag/rig.blend). arg: gorsel no
import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
from yuz import *; from rig import *; import time, shutil; from bak import Bak; from tur import T as TR, AD
arg=sys.argv[sys.argv.index('--')+1:]; no=arg[0] if arg else '1'; S=TR.S; C=B+'/ag'; t0=time.time(); G_=os.environ.get('HAYVAN_GIRDI',C); g_=next(f for f in (G_+'/yuru.blend',G_+'/rig.blend') if os.path.exists(f)); bpy.ops.wm.open_mainfile(filepath=g_); D=bpy.data.objects; o,o1,go,arm=[D[AD+x] for x in('_LOD0','_LOD1','_Goz','_Iskelet')]
if arm.animation_data: arm.animation_data.action=None
sifirla(arm); f=Agiz(np.array(TR.AGIZ)*S); CE,KP=TR.CENE,TR.KAPAK; SO=[]; U0=[len(ucgen(x)) for x in (o,o1)]
g0=gorunen_goz(o,go,TR.GOZ,S)
# doku: iki bos kare (cep, kapak); renk kapagin ustundeki tuyden alinir
im=oku_im(G_+'/'+AD+'_renk.png'); BOY=len(im); n=BOY//32; k1=bos_yer([o,o1],BOY,n)
def dolu(k): d=np.zeros((BOY,BOY),bool); d[k[1]-10:k[1]+n+10,k[0]-10:k[0]+n+10]=1; return d
import pisir as ps; uvm=ps.uv_maske; ps.uv_maske=lambda x,b:uvm(x,b)|dolu(k1); k2=bos_yer([o,o1],BOY,n); ps.uv_maske=uvm; k1_,k2_=[(k[0]/BOY,k[1]/BOY,n/BOY) for k in (k1,k2)]; print('dokuda cep',k1,'kapak',k2,'boy',n)
c,R,u,b,w=goz_eksen(TR.GOZ,S); P=nokta(o); uv=o.data.uv_layers.active.data; q=P-c; m=(np.hypot(q@u,q@w)<2.0*R)&(q@w>1.15*R)&(abs(q@u)<.7*R)&(q@b>-.2*R); r_=np.array([im[int(uv[l.index].uv[1]*BOY)%BOY,int(uv[l.index].uv[0]*BOY)%BOY,:3] for l in o.data.loops if m[l.vertex_index]]); TUY=np.median(r_,0); print('kapak rengi (sRGB)',TUY.round(2),'ornek',len(r_))
y,x=np.mgrid[-8:n+8,-8:n+8]/n; s_=lambda t,a,b_:sm((t-a)/(b_-a)); mx=lambda a,b_,t:a*(1-t[...,None])+np.array(b_)*t[...,None]; cep=mx(np.ones(x.shape+(3,))*(.20,.075,.07),(.075,.022,.026),s_(x,.06,.30)); cep=mx(cep,(.80,.38,.38),s_(x,.58,.60)); cep=mx(cep,(.62,.25,.26),s_(x,.58,.60)*s_(y,.3,.95)); ka=mx(np.ones(x.shape+(3,))*TUY*.93,np.array((.10,.05,.045)),1-s_(y,.055,.10))
for k,v in ((k1,cep),(k2,ka)): im[k[1]-8:k[1]+n+8,k[0]-8:k[0]+n+8,:3]=v
yaz_im(C+'/'+AD+'_renk.png',im)
for ek,bit,d in (('_normal','16',(.5,.5,1)),('_ao','8',(1,1,1))):
    a=oku_im(G_+'/'+AD+ek+'.png',True); a0=a.copy(); z=len(a)/BOY; mk=np.ones(a.shape[:2],bool)
    for k in (k1,k2): i0,i1,j0,j1=[int(v*z) for v in (k[1]-8,k[1]+n+8,k[0]-8,k[0]+n+8)]; a[i0:i1,j0:j1,:3]=d; mk[i0:i1,j0:j1]=0
    yaz_im(C+'/'+AD+ek+'.png',a,bit,True); fk=np.abs(oku_im(C+'/'+AD+ek+'.png',True)[...,:3]-a0[...,:3]).max(2)[mk].max(); print('doku',ek,'kareler disinda en cok fark %.5f'%fk); SO+=['doku bozuldu '+ek] if fk>.003 else []
if G_!=C: shutil.copy(G_+'/Goz_renk.png',C)
for i in bpy.data.images:
    if i.filepath and os.path.exists(C+'/'+os.path.basename(i.filepath)): i.filepath=C+'/'+os.path.basename(i.filepath); i.reload()
# kemikler: cene ortada, kapaklar goz merkezinde (dondukce kure uzerinde kayar)
kemik_ekle(arm,[('Jaw','Head',tuple(CE['bas']*S),tuple(CE['uc']*S),(0,0,-1)),('LidUp.L','Head',tuple(c),tuple(c+1.3*R*b),tuple(-w)),('LidLow.L','Head',tuple(c),tuple(c+1.1*R*b),tuple(w))])
def bag(x,ac_=True):                                                                # mesh islerken armature kapali
    for m in x.modifiers: m.show_viewport=ac_
def ag_say(x): bm=bmesh.new(); bm.from_mesh(x.data); r=(sum(len(e.link_faces)!=2 for e in bm.edges),sum(not e.is_contiguous for e in bm.edges if len(e.link_faces)==2)); bm.free(); return r
DO=CE.get('dolgu')
o.data.calc_loop_triangles(); _P=nokta(o); _L=[t.loops[:] for t in o.data.loop_triangles]; _T=[t.vertices[:] for t in o.data.loop_triangles]; _UV=np.array([q_.uv[:] for q_ in o.data.uv_layers.active.data]); _BV=BVHTree.FromPolygons(_P.tolist(),_T); _es=.55*float(TUY.mean())
def koyu(p):                                                                        # deri burada goz cizgisi boyasi mi
    n_=_BV.find_nearest(p); a_,b_,c_=_P[list(_T[n_[2]])]; k_=np.linalg.lstsq(np.c_[b_-a_,c_-a_],np.array(n_[0])-a_,rcond=None)[0]; q_=np.array([1-k_.sum(),*k_])@_UV[list(_L[n_[2]])]; return im[int(q_[1]*BOY)%BOY,int(q_[0]*BOY)%BOY,:3].mean()<_es
for x,nt,nf in ((o,12,6),(o1,8,4)):
    if DO: q_=nokta(x); q_[:,2]-=cene_dolgu(q_,f,DO[0]*S,DO[1]*S); tasi_nokta(x,q_)
    once=ag_say(x)
    yarik_ac(x,f,k1_,ic=CE['ic'],yuk=np.array(CE['yuk'])*S,derin=CE['derin']*S,kap=.06*S,dil=x is o)
    for yer,k in (('ust','LidUp'),('alt','LidLow')): kapak_ekle(x,TR.GOZ,S,k2_,yer,*KP[yer],k,nt=nt,nf=nf,uz=KP.get('uz',(1,1)),don=KP['don'][yer=='alt'] if 'uz' in KP else 0,koyu=koyu)
    jw=cene_agirlik(x,arm,f,S,CE['arka']*S,CE['alt']*S,ust=.004*S,on=CE.get('on',.72)); ak,ters=ag_say(x); print(x.name,'ucgen',len(ucgen(x)),'acik/cok yuzlu kenar',ak,'ters komsu',ters,'| once',once); SO+=['%s acik kenar %d'%(x.name,ak)] if ak>once[0] else []; SO+=['%s ters %d'%(x.name,ters)] if ters>once[1] else []; x.data.shade_smooth()
d=lambda *a:don(arm,*a); X=V3(1,0,0)
def agiz(k=1): d('Jaw',CE['aci']*k)
def goz(k=1): [(d('LidUp'+y_,KP['don'][0]*k),d('LidLow'+y_,KP['don'][1]*k)) for y_ in('.L','.R')]
POZ={'durus':lambda:0,'agiz':agiz,'goz':goz,'yarim':lambda:goz(.5),'ikisi':lambda:(agiz(),goz()),'kulak':lambda:[(d('Ear1'+y_,30),d('Ear2'+y_,30)) for y_ in('.L','.R')],'kafa':lambda:(d('Neck',20),d('Head',-25,X),agiz(),goz())}
yk=np.array([a.value for a in o.data.attributes['yuz'].data]); ad=[g.name for g in o.vertex_groups]; W=oku(o,ad); hd=sum(W[:,ad.index(a)] for a in ('Head','Jaw')); P0=al(o); OL={}
H0=arm.data.bones['Head'].matrix_local.inverted()
for p,fn in POZ.items():
    sifirla(arm); fn(); bpy.context.view_layer.update(); P1=al(o); M=arm.pose.bones['Head'].matrix@H0; Mt=np.array(M); Q=P0@Mt[:3,:3].T+Mt[:3,3]; dk=1000*np.linalg.norm(P1-P0,axis=1); OL[p]=dict(gorunen=gorunen_goz(o,go,TR.GOZ,S,M)/g0,pay=kapak_payi(o,go,TR.GOZ,S,M))
    ek='' 
    if p=='agiz': gv=(P0[:,1]>CE['arka']*S)|(P0[:,2]<CE['alt']*S); dz=dk[yk==2]; ek=' | boyun/gogus en cok %.3f mm, ust dudak %.3f mm, on dudak acikligi %.1f mm, agiz boyu %.1f mm'%(dk[gv].max(),dk[yk==1].max(),dz.max(),f.boy*1000); SO+=['cene boynu surukluyor'] if dk[gv].max()>.05 else []; ek+=' | gerilme %%99 %.2f, katlanan %d'%gerilme(P0,P1,ucgen(o),ciftler(o),komsu(o),f.kose,r=.10*S)
    if p=='kulak': yz=(yk>0)|((hd>.99)&(P0[:,2]<TR.GOZ['c'][2]*S)); ek=' | yuzde en cok %.3f mm'%dk[yz].max(); SO+=['kulak yuzu surukluyor'] if dk[yz].max()>.05 else []
    print('POZ %-6s gorunen goz %%%.1f  kapak payi %+.2f mm%s'%(p,100*OL[p]['gorunen'],OL[p]['pay'],ek))
    SO+=['%s: goz kapaktan cikiyor %.2f'%(p,OL[p]['pay'])] if OL[p]['pay']<0 else []
SO+=['durusta kapak gorunuyor %%%.1f'%(100*OL['durus']['gorunen'])] if OL['durus']['gorunen']<.985 else []; SO+=['goz tam kapanmiyor'] if OL['goz']['gorunen']>.0 else []
sifirla(arm)
# yuz klibi: kirpma (4 kapan, 1 dur, 4 ac), agiz, ikisi
for b_ in arm.pose.bones: b_.rotation_mode='QUATERNION'
AN={0:(0,0),8:(0,0),10:(.55,0),12:(1,0),13:(1,0),15:(.5,0),18:(0,0),26:(0,0),29:(0,.55),32:(.12,1),40:(.12,.9),46:(0,0),52:(0,0),56:(1,.35),60:(1,1),68:(1,1),73:(.3,.3),78:(0,0)}
animasyon(arm,'Yuz',{k:(lambda v=v:(goz(v[0]),agiz(v[1]))) for k,v in AN.items()},dongu=True); arm.animation_data.action=None; sifirla(arm); bpy.context.scene.frame_set(0)
bpy.ops.wm.save_as_mainfile(filepath=C+'/yuz.blend',copy=True)
# eski hareket ayni mi: onayli dosya ile iki yonlu en yakin nokta
ESKI=os.environ.get('HAYVAN_ESKI'); from rig import bagla
def dolmayan(x,q):                                                                  # dolguyla kipirdamayan ve komsusu da kipirdamayan noktalar
    m=cene_dolgu(q,f,DO[0]*S,DO[1]*S)>0 if DO else np.zeros(len(q),bool); E_=komsu(x); n_=m.copy()
    for _ in range(2): n_[E_[:,0]]|=n_[E_[:,1]]; n_[E_[:,1]]|=n_[E_[:,0]]
    return ~n_
if ESKI and os.path.exists(ESKI):
    YE={}
    for a in ('Yuru','Kos'):
        if a in bpy.data.actions: bagla(arm,bpy.data.actions[a]); YE[a]=[(k,(bpy.context.scene.frame_set(k),al(o))[1]) for k in range(int(bpy.data.actions[a].frame_range[1])+1)]
    T1=ucgen(o); dis=(yk<3)&dolmayan(o,nokta(o))&((yk==0)|(not DO)); T1d=T1[(yk[T1]<3).all(1)|(yk[T1]==5).any(1)&(yk[T1]!=3).all(1)&(yk[T1]!=4).all(1)&(yk[T1]<6).all(1)]; bpy.ops.wm.open_mainfile(filepath=ESKI); D=bpy.data.objects; e,ar=D[AD+'_LOD0'],D[AD+'_Iskelet']; T0=ucgen(e); de=dolmayan(e,nokta(e)); print('ESKI karsilastirma: cene dolgusu disinda',de.sum(),'/',len(de),'nokta')
    for a,L in YE.items():
        bagla(ar,bpy.data.actions[a]); en=[0,0]
        for k,Pn in L:
            bpy.context.scene.frame_set(k); Pe=al(e); A_,B_=BVHTree.FromPolygons(Pe.tolist(),T0.tolist()),BVHTree.FromPolygons(Pn.tolist(),T1d.tolist()); en[0]=max(en[0],max(B_.find_nearest(p)[3] for p in Pe[de])); en[1]=max(en[1],max(A_.find_nearest(p)[3] for p in Pn[dis]))
        print('ESKI %s: %d kare, eski->yeni %.5f mm, yeni->eski %.5f mm'%(a,len(L),en[0]*1000,en[1]*1000)); SO+=['eski %s degisti'%a] if max(en)>1e-5 else []
    bpy.ops.wm.open_mainfile(filepath=C+'/yuz.blend'); D=bpy.data.objects; o,o1,go,arm=[D[AD+x] for x in('_LOD0','_LOD1','_Goz','_Iskelet')]; bagla(arm,None)
# gorsel
g=Bak(B+'/gorsel',px=460); O=V3(TR.YUZ)*S; W_=TR.YUZ_GEN*S*.82; az=f.Q.mean(0)*V3(0,1,1); g.kadraj.update(y3=((.6,-1,.15),O,W_),yo=((0,-1,.02),O,W_),yy=((1,-.05,.02),O,W_),ag=((.55,-1,-.12),az,W_*.42),go=((.5,-1,.1),c,W_*.30),gy=((1,-.25,.15),c,W_*.30))
if 1:
    TT=[]
    for p,L in (('durus',('y3','yo','yy','ag')),('agiz',('y3','yo','yy','ag')),('goz',('y3','yo','yy','go')),('ikisi',('y3','yo','yy','gy')),('kulak',('y3','yo','yy','go')),('kafa',('y3','yo','yy','ag'))):
        sifirla(arm); POZ[p](); TT.append([g.cek(k,'renk',[o,go]) for k in L])
    g.yaz(TT,'yuz_'+no); TT=[]
    for x,p,L in ((o,'agiz',('ag','yy','yo')),(o,'goz',('go','gy','yo')),(o1,'ikisi',('y3','ag','yo'))): sifirla(arm); POZ[p](); TT.append([g.cek(k,'gri',[x,go]) for k in L])
    g.yaz(TT,'yuzgri_'+no)
print('YUZ',SO or 'SORUN YOK','ucgen once',U0,'sure',time.time()-t0)
