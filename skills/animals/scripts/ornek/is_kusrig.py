# kus 3: iskelet, agirlik, goz kapagi, poz sinamasi -> ag/kus_rig.blend. arg: gorsel no
import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
from rig import *; import kus_tur as TR, time, sys as _s; from kus_tur import S,AD,V3,bir,sm; _s.modules.pop('kus_poz',None); import kus_poz as KP; from yuz import kapak_ekle,gorunen_goz,kapak_payi; from bak import Bak; from mathutils.bvhtree import BVHTree
no=sys.argv[sys.argv.index('--')+1:][0]; t0=time.time(); C=B+'/ag'; bpy.ops.wm.open_mainfile(filepath=C+'/kus_pismis.blend'); D=bpy.data.objects; o,o1,go=D[AD+'_LOD0'],D[AD+'_LOD1'],D[AD+'_Goz']; SO=[]
s_=lambda *p:tuple(V3(p if len(p)==3 else p[0])*S); X,Y,Z=V3(1,0,0),V3(0,1,0),V3(0,0,1); ka=lambda a,r=0.,c=.03:tuple(TR.kanat_yer(a,r,c)*S)
OM=[(0,.12,.50),(0,.05,.58),(0,-.04,.68),(0,-.09,.80),(0,-.12,.89),(0,-.16,1.20)]
K=[(a,OA,s_(*OM[i]),s_(*OM[i+1]),-Z) for i,(a,OA) in enumerate(zip(('Hips','Spine','Chest','Neck','Head'),(None,'Hips','Spine','Chest','Neck')))]
gc,bk=V3(TR.GOZ['c']),bir(TR.GOZ['bak']); K+=[('Jaw','Head',s_(*TR.GAGA_MEN),s_(0,-.585,.886),-Z),('Crest','Head',s_(0,-.17,1.22),s_(0,-.04,1.36),Y),('Eye.L','Head',s_(gc),s_(gc+.1*bk),-Z),('LidUp.L','Head',s_(gc),s_(gc+.094*bk),-Z),('LidLow.L','Head',s_(gc),s_(gc+.080*bk),Z)]
K+=[('Tail','Hips',s_(0,.42,.555),s_(0,.80,.51),Z)]+[(TR.KUY[i][0],'Tail',s_(.05*np.sin(np.radians(TR.KUY[i][1])),.43,.555),s_(.38*np.sin(np.radians(TR.KUY[i][1])),.43+.38*np.cos(np.radians(TR.KUY[i][1])),.505),Z) for i in (1,2)]
n0=tuple(-TR.kanat_nor(.0,0.)); K+=[('UpperArm.L','Chest',ka(0,0,-.01),ka(.18),n0),('LowerArm.L','UpperArm.L',ka(.18),ka(.34),n0),('Hand.L','LowerArm.L',ka(.34),ka(.52),n0)]
for i,(ad,a,r,k,ac,L,w) in enumerate(TR.TUY): b=np.radians(k); K.append((ad+'.L','Hand.L' if a>=.33 else 'LowerArm.L' if a>=.18 else 'UpperArm.L',ka(a,r,TR.KAT(i)),ka(a+np.cos(b)*L,r+np.sin(b)*L,TR.KAT(i)),n0))
K+=[('UpperLeg.L','Hips',s_(TR.KALCA),s_(TR.TOPUK),Y),('LowerLeg.L','UpperLeg.L',s_(TR.TOPUK),s_(TR.AYAK),-Y),('Foot.L','LowerLeg.L',s_(TR.AYAK),s_(TR.PARMAK),-Z)]
arm=iskelet(AD+'_Iskelet',K); ad=[b.name for b in arm.data.bones if b.name!='Root' and 'Lid' not in b.name]; PA=[p.ad for p in TR.parcalar()]; ix=ad.index
YE=np.array(o['yelpaze']).reshape(-1,4)
def agirlik(x):
    P=nokta(x); pk=np.array([v.value for v in x.data.attributes['parca'].data]); W=np.zeros((len(P),len(ad))); g=pk==0; q=P[g]; h=q/S
    d=np.array([(q[:,1]-c[0])*c[2]+(q[:,2]-c[1])*c[3] for c in YE]); d=d*np.sign(d[:,h[:,2].argmin()].sum()); u=np.zeros(len(q))      # kesit sirasi: 0 tepe .. 13 kic
    for j in range(len(YE)-1): m=(d[j]>0); u[m]=j+np.clip(d[j][m]/np.maximum(d[j][m]-d[j+1][m],1e-9),0,1)
    ck=[3.2,4.9,6.7,8.7,10.6]; w=np.zeros((len(q),len(ad))); T=[np.clip((u-a)/(b-a),0,1) for a,b in zip(ck,ck[1:])]; T=[t*t*(3-2*t) for t in T]; k_=np.ones(len(q))
    for i,b in enumerate(('Head','Neck','Chest','Spine','Hips')): w[:,ix(b)]=k_*(1-T[i]) if i<4 else k_; k_=k_*(T[i] if i<4 else 1)
    t=sm(h[:,1],.46,.58)*.8; w*=(1-t)[:,None]; w[:,ix('Tail')]+=t
    for y,ek in ((1,'.L'),(-1,'.R')): r=np.linalg.norm((h-[y*.135,.03,.29])/[1,1.1,1],axis=1); t=.85*(1-sm(r,.05,.17))*(h[:,0]*y>0); w*=(1-t)[:,None]; w[:,ix('UpperLeg'+ek)]+=t
    W[g]=w
    for i,a in enumerate(PA,1):
        m=pk==i; h=P[m]/S; ek=a[-2:] if a[-2:] in('.L','.R') else ''; kk=a[:-2] if ek else a
        if kk=='Yaprak':
            s=(h[:,1]-TR.OMZ[0])*np.cos(TR.EG)-(h[:,2]-TR.OMZ[1])*np.sin(TR.EG); a1,a2=sm(s,.11,.25),sm(s,.28,.40); W[m,ix('UpperArm'+ek)]=1-a1; W[m,ix('LowerArm'+ek)]=a1*(1-a2); W[m,ix('Hand'+ek)]=a1*a2
        elif kk=='Bacak': t=sm(h[:,2],.140,.190); W[m,ix('UpperLeg'+ek)]=t; W[m,ix('LowerLeg'+ek)]=1-t
        else: W[m,ix({'GagaUst':'Head','GagaAlt':'Jaw','Tepe1':'Crest','Tepe2':'Crest'}.get(kk,'Foot'+ek if kk.startswith('Parmak') else kk+ek))]=1
    yaz(x,arm,ad,sinirla(W)); return W
