"""Agiz ve dudak araclari. Tipler: TIPLER_AGIZ; ayar anlamlari: references/agiz.md. Kafa birimi goz_cevresi ile ayni: cene z=-1, tepe z=+1, on yuz -Y, X simetrik (1 birim ~ 11,5 cm).

D = agiz_kur(h, tip, **ek)      h: Heykel (kafa()). Eski agzi siler, dis kemerini, dudaklari, oluklari tek yuzey olarak kurar. D: ayarlar
dudak_boya(h, D)                goz_kur'dan SONRA cagir (ten_boya'nin eski dudagini siler, yenisini boyar)
Sira: dis kemeri -> agiz cizgisi -> dudak dolgunlugu -> kenar -> kose ve cevre

EN: mouth and lips; settings: references/agiz.md. Same head units as goz_cevresi.
D = agiz_kur(h, tip='sade', ...)   replaces the mouth of the head      dudak_boya(h, D)   call AFTER goz_kur
"""
import sys,os; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from goz_cevresi import *
# en: agiz yari eni, z: agiz cizgisi, ust/alt: dudak yuksekligi, ust_dol/alt_dol: one cikinti, kose_z: kosenin inis cikisi, kemer: koselerin arkaya donusu
A0=dict(en=.218,z=-.612,ust=.066,alt=.090,ust_dol=.034,alt_dol=.036,kose_z=-.006,kemer=2.0,yay=.14,tepe=.20,cizgi=.75,kenar=.0035,filtrum=.0045,kose_cukur=.010,kose_kabar=.009,cene_oluk=.010,on=0,burus=.00045,gulus=.006,gulus_iz=.40,kukla=0,ust_cizgi=0,tohum=3)
G=lambda t,s:np.exp(-(t/s)**2)
def eg(x,K): Q=egri(np.asarray(K,float),240); return np.interp(x,Q[:,0],Q[:,1])
def cizgiler(x,A):
    """ust kenar, agiz cizgisi, alt kenar (z)"""
    s=x*np.tanh(x/.016)/A['en']; k=A['kose_z']; zc=A['z']+eg(s,[(0,-.0045),(.12,-.002),(.26,.0035),(.5,.002),(.78,-.001),(1,0),(1.3,-.004)])+k*np.clip(s,0,1.25)**2.4
    t=A['tepe']; hu=A['ust']*eg(s,[(0,1-A['yay']),(t*.5,1-A['yay']*.55),(t,.985),(t*1.45,.97),(t*2.1,.88),(.55,.74),(.8,.39),(1,.07),(1.2,.02)]); hl=A['alt']*eg(s,[(0,.985),(.22,1),(.42,.96),(.62,.80),(.82,.45),(1,.08),(1.2,.02)])
    return zc+hu,zc,zc-hl,s
