"""beden.py: ölçülü insan bedeni (2B çizimin alt yapısı). Birim: 1 kafa (H). Boy 7,5 H, taban y=0, yüz -z'ye bakar.
Iskelet(poz) eklem noktalarını ve yerel çerçeveleri verir; govde/kol/bacak/el/ayak Hacim'e kas kütlelerini ekler.
kat: giysi payı (aynı kütleler şişirilir). s=+1: x>0 yanı (karakterin solu, önden bakışta ekranın sağı).
"""
import numpy as np
from form import *
B1=lambda v:np.asarray(v,float)/np.linalg.norm(v)
def yum3(q,n=24):
    """3B kırık çizgiyi köşesi yumuşak eğri yap."""
    from scipy.interpolate import PchipInterpolator as Pc; q=np.asarray(q,float); return Pc(np.arange(len(q)),q,axis=0)(np.linspace(0,len(q)-1,n))
def cer(yon,on):
    """Uzuv çerçevesi: satırlar x (dünya sağına yakın), y (yukarı=-yon), z (arka)."""
    y=-B1(yon); z=-np.asarray(on,float); z=z-y*(z@y); z=B1(z); x=np.cross(y,z); return np.stack([x,y,z])
class Iskelet:
    ERKEK=dict(omuz=.80,kalca=.40,gog=1.,bel=1.,leg=1.,kol=1.,bacak=1.,el=1.,bas=1.,ayak=1.,parmak=1.,govdeb=1.,kolb=1.,bacakb=1.); KADIN=dict(omuz=.66,kalca=.43,gog=.86,bel=.86,leg=1.06,kol=.82,bacak=.95)
    STILIZE=dict(bas=1.75,el=1.36,parmak=1.28,ayak=1.28,govdeb=.80,kolb=.88,bacakb=.60,omuz=.84,kol=1.12,bacak=1.10)   # 3,7 baş boyu
    def __init__(s,leg=(0,0,0),gogus=(0,0,0),bas=(0,0,0),kol=None,bacak=None,el=None,ayak=None,kay=(0,0,0),olcu=None):
        """leg/gogus/bas: (yaw,pitch,roll) derece. kol/bacak: {s:(üst yön, alt yön, eklem önü)} dünya yönleri. Kemik boyu sabit kalır.
        olcu: omuz/kalca yarı en; gog/bel/leg/kol/bacak kalınlık; bas/el/ayak büyüklük; govdeb/kolb/bacakb kemik boyu çarpanı (stilize oran: Iskelet.STILIZE). boyu(): kaç baş."""
        o=s.o=dict(s.ERKEK,**(olcu or {})); s.Rp=don(*leg); s.Rc=don(*gogus); s.Rh=don(*bas); s.Lu,s.Lf,s.Lt,s.Ls=1.30*o['kolb'],1.05*o['kolb'],1.83*o['bacakb'],1.72*o['bacakb']; gb=o['govdeb']; s.pel=np.array([0,.36*o['ayak']+3.69*o['bacakb'],.02])+kay
        s.bel=s.pel+np.array([0,.60*gb,.02])@s.Rp; s.gog=s.bel+np.array([0,.75*gb,.03])@s.Rc; s.boy=s.gog+np.array([0,.77,.10])@s.Rc; s.kafa=s.boy+np.array([0,.38,-.05])@don(gogus[0]*.5+bas[0]*.5,(gogus[1]+bas[1])/2,(gogus[2]+bas[2])/2)
        A={1:((.10,-1,.02),(.06,-1,-.16),(.15,0,-1)),-1:((-.10,-1,.02),(-.06,-1,-.16),(-.15,0,-1))}; A.update(kol or {}); L={1:((.06,-1,-.03),(.03,-1,.07),(.12,0,-1)),-1:((-.06,-1,-.03),(-.03,-1,.07),(-.12,0,-1))}; L.update(bacak or {})
        s.om,s.di,s.bi,s.Ru,s.Rf,s.Re={}, {}, {}, {}, {}, {}; s.ka,s.dz,s.ab,s.Rt,s.Rs,s.Ra={}, {}, {}, {}, {}, {}
        for q in (1,-1):
            u,f,on=A[q]; s.om[q]=s.gog+np.array([q*o['omuz'],.58,.08])@s.Rc; s.di[q]=s.om[q]+B1(u)*s.Lu; s.bi[q]=s.di[q]+B1(f)*s.Lf; s.Ru[q]=cer(u,on); s.Rf[q]=cer(f,on)
            e=(el or {}).get(q,(f,on)); s.Re[q]=cer(e[0],e[1])
            u,f,on=L[q]; s.ka[q]=s.pel+np.array([q*o['kalca'],-.12,.0])@s.Rp; s.dz[q]=s.ka[q]+B1(u)*s.Lt; s.ab[q]=s.dz[q]+B1(f)*s.Ls; s.Rt[q]=cer(u,on); s.Rs[q]=cer(f,on)
            y=(ayak or {}).get(q,((.25*q,0,-1),0)); d=B1(y[0]); s.Ra[q]=don(0,-y[1],0)@np.stack([np.cross([0,1,0],-d),[0,1,0],-d])
    def _ik(s,a,h,L1,L2,on):
        d=np.asarray(h,float)-a; L=min(np.linalg.norm(d),(L1+L2)*.999); d=B1(d); on=np.asarray(on,float); on=B1(on-d*(on@d)); x=(L*L+L1*L1-L2*L2)/(2*L); y=max(L1*L1-x*x,0)**.5; m=a+d*x+on*y; return m,a+d*L,on
    def ayak_koy(s,q,hedef,on=(0,0,-1),yon=None,egim=0):
        """Ayak bileğini hedefe koy (iki kemikli çözüm). on: dizin baktığı yön; yon: ayağın yönü."""
        s.dz[q],s.ab[q],o=s._ik(s.ka[q],hedef,s.Lt,s.Ls,on); s.Rt[q]=cer(s.dz[q]-s.ka[q],o); s.Rs[q]=cer(s.ab[q]-s.dz[q],o)
        if yon is not None: d=B1(yon); s.Ra[q]=don(0,-egim,0)@np.stack([np.cross([0,1,0],-d),[0,1,0],-d])
        return s
    def el_koy(s,q,hedef,on=(0,0,1),el=None):
        """Bileği hedefe koy. on: dirseğin baktığı yön; el: (parmak yönü, el sırtına göre ön)."""
        s.di[q],s.bi[q],o=s._ik(s.om[q],hedef,s.Lu,s.Lf,on); u,f=s.di[q]-s.om[q],s.bi[q]-s.di[q]; s.Ru[q]=cer(u,-o); s.Rf[q]=cer(f,f-u*(f@u)/(u@u) if np.linalg.norm(np.cross(B1(u),B1(f)))>.15 else -o); s.Re[q]=cer(*el) if el else s.Rf[q]; return s
    def P(s,v): return np.asarray(v,float)@s.Rp+s.pel
    def C(s,v): return np.asarray(v,float)@s.Rc+s.gog
    def F(s,v): return np.asarray(v,float)@s.Rh+s.kafa
    def boyu(s): return (s.F((0,s.o['bas'],0))[1])/s.o['bas']
    def uz(s,a,b,R,t,dis=0,on=0): return a+(b-a)*t+R[0]*dis-R[2]*on
    def taban(s):
        """En alçak ayak bileğine göre zemini 0 yap."""
        m=min(s.ab[1][1],s.ab[-1][1])-.36*s.o['ayak']
        for d in (s.om,s.di,s.bi,s.ka,s.dz,s.ab):
            for q in d: d[q]=d[q]-[0,m,0]
        for n in ('pel','bel','gog','boy','kafa'): setattr(s,n,getattr(s,n)-[0,m,0])
        return s