ka0=tuple(o['kapak_kare']); KARE=dict(ust=(ka0[0],ka0[1],ka0[2]/2),alt=(ka0[0]+ka0[2]/2,ka0[1],ka0[2]/2)); _p=nokta(o); _f=[tuple(q.vertices) for q in o.data.polygons]; _y=[v.value for v in o.data.attributes['yuva'].data]; _b=BVHTree.FromPolygons(_p.tolist(),_f)
koyu=lambda q:bool(_y[_b.find_nearest(q)[2]])                                       # goz yuvasinin koyu ici
for x,nt,nf in ((o,10,5),(o1,6,3)): agirlik(x); [kapak_ekle(x,TR.GOZ,S,KARE[yer],yer,*TR.KAPAK[yer],k,nt=nt,nf=nf,uz=TR.KAPAK['uz'],don=TR.KAPAK['don'][yer=='alt'],koyu=koyu) for yer,k in (('ust','LidUp'),('alt','LidLow'))]; x.data.shade_smooth()
w=np.zeros((len(go.data.vertices),2)); x_=nokta(go)[:,0]; w[x_>0,0]=1; w[x_<0,1]=1; yaz(go,arm,['Eye.L','Eye.R'],w)
for x in (o,o1): bm=bmesh.new(); bm.from_mesh(x.data); print('UCGEN',x.name,len(ucgen(x)),'acik',sum(len(e.link_faces)!=2 for e in bm.edges),'ters',sum(not e.is_contiguous for e in bm.edges if len(e.link_faces)==2),'agirliksiz',sum(not v.groups for v in x.data.vertices)); bm.free()
A=arm
def dur(): return KP.govde(A)
POZ={'durus':lambda:0,'acik':lambda:KP.kanat(A,1,5),'yukari':lambda:KP.kanat(A,1,50,dir=-8,bil=-10),'asagi':lambda:KP.kanat(A,1,-40,tw=-8,dir=10,bil=10),'kirik':lambda:KP.kanat(A,1,5,20,15,40,45,.6,12),'yari_ac':lambda:KP.kanat(A,.5,10),'ceyrek':lambda:KP.kanat(A,.2,0),
 'bas_asagi':lambda:KP.bas(A,22),'bas_yukari':lambda:KP.bas(A,-18),'bas_yana':lambda:KP.bas(A,0,40,8),'gaga_goz':lambda:(KP.gaga(A,18),KP.goz(A,1)),'goz':lambda:KP.goz(A,1),'comel':lambda:KP.bacaklar(A,KP.govde(A,-.075,10)),'topla':lambda:KP.bacaklar(A,KP.govde(A,.0,-8),(0,.07,.11),45),'kuyruk':lambda:KP.kuyruk(A,25,1)}
