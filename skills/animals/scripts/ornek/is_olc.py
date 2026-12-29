# olcu: oranlar (H=1) ve tutamlarin sade formdan disarida kalan payi: >= .38 kip='kaynat', <= .30 kip='kabart'. form'dan sonra calistir
import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
import bpy,numpy as np; from oyun import *; from heykel import egri; from tur import T as TR, olculer
bpy.ops.wm.open_mainfile(filepath=B+"/form.blend"); o=bpy.data.objects['sade']; n=len(o.data.vertices); v=np.empty(n*3); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); X,Y,Z=v.T; F=Form(o)
ku=np.array(TR.KUY); L=np.linalg.norm(np.diff(egri(ku,200),axis=0),axis=1).sum()
g=lambda m,a: (round(float(a[m].min()),3),round(float(a[m].max()),3))
en=lambda y,z0=.0,z1=9: g((np.abs(Y-y)<.012)&(Z>z0)&(Z<z1)&(np.abs(X)<.25),X)
print('OLCU boy z',g(X<9,Z),'burun-kic y',g((Z<1.7)&(np.abs(X)<9)&(Y<.8),Y),'kuyruk boyu %.2f'%L)
kafa=(Z>1.02)&(Y<.0); print('OLCU kafa y',g(kafa&(np.abs(X)<.03),Y),'kafa en',g(kafa&(Z<1.36),X),'kafa tepe z',g(kafa&(np.abs(X)<.03),Z),'kulak ucu z',g(Y<.2,Z)[1])
for ad,y in (('gogus',0.0),('bel',.33),('sagri',.55)): m=(np.abs(Y-y)<.012)&(np.abs(X)<.02)&(Z>.45); print('OLCU',ad,'y %.2f'%y,'z',g(m,Z),'en',en(y,.72))
for ad,x,y,zs in (('on',.115,-.02,(.53,.39,.235,.14)),('arka',.118,.55,(.50,.42,.295,.18))):
    for z in zs: m=(np.abs(Z-z)<.008)&(X>.02)&((Y<.25) if ad=='on' else (Y>.25)); print('OLCU bacak',ad,'z %.3f'%z,'en %.3f'%np.ptp(X[m]),'derinlik %.3f'%np.ptp(Y[m]))
P=olculer(); TU=list(zip(P['tutam'],P['kip']))
for t,k in TU:
    a=np.asarray(t[0],float); q=egri(np.c_[a,np.broadcast_to(t[1],len(a)),np.broadcast_to(t[2],len(a))],21); d=[]
    for p in q: h=F.yakin(p[:3]); d.append((p[:3]-h[0])@h[1])
    d=np.array(d); print('TUTAM',k,'kok',np.round(q[0,:3],2),'uc',np.round(q[-1,:3],2),'uc yuzeyden %.3f'%d[-1],'disarida kalan pay %.2f'%np.mean(d>q[:,4]),'boy %.3f'%np.linalg.norm(q[-1,:3]-q[0,:3]))