def govde(h,i,kat=0,k=.16,kas=1.):
    g,b,l=i.o['gog'],i.o['bel'],i.o['leg']; R=lambda *r:np.array(r)+kat
    h.elips(i.C((0,.02,.05)),R(.60*g,.80,.42*g),i.Rc,k); h.elips(i.C((0,.42,.07)),R(.70*g,.34,.33*g),i.Rc,k)
    for s in (1,-1):
        h.elips(i.C((s*.31*g,.27,-.20*g)),R(.36*g,.23,.155*g*kas),don(0,10,-s*12)@i.Rc,.14); h.kon(i.C((s*.54*g,.15,.16)),i.C((s*.36*g,-.62,.10)),.19*g+kat,.13+kat,k)
        h.elips(i.C((s*.34*g,.32,.30*g)),R(.30*g,.34,.15),don(0,-6,s*18)@i.Rc,.12)
        h.kon(i.C((s*.10,.98,.12)),i.C((s*.62*g,.66,.10)),.13+kat,.11+kat,.16)
    h.kon(i.C((0,-.45,.02)),i.P((0,.25,.0)),.52*b+kat,.53*b+kat,k,yas=.72,yon=i.Rp[2]); h.elips(i.P((0,.02,.03)),R(.60*l,.44,.38),i.Rp,.2)
    for s in (1,-1): h.elips(i.P((s*.30*l,-.22,.24)),R(.31*l,.36,.27),don(0,0,s*8)@i.Rp,.16); h.elips(i.P((s*.47*l,.0,.0)),R(.15,.34,.24),i.Rp,.16)
    return h
