# kus 4: Cirp, Bekle, Yuru (dongu); Sek, Kalk, Kon (tek) -> ag/kus_hareket.blend, cikti/Kus.fbx + geri okuma. arg: gorsel no [,video]
import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
from rig import *; import kus_tur as TR, time, shutil, sys as _s; from kus_tur import S,AD,V3,sm; _s.modules.pop('kus_poz',None); import kus_poz as KP; from bak import Bak; from mathutils.bvhtree import BVHTree
arg=sys.argv[sys.argv.index('--')+1:]; no=arg[0]; t0=time.time(); C=B+'/ag'; U=B+'/cikti'; bpy.ops.wm.open_mainfile(filepath=C+'/kus_rig.blend'); D=bpy.data.objects; o,o1,go,arm=[D[AD+x] for x in('_LOD0','_LOD1','_Goz','_Iskelet')]; sc=bpy.context.scene; SO=[]; TB=KP.tablo
# --- cirpma: 12 kare (0,4 sn). 0-4 asagi vurus: hizli, acik. 4-12 yukari: dirsek ve bilek kirik, tuyler toplu
NC=12; k=[0,1,3,4,6,9,12]
CE=dict(el=TB(k,[48,38,-22,-34,-12,30,48],NC),tw=TB(k,[4,-10,-14,-4,18,14,4],NC),dir=TB(k,[-6,-12,-14,6,42,26,-6],NC),bil=TB(k,[4,-10,-20,2,46,34,4],NC),ic=TB(k,[0,0,-2,4,20,12,0],NC),fan=TB(k,[1,1,1,.95,.55,.70,1],NC),dz=TB(k,[-.016,-.020,.008,.022,.024,.002,-.016],NC),eg=TB(k,[-10,-10.5,-12,-13,-12,-10.5,-10],NC))
def cirp(f):
    v={a:g(f) for a,g in CE.items()}; g_={a:g(f-1.) for a,g in CE.items()}; H=KP.govde(arm,v['dz'],v['eg']); KP.kanat(arm,1.,v['el'],8,v['tw'],v['dir'],g_['bil'],v['fan'],v['ic'])
    KP.bas(arm,-v['eg']*.95,t=(0,0,-.8*v['dz'])); KP.kuyruk(arm,-6+3.2*(g_['eg']+11.5),.55); KP.bacaklar(arm,H,(0,.075,.105+v['dz']+.25*(CE['dz'](f-2.)-v['dz'])),42)
# --- bekleme: 90 kare. nefes, ani bas donusleri (2-3 kare) ve uzun duruslar, kirpma, kuyruk silkme, kanat yerlestirme
NB=90; hz=lambda X,Y:TB(X,Y); BD=hz([0,14,17,40,43,63,66,90],[0,0,26,26,-20,-20,0,0]); BY=hz([0,14,17,40,43,63,66,90],[0,0,9,9,-3,-3,0,0]); BE=hz([0,14,16,18,40,42,44,63,65,67,90],[0,0,5,-2,-2,5,3,3,5,0,0]); GZ=hz([0,13,15,16,19,39,41,42,45,76,78,79,82,90],[0,0,1,1,0,0,1,1,0,0,1,1,0,0]); KK=hz([0,48,50,52,54,57,90],[0,0,14,-3,9,0,0]); KA=hz([0,68,71,74,77,81,90],[0,0,.13,.05,.10,0,0])
def bekle(f):
    n=np.sin(2*np.pi*2*f/NB); H=KP.govde(arm,-.006+.006*np.cos(2*np.pi*2*f/NB),.8*n,gogus=-1.1*n); KP.bas(arm,BE(f)+.3*n,BD(f),BY(f)); KP.goz(arm,GZ(f)); KP.kuyruk(arm,KK(f)-1.2*n,.12*abs(KK(f))/14); a=KA(f); KP.kanat(arm,a,10,fan=a*.8,dis=.005*abs(BD(f))/26); KP.bacaklar(arm,H)
