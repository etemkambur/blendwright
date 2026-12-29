# 5 iskelet, agirlik, poz sinamasi -> ag/rig.blend. arg: poz
import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
from rig import *; import time; from yuruyus import *; import yuruyus as yr; from bak import Bak; from heykel import egri; from tur import T as TR, AD
arg=sys.argv[sys.argv.index('--')+1:]; S=TR.S; C=B+"/ag"; t0=time.time(); bpy.ops.wm.open_mainfile(filepath=C+"/pismis.blend"); D=bpy.data.objects; o,o1,go=D[AD+'_LOD0'],D[AD+'_LOD1'],D[AD+'_Goz']; D.remove(D['yogun'])
X,Y,Z=V3(1,0,0),V3(0,1,0),V3(0,0,1); s_=lambda *p:tuple(np.array(p)*S)
KM=TR.KEMIK; e_=lambda k:[s_(*p) for p in KM[k]]; KU=egri(np.array(TR.KUY),101); kq=[tuple(KU[i]*S) for i in KM['kuyruk']]
def zincir(adlar,eb,N,z): return [(a,adlar[i-1] if i else eb,N[i],N[i+1],z) for i,a in enumerate(adlar)]
gz=TR.GOZ; go_=V3(gz['c']); gu=go_+.1*bir(gz['bak'])
K=zincir(['Hips','Spine','Chest','Neck','Head'],None,e_('omurga'),-Z)
K+=zincir(['Tail%d'%i for i in range(1,6)],'Hips',kq,Z)
K+=zincir(['Shoulder.L','UpperArm.L','LowerArm.L','Hand.L','Fingers.L'],'Chest',e_('on'),-Y)
K+=zincir(['UpperLeg.L','LowerLeg.L','Foot.L','Toes.L'],'Hips',e_('arka'),Y)
K+=zincir(['Ear1.L','Ear2.L'],'Head',e_('kulak'),-Y)+[('Eye.L','Head',s_(*go_),s_(*gu),-Z)]
# bukulme yonu isareti: on kol one, el arkaya...
arm=iskelet(AD+'_Iskelet',K); arm.data.bones['Eye.L'].use_deform=arm.data.bones['Eye.R'].use_deform=False; H_=[]
# agirlik: once yalniz govde (tutamlar ayri kabuk, isi yontemi tutmaz), sonra tutama en yakin govdeden
gn=int(o['govde_n']); g=o.copy(); g.data=o.data.copy(); bpy.context.scene.collection.objects.link(g); bm=bmesh.new(); bm.from_mesh(g.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index>=gn],context='VERTS'); bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary],sides=0); bm.to_mesh(g.data); bm.free(); H_=iskelet_denetle(arm,g)      # tutam delikleri kapanir: isi yontemi kapali govde ister
ONB={'UpperArm','LowerArm','Hand','Fingers'}; ARB={'UpperLeg','LowerLeg','Foot','Toes'}
ad,W=agirla(g,arm,[ONB,ARB,{'Tail'},{'Ear'}],orta=[('UpperLeg','Hips',.075*S/.5,.1),('UpperArm','Chest',.075*S/.5,.1),('Shoulder','Chest',.05*S/.5,.0)],yum=3,yarim=dict(ust={'LowerArm':['UpperArm'],'LowerLeg':['UpperLeg'],'Hand':['LowerArm'],'Foot':['LowerLeg'],'UpperLeg':['Hips','Spine'],'UpperArm':['Shoulder','Chest']},son=2),govde=dict(zincir=['Hips','Spine','Chest','Neck','Head'],gen=.8))
# kafa: yanak ve cene tamamen Head; boyun gecisi ensede
P=nokta(g); hd,nk=ad.index('Head'),ad.index('Neck'); yb,zb=P[:,1]/S,P[:,2]/S; q=TR.kafa_agirlik(yb,zb); ku=[i for i,a in enumerate(ad) if a.startswith('Ear')]; dig=[i for i in range(len(ad)) if i not in ku and i!=hd]; al_=(W[:,dig]*q[:,None]).sum(1); W[:,dig]*=(1-q)[:,None]; W[:,hd]+=al_
k0,k1=V3(TR.KULAK['q0']),V3(TR.KULAK['q1']); kL=np.linalg.norm(k1-k0); ku_=((np.c_[np.abs(P[:,0]),P[:,1:]]/S-k0)@bir(k1-k0))/kL; kq_=sm((ku_+.02)/.22); al_=(W[:,ku]*(1-kq_)[:,None]).sum(1); W[:,ku]*=kq_[:,None]; W[:,hd]+=al_                                # kulak agirligi kulagin kokunden asagi inmesin
yaz(g,arm,ad,W)
def giy(h):
    n=int(h['govde_n']); w=sinirla(yanlari_ayir(nokta(h),aktar(g,W,h),ad)); PP=nokta(h); tk,kk=[np.array([a.value for a in h.data.attributes[x].data]) for x in('tutam','kok')]
    # tutam: kok halkasinin ortalamasi butun tutama (rijit sallanir, bukulmez)
    for p in np.unique(tk[n:]):
        i=np.flatnonzero(tk==p); i=i[i>=n]
        w[i]=w[i[kk[i]==1]].mean(0)
        if abs(PP[i,0].mean())<.01:                             # orta tutam: sag ve sol kemikten esit pay
            for a_ in [x for x in ad if x.endswith('.L')]: j,k=ad.index(a_),ad.index(a_[:-1]+'R'); w[np.ix_(i,[j,k])]=w[np.ix_(i,[j,k])].mean()
    w=sinirla(w); yaz(h,arm,ad,w); return w