def boyun(h,i,kat=0):
    u=i.o['bas']; a,b=i.C((0,.70,.10)),i.F((0,.12*u,.06)); h.kon(a,b,.25+kat,.225+kat,.12)
    for s in (1,-1): h.kon(i.C((s*.07,.72,-.12)),i.F((s*.25*u**.5,.16*u,.10)),.055+kat,.075+kat,.06)
    return h
def bacak(h,i,s,kat=0,alt=1.,k=.12):
    m=i.o['bacak']*np.array([1,i.o['bacakb']/i.o['bacak'],1]); M=m; m=i.o['bacak']; a,d,b=i.ka[s],i.dz[s],i.ab[s]; T,S=i.Rt[s],i.Rs[s]; U=lambda t,x=0,o=0:i.uz(a,d,T,t,s*x,o); V=lambda t,x=0,o=0:i.uz(d,b,S,t,s*x,o)
    h.zincir([U(.02,.02),U(.35,.02,.03),U(.75,0,.02),U(1)],[.36*m+kat,.33*m+kat,.24*m+kat,.205*m+kat],k)
    h.kon(U(.15,.16,.06),U(.62,.10,.06),.20*m+kat,.15*m+kat,k); h.kon(U(.05,-.14,-.02),U(.42,-.09,0),.21*m+kat,.15*m+kat,k); h.elips(U(.86,-.09,.09),np.array([.11,.20,.11])*M+kat,T,.10); h.elips(U(.80,.10,.08),np.array([.10,.22,.11])*M+kat,T,.10)
    h.kon(U(.30,.0,-.14),U(.85,.02,-.10),.20*m+kat,.12*m+kat,k)
    if alt>.05:
        h.elips(U(1,0,.10),np.array([.125,.15,.11])*M+kat,S,.09); h.zincir([V(0),V(.3,0,.0),V(.72,0,.03),V(1,0,0)],[.20*m+kat,.20*m+kat,.125*m+kat,.108*m+kat],k)
        h.elips(V(.25,.095,-.10),np.array([.165,.46,.19])*M+kat,S,.14); h.elips(V(.35,-.095,-.10),np.array([.17,.48,.19])*M+kat,S,.14); h.kon(V(.6,0,-.09),V(1,0,-.10),.075*m+kat,.05*m+kat,.08)
        h.elips(V(.985,.095,-.01),.055+kat,None,.05); h.elips(V(.955,-.09,.02),.058+kat,None,.05)
    return h
def ayak(h,i,s,kat=0,ayakkabi=False):
    R=i.Ra[s]; o=i.ab[s]; e=i.o['ayak']; A=lambda x,y,z:np.array([s*x,y,z])*e@R+o
    h.elips(A(0,-.20,.17),np.array([.13,.15,.16])*e+kat,R,.10); h.kon(A(0,-.02,.0),A(-.02,-.17,-.38),.125*e+kat,.10*e+kat,.12); h.kon(A(-.05,-.22,-.05),A(-.06,-.245,-.52),.10*e+kat,.095*e+kat,.10); h.kon(A(.07,-.25,.05),A(.09,-.265,-.42),.09*e+kat,.08*e+kat,.10)
    if ayakkabi: h.elips(A(0,-.23,-.52),np.array([.20,.12,.25])*e+kat,R,.10)
    else:
        for x,z,r in ((-.115,-.74,.07),(-.02,-.74,.05),(.055,-.70,.046),(.118,-.65,.043),(.172,-.585,.04)): h.zincir([A(x*.9,-.24,z+.24),A(x,-.265,z+.1),A(x,-.30,z)],[r*1.1*e,r*e,r*.95*e],.045)
    return h
def kol(h,i,s,kat=0,alt=True,k=.10,ust=True):
    m=i.o['kol']; M=np.array([m,i.o['kolb'],m]); a,d,b=i.om[s],i.di[s],i.bi[s]; T,S=i.Ru[s],i.Rf[s]; U=lambda t,x=0,o=0:i.uz(a,d,T,t,s*x,o); V=lambda t,x=0,o=0:i.uz(d,b,S,t,s*x,o)
    if ust:
        h.elips(U(.06,.03,.0),np.array([.235,.27,.25])*M+kat,T,.14); h.kon(U(.10,.05),U(.42,.03),.20*m+kat,.12*m+kat,k); h.zincir([U(0),U(.5),U(1)],[.17*m+kat,.155*m+kat,.135*m+kat],k)
        h.elips(U(.56,-.02,.085),np.array([.135,.33,.135])*M+kat,T,.09); h.elips(U(.46,.01,-.085),np.array([.145,.38,.14])*M+kat,T,.09)
    if alt:
        h.zincir([V(0),V(.25,.0,.0),V(.7),V(1)],[.135*m+kat,.155*m+kat,.105*m+kat,.085*m+kat],k); h.elips(V(.18,.065,.03),np.array([.115,.30,.125])*M+kat,S,.08); h.elips(V(.28,-.055,-.01),np.array([.12,.33,.125])*M+kat,S,.08); h.elips(V(0,0,-.09),np.array([.08,.09,.07])*M+kat,S,.06)
    return h
