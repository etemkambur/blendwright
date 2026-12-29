"""Renkli karakter konsepti, elde balta. python ornek_konsept.py cikti.png voksel ss   (deneme .045 1, 30 sn; son .032 2, 105 sn)"""
import sys; from karakter import *; import ornek_balta as e_balta
def poz():
    """Ağırlık s=+1 bacakta (ekranın sağı); el belde. Öteki el uzun baltayı asa gibi tutar."""
    i=Iskelet(leg=(-6,3,7),gogus=(4,-3,-6),bas=(14,1,3),kay=(.14,0,0))
    i.ayak_koy(1,(.22,.40,.10),(.15,0,-1),(.30,0,-1)); i.ayak_koy(-1,(-.66,.36,-.22),(-.42,0,-1),(-.70,0,-1)); i.taban()
    bas_=np.array([-1.52,0,-.72]); yon=B1((.0,1,.03)); kavra=bas_+yon*3.75   # sap ekseni ve kavrama noktası
    fr=B1((-.88,-.05,-.48)); dis=-np.cross(yon,fr); s=-1
    bil=kavra-fr*.40; i.el_koy(-1,bil,(-.75,-.35,.6),(fr,yon)); m=.86+.14*i.o['kol']; R=i.Re[-1]; pal=-R[0]*-1
    i.bi[-1]=kavra-(-R[1])*.285*m-pal*.135*m; i.di[-1],_,o=i._ik(i.om[-1],i.bi[-1],i.Lu,i.Lf,(-.75,-.35,.6)); u,f=i.di[-1]-i.om[-1],i.bi[-1]-i.di[-1]; i.Ru[-1]=cer(u,-o); i.Rf[-1]=cer(f,f-u*(f@u)/(u@u))
    i.el_koy(1,i.P((.98,.34,.05)),(1,-.05,.45),((-.72,-.55,-.30),(-.35,.25,-1))); return i,bas_,yon,kavra
def topla(vox,kvox):
    i,b0,yon,kv=poz(); P,D=karakter(i,vox,(dict(kivrim=.92,basparmak=.75),dict(kivrim=.86,basparmak=.9)),kvox); k=1.95; A,AD=e_balta.balta(.62); z=yon; x=B1(np.cross([0,0,-1.],z))*-1; x=B1(np.array([1,0,.35])-z*(np.array([1,0,.35])@z)); R=np.stack([x,z,np.cross(x,z)]); t=b0+yon*1.57*k
    A=[p for p in A if p.ad!='kayis']; A=[p.tasi(R,t,k) for p in A]; AD=[(np.asarray(a)*k@R+t,np.array(n,float)@R,q) for a,n,q in AD]
    return P,D,A,AD
if __name__=='__main__':
    ad,vox,s_=cikti('g_konsept.png',.045,1); P,D,A,AD=topla(vox,vox*.5); W,H=1300,1750; yaw=-16; g=np.array([0,.15,-22.])@don(yaw); K=Kam(W,H,g+[0,3.6,0],(0,3.9,0),fov=24).sigdir(P+A,.085); L3=np.array([-.62,.85,-.62]); Le=ekranL(K,L3)
    ze=kutu((0,-.02,0),(16,.04,16),ad='zemin'); hep=P+A; B=sahne(hep,K,s_); Z=sahne(hep+[ze],K,s_); ga=golge(B,L3,2200,pay=.03); gz=golge(Z,L3,2200,pay=.03,kapsam=hep); az=ao(Z,.35)
    T=dict(TARIF,**e_balta.TARIF); T.update(deri=TARIF['deri'],deri2=TARIF['deri2'],sargi=e_balta.TARIF['deri'],bag=e_balta.TARIF['deri2'],sap=e_balta.TARIF['ahsap'],uc=e_balta.TARIF['ahsap'])
    a=ao(B,.25)*(.5+.5*ao(B,.07)); y=yuz_boya(B,np.zeros_like(B['N'])); C=boya_sahne(B,Le,T,ga,a,y); goz_boya(B,C)
    # soğuk kenar ışığı: sağ arkadan (enin %2-5'i)
    rim=ss(.45,.80,1-B['N'][...,2])*ss(.1,.6,B['N']@birim([.85,.35,-.15]))*(.35+.65*a); C=1-(1-C)*(1-(rim*.42*B['var'])[...,None]*rk('#9fc0de'))
    t=Tuval(W,H,s_,'#c9c2b4'); yy,xx=np.mgrid[0:H*s_,0:W*s_]/s_; v=np.hypot((xx-W*.47)/W*1.1,(yy-H*.36)/H); zem=mix(rk('#d9cfb9'),rk('#7e8486'),ss(.08,.72,v)); zem=mix(zem,rk('#8d8a80'),ss(H*.80,H*.99,yy)*.6); zem=ressam(zem,((90*s_,.6),(46*s_,.4)),oynama=.03,esik=-1,kil=.8); t.a[:]=zem
    zm=sec(Z,'zemin')*1.; t.boya(zm*(1-gz)*ss(1.1,.35,np.hypot((xx-W*.5)/W,(yy-H*.9)/H*1.6)),'#6c6a86',.75,'carp'); t.boya(zm*(1-az),'#4b4250',.9,'carp')
    ix=ndi.distance_transform_edt(~B['var'],return_indices=True)[1]; dol=C[ix[0],ix[1]]; yuz=ndi.gaussian_filter(sec(B,lambda p:p.ad in('yuz','goz'))*1.,3*s_); C2=ressam(dol,((13*s_,.5),(6.5*s_,.5)),oynama=.035,esik=.012); w=(.55*(1-yuz))[...,None]; t.boya(B['var']*1.,C*(1-w)+C2*w)
    hh=hatlar(B,eps=.035,enaz=8,detay=D+AD); mt=sec(B,lambda p:p.mat in('celik','pirinc'))*1.; t.cizgiler(kenar_isigi([h for h in hh if h['no']>=0 and hep[h['no']].mat in('celik','pirinc')],Le[:2],4,k=.32),'#eef1f2',.85,kes=B['var']*1.)
    t.cizgiler(kenar_isigi([h for h in hh if h['no']>=0 and hep[h['no']].mat in('deri','deri2','ahsap')],Le[:2],3.2,k=.3,tohum=4),'#d9a982',.55,kes=B['var']*1.); t.cizgiler([(h['p']+[1.2,1.2],1.3) for h in hh if h['tur']=='oyma'],'#dfe6ee',.6)
    t.cizgiler(agirlik(hh,3.6,isik=Le[:2],isik_guc=.7,kademe=kalin(.55,siluet=.55,ic=.28,oyma=.3,**CIZGI)),'#251a1e',.93); t.kaydet(ad); im=t.son(); denetim(im,ad='bütün'); denetim(im,np.asarray(Image.fromarray(np.uint8(B['var'])*255).resize((W,H)))>127,'karakter'); kucuk(im,ad.replace('.png','_kucuk.png'))