# --- tek sekme: 24 kare, yerinde. comel, firla, havada 6 kare, karsila, otur
NS=24; k=[0,5,7,10,13,15,20,24]; SZ=TB(k,[0,-.080,-.004,.270,-.004,-.085,.002,0]); SE=TB(k,[0,11,-7,-4,3,12,-2,0]); SK=TB(k,[0,0,.42,.50,.30,.16,.03,0]); SL=TB(k,[0,0,-20,20,30,8,0,0]); KU=TB(k,[0,-8,10,-6,-14,14,-4,0]); BA=TB([0,4,7,10,13,16,20,24],[0,4,6,-4,-6,8,-1,0]); AY=TB([0,6,7.5,10,12,13,24],[0,0,34,26,-6,0,0])
def havada(f): return 0. if f<=7 or f>=13 else .270*(1-((f-10)/3)**2)
def sek(f):
    z=havada(f)-.004 if 7<=f<=13 else SZ(f); H=KP.govde(arm,z,SE(f)); KP.bas(arm,BA(f)-SE(f)*.7); a=SK(f); KP.kanat(arm,a,SL(f),fan=a*1.1) if a>1e-4 else 0; KP.kuyruk(arm,KU(f),a*.8); ay=havada(f); KP.bacaklar(arm,H,(0,.02*min(ay/.1,1),ay+.03*min(ay/.15,1)),AY(f) if ay>0 else 0); KP.goz(arm,.55*np.exp(-((f-15)/1.6)**2))
# --- buradan sonrasi sozlukle (KP.uygula): kalkis ve konma, cirpmanin kendi degerleriyle karisir
def cirp_p(f):                                                                      # cirp() ile ayni poz, sozluk olarak
    f=f%NC; v={a:g(f) for a,g in CE.items()}; g_={a:g(f-1.) for a,g in CE.items()}; lz=.105+v['dz']+.25*(CE['dz'](f-2.)-v['dz'])
    return dict(dz=v['dz'],eg=v['eg'],ac=1.,el=v['el'],sw=8.,tw=v['tw'],dir=v['dir'],bil=g_['bil'],fan=v['fan'],ic=v['ic'],beg=-v['eg']*.95,bz=-.8*v['dz'],kuy=-6+3.2*(g_['eg']+11.5),yel=.55,ly=.075,ry=.075,lz=lz,rz=lz,lay=42.,ray=42.)
# --- yurume: 20 kare, iki adim, yerinde. Yerdeki ayak sabit hizla geri gider; bas her adimda one atilip orada bekler; govde basilan ayaga yaslanir
NY,DUR,ADIM=20,.60,.19; HIZ=ADIM*S/(DUR*NY/30)
def ayak(p):                                                                        # p 0..1: 0-DUR yerde. donen: y, z, aci
    p%=1.
    if p<=DUR: return ADIM*(p/DUR-.5),0.,0.
    q=(p-DUR)/(1-DUR); return ADIM*(.5-sm(q)),.093*np.sin(np.pi*q**.62),34*np.sin(np.pi*min(q/.75,1))-14*np.sin(np.pi*max(q-.6,0)/.4)
BO=TB([0,3,6,10],[.028,-.030,-.026,.028],10)                                        # bas: hizla one (3 kare), sonra govdeye gore geri kayar = dunyada durur
def yuru(f):
    p=f/NY; l=ayak(p); r=ayak(p+.5); y=np.cos(2*np.pi*(p-DUR/2)); z=np.cos(4*np.pi*(p-DUR/2)); return KP.uygula(arm,dict(dz=-.052+.010*z,eg=4.+1.2*z,dx=.026*y,yat=3.6*y,by=BO(f),beg=-4.,byat=-3.4*y,bz=-.006*z,kuy=-3+4*np.sin(4*np.pi*p),dis=.004,ly=l[0],lz=l[1],lay=l[2],ry=r[0],rz=r[1],ray=r[2]))
