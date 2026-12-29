# kus 1: govde formu + oyun agi + ayri kabuk parcalar -> ag/kus_ag.blend. arg: voksel, gorsel no
import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
from oyun import *; import kus_tur as TR, time, kabuk; from kus_tur import S,AD; from form import tek_parca; from heykel import Heykel; from kurk import *; from bak import Bak; from goruntu import Goruntu; import sahne
arg=sys.argv[sys.argv.index('--')+1:]; dx=float(arg[0]); no=arg[1]; t0=time.time(); sahne.temiz(); C=B+'/ag'
A=TR.govde_alan(dx); y=tek_parca(A.ag('govde')); h=Heykel(y); h.yumusat(w=np.ones(len(h.v)),tur=3)
sade=y.copy(); sade.data=y.data.copy(); sade.name='sade'; bpy.context.scene.collection.objects.link(sade)
def olcekle(o): n=len(o.data.vertices); p=np.empty(n*3); o.data.vertices.foreach_get('co',p); o.data.vertices.foreach_set('co',p*S); o.data.update(); return p.reshape(-1,3)
# sirtta kisa tuy uclari (kus.py ile ayni)
rng=np.random.default_rng(2); KY=[((0,-.42,.62),(0,.2,-1)),((0,.1,.95),(0,1,-.3)),((0,.35,.75),(0,1,-.4)),((.2,.2,.85),(.1,1,-.4)),((0,.2,.25),(0,1,.1)),((.2,.3,.35),(0,1,.1))]
f=lambda v:((v[:,1]>.10)&(v[:,2]>.72)&(v[:,2]<.95)&(v[:,0]<.22)); isler=dok(h,aday(h,f,rng,4000),[k[0] for k in KY],[k[1] for k in KY],lambda v:np.full(len(v),.13),rng,oran=1.75,ara=1.35,oynat=.10); H=tutam_bas(h,isler,.13); h.yumusat(w=(H>0)*1.,tur=2); h.nor()
rk=TR.govde_renk(olcekle(y),H); a=y.data.color_attributes.new('Renk','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[rk,np.ones(len(rk))].astype(np.float32).ravel()); y.data.attributes.new('parca','INT','POINT')
olcekle(sade); F=Form(sade); print('form',time.time()-t0)
# kafes: yan siluetten yelpaze kesitler; her kesit on ve sirt cizgisinden birer noktayi baglar, birbirini kesmez
M=V3(0,-.02,.74)*S; ac=np.radians(np.arange(0,360,1.)); PR=np.array([F.isin(M+3*S*V3(0,np.cos(q),np.sin(q)),-V3(0,np.cos(q),np.sin(q)))[0] for q in ac]); i0=int(np.argmax(PR[:,2])); i1=int(np.argmax(PR[:,1]-.0*PR[:,2]))
yol=lambda I:(lambda Q:(lambda L:lambda u:np.array([np.interp(u*L[-1],L,Q[:,c]) for c in range(3)]))(np.insert(np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1)),0,0)))(PR[I])
ON=yol(np.arange(i0,i1+361)%360 if i1<i0 else np.arange(i0,i1+1)); SI=yol(np.arange(i0,i1-1,-1) if i1<i0 else np.arange(i0+360,i1-1,-1)%360)
FO=[.055,.110,.165,.235,.310,.385,.460,.535,.610,.685,.760,.835,.905,.955]; FS=[.060,.130,.200,.275,.345,.415,.485,.555,.625,.695,.765,.835,.900,.950]; GO=2; BO=4; n=12
gc=V3(TR.GOZ['c'])*S; k_=SI(FS[GO]); FO[GO]=min(np.linspace(.08,.26,400),key=lambda u:abs(np.cross(ON(u)-k_,(gc-k_)*[0,1,1])[0])); FO[0],FO[1]=FO[GO]*.36,FO[GO]*.68; print('goz sirasi',round(FO[GO],3))
K=Kafes(); R=[]
for j,(u,v) in enumerate(zip(FO,FS)): p,q=ON(u),SI(v); R.append([K.n('g%d_%d'%(j,i),x) for i,x in enumerate(orta_halka(F,(p+q)/2,np.cross((1,0,0),q-p),q-p,n,tavan=1.6))])
gi=min(range(2,n-1),key=lambda i:np.linalg.norm(K.p(R[GO][i])-gc)); print('goz sutunu',gi); d_go,=K.govde(R,[(GO,gi-1)]); G0=K.yarim_kapak(R[0],F,'tepe',OZ); G1=K.yarim_kapak(R[-1],F,'kic',OY)
gz=[TR.GOZ[k] for k in('ust','alt','gen','egim')]; Rg=TR.GOZ['R']*S; bk=TR.GOZ['bak']; A_,B_,C_=goz_halka(F,gc,Rg,bk,*gz,1.36); K.otur_halka(d_go,A_); oran=goz_ac(K,F,[i for r in R for i in r if i not in d_go],gc,Rg,bk,*gz,1.36,pay=.3); goz_yay(K,F,R,d_go,gc,Rg,bk,40)
G_=K.boru(d_go,[B_,C_],'goz',hizala=True); K.kapak(G_[-1],F,'goz_dip',bir(bk)); K.dik(*G_[1],G_[1][0])
K.dik(*G0[0][3:0:-1],*[r[0] for r in R[:BO+1]]); K.dik(*R[BO]); K.dik(*[r[n] for r in R[BO:]],*G1[0][5:2:-1])
l1=K.nesne(AD+'_LOD1'); l0=bol(l1,AD+'_LOD0'); sag=lambda p:V3(abs(p[0]),p[1],p[2]); kl=lambda p:np.linalg.norm(sag(p)-gc)<Rg*1.6 and oran(sag(p))<1.38; surumler(l0,l1,F,kilit=kl,dar=lambda p:np.linalg.norm(p-gc)<Rg*1.12 or oran(p)<1.2)
def yuva_duz(o):
    """Goz yuvasinin ici (dikisle cevrili ada): kenar sabit, icerisi gergin zar + sig canak. Kapak altinda kalan katlanmayi acar; goz kuresi onu ortar."""
    bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); say=0; yv=bm.faces.layers.int.new('yuva')
    for m in (1,-1):
        c=gc*V3(m,1,1); b=bir(V3(bk)*V3(m,1,1)); f0=min(bm.faces,key=lambda f:np.linalg.norm(V3(f.calc_center_median())-(c+.55*Rg*b))); Y={f0}; s_=[f0]
        while s_:
            for e in s_.pop().edges:
                if not e.seam:
                    for g in e.link_faces:
                        if g not in Y: Y.add(g); s_.append(g)
        assert len(Y)<120,'yuva adasi kapanmiyor'; [f.__setitem__(yv,1) for f in Y]; ke={v for f in Y for e in f.edges if e.seam for v in e.verts}; ic=[v for v in {v for f in Y for v in f.verts} if v not in ke]; say+=len(ic)
        for _ in range(300):
            y_={v:sum((e.other_vert(v).co for e in v.link_edges),Vector())/len(v.link_edges) for v in ic}
            for v,q in y_.items(): v.co=q
        R_=max(np.linalg.norm(V3(v.co)-c-((V3(v.co)-c)@b)*b) for v in ke)
        for v in ic: q=V3(v.co)-c; v.co=Vector(V3(v.co)-.22*Rg*b*(1-min(np.linalg.norm(q-(q@b)*b)/R_,1)**2))
    bm.normal_update(); bm.to_mesh(o.data); bm.free(); print('goz yuvasi duzlendi, nokta',say)
