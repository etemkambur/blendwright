"""En kısa çalışan örnek: fıçı ve sandık. Yeni işe bunu kopyalayıp başla. python ornek_ilk.py cikti.png [ss]  (~8 sn)"""
import sys; sys.dont_write_bytecode=True
from malzeme import *                       # cizim ve form da gelir

ad,s=cikti('ornek_ilk.png',1); W,H=1000,1000   # s: 1 deneme, 2 son hal
R=lambda y:.34+.10*np.sin(np.pi*y)          # fıçı karnı
N=16                                        # tahta sayısı
f=torna((0,0,0),(0,1,0),[(0,.34,1)]+[(y,R(y)) for y in np.linspace(.03,.97,24)]+[(1,.34,1),(1,.30,1),(.96,.30,1),(.96,0)],N*8,ad='govde',mat='ahsap')
# damar koordinatı: T.x damar boyu. Gövdede yükseklik, kapakta x; dikişi (açı ±180) göze görünmeyen yana düşür
a=np.arctan2(f.V[:,2],f.V[:,0]); kapak=f.N[:,1]>.7
f.T=np.where(kapak[:,None],np.c_[f.V[:,0],f.V[:,2]*.6+3,0*a],np.c_[f.V[:,1],a*.34,0*a])
P=[f]+[torna((0,y,0),(0,1,0),[(0,R(y),1),(0,R(y)+.02,1),(.08,R(y+.08)+.02,1),(.08,R(y+.08),1)],96,ad='cember',mat='celik') for y in (.16,.76)]
P+=[kutu((.75,.2,-.2),(.45,.4,.45),don(yaw=25),ad='sandik',mat='ahsap2')]
# tahta araları: yüzey çizgisi (nokta, normal, ad)
D=[]; y=np.linspace(.02,.98,40)
for k in range(N): u=np.array([np.cos(2*np.pi*k/N),0,np.sin(2*np.pi*k/N)]); D.append((u*R(y)[:,None]+np.c_[0*y,y,0*y],u,'ara'))
for z in (-.18,-.06,.06,.18): x=np.linspace(-1,1,20)*(.29**2-z*z)**.5; D.append((np.c_[x,0*x+.96,0*x+z],(0,1,0),'ara'))
Rs=don(yaw=25)                              # sandığın ön ve yan yüzünde iki tahta arası
for y_ in (-.067,.067):
    for n,b in (((0,0,-1),(1,0,0)),((-1,0,0),(0,0,1))): n,b=np.array(n,float),np.array(b,float); D.append((np.array([(n*.2255+b*q+[0,y_,0])@Rs+(.75,.2,-.2) for q in np.linspace(-.225,.225,12)]),n@Rs,'ara'))

K=Kam(W,H,(2.2,1.7,-4),(.2,.5,0),fov=32).sigdir(P,.12)
L3=(-.6,.8,-.6); L=ekranL(K,L3)             # dünya ışığı -> ekran ışığı
yer=kutu((0,-.02,0),(12,.04,12),ad='zemin')
B=sahne(P,K,s); Z=sahne(P+[yer],K,s)        # çizim tamponu, zeminli tampon
M=dict(ahsap=ahsap(olcek=(.75,.030,.030)),ahsap2=ahsap('#a98660','#54362a',olcek=(.6,.03,.03)),celik=metal())
t=Tuval(W,H,s,'#cfc8bb')
t.boya(sec(Z,'zemin')*(1-golge(Z,L3,pay=.01,kapsam=P)),'#8a8296',.8,'carp')
t.boya(B['var']*1.,boya_sahne(B,L,M,golge(B,L3,pay=.01),ao(B,.15)))
h=hatlar(B,eps=.015,enaz=8,detay=D)
t.cizgiler(agirlik(h,4.5,isik=L[:2],kademe=dict(siluet=.6,ic=.3,temas=.45,ara=.6)),'#221a1e')
t.kaydet(ad); denetim(t.son()); kucuk(t.son(),ad.replace('.png','_kucuk.png'))
