# 3 oyun agi LOD0/LOD1 -> ag/ag.blend
import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
from oyun import *; from tur import T as TR, AD, olculer; import time; from uv import *; from pisir import *; from goruntu import Goruntu
arg=sys.argv[sys.argv.index('--')+1:]; S=TR.S; t0=time.time(); C=B+"/ag"; os.makedirs(C,exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=B+"/form.blend")
P=olculer()                # yalniz olculeri al, alan hesaplama
sade=bpy.data.objects['sade']; [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o!=sade]
n=len(sade.data.vertices); p=np.empty(n*3); sade.data.vertices.foreach_get('co',p); sade.data.vertices.foreach_set('co',p*S); sade.data.update(); import form; form.disa_cevir(sade.data)
F=Form(sade); GO,KU,BO,ON,AR=TR.GO,TR.KU,TR.BO,TR.ON,TR.AR
def kur(V_):
    GZ=dict(TR.GOZ,dis=V_['dis'])
    K=Kafes()
    HAT=[(y+(V_['kay'] if j<=GO+1 else V_['onk'] if abs(j-ON)<2 else V_['ark'] if abs(j-AR)<2 else 0),z+(V_['zk'] if j<=GO+1 else 0),e) for j,(y,z,e) in enumerate(TR.HAT)]
    R=[[K.n('g%d_%d'%(j,i),q) for i,q in enumerate(orta_halka(F,(0,y*S,z*S),(0,1,e),OZ,tavan=1.5))] for j,(y,z,e) in enumerate(HAT)]
    d_go,d_ku,d_on,d_ar=K.govde(R,[(GO,2),(KU,1),(ON,5),(AR,5)]); K.yarim_kapak(R[0],F,'burun',-OY)
    # goz yuvasi
    c,Rg,b=P['goz']; A_,B_,C_=goz_halka(F,c*S,Rg*S,b,*[GZ[k] for k in('ust','alt','gen','egim','dis')]); K.otur_halka(d_go,A_); oran=goz_ac(K,F,[i for r in R for i in r if i not in d_go] if V_['pay'] else [],c*S,Rg*S,b,*[GZ[k] for k in('ust','alt','gen','egim','dis')],pay=V_['pay'] or 0); goz_yay(K,F,R,d_go,c*S,Rg*S,b,V_['duz']); G_=K.boru(d_go,[B_,C_],'goz',hizala=True); K.kapak(G_[-1],F,'goz_dip',bir(b)); K.dik(*G_[1],G_[1][0]); K.dik(d_go[7],R[GO-1][8]) if 0 else None
    # kulak
    U_=TR.KULAK; q0,q1,nz=U_['q0'],U_['q1'],V3(U_['yuz']); y=bir(q1-q0); nn=bir(nz-y*(nz@y)); L=np.linalg.norm(q1-q0); E=[(q0+y*L*t-nn*.012)*S for t in (.10,.27,.45,.64,.82,.95)]
    KL=uzuv(K,F,d_ku,halka(F,E[0],y,nn,8,tavan=1.8),E[1:],nn,'kulak',y,tavan=2.6,T=[y]*5); K.dik(*[h[min(range(8),key=lambda i:K.p(h[i])@nn)] for h in KL])
    # bacaklar
    J=TR.J
    BC={}
    for k,d,ad,zs in ((ON,d_on,'on',TR.KOK['on']),(AR,d_ar,'ar',TR.KOK['ar'])):
        j=[V3(q)*S for q in J[ad]]; M=eklem(j,.034*S)+[j[-1]-V3(0,0,.028*S)]; T=[bir(M[min(i+1,len(M)-1)]-M[max(i-1,0)]) for i in range(len(M))]; T[-1]=T[-2]=-OZ; T=[V3(0,x,-1) for x in (-.45,-.42,-.32,-.12,.12)]+T[5:] if ad=='ar' else T; T=[bir(t+np.tan(np.radians(e))*OX) for t,e in zip(T,[50,42,32,22,12,5]+[0]*len(T))]
        M,T=(M[2:],T[2:]) if ad=='ar' else (M,T); BC[ad]=B1=uzuv(K,F,d,bacak_kok(F,HAT[k][0]*S,zs*S,S),M,-OY,ad,-OZ,T=T); ic=min(range(8),key=lambda i:K.p(B1[-4][i])[0]); K.dik(*[h[ic] for h in B1]); K.dik(R[k][7],R[k][8])
    # kuyruk
    G=K.yarim_kapak(R[-1],F,'kic',OY); from heykel import egri; Q=egri(np.array(P['kuyruk']),101); ks=[Q[int(t*100)]*S for t in TR.KUT]
    KY=K.orta_uzuv(G,[orta_halka(F,m,ks[min(i+1,len(ks)-1)]-ks[max(i-1,0)],OZ if ks[min(i+1,len(ks)-1)][2]-ks[max(i-1,0)][2]<.05 else V3(0,-1,.5),4,tavan=1.6) for i,m in enumerate(ks)],'kuyruk',F,ks[-1]-ks[-2])
    K.dik(*[r[8] for r in R],G[0][3]); K.dik(*[h[4] for h in KY]); K.dik(*KY[0]); K.dik(*R[BO])
    lod1=K.nesne(AD+'_LOD1'); lod0=bol(lod1,AD+'_LOD0'); gc=c*S; goz_b=lambda p:np.linalg.norm(V3(abs(p[0]),p[1],p[2])-gc)<Rg*S*(1.6 if V_['pay'] else 1.45) and (not V_['pay'] or oran(V3(abs(p[0]),p[1],p[2]))<GZ['dis']+.02)
    kr=lambda p:p[0]<.15*S and .45*S<p[2]<.70*S; dr=lambda p:np.linalg.norm(p-gc)<Rg*S*1.12
    surumler(lod0,lod1,F,kirisik=kr,kilit=goz_b,dar=dr); return lod0,lod1