yuva_duz(l0)
SO=denetle(l0,F,sinir=24*S,dar=lambda p:np.linalg.norm(p-gc)<Rg*1.02)+denetle(l1,F,sinir=.03*F.boy*1000)
# kabuklar
PA=TR.parcalar(); kb=[kabuk.ag(PA,AD+'_kabuk%d'%i,i,S) for i in (0,1,2)]
for k in kb: bm=bmesh.new(); bm.from_mesh(k.data); print(k.name,'parca',len(PA),'ucgen',sum(len(q.verts)-2 for q in bm.faces),'acik',sum(len(e.link_faces)!=2 for e in bm.edges),'ters',sum(not e.is_contiguous for e in bm.edges)); bm.free()
# kanat kapaliyken govdeye payi: kabugun ic yuzu ile govde
kt=F; ad=[p.ad for p in PA]; q=kb[0]; pk=np.array([x.value for x in q.data.attributes['parca'].data]); Q=np.array([v.co[:] for v in q.data.vertices]); m=np.array([ad[i-1].startswith(('Yaprak','Feather')) for i in pk]); z=[]
for p,i in zip(Q[m],pk[m]):
    u,nn,_=F.yakin(p); z.append(((p-u)@nn*1000,ad[i-1],np.round(p/S,2)))
