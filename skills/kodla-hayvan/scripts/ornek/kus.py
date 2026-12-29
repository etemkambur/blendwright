# tombul kus: form + yuzey + renk. arg: voksel, gorsel adi
import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
from form import *; import time; from sahne import *; from bak import Bak; from kurk import *
a=sys.argv[sys.argv.index('--')+1:]; dx=float(a[0]); t0=time.time(); temiz(); A=Alan((.55,-.75,.95,1.45),dx)
# govde yumurta: kuyruga dogru ~15 derece asagi, en genis yer onde-altta
A.ekle(yumru((0,-.10,.63),(.365,.385,.365),(12,0,0)),0); A.ekle(et([(0,.02,.60),(0,.20,.575),(0,.36,.555),(0,.52,.54)],[.345,.325,.22,.09],[.335,.305,.20,.07],n=30),.12)      # tek boru yerine yumurta + boru: borunun kut ucu karinda dikis birakiyordu
A.ekle(yumru((0,-.17,.985),(.300,.290,.265)),.12)                                         # kafa: boyun yok, genis birlesim
A.ekle(yumru((.15,-.30,.90),(.12,.12,.10)),.08)                                          # yanak
# gaga: ust ve alt ayri koni
GAGA=[A.ekle(et([(0,-.41,.955),(0,-.52,.945),(0,-.63,.905)],[.095,.064,.006],[.056,.042,.006]),.012)]
GAGA+=[A.ekle(et([(0,-.41,.900),(0,-.50,.895),(0,-.575,.885)],[.075,.048,.006],[.030,.022,.006]),.010)]
# kanat: govdeye yasli damla + uc sira tuy
A.ekle(et([(.31,-.17,.72),(.365,.05,.64),(.30,.33,.53)],[.13,.17,.05],[.055,.055,.02],yan=(0,.35,1)),.03)
n=(1,-.05,.25); UCUS=[];ORTU=[]
for i,(z,u,L) in enumerate(((.66,.62,.40),(.60,.56,.40),(.54,.47,.36),(.485,.36,.30))): UCUS.append(A.ekle(tutam((.355-.01*i,.10-.03*i,z),(.262-.018*i,u,z-.135),.115,n,.30,0,.10,.8),.012))       # ucus tuyleri
for i,(y,z,L) in enumerate(((.13,.700,.20),(.10,.635,.20),(.05,.575,.18),(-.02,.735,.18),(-.05,.665,.18),(-.08,.600,.16))): ORTU.append(A.ekle(tutam((.352-.004*i,y-.06,z),(.398-.010*(i>2)-.010*(i%3),y+L-.06,z-.065),.105,n,.30,0,.06,.85),.008))      # ortu tuyleri: disa tasar, ucus tuyunun kokunu orter
# kuyruk: bes tuy, orta en ustte
for i,ac in enumerate((26,13,0)): c,s=np.sin(np.radians(ac)),np.cos(np.radians(ac)); A.ekle(tutam((.05*c,.40,.565-.012*(2-i)),(.42*c,.40+.44*s,.50-.012*(2-i)),.125,(0,.12,1),.22,0,.05,.8),.010)
# tepe tutami
for a_,b_,e in (((0,-.17,1.20),(.0,-.02,1.36),.085),((.035,-.13,1.20),(.05,.05,1.29),.075)): A.ekle(tutam(a_,b_,e,(0,-.7,.7),.6,.05,.12),.03)
# bacak: ayak agirlik merkezinin altinda (y ~ 0)
A.ekle(yumru((.135,.03,.33),(.085,.095,.12)),.06); A.ekle(et([(.135,.04,.27),(.135,.055,.15),(.135,.03,.045)],[.038,.026,.030]),.03)
for ac,L in ((-24,.15),(2,.17),(28,.15)): r=np.radians(ac); A.ekle(et([(.135,.02,.035),(.135+.55*L*np.sin(r),.02-.55*L*np.cos(r),.045),(.135+L*np.sin(r),.02-L*np.cos(r),.018)],[.028,.025,.012],n=10),.018)
A.ekle(et([(.135,.03,.035),(.135,.10,.038),(.135,.155,.016)],[.027,.022,.011],n=10),.018)
G=((.172,-.345,1.03),.072,(.66,-.75,.05)); goz_yeri(A,*G,ust=.86,alt=.80,gen=1.0,egim=3,et_=1.13,k=.035)
A.duzle(); o=tek_parca(A.ag('kus')); h=Heykel(o); h.yumusat(w=np.ones(len(h.v)),tur=3); print('form',time.time()-t0)
rng=np.random.default_rng(2)
# sirt: az sayida kisa tuy ucu. Gogse de basildi (1. tur): cizik gibi durdu, kaldirildi
KY=[((0,-.42,.62),(0,.2,-1)),((.2,-.38,.62),(.1,.4,-1)),((0,-.45,.8),(0,-.1,-1)),((.3,-.2,.5),(0,.7,-.7)),((0,.1,.95),(0,1,-.3)),((0,.35,.75),(0,1,-.4)),((.2,.2,.85),(.1,1,-.4)),((0,.2,.25),(0,1,.1)),((.2,.3,.35),(0,1,.1))]
f=lambda v:((v[:,1]>.10)&(v[:,2]>.72)&(v[:,2]<.95)&(v[:,0]<.22))
isler=dok(h,aday(h,f,rng,4000),[k[0] for k in KY],[k[1] for k in KY],lambda v:np.full(len(v),.13),rng,oran=1.75,ara=1.35,oynat=.10); H=tutam_bas(h,isler,.13); h.yumusat(w=(H>0)*1.,tur=2); print('tuy',len(isler)); h.nor()
v=h.v; X,Y,Z=np.abs(v[:,0]),v[:,1],v[:,2]
SIRT,GOG,KAR,KAN,GAG,BAC,KOY=(.10,.17,.25),(.80,.19,.035),(.78,.70,.56),(.055,.085,.13),(.035,.03,.035),(.24,.11,.05),(.06,.10,.16)
C=np.tile(SIRT,(len(v),1)); dis=np.sqrt((X/.335)**2+((Z-.80)/.36)**2); on_=ss(-Y,.02,.16)
C=mix(C,KAR,ss(-Z,-.52,-.40)*(Y<.6)); C=mix(C,GOG,(1-ss(dis,.86,.98))*on_)
ka=np.min([et([(.31,-.17,.72),(.365,.05,.64),(.30,.33,.53)],[.13,.17,.05],[.055,.055,.02],yan=(0,.35,1))(np.c_[X,Y,Z])]+[p(np.c_[X,Y,Z]) for p in UCUS],0); w=1-ss(ka,.004,.014); C=mix(C,KOY,w); 
uc=1-ss(np.min([p(np.c_[X,Y,Z]) for p in UCUS],0),.002,.008); C=mix(C,KAN,uc); C=mix(C,(.16,.25,.34),np.clip(1-ss(np.min([p(np.c_[X,Y,Z]) for p in ORTU],0),.001,.007),0,1)*.9)
C=mix(C,KAN,ss(Y,.60,.66)); C=mix(C,GAG,1-ss(np.min([p(np.c_[X,Y,Z]) for p in GAGA],0),.004,.010)); C=mix(C,BAC,ss(-Z,-.25,-.20)); C=C*(1+.10*np.clip(H/ max(H.max(),1e-6),0,1))[:,None]
boya(o,C,.62)
gz=goz(*G,iris=1.05); denetim(o); bpy.ops.wm.save_as_mainfile(filepath=B+"/kus.blend")
g=Bak(B+"/gorsel",orta=(0,.08,.68),gen=1.75); g.kadraj['yuz']=((.8,-1,.12),V3(0,-.25,1.0),.85); g.kadraj['kanat']=((1,.35,.3),V3(.2,.25,.6),.95)
g.tablo(a[1],[[('yan','gri'),('uc','gri'),('on','gri')],[('yan','siluet'),('yuz','gri'),('kanat','gri')],[('yan','renk'),('uc','renk'),('yuz','renk')]],[o]+gz); print('sure',time.time()-t0)