def el(h,i,s,kat=0,kivrim=.25,ac=.10,basparmak=.5):
    """kivrim 0 açık, 1 yumruk. Avuç gövdeye bakar; parmak sırası öne doğru. Yumrukta (kivrim>.6) başparmak sapın üstünden parmaklara sarılır.
    Döner: ayrım, boğum ve tırnak çizgileri [(P,n,ad)]; ızgara parmak arasını tutamasa da parmak sayısı bunlardan okunur."""
    m=(.86+.14*i.o['kol'])*i.o['el']; R=i.Re[s]; o=i.bi[s]; y=-R[1]; dis=R[0]*s; on=-R[2]; Q=lambda u,x,f:o+(y*u+dis*x+on*f*i.o['parmak'])*m; D=[]; pk=i.o['parmak']; ac=ac*9*(1-kivrim)
    h.kon(Q(-.05,0,0),Q(.12,0,0),.085*m+kat,.09*m+kat,.05,yas=.75,yon=dis)
    fr=np.stack([on,y,dis]); h.kutu(Q(.195,0,.0),np.array([.30*pk,.27,.13*pk**.5])*m+2*kat,.06,fr,.045); Z,O,rr=[],[],[]
    for j,(f,L) in enumerate(((.134,.39),(.046,.43),(-.044,.405),(-.130,.325))):
        p=Q(.325,.0,f*1.02); a=0; r=(.0435-.003*(j==3))*pk*m+kat; P=[p]; U=[dis]
        for bo,ko in ((.42,1.2),(.32,1.5),(.26,1.1)):
            a+=kivrim*ko*(1-.035*j); d=B1(y*np.cos(a)-dis*np.sin(a)+on*f*ac); p=p+d*bo*L*m; P.append(p); U.append(dis*np.cos(a)+y*np.sin(a))
        h.zincir(P,[r*1.05,r*.98,r*.93,r*.80],.003); h.elips(P[0]+dis*r*.35,r*1.02,None,.02); h.elips(P[1]+(U[1]+U[2])*.5*r*.12,r*1.02,None,.01)
        Z.append(np.array(P)); O.append(np.array(U)); rr.append(r)
        yay=lambda c,n,g=55,k=1.:[(c+(n*np.cos(t)+on*np.sin(t))*r*k,n*np.cos(t)+on*np.sin(t)) for t in np.radians(np.linspace(-g,g,9))]
        for e in ((0,1,2) if kivrim>.5 else (1,2)): n=B1(U[e]+U[e+1]); D.append((*map(np.array,zip(*yay(P[e],n,42 if e==2 else 58,1.06))),'bogum'))
        u=B1(P[3]-P[2]); n=U[3]; tn=[(P[2]*(1-w)+P[3]*w+u*.0+(n*np.cos(t)+on*np.sin(t))*r*.92,n*np.cos(t)+on*np.sin(t)) for w,t in ((1.15,-.75),(.75,-.8),(.52,-.5),(.48,0),(.52,.5),(.75,.8),(1.15,.75))]; q,n=map(np.array,zip(*tn)); D.append((yum3(q),B1(U[3]),'tirnak'))
    for j in range(3):   # ayrım: komşu iki parmağın orta çizgisi, sırt ve avuç yanında
        t=np.linspace(0,3,31); I=lambda A:np.stack([np.interp(t,range(4),A[:,k]) for k in range(3)],-1); a,b=I(Z[j]),I(Z[j+1]); n=I(O[j]); n/=np.linalg.norm(n,axis=1)[:,None]; g=np.linalg.norm(a-b,axis=1)<2.25*rr[j]; e=len(g) if g.all() else int(np.argmin(g))
        k=3 if kivrim>.5 else 9
        if e>k+3: c=(a+b)/2; D.append(((c+n*rr[j]*.55)[k:e],n[k:e],'parmak')); D.append(((c-n*rr[j]*.55)[k:e],-n[k:e],'parmak'))
    t=basparmak; p0=Q(.08,-.01,.10); ax=1-min(t,1); p1=p0+(y*(.17-.05*ax)+on*(.09+.07*ax)-dis*.10*t)*m; p2=p1+(y*(.17-.03*ax)+on*(.13*ax)-dis*.14*t)*m; p3=p2+(y*.14+on*(.07*ax-.02*t)-dis*.12*t)*m; w=np.clip((kivrim-.55)/.2,0,1)
    A=[p0,p1,p2,p3]; Bq=[Q(.06,-.02,.10),Q(.13,-.13,.215),Q(.235,-.265,.205),Q(.335,-.315,.10)]; A=[a*(1-w)+b*w for a,b in zip(A,Bq)]; h.zincir(A,np.array([.075,.062,.054,.043])*pk**.8*m+kat,.018 if w<.5 else .008)
    if w>.5:   # yumrukta başparmağın çevresi: işaret parmağından ayrı okunsun
        N_=[]; Bc=np.array(A); rb=np.array([.062,.062,.054,.043])*pk**.8*m+kat
        for yan in (1,-1):
            L_=[]
            for g_ in np.linspace(1.0,3,14): c=np.array([np.interp(g_,range(4),Bc[:,k]) for k in range(3)]); j=min(int(g_),2); u=B1(Bc[j+1]-Bc[j]); n=B1(np.cross(u,np.cross(-dis,u))); L_.append((c+np.cross(u,n)*yan*np.interp(g_,range(4),rb)*.98+n*rb[2]*.15,n))
            N_.append(L_)
        uc=[(Bc[3]+(np.cross(u,n)*np.cos(q)+u*np.sin(q))*rb[3]*.98+n*rb[2]*.1,n) for q in np.radians(np.linspace(15,165,9))]; q,n=map(np.array,zip(*(N_[0]+uc+N_[1][::-1]))); D.append((yum3(q,70),yum3(n,70),'parmak'))
    u=B1(A[3]-A[2]); n=B1(np.cross(u,np.cross(dis if w<.5 else -dis,u))); e=np.cross(u,n); r=.05*pk**.8*m+kat; D.append((np.array([A[2]+(n*np.cos(q)+e*np.sin(q))*r*1.05 for q in np.radians(np.linspace(-55,55,9))]),n,'bogum')); D.append((yum3(np.array([A[2]*(1-w_)+A[3]*w_+(n*np.cos(q)+e*np.sin(q))*r*.95 for w_,q in ((1.2,-.7),(.8,-.8),(.55,-.45),(.52,0),(.55,.45),(.8,.8),(1.2,.7))])),n,'tirnak'))
    return D
