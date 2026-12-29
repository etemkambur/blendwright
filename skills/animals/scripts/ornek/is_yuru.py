# 6 yuruyus (ve kosu) -> ag/yuru.blend. arg: gorsel no, kos
import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
import bpy, os, time, numpy as np; from math import sin,cos,pi; from mathutils import Vector; from yuruyus import *; from bak import Bak; from tur import T as TR, AD
arg=sys.argv[sys.argv.index('--')+1:]; S=TR.S; C=B+"/ag"; t0=time.time(); bpy.ops.wm.open_mainfile(filepath=C+"/rig.blend"); D=bpy.data.objects; o,o1,go,arm=D[AD+'_LOD0'],D[AD+'_LOD1'],D[AD+'_Goz'],D[AD+'_Iskelet']
ON=('Shoulder','UpperArm','LowerArm','Hand','Fingers'); ARKA=('UpperLeg','LowerLeg','Foot','Toes'); d2=2*pi; w=lambda f,k=1,o_=0.: sin(d2*(k*f-o_))
def yuru_govde(arm,f):
    # sagri: arka ayak basarken en alcak, yaninda gecerken en yuksek; agirlik basan yana (LH: 0-.62, orta .31 -> +X)
    tasi(arm,'Hips',(.022*S*cos(d2*(f-.31)),0,S*(-.020-.014*cos(d2*2*f))))
    don_dunya(arm,'Hips',x=1.0*w(f,2,.10),y=3.0*cos(d2*(f-.31+.5)),z=5*cos(d2*f))                                    # leğen: basan arka ayak one
    don_dunya(arm,'Spine',y=-1.5*cos(d2*(f-.31+.5)),z=-4.0*cos(d2*(f-.04))); don_dunya(arm,'Chest',x=1.2*w(f,2,.30),y=-2.5*cos(d2*(f-.31+.5)),z=-4.0*cos(d2*(f-.08)))
    don_dunya(arm,'Neck',x=2.0*cos(d2*2*(f-.20)),z=1.6*cos(d2*(f-.10))); don_dunya(arm,'Head',x=-2.8*cos(d2*2*(f-.24)),y=1.0*cos(d2*(f-.3)),z=1.4*cos(d2*(f-.12)))   # on ayak basarken bas alcak
    for i in range(1,6): don_dunya(arm,'Tail%d'%i,**TR.kuyruk_yuru(i,f))                        # sarkik kuyruk z, dik kuyruk y ile savrulur
    for y,s in(('.L',1),('.R',-1)): don_dunya(arm,'Ear1'+y,x=2.5*cos(d2*2*(f-.30))); don_dunya(arm,'Ear2'+y,x=4*cos(d2*2*(f-.36)))
ALC=[.03]
def kos_govde(arm,f):
    # donerdortnal: LH 0, RH .15, RF .47, LF .65. Toplanma ~.95, uzanma ~.42
    t=cos(d2*(f-.93)); tasi(arm,'Hips',(0,0,S*(-ALC[0]+.025*cos(d2*2*(f-.42)))))
    don_dunya(arm,'Hips',x=-9*t+3); don_dunya(arm,'Spine',x=9*t-2); don_dunya(arm,'Chest',x=8*t-1); don_dunya(arm,'Neck',x=-9*cos(d2*(f-.90))+6); don_dunya(arm,'Head',x=-4*cos(d2*(f-.88))-4)
    for i in range(1,6): don_dunya(arm,'Tail%d'%i,x=(7 if i<4 else 9)*cos(d2*(f-.75-.07*i))-(4 if i<4 else 2))
    for y in('.L','.R'): don_dunya(arm,'Ear1'+y,x=-14+7*cos(d2*(f-.05))); don_dunya(arm,'Ear2'+y,x=-8+8*cos(d2*(f-.12)))
BC=Bacaklar(arm,ON,ARKA,H=S,orta=(.02,.0),dar=.80); SO=[]
G1=dict(YURUYUS['yurume']); h1=yaz_dongu(arm,'Yuru',G1,BC,yuru_govde); SO+=kayma(o,arm,G1,BC,h1)
KL=[('Yuru',G1,h1)]
if 'kos' in arg:
    # bacak yetisene kadar tara: en az degisiklikten en coga (adim boyu, on ayagin yeri, govde alcalmasi)
    AD_=sorted([(2*(.75-A)+abs(q-.02)+2*(z-.03),A,q,z) for A in(.75,.70,.65,.60) for q in(.02,-.05,-.11) for z in(.03,.05,.07)])
    for _,A,q,z in AD_:
        ALC[0]=z; BC2=Bacaklar(arm,ON,ARKA,H=S,orta=(q,-.06),dar=.75); G2=dict(YURUYUS['dortnal'],A=A,kurek=18); yaz_dongu(arm,'dene',G2,BC2,kos_govde); a_=bpy.data.actions['dene']; e_=a_['erisim']; arm.animation_data.action=None; bpy.data.actions.remove(a_)
        if e_<.995: break
    print('kosu secildi A %.2f on %.2f alcalma %.2f erisim %.3f'%(A,q,z,e_)); h2=yaz_dongu(arm,'Kos',G2,BC2,kos_govde); SO+=kayma(o,arm,G2,BC2,h2); KL.append(('Kos',G2,h2))
from bpy_extras import anim_utils
for a,_,_ in KL:
    ac_=bpy.data.actions[a]; fc=anim_utils.action_get_channelbag_for_slot(ac_,ac_.slots[0]).fcurves; N=int(ac_.frame_range[1]); k=[c.data_path for c in fc if abs(c.evaluate(0)-c.evaluate(N))>1e-4]; print(a,'dikis',len(k)); SO+=['%s dikis %d'%(a,len(k))] if k else []
bpy.ops.wm.save_as_mainfile(filepath=C+"/yuru.blend",copy=True)
g=Bak(B+"/gorsel",px=360,orta=V3(TR.ORTA)*S,gen=TR.GEN*S); g.kadraj["uc3"]=((.8,-1,.3),V3(TR.ORTA)*S,TR.GEN*.92*S); sc=bpy.context.scene
for a,G,h in KL:
    arm.animation_data.action=bpy.data.actions[a]; arm.animation_data.action_slot=bpy.data.actions[a].slots[0]; TT=[[],[],[],[]]; N=G['N']
    for j in range(8):
        f=round(j*N/8); sc.frame_set(f); TT[j//4].append(g.cek('yan','renk',[o,go])); TT[2+j//4].append(g.cek('on' if j%2==0 else 'uc3','gri',[o,go]))
    g.yaz(TT,'y_'+a+'_'+arg[0])
print('HAREKET',SO or 'SORUN YOK','sure',time.time()-t0)