def alan(x,z,A):
    """yuzun one cikintisi (-y): dis kemeri + dudaklar"""
    zu,zc,zl,s=cizgiler(x,A); ax=np.abs(x); dz=A['z']+.612; zz=z-dz*(1-ss(-z,.70,.86))
    P=eg(zz,[(-1.1,.70),(-.92,.815),(-.86,.832),(-.81,.822),(-.755,.807),(-.70,.818),(-.65,.840),(-.60,.853),(-.55,.857),(-.50,.852),(-.44,.848),(-.38,.846)]); Py=eg(zz,[(-1.1,.70),(-.92,.812),(-.86,.820),(-.78,.820),(-.70,.829),(-.62,.844),(-.55,.853),(-.50,.852),(-.44,.848),(-.38,.846)]); yk=ss(ax,.07,.24); F=P*(1-yk)+Py*yk+A['on']*G(z-A['z'],.12)          # cene ustu oluk yalniz ortada; yanlara cizgi gibi uzamaz
    yu=ss(z,-.60,-.42); F=F-(A['kemer']*(1-yu)+1.52*yu)*x*x-3.6*(1-yu)*np.maximum(ax-.28,0)**2-.012*ss(ax,.035,.11)*(1-ss(ax,.15,.26))*(1-ss(-z,.455,.545))          # cene kosesi arkaya doner; burun kanadinin alti geride
    # dolgunluk: ustte orta damla + iki yan, altta iki yastik
    Hu=A['ust_dol']*eg(s,[(0,1.06),(.14,.95),(.34,.97),(.6,.74),(.85,.30),(1,.03),(1.2,0)]); Hl=A['alt_dol']*eg(s,[(0,.93),(.24,1.0),(.45,.90),(.7,.52),(.88,.18),(1,.02),(1.2,0)])
    gu=np.maximum(zu-zc,.004); gl=np.maximum(zc-zl,.004); tu=(z-zc)/gu; tl=(zc-z)/gl
    pu=eg(np.clip(tu,0,1),[(-.02,.60),(0,.64),(.08,.80),(.20,.95),(.34,1),(.54,.93),(.78,.66),(1,.34),(1.1,.22)]); pl=eg(np.clip(tl,0,1),[(-.02,.36),(0,.40),(.08,.68),(.20,.92),(.36,1),(.56,.93),(.80,.58),(1,.24),(1.1,.12)]); yn=ss(s,.35,.95); pl=pl*(1-yn)+(.40+.60*G(tl-.36,.36)*1.0)*yn*(1-ss(tl,.45,1.25))+0*yn
    dis_u=.34*np.exp(-np.maximum(z-zu,0)/.034); dis_l=(.24*(1-yn)+yn*.60*(.40+.60*G(tl-.36,.36))*(1-ss(tl,.45,1.25))/.60)*np.exp(-np.maximum(zl-z,0)/.024)
    ic=np.where(tu>=0,np.where(tu<=1,pu,dis_u),np.where(tl<=1,pl,dis_l)); ic=np.maximum(ic,0); F=F+np.where(z>=zc,Hu,Hl)*ic
    # agiz cizgisi: iki yuvarlak yuzeyin bulustugu oluk; koseyi biraz gecip soner
    F=F-A['cizgi']*.030*np.exp(-(np.sqrt((z-zc)**2+.0012**2)-.0012)/.0055)*(1-ss(s,.74,1.07))-A['cizgi']*.006*G(z-zc,.016)*(1-ss(s,.85,1.25))
    F=F+A['kenar']*G(z-zu,.009)*(1-ss(s,.55,.95))                                                     # ust kenar cizgisi (beyaz kenar)
    # filtrum: burundan yaya inen oluk ve iki sirti
    ust=ss(z-zu,-.006,.018)*(1-ss(z,-.53,-.44)); xr=np.interp(z,[-.56,-.44],[A['tepe']*A['en']*1.05,.034]); F=F-A['filtrum']*ust*G(x,.034)+A['filtrum']*.55*ust*(G(x-xr,.026)+G(x+xr,.026))
    # kose: kucuk cukur, disinda kaslarin bulustugu kabarti; alt dudagin altinda golge
    zk=A['z']+A['kose_z']; F=F-A['kose_cukur']*np.exp(-(((ax-A['en']*1.03)/.050)**2+((z-zk+.002)/.036)**2))+A['kose_kabar']*np.exp(-(((ax-A['en']-.080)/.055)**2+((z-zk+.004)/.065)**2))
    F=F-A['cene_oluk']*np.exp(-((x/.11)**2+((z-(A['z']-A['alt'])+.040)/.034)**2))+.006*np.exp(-(((ax-.125)/.045)**2+((z-A['z']+.125)/.05)**2))
    return F