def el_ag(i,s,vox=.018,ad='ten',**k):
    """Parmakları ayrık el: kendi küçük, ince ızgarasında. Çizgileri parçanın .detay'ında; hatlar() kendisi çizer."""
    e=i.o['el']; vox=vox*e; c=i.bi[s]-i.Re[s][1]*.38*e; h=Hacim(c-.62*e,c+.62*e,vox); a=i.di[s]; b=i.bi[s]; h.kon(a+(b-a)*.80,b,.098*i.o['kol'],.086*i.o['kol'],.03); D=el(h,i,s,**k); p=h.yumusat(.45).ag(ad=ad,mat='ten'); p.detay=[(a,np.broadcast_to(n,a.shape),x) for a,n,x in D]; return p
def pantolon(i,vox,kat=.08,ust=.16,k=.12):
    """Kalça + iki bacak tek Hacim: govde ile bacak ayrı kurulunca arada kalan boşluğu kapatır. ust: bel kesimi (kalça yerelinde y).
    Döner: Hacim; kıvrım/kes ekle, sonra .ag(ad='pantolon',mat=...). Pelvis and both legs in one Hacim, so no gap at the hips."""
    q=np.array([i.pel,i.bel]+[d[s] for d in (i.ka,i.dz,i.ab) for s in (1,-1)]); e=max(i.o['bacak'],i.o['leg'])
    h=Hacim(q.min(0)-.9*e,q.max(0)+.9*e,vox); govde(h,i,kat); h.kes(i.P((0,ust,0)),i.Rp[1]); h.kes(i.P((0,-.55,0)),-i.Rp[1])
    for s in (1,-1):
        b=Hacim.__new__(Hacim); b.o,b.vox,b.n=h.o,h.vox,h.n; b.D=np.full(h.n,.5*np.ptp(h.n)*vox+vox*20,np.float32); bacak(b,i,s,kat,k=k); h.al(b)   # bacaklar birbirine kaynaşmasın
    return h