# --- kalkis: 33 kare. comel, kanadi kaldir, ilk asagi vurusla ayni anda firla; son kare = Cirp'in ilk karesi. Yer degistirme Root'ta
NK,K0=33,9; T_=lambda X,Y:TB(X,Y); kd=T_([0,5,8,11,14],[0,-.095,-.070,.012,.02]); ke=T_([0,5,8,11,14],[0,15,9,-4,-8]); ka=T_([0,3,5,9],[0,.03,.45,1]); kl=T_([0,4,9],[0,5,48]); kb=T_([0,5,9,12],[0,-10,-14,2]); kq=T_([0,5,8,11],[0,-8,-4,12]); RZ=T_([0,10,13,18,25,33],[0,0,.13,.38,.66,.90]); RY=T_([0,10,13,18,25,33],[0,0,-.07,-.34,-.85,-1.50]); IT=11
def kalk_p(f):
    c=cirp_p(max(f-K0,0.)); a=ka(f); y=dict(dz=kd(f),eg=ke(f),ac=a,el=kl(f),sw=8*a,tw=4*a,dir=-6*a,bil=4*a,fan=a,beg=kb(f),kuy=kq(f),yel=.55*a); p=KP.karis(y,c,sm(f,10,17))
    if f>=K0: p.update({k:c[k] for k in('ac','el','sw','tw','dir','bil','fan','ic')})                      # kanat tumuyle cirpmadan
    w=sm(f,IT,IT+7); u=np.sin(np.pi*np.clip((f-10)/7,0,1)); p.update({s+k:c[s+k]*w+e for s in'lr' for k,e in(('y',.035*u),('z',-.02*u),('ay',26*u))}); return dict(p,ky=RY(f),kz=RZ(f))
def kalk(f): KP.uygula(arm,kalk_p(f) if f<NK else dict(cirp_p(0.),ky=RY(NK),kz=RZ(NK)))
# --- konma: 42 kare. ilk kare = Cirp'in ilk karesi. govde diklesir, kanat onde frenler, ayak one uzanir; 24'te degis, comel, kanadi topla
NO,DE=42,24; od=T_([0,16,24,28,33,37,42],[0,.01,-.050,-.095,.004,-.008,0]); oe=T_([0,12,20,24,28,33,42],[-10,-26,-34,-16,12,-2,0]); oa=T_([0,24,27,32,36,42],[1,1,.80,.25,.04,0]); oL=T_([24,28,33],[48,34,10]); ob=T_([0,12,20,24,28,33,42],[9.5,27,35,19,-6,3,0]); oq=T_([0,14,22,26,30,35,42],[-4,-16,-20,12,-6,3,0]); OZ_=T_([0,8,16,21,24,42],[.90,.62,.27,.06,0,0]); OY_=T_([0,8,16,21,24,42],[0,-.55,-1.00,-1.16,-1.20,-1.20])
def kon_p(f):
    c=cirp_p(f if f<DE else 0.); a=oa(f); w=sm(f,2,14); y=dict(dz=od(f),eg=oe(f),beg=ob(f),kuy=oq(f),yel=max(a,.0)*.9)
    p=dict(KP.karis(c,dict(c,**y),w)); p.update({k:c[k]*(1-w)+w*y[k] for k in y}); g=sm(f,DE,DE+9); p.update({k:p[k]*(1-g) for k in('sw','tw','dir','bil','ic')},ac=a,fan=p['fan']*a if f>=DE else p['fan'])
    if f>=DE: p['el']=oL(f)
    q=sm(f,8,18); s=1-sm(f,18,DE); p.update({k+n:(c[k+n]*(1-q)+q*e)*s for k in'lr' for n,e in(('y',-.075),('z',.075),('ay',-24.))}); p['goz']=.6*np.exp(-((f-27)/2.)**2); p['bz']=p['bz']*(1-sm(f,14,DE)); return dict(p,ky=OY_(f),kz=OZ_(f))