giy(o); giy(o1); D.remove(g); w=np.zeros((len(go.data.vertices),2)); x=nokta(go)[:,0]; w[x>0,0]=1; w[x<0,1]=1; arm.data.bones['Eye.L'].use_deform=arm.data.bones['Eye.R'].use_deform=True; yaz(go,arm,['Eye.L','Eye.R'],w)
d=lambda *a:don(arm,*a)
POZ={'durus':lambda:0,'on_ileri':lambda:(d('Shoulder.L',-12,X),d('UpperArm.L',-35,X)),'on_geri':lambda:(d('Shoulder.L',12,X),d('UpperArm.L',35,X)),'dirsek80':lambda:d('LowerArm.L',70),'bilek60':lambda:d('Hand.L',-60),'arka_ileri':lambda:d('UpperLeg.L',-40,X),'arka_geri':lambda:d('UpperLeg.L',40,X),'diz50':lambda:d('LowerLeg.L',45),'topuk50':lambda:d('Foot.L',-45),
 'bas_egik':lambda:(d('Neck',35),d('Head',20)),'bas_yana':lambda:(d('Neck',25,Z),d('Head',35,Z)),'kambur':lambda:[d(b,18) for b in('Spine','Chest')],'kuyruk':lambda:[d('Tail%d'%i,18) for i in range(1,6)],'kulak':lambda:(d('Ear1.L',30),d('Ear2.L',30)),
 'otur':lambda:(d('Hips',-38,X),[(d('UpperLeg'+y,-28,X),d('LowerLeg'+y,38),d('Foot'+y,-42)) for y in('.L','.R')],[d('UpperArm'+y,38,X) for y in('.L','.R')])}
EK={'dirsek80':('LowerArm.L',.10*S),'diz50':('LowerLeg.L',.13*S),'on_ileri':('UpperArm.L',.15*S),'arka_ileri':('UpperLeg.L',.18*S)}
YON={'on_ileri':('UpperArm.L',-Y),'on_geri':('UpperArm.L',Y),'dirsek80':('LowerArm.L',-Y),'bilek60':('Hand.L',Y),'arka_ileri':('UpperLeg.L',-Y),'arka_geri':('UpperLeg.L',Y),'diz50':('LowerLeg.L',Y),'topuk50':('Foot.L',-Y),'bas_egik':('Head',-Z),'bas_yana':('Head',X),'kambur':('Neck',-Z),'kuyruk':('Tail5',Z),'kulak':('Ear2.L',-Y),'otur':('Chest',Z)}
H_+=sina(o,arm,POZ,EK,YON)
YA=TR.J["ar"][0][1]; G_=Bak(B+"/gorsel",px=440,orta=V3(TR.ORTA)*S,gen=TR.GEN*S); G_.kadraj.update(b=((1,-.45,.2),V3(TR.ORTA)*S,TR.GEN*S),kr=((.8,-.9,-.2),V3(.05,-.10,.6)*S,1.1*S),ka=((.9,.7,-.1),V3(.05,YA,.6)*S,1.1*S))
def sayfa(ad_,L):
    TT=[]
    for r in L:
        t=[]
        for p,k,kip in r: sifirla(arm); POZ[p](); t.append(G_.cek(k,kip,[o,go]))
        TT.append(t)
    sifirla(arm); G_.yaz(TT,ad_)
bpy.ops.wm.save_as_mainfile(filepath=C+"/rig.blend",copy=True)
if 'poz' in arg: sayfa('r_poz',[[(p,'b','gri') for p in('on_ileri','on_geri','dirsek80','arka_ileri','arka_geri')],[(p,'b','gri') for p in('diz50','bas_egik','kambur','kuyruk','otur')],[('on_ileri','kr','gri'),('on_geri','kr','gri'),('arka_ileri','ka','gri'),('arka_geri','ka','gri'),('bas_yana','b','renk')]])
print('RIG', H_ or 'SORUN YOK','sure',time.time()-t0)