def iz(x,z,A):
    """yuzun geri kalanina tasan kivrimlar, agiz bolgesinden bagimsiz eklenir. gulus: burun kanadindan kavisle agzin disina inen yanak gecisi; kukla: koseden ceneye"""
    ax=np.abs(x); zk=A['z']+A['kose_z']; e=A['en']-.218
    xn=eg(-z,[(.24,.120),(.31,.152),(.37,.172),(.43,.204),(.50,.240+e*.6),(.57,.266+e),(.65,.278+e),(.75,.275+e),(.90,.26)]); dn=ax-xn
    uc=ss(-z,.31,.41)*(1-ss(-z,.50,.72)); gen=.030+.026*ss(-z,.38,.60)          # cizgi degil yuzey: burunda dar, asagida genisleyip kaybolur
    F=A['gulus']*uc*(1.15*np.exp(-((dn-.075)/.070)**2)*ss(dn,-.055,.095)-A['gulus_iz']*G(dn,gen))
    if A['kukla']: t=np.clip(zk-z,-.05,.3); dk=ax-(A['en']*1.04+.030*np.sin(np.clip(t/.20,0,1)*np.pi*.6)); F=F+A['kukla']*(.8*G(dk-.045,.045)-G(dk,.018+.10*np.clip(t,0,.2)))*ss(t,-.02,.05)*(1-ss(t,.05,.20))
    return F*(1-ss(np.hypot(x/.43,(z-A['z'])/.36),.70,.97))          # secilen bolgenin sinirinda sifira iner; yoksa yanakta kesik izi kalir
def bolge(x,z,A):
    k=ss(np.abs(x),.13,.24); return (1-ss(np.hypot(x/.43,(z-A['z'])/.32),.58,1))*ss(-z,.432-.09*k,.475-.02*k)          # ortada burun altinda biter, yanda yanaga dogru uzun erir
def _bol(h,f):
    m=f(h.v)&(h.n[:,1]<.2)&~(h.bolme(h.v) if hasattr(h,'bolme') else False); bm=bmesh.new(); bm.from_mesh(h.o.data); bm.verts.ensure_lookup_table()
    bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if m[e.verts[0].index] and m[e.verts[1].index]],cuts=1,use_grid_fill=True); bm.to_mesh(h.o.data); bm.free(); h.m=np.zeros(0); h.oku()
def burus(x,z,A):
    """dudaktaki ince dikey cizgiler: ortadan yanlara yelpaze gibi acilir"""
    if not A['burus']: return 0
    zu,zc,zl,s=cizgiler(x,A); g=np.random.default_rng(A['tohum']); n=90; u=x/(1+.35*np.abs(z-zc)/A['alt']); k=(np.linspace(-1,1,n)+g.normal(0,.008,n))*A['en']; d=sum(a*G(u-c+.004*np.sin(z*60+c*90),w) for c,w,a in zip(k,g.uniform(.0016,.0026,n),g.uniform(.15,1,n)**1.5))
    tu,tl=(z-zc)/np.maximum(zu-zc,.004),(zc-z)/np.maximum(zc-zl,.004); ic=np.where(z>zc,ss(tu,.04,.25)*(1-ss(tu,.70,.98)),ss(tl,.04,.22)*(1-ss(tl,.62,.95))); F=-A['burus']*d*ic*(1-ss(s,.75,.98)); return F-A['ust_cizgi']*d*ss(z-zu,-.022,.004)*(1-ss(z-zu,.012,.055))*(1-ss(s,.55,.9))
TIPLER_AGIZ=dict(sade={},
 dolgun=dict(en=.208,ust=.086,alt=.112,ust_dol=.044,alt_dol=.048,yay=.12,cene_oluk=.013),
 ince=dict(en=.216,ust=.040,alt=.058,ust_dol=.021,alt_dol=.023,yay=.09,filtrum=.003,cizgi=.65),
 genis=dict(en=.244,ust=.050,alt=.082,ust_dol=.028,alt_dol=.033,yay=.10,tepe=.17,on=.004),
 gulen=dict(en=.250,ust=.052,alt=.078,ust_dol=.027,alt_dol=.031,kose_z=.036,kemer=2.15,gulus=.015,gulus_iz=.28,kose_cukur=.010,kose_kabar=.015,yay=.09,filtrum=.003,cene_oluk=.006),
 asik=dict(en=.206,ust=.058,alt=.086,kose_z=-.036,kose_cukur=.013,cene_oluk=.015,gulus=.009,kukla=.0025),
 yasli=dict(en=.220,ust=.038,alt=.056,ust_dol=.018,alt_dol=.021,kose_z=-.020,yay=.06,filtrum=.002,gulus=.017,gulus_iz=.62,kukla=.006,burus=.0007,ust_cizgi=.0006,on=-.012))