def kon(f): KP.uygula(arm,dict(cirp_p(0.),ky=0.,kz=OZ_(0)) if f==0 else kon_p(f) if f<NO else dict(ky=OY_(NO)))
KL=dict(Cirp=(cirp,NC,True),Bekle=(bekle,NB,True),Sek=(sek,NS,False),Yuru=(yuru,NY,True),Kalk=(kalk,NK,False),Kon=(kon,NO,False))
YER=dict(Bekle=lambda i:True,Sek=lambda i:havada(i)<1e-6,Kalk=lambda i:i<=10,Kon=lambda i:i>=DE)                # iki ayak da yerde olan kareler
for b in arm.pose.bones: b.rotation_mode='QUATERNION'
AC={ad:animasyon(arm,ad,{k:(lambda k=k,f=f:f(float(k))) for k in range(n+1)},fps=30,dongu=dg) for ad,(f,n,dg) in KL.items()}
# --- olcum
pk=np.array([v.value for v in o.data.attributes['parca'].data]); yk=np.array([v.value for v in o.data.attributes['yuz'].data]); T=ucgen(o); PA=[p.ad for p in TR.parcalar()]; km=np.isin(pk,[i for i,a in enumerate(PA,1) if a.startswith(('Yaprak','Feather'))]); arm.animation_data.action=None; sifirla(arm); sc.frame_set(0); P0=al(o); s0=(P0[:,1]/S-TR.OMZ[0])*np.cos(TR.EG)-(P0[:,2]/S-TR.OMZ[1])*np.sin(TR.EG); kok=np.isin(pk,[PA.index(a)+1 for a in('Yaprak.L','Yaprak.R')])&(s0<.05); TG=T[(pk[T]==0).all(1)&(yk[T]==0).all(1)]; py=np.isin(pk,[i for i,a in enumerate(PA,1) if a.startswith('Parmak')]); PO={}; bas_=arm.pose.bones['Head']
def pay(P,I): b=BVHTree.FromPolygons(P.tolist(),TG.tolist()); return np.array([(lambda h:(Vector(P[i])-h[0]).dot(h[1])*1000 if h[3]<.02 else 20.)(b.find_nearest(Vector(P[i]))) for i in I])
for ad,(f,n,dg) in KL.items():
    bagla(arm,AC[ad]); L=[]; hz_=[]; bz=[]
    for k in range(n+1): sc.frame_set(k); L.append(al(o)); bz.append(bas_.head.z*1000)
    PO[ad]=L; dk=1000*np.abs(L[0]-L[-1]).max(); v=[1000*np.linalg.norm(L[i+1]-L[i],axis=1).max() for i in range(n)]; dv=1000*np.linalg.norm((L[1]-L[0])-(L[-1]-L[-2]),axis=1).max(); ivme=max(1000*np.linalg.norm(L[i+1]-2*L[i]+L[i-1],axis=1).max() for i in range(1,n)); kp=[pay(P,np.flatnonzero(km&~kok)) for P in L]; kk=max(pay(P,np.flatnonzero(kok)).min() for P in L); en=min(range(n+1),key=lambda i:kp[i].min())
    print('HAREKET %-6s %d kare | dikis %.5f mm, dikiste hiz farki %.2f mm/kare (klip icinde en cok %.2f, en hizli kare %.1f) | kanat-govde en az %+.2f mm (kare %d, %d nokta) | kok en sig %+.2f mm | durusla ilk kare farki %.3f mm | bas kemigi dikey oynama %.2f mm'%(ad,n,dk,dv,ivme,max(v),kp[en].min(),en,(kp[en]<-.05).sum(),kk,1000*np.abs(L[0]-P0).max(),max(bz)-min(bz)))
    if ad in('Kalk','Kon'):                                                         # durusla ve Cirp'in ilk karesiyle ayni mi (yer degistirme dusulerek)
        cz=PO['Cirp'][0]; bagl=(L[0]-P0,L[-1]-cz-[0,RY(NK)*S,RZ(NK)*S]) if ad=='Kalk' else (L[0]-cz-[0,0,OZ_(0)*S],L[-1]-P0-[0,OY_(NO)*S,0]); dk=1000*max(np.abs(x).max() for x in bagl); print('   durus ve Cirp ile birlesme farki %.5f mm'%dk)
    SO+=['%s dikis %.4f'%(ad,dk)] if dk>1e-3 else []; SO+=['%s kanat kokten koptu'%ad] if kk>-.3 else []
    if ad=='Yuru':                                                                  # yerdeki ayak, yer HIZ ile geri aksaydi kaymiyor mu
        sol=py&(P0[:,0]>0); ky=0.
        for m_,e in((sol,0.),(py&~sol,.5)):
            I=[i for i in range(n) if (i/n+e)%1<=DUR]; ky=max([ky]+[1000*np.linalg.norm(L[i][m_]-P0[m_]-[0,S*ayak(i/n+e)[0],0],axis=1).max() for i in I])
        print('   yurume hizi %.3f m/sn | yerdeki ayagin yere gore kaymasi en cok %.4f mm, taban en alcak %.2f mm'%(HIZ,ky,1000*min(P[:,2].min() for P in L))); SO+=['Yuru ayak kayiyor'] if ky>.3 else []
    yd=[1000*x[:,2].min() for x in L]; print('   butun karelerde en alcak nokta %.2f mm (kare %d)'%(min(yd),int(np.argmin(yd)))); SO+=['%s yere giriyor %.2f'%(ad,min(yd))] if ad!='Cirp' and min(yd)<-.6 else []
    if ad in YER:
        yer=[i for i in range(n+1) if YER[ad](i)]; son=V3(0,OY_(NO)*S if ad=='Kon' else 0,0); ky=max(1000*np.linalg.norm(L[i][py]-P0[py]-son,axis=1).max() for i in yer); print('   ayak yerdeyken kayma %.4f mm, taban en alcak %.2f mm'%(ky,1000*min(P[:,2].min() for P in L))); SO+=['%s ayak kayiyor'%ad] if ky>.3 else []