pk=np.array([v.value for v in o.data.attributes['parca'].data]); yk=np.array([v.value for v in o.data.attributes['yuz'].data]); T=ucgen(o); P0=al(o); ka_=[i for i,a in enumerate(PA,1) if a.startswith(('Yaprak','Feather'))]; s0=(P0[:,1]/S-TR.OMZ[0])*np.cos(TR.EG)-(P0[:,2]/S-TR.OMZ[1])*np.sin(TR.EG); km=np.isin(pk,ka_); kok=np.isin(pk,[PA.index(a)+1 for a in('Yaprak.L','Yaprak.R')])&(s0<.05)
TG=T[(pk[T]==0).all(1)&(yk[T]==0).all(1)]; E=komsu(o); eb=E[(pk[E]==0).all(1)&(yk[E]==0).all(1)]; H0=arm.data.bones['Head'].matrix_local.inverted(); g0=gorunen_goz(o,go,TR.GOZ,S); OL={}
def batma(P):
    """Kanat noktalarinin govdeye gore payi (mm, eksi = icinde), kok bolgesi haric; kokun en derin ve en disari noktasi."""
    b=BVHTree.FromPolygons(P.tolist(),TG.tolist()); f=lambda I:np.array([(lambda h:(Vector(P[i])-h[0]).dot(h[1])*1000 if h[3]*1000<25 else 25.)(b.find_nearest(Vector(P[i]))) for i in I]); return f(np.flatnonzero(km&~kok)),f(np.flatnonzero(kok))
for p,fn in POZ.items():
    sifirla(arm); fn(); bpy.context.view_layer.update(); P=al(o); d,k=batma(P); l0=np.linalg.norm(P0[eb[:,0]]-P0[eb[:,1]],axis=1); l1=np.linalg.norm(P[eb[:,0]]-P[eb[:,1]],axis=1); r=(l1+2e-4)/(l0+2e-4); M=arm.pose.bones['Head'].matrix@H0
    OL[p]=(d.min(),k.min()); print('POZ %-10s kanat payi en az %+.2f mm (icerde %d nokta) | kok en derin %+.2f, icerdeki kok noktasi %d/%d | govde gerilme %%1 %.2f %%99 %.2f | goz %%%.0f kapak payi %+.2f mm | taban z %.2f mm'%(p,d.min(),(d<-.05).sum(),k.min(),(k<0).sum(),len(k),np.percentile(r,1),np.percentile(r,99),100*gorunen_goz(o,go,TR.GOZ,S,M)/g0,kapak_payi(o,go,TR.GOZ,S,M),P[:,2].min()*1000))
sifirla(arm); SO+=['kapali kanat batiyor'] if OL['durus'][0]<0 else []; SO+=['%s: kanat kokten koptu'%p for p in POZ if OL[p][1]>-.5]
bpy.ops.wm.save_as_mainfile(filepath=C+'/kus_rig.blend',copy=True); g=Bak(B+'/gorsel',orta=V3(0,.05,.70)*S,gen=1.75*S,px=440); O=V3(0,.05,.75)*S; g.kadraj.update(g=((.75,-1,.35),O,2.35*S),o=((0,-1,.05),O,2.5*S),u=((.01,-.05,1),O,2.5*S),a=((.7,1,.5),O,2.35*S),y3=((.6,-1,.12),V3(0,-.25,1.)*S,.85*S),yy=((1,-.1,.05),V3(0,-.2,.95)*S,1.*S),ko=((.5,-1,.25),V3(.33,-.18,.75)*S,.75*S),ka=((.3,1,.35),V3(.33,-.1,.75)*S,.8*S),kl=((.4,-.8,-.6),V3(.33,-.15,.7)*S,.8*S))
def sayfa(n,L): 
    TT=[]
    for r in L:
        t=[]
        for p,k in r: sifirla(arm); POZ[p](); t.append(g.cek(k,'renk',[o,go]))
        TT.append(t)
    sifirla(arm); g.yaz(TT,n)
sayfa('k_poz_'+no,[[(p,'g') for p in('acik','yukari','asagi','kirik')],[('acik','o'),('acik','u'),('acik','a'),('kirik','o')],[(p,'uc') for p in('ceyrek','yari_ac','comel','topla')],[('comel','yan'),('topla','yan'),('kuyruk','uca'),('bas_yana','uc')]])
sayfa('k_yuz_'+no,[[('goz','y3'),('gaga_goz','y3'),('gaga_goz','yy'),('bas_asagi','yy')],[('bas_yukari','yy'),('bas_yana','y3'),('acik','ko'),('yukari','ka')],[('asagi','ko'),('kirik','ko'),('yukari','ko'),('acik','kl')]])
print('KUSRIG',SO or 'SORUN YOK','kemik',len(arm.data.bones),time.time()-t0)