# AG=None ise 8 ayar denenir, en az katlanan secilir; secileni tur dosyasina AG olarak yaz
def kotu(o):   # katlanan dortgen + forma ters yuz
    n=0
    for f in o.data.polygons:
        a,b_,c_,d_=[V3(o.data.vertices[i].co) for i in f.vertices]; n+=(np.cross(b_-a,c_-a)@np.cross(c_-a,d_-a)<=0)+(F.yakin((a+b_+c_+d_)/4)[1]@V3(f.normal)<0)
    return n
DEN=[dict(dis=TR.GOZ['dis'],duz=200,pay=.3,kay=0,zk=0,onk=a,ark=b) for a,b in ((0,0),(0,.02),(0,-.02),(0,-.04),(.02,-.03),(-.02,.03),(-.02,-.03),(.02,.02))]
if TR.AG: DEN=[TR.AG]
en=None
for V_ in DEN:
    try: q=kur(V_); m=kotu(q[0])+kotu(q[1]); print('DENE',V_,'kotu yuz',kotu(q[0]),kotu(q[1]))
    except Exception as e: print('DENE',V_,'HATA',e); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o!=sade]; continue
    if en is None or m<en[0]: [bpy.data.objects.remove(o) for o in (en[1] if en else ())]; en=(m,q,V_)
    else: [bpy.data.objects.remove(o) for o in q]
(lod0,lod1)=en[1]; print('SECILDI',en[2],'kotu yuz',en[0]); lod0.name,lod1.name=AD+'_LOD0',AD+'_LOD1'
s_=denetle(lod0,F,sinir=24*S)+denetle(lod1,F,sinir=.03*F.boy*1000); print('ag',time.time()-t0)
bpy.ops.wm.save_as_mainfile(filepath=C+"/ag.blend",copy=True)
g=Goruntu(C,sade); O=V3(TR.YUZ)*S; YA=TR.J['ar'][0][1]; g.kadraj.update(kafa=((1,-.9,.4),O,.52),kafaon=((0,-1,.05),O,.52),kasik=((.6,-.7,-.6),V3(.1,YA-.2,.55)*S,.5),kuyruk=((.8,1,.4),V3(TR.KUY[len(TR.KUY)//2])*S,.65),ickok=((-.5,-1,-.3),V3(.10,-.02,.50)*S,.22),gozyakin=((.6,-1,.1),V3(TR.GOZ['c'])*S,.18),kasik2=((-.5,.9,-.3),V3(.10,YA,.52)*S,.25),pati=((.7,-1,.4),V3(.1,-.05,.15)*S,.25))
g.tel(lod0,'tel0','yan','on','uca' if 0 else 'arka','kafa','kafaon','kasik','kuyruk','pati','ust','ickok','gozyakin','kasik2',kol=4); g.tel(lod1,'tel1','yan','on','kafa')