def agiz_kur(h,tip='sade',**ek):
    A={**A0,**TIPLER_AGIZ[tip],**ek}
    v=h.v; w=(1-ss(np.hypot(v[:,0]/.30,(v[:,2]-A['z'])/.10),.5,1))*(v[:,1]<-.6)*(h.koru(v) if hasattr(h,'koru') else 1); h.yumusat(w=w,tur=40)          # hazir kafanin eski agiz oyugu: remesh dibinde yuz ters doner, asagidaki normal secimi onu atlar ve dudak ortasinda yirtik kalirdi
    for r in ((.46,.36),(.33,.17),(.27,.125)): _bol(h,lambda v,r=r:(np.hypot(v[:,0]/r[0],(v[:,2]-A['z']+.01)/r[1])<1)&(v[:,1]<-.45))
    for en in (.028,.013): _bol(h,lambda v,en=en:(lambda c:(np.abs(v[:,2]-c[1])<en)&(c[3]<1.16)&(v[:,1]<-.6))(cizgiler(v[:,0],A)))          # agiz cizgisi boyunca iki kat daha sik: yoksa kenar tirtikli cikar
    for t in range(2):
        v=h.v; i=np.nonzero((v[:,1]<-.45)&(h.n[:,1]<.25)&(np.hypot(v[:,0]/.43,(v[:,2]-A['z'])/.36)<1)&(v[:,2]<-.24))[0]; x,z=v[i,0],v[i,2]; kb=h.koru(v[i]) if hasattr(h,'koru') else 1; m=bolge(x,z,A)*kb; q=-v[i,1]          # koru: burun_kur koyar, burunda 0
        if t==0: w=np.zeros(len(v)); w[i]=m*ss(-z,.40,.5); h.v[i,1]=-(q+(alan(x,z,{**A,'cizgi':0})-q)*m); h.nor(); h.yumusat(w=w,tur=25)      # bolunen agdaki eski basamaklar silinir
        else: h.v[i,1]=-(q+(alan(x,z,A)+burus(x,z,A)-q)*m+iz(x,z,A)*kb)
    h.nor(); h.bvh=None; return A
def dudak_boya(h,A,ust=(.35,.105,.088),alt=(.47,.170,.138),ten=(.50,.265,.17),kizil=(.46,.15,.105)):
    a=h.o.data.color_attributes['Renk']; C=np.empty(len(h.v)*4,np.float32); a.data.foreach_get('color',C); C=C.reshape(-1,4); v=h.v; x,z=v[:,0],v[:,2]; on=(v[:,1]<-.5)&(h.n[:,1]<.3); c=C[:,:3].astype(float)
    c=mix(c,ten,on*(1-ss(np.hypot(x/.30,(z+.60)/.17),.75,1))); zu,zc,zl,s=cizgiler(x,A); yum=.004+.010*ss(s,.5,1)
    c=mix(c,kizil,on*.30*(1-ss(np.hypot(x/.30,(z-A['z'])/.15),.4,1))); w01=lambda t,k:np.clip(.5+.5*t/k,0,1)
    u=on*w01(z-zc,.001)*(1-w01(z-zu,yum))*(1-ss(s,.90,1.03)); l=on*(1-w01(z-zc,.001))*(1-w01(zl-z,yum*1.5))*(1-ss(s,.88,1.02)); c=mix(c,ust,u*.84); c=mix(c,alt,l*.80)
    c=mix(c,(.10,.022,.020),on*G(z-zc,.0045)*(1-ss(s,.90,1.06))*.85); C[:,:3]=np.clip(c,0,1); a.data.foreach_set('color',C.ravel())
