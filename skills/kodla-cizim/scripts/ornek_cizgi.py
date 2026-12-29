"""Yalnız çizgi ve tek ton gölge: perspektifte top arabası. python ornek_cizgi.py cikti.png  (~15 sn)"""
import sys; from cizim import *; from form import *
W,H=1500,1050
def top_arabasi():
    P=[]; e=np.radians(14); ek=np.array([np.cos(e),np.sin(e),0]); M=np.array([-.1,1.08,0])
    # namlu: silindir ailesi, ağız +x
    P.append(torna(M-ek*.95,ek,[(-.17,0),(-.17,.075),(-.13,.10),(-.07,.10),(-.03,.06),(0,.07,1),(.02,.25,1),(.09,.27,1),(.12,.245,1),(.62,.225,1),(.65,.245,1),(.71,.245,1),(.74,.215,1),(1.32,.185,1),(1.34,.205,1),(1.38,.205,1),(1.40,.18,1),(1.98,.155,1),(2.0,.18,1),(2.05,.215),(2.12,.22,1),(2.14,.20,1),(2.14,.115,1),(1.7,.115)],ad='namlu',mat='metal'))
    P.append(silindir(M+[0,-.02,-.42],M+[0,-.02,.42],.075,ad='muylu',mat='metal'))
    # kundak: iki yan levha (kutu) + arka kuyruk
    prof=np.array([(-1.75,.05),(-1.55,.02),(-.55,.52),(.55,.52),(.62,.62),(.62,.98),(.1,1.10),(-.35,1.10),(-.6,.92),(-1.0,.72),(-1.7,.24)])
    for z in (-.31,.31): P.append(levha(prof,.11,t=(0,0,z),ad='yanlevha',mat='ahsap'))
    P.append(kutu((-.75,.50,0),(.34,.10,.52),don(roll=26),ad='ara',mat='ahsap')); P.append(kutu((.42,.72,0),(.16,.22,.52),ad='ara',mat='ahsap')); P.append(kutu((-1.58,.13,0),(.22,.12,.52),don(roll=26),ad='ara',mat='ahsap'))
    # dingil ve tekerlek
    P.append(silindir((.12,.62,-.86),(.12,.62,.86),.055,ad='dingil',mat='metal'))
    for z in (-.68,.68):
        c=np.array([.12,.62,z]); P.append(torna(c-[0,0,.06],(0,0,1),[(0,.50,1),(0,.625),(.12,.625),(.12,.50,1),(0,.50,1)],96,ad='tekerlek',mat='ahsap')); P.append(torna(c-[0,0,.062],(0,0,1),[(0,.60,1),(0,.645,1),(.124,.645,1),(.124,.60,1)],96,ad='cember',mat='metal'))
        P.append(torna(c-[0,0,.11],(0,0,1),[(0,0),(0,.075,1),(.04,.12,1),(.18,.12,1),(.22,.075,1),(.22,0)],ad='gobek',mat='ahsap'))
        for i in range(10):
            a=2*np.pi*(i+.5)/10; d=np.array([np.cos(a),np.sin(a),0]); P.append(silindir(c+d*.10,c+d*.52,.04,.03,24,ad='parmak',mat='ahsap'))
    # gülleler ve sandık
    r=.13; b=np.array([.95,0,-1.15])
    for i,(x,z) in enumerate(((0,0),(2,0),(1,1.732))): P.append(kure(b+[x*r,r,z*r],r,ad='gulle',mat='metal'))
    P.append(kure(b+[r,r+r*1.633,r*.577],r,ad='gulle',mat='metal'))
    R=don(yaw=24); s=np.array([-1.35,0,-1.0]); P.append(kutu(s+[0,.2,0],(.62,.40,.44),R,ad='sandik',mat='ahsap')); P.append(kutu(s+[0,.43,0],(.68,.07,.50),R,ad='kapak',mat='ahsap'))
    for x in (-.2,.2): P.append(kutu(s+np.array([x,.195,-.235])@R,(.06,.385,.03),R,ad='bant',mat='metal'))
    return P
def damarlar():
    """Az sayıda ahşap damarı ve cıvata: yüzeyin %70'i boş kalır."""
    r=np.random.default_rng(4); D=[]
    def cz(a,b,n,dal=.006):
        t=np.linspace(0,1,30)[:,None]; a,b=np.array(a,float),np.array(b,float); D.append((a+(b-a)*t+np.array([0,1,0])*dal*np.sin(t*5+r.random()*6),n))
    zz=-.31-.0555
    for a,b in (((-1.45,.22),(-.95,.50)),((-1.2,.24),(-.8,.46)),((-1.0,.5),(-.55,.76)),((-.4,.72),(.05,.75)),((.2,.88),(.55,.86)),((-.1,.98),(.3,.96))): cz((*a,zz),(*b,zz),(0,0,-1))
    R=don(yaw=24); s=np.array([-1.35,0,-1.0])
    for y,x0,x1 in ((.12,-.12,.12),(.25,-.13,.05),(.31,.0,.14),(.2,-.29,-.24),(.16,.24,.3)): cz(s+np.array([x0,y,-.2205])@R,s+np.array([x1,y,-.2205])@R,np.array([0,0,-1.])@R,.003)
    for z,x0,x1 in ((-.12,-.28,.1),(.05,-.1,.27),(.14,-.25,-.02)): cz(s+np.array([x0,.4655,z])@R,s+np.array([x1,.4655,z])@R,(0,1,0),0)
    return D
if __name__=='__main__':
    ad=cikti('a_prop.png'); K=Kam(W,H,(3.3,2.1,-5.6),(-.12,.58,-.1),fov=33); P=top_arabasi(); K.sigdir(P,.07); L=(-.55,1.,-.35)
    z=kutu((0,-.02,0),(9,.04,9),ad='zemin'); B=sahne(P,K); Z=sahne(P+[z],K); g=golge(Z,L,2600,pay=.012,kapsam=P); t=Tuval(W,H,2,'#f6f3ec')
    zm=sec(Z,'zemin'); nd=(Z['N']@ekranL(K,L)); a=ao(Z,.16)
    # tek ton gölge: gövde gölgesi + düşen gölge aynı leke, üstüne kuytu
    G=np.where(zm,(1-g)*.8,1-ss(-.03,.05,nd)*g); G=G*Z['var']; t.boya(G,'#cfc9bf',1,'carp'); t.boya(Z['var']*ss(.72,.35,a),'#b9b1a8',.9,'carp')
    hh=hatlar(B,eps=.02,enaz=7,hale=2.,hale_z=.3,detay=damarlar()); print('ufuk',round(K.ufuk()),'çizgi',len(hh))
    t.cizgiler(agirlik(hh,6.5,isik=(-.5,.8),derin=.45,isik_guc=.45,kademe=dict(siluet=.6,ic=.32,temas=.5)),'#1b1a20'); t.kaydet(ad)