bagla(arm,None); sifirla(arm); bpy.ops.wm.save_as_mainfile(filepath=C+'/kus_hareket.blend',copy=True)
# --- serit
g=Bak(B+'/gorsel',px=300); O=V3(0,.05,.76)*S; g.kadraj.update(s=((.75,-1,.25),O,2.35*S),o=((0,-1,.05),O,2.6*S),y=((1,-.12,.05),V3(0,.05,.82)*S,2.1*S),b=((.6,-1,.15),V3(0,.02,.72)*S,1.6*S),f=((1,-.12,.05),V3(0,-.55,1.05)*S,3.7*S),a=((.75,-1,.12),V3(0,.03,.55)*S,1.9*S))
def serit(ad,K_,ad2,kip='renk'):
    bagla(arm,AC[ad]); TT=[]
    for kd,kk_ in K_: TT.append([(sc.frame_set(k),g.cek(kd,kip,[o,go]))[1] for k in kk_])
    g.yaz(TT,ad2); bagla(arm,None)
serit('Cirp',[('o',[0,1,2,3,4,6,8,10]),('s',[0,1,2,3,4,6,8,10]),('y',[0,1,2,3,4,6,8,10])],'k_cirp_'+no); serit('Sek',[('y',[0,3,5,7,8,10,12]),('y',[13,14,15,17,19,21,24]),('b',[0,5,7,10,13,15,24])],'k_sek_'+no); serit('Bekle',[('b',[0,16,18,30,41,44,55]),('b',[50,52,66,71,74,78,90])],'k_bekle_'+no)
serit('Yuru',[('a',[0,2,4,6,8,10,12,15,18]),('y',[0,2,4,6,8,10,12,15,18])],'k_yuru_'+no); serit('Kalk',[('f',[0,3,6,8,9,10,11]),('f',[12,13,15,18,21,26,33])],'k_kalk_'+no); serit('Kon',[('f',[0,4,8,12,15,18,21]),('f',[23,24,26,28,31,35,42])],'k_kon_'+no)
# --- FBX: alti klip tek dosyada, dokular, geri okuma
for f in(AD+'_renk',AD+'_normal',AD+'_ao','Goz_renk'): shutil.copy(C+'/'+f+'.png',U)
bagla(arm,AC['Bekle']); KR=dict(Cirp=[0,3,6],Bekle=[17,52,72],Sek=[5,10,15],Yuru=[3,9,16],Kalk=[5,12,22],Kon=[6,20,28]); fbx(U+'/'+AD+'.fbx',arm,[o,o1,go],klipler=list(KL)); unity_kontrol(U+'/unity_kontrol.json',o,AD+'.fbx',KR); print('KUSHAREKET',SO or 'SORUN YOK',time.time()-t0)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.fps=30; bpy.ops.import_scene.fbx(filepath=U+'/'+AD+'.fbx',anim_offset=0.); q=bpy.data.objects[AD+'_LOD0']; ar=next(x for x in bpy.data.objects if x.type=='ARMATURE')
for ad,K_ in KR.items():
    a=next(a for a in bpy.data.actions if a.name.split('|')[-1]==ad or ad in a.name.split('|')); bagla(ar,a); r=[]
    for k in K_: sc.frame_set(k); e=q.evaluated_get(bpy.context.evaluated_depsgraph_get()); m=e.to_mesh(); R=np.array([e.matrix_world@v.co for v in m.vertices]); e.to_mesh_clear(); r.append(1000*np.abs(R-PO[ad][k]).max() if len(R)==len(PO[ad][k]) else -1)
    print('geri okuma',ad,'kareler',K_,'en cok fark mm',np.round(r,4),'klip boyu',a.frame_range[:])
print('kemik',len(ar.data.bones),'malzeme',[m.name for m in q.data.materials],'sure',time.time()-t0)