kok=lambda e:e[1].startswith('Yaprak') and e[2][1]<-.14; ic=[e for e in z if not kok(e)]; e=min(ic,key=lambda e:e[0]); print('kanat-govde en az pay mm (kok haric): %.2f'%e[0],e[1],e[2],'| kok gomme %.2f'%min(e[0] for e in z if kok(e)))
SO+=['kanat govdeye batiyor'] if e[0]<0 else []
for o_ in (l0,l1): o_['yelpaze']=[float(x) for u,v in zip(FO,FS) for p_,q_ in ((ON(u),SI(v)),) for x in (*((p_+q_)/2)[1:],*bir(np.cross((1,0,0),q_-p_)*(1 if np.cross((1,0,0),q_-p_)[2]<0 or np.cross((1,0,0),q_-p_)[1]>0 else -1))[1:])]
kb[2].name='yogun_kabuk'; y.name='yogun_govde'; bpy.data.objects.remove(sade); bpy.ops.wm.save_as_mainfile(filepath=C+'/kus_ag.blend',copy=True); print('KUSAG',SO or 'SORUN YOK',time.time()-t0)
for o in (y,kb[2]): sahne_m=sahne.malzeme(o.name,puruz=.62,nitelik='Renk'); o.data.materials.clear(); o.data.materials.append(sahne_m); o.data.shade_smooth()
gzl=sahne.goz(tuple(gc),Rg,bk,iris=1.05)
g=Bak(B+'/gorsel',orta=V3(TR.ORTA)*S,gen=1.75*S,px=460); g.kadraj['yuz']=((.8,-1,.12),V3(0,-.25,1.0)*S,.85*S); g.kadraj['kanat']=((1,.35,.3),V3(.2,.25,.6)*S,1.05*S)
g.tablo('k_ag_'+no,[[('yan','renk'),('uc','renk'),('on','renk'),('uca','renk')],[('yan','gri'),('kanat','renk'),('yuz','renk'),('yan','siluet')]],[y,kb[2]]+gzl)
g.tablo('k_ag0_'+no,[[('yan','gri'),('uc','gri'),('uca','gri'),('ust','gri')]],[l0,kb[0]]+gzl)
g=Goruntu(B+'/gorsel',l0); g.kadraj['yuz']=((.6,-1,.1),gc*[.4,1,1],.6*S); g.kadraj['goz']=((.66,-.75,.05),gc,.26*S); g.kadraj['goz2']=((.3,-.75,-.4),gc,.26*S); g.tel(l0,'k_tel0_'+no,'yan','yuz','goz','goz2',kol=4); g.tel(l1,'k_tel1_'+no,'yan','on','ust','yuz',kol=4); g.boy*=1.3; g.tel(kb[0],'k_telk_'+no,'yan','ust',kol=2)
print('sure',time.time()-t0)
print('kanat parca paylari mm (en az / en cok): '+' '.join('%s %.1f/%.1f'%(a,min(e[0] for e in ic if e[1]==a),max(e[0] for e in ic if e[1]==a)) for a in ad if a.endswith('.L') and a.startswith(('Yaprak','Feather'))))
