"""Insan vucudu (23. ders). Govde + kol + bacak + ayak; kafa ve el yok (boyun ve bilek temiz kesik). Bkz. references/vucut.md

h = vucut_kur(tip, **ek)       Heykel nesnesi. tip: TIPLER_VUCUT; ek: B0'daki her ayar
Birim: METRE. Boy (kafa takilinca) 1,80 = 7,8 kafa. On yuz -Y, yukari +Z, taban z=0, X simetrik.
Kafa birimi (cene -1, tepe +1): 1 kafa birimi = .115 m; kafa merkezi KAFA0. metre = kafa * .115 + KAFA0

EN: human body without head and hands (references/vucut.md). Units: metres, face to -Y, up +Z, soles at z=0.
h = vucut_kur(tip='sade', m=4, asama=3, ad=None, ...)   returns a Heykel; types: TIPLER_VUCUT; keywords: any setting in B0
"""
import sys, os; sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alan import *
KU = .115; KAFA0 = np.array([0, -.012, 1.685]); BOYUN_KES = 1.553; v = lambda *a: np.array(a, float)

# en/derinlik carpanlari 1 = temel erkek. kas: kas yastiklarinin kalinligi, oluk: aralarindaki cizgi, yag: deri alti (m)
B0 = dict(bilek=1., scm=1., trapez=1., girtlak=1., omuz=1., gogus=1., gogus_d=1., bel=1., bel_d=1., kalca=1., kalca_d=1., boyun=1., kol=1., onkol=1., bacak=1., baldir=1., eklem=1., ayak=1.,
          kas=1., oluk=1., kemik=1., yag=0., gobek=0., yan_yag=0., meme=0., sark=0., popo=1., kambur=0., omuz_dus=0., gogus_yay=0., omuz_in=0., kemik_yuz=0., boy=1.80, kol_aci=38., onkol_aci=30., yum=3)
TIPLER_VUCUT = dict(sade=dict(gogus_yay=1., omuz_in=1., kas=.62, oluk=.42, bel=1.05, bel_d=1.04, kol=.94, yum=5),
 kasli=dict(omuz_in=.7, bilek=1.187, trapez=1.12, scm=1.05, omuz=1.09, gogus=1.10, gogus_d=1.08, bel=1.02, bel_d=1.02, boyun=1.06, kol=1.24, onkol=1.16, bacak=1.10, baldir=1.12, eklem=1.03, kas=1.65, oluk=1.45, popo=1.08),
 ince=dict(gogus_yay=1.05, omuz_in=1., kemik_yuz=1., bilek=.92, omuz=.90, gogus=.89, gogus_d=.90, bel=.88, bel_d=.90, kalca=.92, kalca_d=.92, boyun=.92, kol=.77, onkol=.68, bacak=.80, baldir=.82, eklem=.92, kas=.40, oluk=.35, kemik=1.08, popo=.66, yum=5),
 kilolu=dict(bilek=1.187, girtlak=0., trapez=1.10, scm=.5, omuz=1.02, gogus=1.18, gogus_d=1.14, bel=1.44, bel_d=1.22, kalca=1.22, kalca_d=1.14, boyun=1.10, kol=1.26, onkol=1.20, bacak=1.24, baldir=1.18, eklem=1.12, kas=.35, oluk=.12, kemik=.3, yag=.004, gobek=.085, yan_yag=.012, meme=.34, popo=1.15, yum=12),
 kadin=dict(bilek=.82, girtlak=.5, trapez=.80, scm=.5, omuz=.87, gogus=.86, gogus_d=.90, bel=.86, bel_d=.90, kalca=1.07, boyun=.90, kol=.75, onkol=.75, bacak=1.01, baldir=.93, eklem=.87, ayak=.94, kas=.40, oluk=.30, kemik=.45, yag=.002, meme=.9, popo=1.12, boy=1.68, yum=7),
 yasli=dict(bilek=1.025, girtlak=1.15, trapez=.90, scm=1.15, omuz=.94, gogus=.95, gogus_d=1.0, bel=1.09, bel_d=1.10, boyun=.92, kol=.70, onkol=.70, bacak=.77, baldir=.80, eklem=.97, kas=.34, oluk=.35, kemik=1.25, gobek=.034, meme=.22, sark=.022, popo=.74, kambur=.085, omuz_dus=.022, boy=1.72, yum=6))

# z, yari en, on y, arka y, en genis yerin y'si, kose
GOVDE = [(1.515,.054,-.026,.062,.026,2.0),(1.485,.100,-.050,.090,.028,2.1),(1.450,.132,-.070,.104,.024,2.2),(1.410,.149,-.090,.111,.018,2.3),(1.360,.155,-.104,.111,.010,2.4),(1.310,.155,-.108,.105,.006,2.4),(1.255,.148,-.106,.093,.002,2.4),
         (1.200,.138,-.102,.080,-.002,2.4),(1.150,.132,-.100,.071,-.005,2.4),(1.105,.134,-.101,.070,-.004,2.4),(1.060,.142,-.101,.076,.000,2.4),(1.020,.150,-.098,.084,.005,2.4),(.975,.157,-.093,.090,.008,2.3),(.930,.158,-.084,.088,.010,2.2),(.890,.146,-.070,.076,.010,2.1),(.862,.115,-.045,.058,.010,2.0)]
# z, ic x, dis x, on y, arka y, kose
BACAK = [(1.000,.045,.130,-.045,.055,2.0),(.950,.014,.156,-.071,.077,2.1),(.900,.008,.1665,-.083,.082,2.1),(.860,.009,.1735,-.088,.082,2.15),(.800,.0125,.1785,-.093,.079,2.15),(.740,.0205,.1805,-.092,.075,2.2),(.680,.031,.1775,-.086,.069,2.2),(.625,.0425,.170,-.077,.062,2.3),(.575,.0515,.1605,-.065,.054,2.4),(.520,.0575,.1555,-.057,.045,2.6),(.482,.0585,.1555,-.050,.046,2.5),
         (.450,.054,.161,-.047,.056,2.3),(.408,.0465,.168,-.043,.072,2.15),(.362,.0455,.1645,-.039,.077,2.1),(.300,.056,.1545,-.034,.067,2.1),(.240,.069,.1445,-.029,.055,2.1),(.170,.078,.138,-.023,.047,2.1),(.120,.0785,.139,-.020,.047,2.1),(.085,.076,.142,-.020,.050,2.1),(.050,.078,.140,-.018,.052,2.1)]
# t (0 omuz, 1 dirsek, 2 bilek), dis, ic, on, arka, kose. Onkolda dis = basparmak yani
KOL = [(0,.040,.044,.044,.044,2.0),(.20,.040,.043,.043,.045,2.0),(.42,.0395,.047,.049,.055,2.1),(.60,.042,.049,.056,.052,2.1),(.80,.043,.046,.051,.045,2.2),(.92,.0445,.044,.042,.040,2.2),(1.0,.0450,.0435,.0395,.0385,2.15),(1.12,.0465,.0455,.041,.039,2.1),(1.27,.0480,.0480,.0415,.0385,2.1),(1.45,.0445,.0455,.0375,.0350,2.1),(1.62,.0385,.0390,.0315,.0295,2.2),(1.77,.0335,.0335,.0255,.0240,2.3),(1.88,.0300,.0300,.0208,.0195,2.4),(2.0,.0281,.0281,.0172,.0160,2.4)]
# f topuktan uca, ic s, dis s, ust, alt, sirtin tepesi s
AYAK = [(.046,-.030,.031,.067,-.004,0),(.060,-.033,.034,.080,-.006,-.001),(.080,-.032,.037,.083,-.006,-.004),(.105,-.033,.040,.069,-.006,-.008),(.132,-.037,.043,.056,-.006,-.012),(.158,-.044,.045,.045,-.006,-.016),(.176,-.047,.041,.037,-.005,-.018)]
# parmak: s kok, f kok, s uc, f uc, yari en, yari kalin
PARMAK = [(-.0315,.178,-.0290,.2560,.0190,.0140),(-.0045,.190,.0000,.2480,.0100,.0102),(.0140,.184,.0190,.2370,.0095,.0097),(.0285,.174,.0355,.2235,.0092,.0093),(.0395,.160,.0485,.2060,.0095,.0089)]

def smin_k(a, b, k): h = np.clip(k-np.abs(a-b), 0, None)/k; return np.minimum(a, b)-h*h*k*.25          # k nokta basina
def kafadan(p): return np.asarray(p, float) * KU + KAFA0

class Iskelet:
    """ayarlardan eklemler ve bos kesit borulari"""
    def __init__(s, A):
        s.A = A; G = np.array(GOVDE); z = G[:, 0]; f = lambda *k: np.interp(z, [.90, 1.01, 1.07, 1.17, 1.30, 1.42, 1.50], k)
        g, b, k = A['gogus'], A['bel'], A['kalca']; alt = k if A['bacak'] >= k else (k+A['bacak'])/2; en = f(alt, k*.60+b*.40, k*.30+b*.70, b, g, g*.5+A['omuz']*.5, .2+.8*A['boyun']); gd, bd, kd = A['gogus_d'], A['bel_d'], A['kalca_d']; de = f(kd, kd*.60+bd*.40, kd*.30+bd*.70, bd, gd, gd, .5+.5*A['boyun']); s.en = lambda q, z=z: float(np.interp(-q, -z, en))
        s.govde = Boru(np.c_[z*0, G[:, 4], z], np.c_[G[:, 1]*en, G[:, 1]*en, (G[:, 4]-G[:, 2])*de, (G[:, 3]-G[:, 4])*de], (1, 0, 0), G[:, 5], par=z, n=90)
        L = np.array(BACAK); z = L[:, 0]; c = (L[:, 1]+L[:, 2])/2; e = (L[:, 2]-L[:, 1])/2; y = (L[:, 3]+L[:, 4])/2; d = (L[:, 4]-L[:, 3])/2; w = np.interp(z, [.05, .12, .22, .36, .46, .52, .60, .76, .88], [A['eklem'], A['eklem'], A['eklem']*.4+A['baldir']*.6, A['baldir'], A['baldir']*.5+A['eklem']*.5, A['eklem'], A['bacak'], A['bacak'], A['bacak']+.55*max(A['kalca']-A['bacak'], 0)])
        kay = np.interp(z, [.05, .5, .94], [0, .3, 1]) * (A['kalca']-1) * .085 + np.interp(z, [.05, .5, .85], [0, .4, 1]) * (e*w-e) * np.where(w > 1, .75, .55); s.bkay = lambda q, z=z: float(np.interp(-q, -z, kay))
        s.bacak = Boru(np.c_[c+kay, y, z], np.c_[e*w, d*w], (1, 0, 0), L[:, 5], par=z, n=90)
        a, b = np.radians(A['kol_aci']), np.radians(A['onkol_aci']); o = A['omuz']; u = A['omuz_dus']; s.J = v(.166*o, .012, 1.428-u); s.D = s.J + .300*birim(v(np.sin(a), .05, -np.cos(a))); s.B = s.D + .262*birim(v(np.sin(b), -.24, -np.cos(b)))
        s.ac = v(.166*o, .016, 1.472-u)          # akromion
        K = np.array(KOL); t = K[:, 0]; P = np.array([s.J+(s.D-s.J)*x if x <= 1 else s.D+(s.B-s.D)*(x-1) for x in t]); T1, T2 = birim(s.D-s.J), birim(s.B-s.D); m = np.clip((t-.70)/.60, 0, 1)[:, None]; P = np.where((m > 0) & (m < 1), (1-m)**2*(s.D-.30*(s.D-s.J))+2*m*(1-m)*s.D+m*m*(s.D+.30*(s.B-s.D)), P);          # dirsek: orta cizgi kose degil yay, yoksa on yuzde sert basamak kalir
        T = birim(T1*(1-m)+T2*m)
        ro = np.radians(12-42*ss(t, 1.0, 2.0)); dis = birim(v(1, 0, 0)-T*T[:, [0]]); on = np.cross(T, dis); yan = dis*np.cos(ro)[:, None]+on*np.sin(ro)[:, None]
        w = np.interp(t, [0, .8, .95, 1.05, 1.25, 1.45, 1.80, 2], [A['kol'], A['kol'], A['eklem']*.5+A['kol']*.5, A['eklem']*.5+A['onkol']*.5, A['onkol'], A['onkol'], A['bilek'], A['bilek']])
        s.kol = Boru(P, K[:, 1:5]*w[:, None], yan, K[:, 5], par=t, uc='duz', n=80, kose=40)
        r = np.radians(8.); s.AF, s.AS = v(np.sin(r), -np.cos(r), 0), v(np.cos(r), np.sin(r), 0); s.A0 = v(.108+s.bkay(.08)-.0095, .078, 0)          # ayak: ileri, dis yan, topuk arkasi
    def ay(s, f, q, z): return s.A0 + s.AF*f*s.A['ayak'] + s.AS*q*s.A['ayak'] + v(0, 0, z)
    def on(s, x, z, ic=0.): return s.govde.kesis(z, x*s.en(z), 1, ic)
    def arka(s, x, z, ic=0.): return s.govde.kesis(z, x*s.en(z), -1, ic)
    def yan(s, z, aci, dis=0.): return s.govde.yuzey(z, aci, dis)

def serit(K, N, en, kal, **k):
    """yassi kas demeti: K orta cizgi, N her noktada disa bakan yon, en ve kal yari olculer"""
    K = np.asarray(K, float); T = np.gradient(K, axis=0); N = np.asarray(N, float); N = np.tile(N, (len(K), 1)) if N.ndim == 1 else N; return Boru(K, np.c_[np.broadcast_to(en, len(K)), np.broadcast_to(kal, len(K))], np.cross(N, T), **k)

def alan_kol(p, I, A, asama):
    F = Alan(p); L = I.kol; F.ekle(L, 0)
    if asama < 3: return F
    k, o, e = A['kas'], A['oluk'], A['kemik']; K = lambda D, r, h, sert=0., c=k: F.kabart([L.yuzey(t, a-100*ss(t, 1.0, 2.0)) for t, a in D], r, np.asarray(h)*c, sert)          # aci: donmemis onkola gore
    K([(.20,-8),(.45,-8),(.62,-6),(.82,-6),(.97,-12)], [.018,.030,.036,.026,.012], [0,.004,.0095,.0070,.0015])          # biceps
    if A['omuz_in']: F.kabart([L.yuzey(t, a) for t, a in ((.44,118),(.52,115),(.60,109),(.68,103),(.77,98),(.87,95),(1.0,92))], [.026,.034,.040,.042,.042,.038,.028], np.array([.0003,.0024,.0056,.0066,.0056,.0032,.0003])*A['omuz_in']*(.75+.25*A['kol']))          # deltoid ucu uzun iner: dis kenarda basamak kalmaz
    K([(.52,58),(.72,60),(.92,50)], [.017,.023,.015], [.001,.0050,.001])                                                # brakialis
    K([(.12,-145),(.36,-155),(.62,-162)], [.022,.038,.022], [.001,.0092,.001]); K([(.24,152),(.42,142),(.66,152)], [.020,.032,.018], [.001,.0088,.001]); K([(.66,-128),(.80,-122)], .026, [.0035,.0025])          # triceps: uzun, dis, ic bas
    K([(.60,180),(.80,180),(.96,180)], .018, [-.001,-.0026,-.001], .2); K([(.46,86),(.62,92),(.84,96)], .017, [-.001,-.0030,-.001], 0, o); K([(.30,-78),(.55,-84),(.84,-86)], .018, [-.001,-.0038,-.001], 0, o)
    K([(.76,72),(.95,64),(1.14,58),(1.35,54),(1.68,48)], [.015,.024,.034,.027,.013], [.001,.0036,.0066,.0062,.0008])      # brakiyoradialis
    K([(1.05,122),(1.25,132),(1.5,140),(1.8,150)], [.019,.030,.023,.012], [.001,.0056,.0044,.0006]); K([(1.03,-68),(1.24,-58),(1.5,-42),(1.8,-10)], [.020,.036,.027,.013], [.001,.0062,.0054,.0008])          # acici, bukucu demet
    K([(1.06,178),(1.4,-166),(1.82,-140)], .011, [-.0008,-.0024,-.0008], 0, o); K([(.74,-28),(.96,-30),(1.20,-30)], [.036,.052,.038], [.0004,.0075,.0004], 0, 1)          # dirsek onu: ic yandaki basamagi dolduran genis dolgu
    K([(.93,180),(.985,180),(1.05,179),(1.14,178)], [.022,.027,.024,.018], [.001,.0066,.0040,.0006], 0, e); K([(.95,-100),(.99,-100)], [.024,.027], [.002,.0040], 0, e); K([(1.0,98)], .015, .0022, 0, e); K([(1.02,134)], .015, -.0028, 0, e)          # dirsek ucu, ic ve dis kemik, gamze
    F.kabart([L.yuzey(1.90, 58)], .017, .0040*e, .1); return F          # ulna basi: serce yani, el sirtinda

def alan_bacak(p, I, A, asama):
    F = Alan(p); L = I.bacak; F.ekle(L, 0)
    if asama < 3: return F
    k, o, e = A['kas'], A['oluk'], A['kemik']; K = lambda D, r, h, sert=0., c=k: F.kabart([L.yuzey(t, a) for t, a in D], r, np.asarray(h)*c, sert)
    K([(.90,18),(.75,8),(.63,4),(.565,1)], [.024,.040,.033,.018], [.001,.0070,.0055,.0005]); K([(.86,72),(.74,68),(.63,60),(.555,48)], [.032,.052,.042,.019], [.0002,.0090,.0078,.0008])          # duz bas, dis bas
    K([(.70,-38),(.625,-54),(.578,-60),(.540,-54)], [.020,.036,.036,.018], [.0008,.0085,.0130,.0012]); K([(.87,-84),(.79,-88),(.70,-92),(.63,-96)], [.034,.050,.042,.022], [.0006,.0068,.0050,.0002])                                                                                      # ic bas: diz ustu damla
    K([(.70,24),(.62,24),(.565,22)], .017, [-.0006,-.0024,-.0008], 0, o); K([(.72,-14),(.63,-20),(.575,-24)], .017, [-.0006,-.0030,-.001], 0, o); K([(.90,-2),(.78,-34),(.66,-78),(.55,-104)], .022, [-.001,-.0036,-.0030,-.0008], 0, o)          # sartorius cizgisi
    K([(.80,158),(.68,150),(.58,136),(.50,120),(.455,112)], [.028,.038,.029,.021,.018], [.001,.0092,.0080,.0034,.0002]); K([(.80,-163),(.68,-154),(.58,-138),(.495,-122),(.45,-114)], [.028,.038,.029,.021,.018], [.001,.0092,.0080,.0034,.0002])                                                 # arka uyluk
    K([(.75,180),(.64,180),(.56,180)], .022, [-.0008,-.0036,-.002], 0, o); K([(.80,106),(.66,102),(.55,96)], .023, [-.0008,-.0036,-.001], 0, o); K([(.545,180),(.510,180),(.480,180)], .030, [-.0006,-.0030,-.0006], 0, e)
    K([(.534,0),(.514,0)], [.030,.026], .0068, .2, e); K([(.545,44),(.515,48),(.490,40)], .021, [-.0008,-.0034,-.0014], 0, e); K([(.540,-44),(.513,-48),(.488,-40)], .021, [-.0008,-.0038,-.0014], 0, e); K([(.505,0),(.462,2),(.425,3)], [.017,.020,.016], [.0020,.0042,.0004], 0, e)          # diz kapagi, yan cukurlar, kiris
    K([(.47,-146),(.385,-143),(.318,-152)], [.024,.042,.022], [.001,.0100,.0008]); K([(.475,146),(.415,145),(.350,156)], [.022,.037,.020], [.001,.0088,.0008]); K([(.455,180),(.40,180),(.335,180)], .018, [-.001,-.0038,-.001], 0, o)          # baldirin iki basi
    K([(.36,112),(.28,118),(.20,138)], [.020,.024,.015], [.0008,.0044,.0006]); K([(.33,-112),(.26,-118),(.19,-140)], [.020,.025,.015], [.0008,.0048,.0006])
    K([(.44,32),(.36,34),(.25,22),(.14,-8)], [.018,.028,.021,.011], [.001,.0062,.0036,.0014]); K([(.44,-10),(.30,-14),(.15,-22)], .012, .0014, 0, e); K([(.43,80),(.30,84),(.15,112)], [.015,.017,.010], [.0008,.0028,.001])          # kaval on kasi, kaval kenari, dis serit
    K([(.24,180),(.13,180),(.055,180)], [.016,.0125,.015], [.0008,.0042,.002], .1, e); K([(.165,142),(.115,142),(.080,138)], .022, [-.0012,-.0050,-.0025], 0, e); K([(.170,-142),(.120,-142),(.085,-138)], .022, [-.0012,-.0050,-.0025], 0, e)          # asil ve iki yani
    K([(.092,-84)], .026, .0080, .1, e); K([(.0745,108)], .025, .0090, .1, e); return F                                      # ic bilek yukarida, dis bilek asagida ve geride

def alan_ayak(p, I, A, asama):
    G = np.array(AYAK); F = Alan(p); a = A['ayak']; mz = (G[:, 3]+G[:, 4])/2; K = np.array([I.ay(f, q, z) for f, q, z in zip(G[:, 0], G[:, 5], mz)]); E = np.c_[G[:, 2]-G[:, 5], G[:, 5]-G[:, 1], (G[:, 3]-G[:, 4])/2, (G[:, 3]-G[:, 4])/2]
    F.ekle(Boru(K, E*[a, a, 1, 1], I.AS, 2.35, n=60), 0); F.ekle(Yumru(I.ay(.041,.000,.034), (.034*a,.041*a,.042), np.c_[I.AS, -I.AF, [0, 0, 1]]), .022)          # topuk: borunun ucu bunun icinde kalir
    if asama < 2: F.F = smax(F.F, -p[:, 2], .006); return F
    kab = lambda D, r, h, sert=0.: F.kabart([I.ay(*d) for d in D], r, h, sert)
    F.oy(Yumru(I.ay(.100,-.056,-.012), (.040*a,.062*a,.034), np.c_[I.AS, -I.AF, [0, 0, 1]]), .034); kab([(.180,-.038,.014)], .030, .004)          # ic kemer, basparmak topu
    F.ekle(Boru([I.ay(.194,-.032,.0125), I.ay(.196,-.004,.0125), I.ay(.187,.020,.012), I.ay(.171,.039,.011)], np.c_[[.017,.016,.015,.013], [.014,.014,.0125,.011]]*np.array([[a, 1]]), I.AF), .024)          # parmak dibi yastigi: parmaklar bunun icinden cikar
    F.ekle(Boru([I.ay(.085,.020,.020), I.ay(.120,.027,.019), I.ay(.150,.034,.017), I.ay(.176,.040,.015)], [(.012*a,.014),(.015*a,.016),(.015*a,.016),(.012*a,.013)], I.AS), .026)          # dis kenar: kucuk parmak koku topuga dogru sonerek gider
    P = Alan(p)
    for j, (s0, f0, s1, f1, e, c) in enumerate(PARMAK):
        L = f1-f0; q = lambda t, z: I.ay(f0+L*t, s0+(s1-s0)*t, z)
        if j == 0: B = Boru([q(0,.0180), q(.34,.0152), q(.66,.0130), q(.84,.0108)], [(e*.98,c*1.14),(e*.94,c*.98),(e*1.03,c*.86),(e*.93,c*.70)], I.AS, 2.25, n=24)
        else: B = Boru([q(-.05,.022), q(.34,.0232-j*.0010), q(.62,.0178-j*.0007), q(.84,.0096-j*.0002)], [(e*.86,c*.98),(e*.98,c*.94),(e*.90,c*.84),(e*1.0,c*.92)], I.AS, 2.15, n=24)
        P.ekle(B, .0030)
        if asama > 2: t = q(.86, .0104+c*.68) if j == 0 else q(.90, .0088+c*.86); P.kabart([t-I.AF*e*.42, t+I.AF*e*.22], e*.72, -.0007 if j == 0 else -.0012, .55)          # tirnak yeri
    F.F = smin(F.F, P.F, .009)
    if asama > 2:
        for (s0, f0, *_), h in zip(PARMAK, (.0022, .0016, .0016, .0014, .0010)): kab([(.095,-.012+s0*.25,.070),(.140,s0*.72-.003,.048),(f0+.004,s0,.031)], [.010,.009,.009], [.0004,h,h*.8])          # kirisler
    F.F = smax(F.F, .0005-p[:, 2], .005); return F

LX = np.linspace(0, .16, 65)          # gogus alt siniri: x, z, gecis genisligi (yumusatilmis)
LZ, LW = [np.convolve(np.pad(np.interp(LX, (0,.022,.050,.078,.100,.122,.140,.160), q), 6, 'edge'), np.hanning(15)[1:-1]/np.hanning(15).sum(), 'valid') for q in ((1.316,1.312,1.303,1.299,1.298,1.307,1.330,1.360), (.054,.052,.046,.040,.034,.032,.036,.040))]

def gogus_levha(F, p, I, A):
    """gogus kasi tek levha. Yukseklik eklemek yerine on yuzun HEDEF kesiti kurulur: kopru kemiginden en dolgun yere (alt ucte) neredeyse duz iner, altta yumusak yayla kaburgaya doner; koltuk altina tek kivrimla deltoidin altina girer"""
    y, g = A['gogus_yay'], A['gogus']; L = I.kol; X = np.linspace(0, .168, 57); Z = np.linspace(1.236, 1.488, 85); ust = 1.447; q = np.minimum(X, .122)
    C = np.array([[I.on(a, c)[1] for c in Z] for a in q]); alt = np.interp(q, LX, LZ)[:, None]; w = np.interp(q, LX, LW)[:, None]; E = (.42*ss(q, -.012, .058)+.58*ss(q, .020, .108))[:, None]*.0130*y          # C: bos govdenin on y'si
    zt = alt+.85*w; al = lambda z: np.array([np.interp(c, Z, C[i]) for i, c in enumerate(np.broadcast_to(z, (len(X), 1))[:, 0])])[:, None]; yt, yu = al(zt)-E, al(ust)-(.0035+.0090*ss(q, .020, .112))[:, None]
    t = np.clip((Z[None]-zt)/(ust-zt), 0, 1.3); e = .22; f = lambda t: (t*t+e*e)**.62-e**1.24; H = np.where(Z[None] > zt, C-(yt+(yu-yt)*f(t)/f(1.)), E*ss(Z[None]-alt, -w*.45, w*.85))*(1-ss(Z, 1.444, 1.480))
    k = np.hanning(9)[1:-1]; k /= k.sum(); H = np.apply_along_axis(lambda h: np.convolve(np.r_[h[3:0:-1], h, h[-2:-5:-1]], k, 'valid'), 0, H); H = np.apply_along_axis(lambda h: np.convolve(np.pad(h, 3, 'edge'), k, 'valid'), 1, H)*(1-ss(X, .130, .167))[:, None]
    i = np.nonzero((p[:, 1] < .01) & (p[:, 2] > Z[0]) & (p[:, 2] < Z[-1]) & (np.abs(p[:, 0])/g < X[-1]))[0]; u, r = np.abs(p[i, 0])/g/(X[1]-X[0]), (p[i, 2]-Z[0])/(Z[1]-Z[0]); m, n = np.minimum(u.astype(int), len(X)-2), np.minimum(r.astype(int), len(Z)-2); u, r = u-m, r-n
    F.F[i] -= ((H[m, n]*(1-u)+H[m+1, n]*u)*(1-r)+(H[m, n+1]*(1-u)+H[m+1, n+1]*u)*r)*ss(-p[i, 1], .0, .045)
    F.ekle(Boru([I.on(.084,1.366,.026), I.on(.116,1.370,.020), L.yuzey(.19,-40,-.022)], np.array([(.030,.016),(.034,.020),(.022,.015)])*(.55+.45*A['kas']), (0,0,1)), .050)
    F.ekle(Boru([I.on(.072,1.412,.030), I.on(.106,1.412,.0125), L.yuzey(.11,-16,-.020)], [(.020,.012),(.026,.014),(.022,.013)], (0,0,1)), .050)          # ust lifler: kopru kemigi altinin disi cukur kalmaz

def alan_govde(p, I, A, asama):
    F = Alan(p); F.ekle(I.govde, 0); k = A['boyun']; q = lambda L: [kafadan(x) for x in L]
    # kesikte 10-kafa/kafa_yeni.py boynuyla ayni kesit (eksen, yan dolgu, trapez, on kas, girtlak); altta trapeze dogru acilir
    F.ekle(Boru(q([(0,.44,-1.95),(0,.33,-1.60),(0,.195,-1.22),(0,.150,-.80)]), np.array([(.56,.53),(.50,.49),(.445,.454),(.440,.449)])*KU*k*.985), .022); F.ekle(Boru(q([(.275,.29,-.70),(.26,.26,-1.15),(.24,.31,-1.55)]), np.array([(.150,.150),(.150,.150),(.14,.14)])*KU*k), .020)
    t = A['trapez']; tk = min(I.J[0]/.166, 1.); F.ekle(Boru(q([(.19,.44,-.74),(.38,.42,-1.24)])+[v(.074*tk, .042, 1.5000-A['omuz_dus']*.40), v(.110*tk, .038, 1.4770-A['omuz_dus']*.6), I.ac+v(-.02,.014,-.026)], np.array([(.015,.015),(.0190,.0190),(.021,.020),(.0195,.017),(.018,.015)])*np.array([t, t, .5+.5*t, .5+.5*t, .5+.5*t])[:, None]), .024)          # trapez ustu
    m = A['scm']; F.ekle(Boru(q([(.375,.13,-.70),(.320,-.02,-1.12),(.180,-.120,-1.48),(.07,-.14,-1.76)]), np.array([.095*m,.082*m,.066*(1+m)/2,.050])[:, None]*np.array([[1, 1]])*KU), .030); g = max(A['girtlak'], .3); F.ekle(Boru(q([(0,-.165+.4*max(1-k, 0),-1.0),(0,-.185+.4*max(1-k, 0),-1.20),(0,-.16,-1.45),(0,-.10,-1.7)]), np.array([(.066,.055),(.080,.070),(.080,.070),(.090,.080)])*KU*g), .030)
    if asama < 2: return F
    m, o, kk, e = A['omuz'], A['oluk'], A['kas'], A['kemik']; on, ar, yn, L, ac = I.on, I.arka, I.yan, I.kol, I.ac; kal = min(.12+.88*kk, .55+.45*kk); ORT = lambda P: v(P[0], P[1]-.012, P[2])
    disa = lambda P: [birim(v(q[0], q[1]-.012, 0)) for q in P]
    # --- sirt kanadi: yanda genis yassi kutle + koltuk altinin arka duvari olan kola giden uc serit
    son = L.yuzey(.23, -118, -.014); g = A['gogus']; F.ekle(Yumru((.098*g,.030,1.262), np.array([.056*g,.064,.165])*(.85+.15*kk), don(y=7)), .055)
    P = [v(.096*g,.028,1.215), v(.120*g,.036,1.290), v(.146*g,.040,1.338), son+v(.010,0,-.012)]; F.ekle(Boru(P, np.array([(.024,.024),(.034,.032),(.033,.031),(.020,.020)])*(.5+.5*kal)), .042)          # tek yuvarlak kivrim; yassi seritlerin ic kenari sirtta V cizgisi birakiyordu
    # --- kurek: alt kas kola gider, ustu genis yassi kabarti
    P1 = [ar(.098,1.300), ar(.132,1.345), L.yuzey(.12,-160,-.002)]; P3 = [ar(.070,1.440,.018), ar(.120,1.440,.008), ac+v(-.016,.018,-.022)]
    F.kabart(P1, [.034,.044,.030], np.array([.0004,.0060,.0040])*kk); F.grup([serit(P3, disa(P3), [.024,.026,.018], np.array([.007,.012,.011])*kal)], .046, .044)
    F.kabart([ar(.092,1.350), ar(.122,1.378), ar(.150,1.402)], [.036,.050,.040], np.array([.001,.0085,.003])*kk)
    # --- gogus: kopru kemigi ve gogus kemiginden kola toplanan yelpaze
    yay = A['gogus_yay']; D = []; son = L.yuzey(.19, -40, -.020)          # lifler deltoidin ALTINA girer; kolun onune yapisirsa perde gibi durur
    if yay: gogus_levha(F, p, I, A)          # tek yaygin levha: serit izi ve yuksekte top kalmaz
    else:
        for x0, z0, x1, z1, x2, z2, t in ((.048,1.436,.092,1.426,.122,1.418,.55),(.024,1.424,.082,1.412,.124,1.405,.72),(.017,1.394,.078,1.384,.124,1.390,.88),(.017,1.364,.078,1.352,.126,1.366,1.),(.022+.008*yay,1.342+.012*yay,.080,1.324+.004*yay,.124,1.343+.014*yay,1.),(.040+.004*yay,1.328+.018*yay,.084-.008*yay,1.307+.004*yay,.118,1.324+.028*yay,.80-.10*yay)):
            z0, z1, z2 = (z-A['omuz_dus']*.8*ss(z, 1.35, 1.44) for z in (z0, z1, z2)); P = [on(x0, z0, .010+.010*ss(z0, 1.41, 1.44)+.20*(1-min(kk, 1))*max(A['gogus_d']-1, 0)*ss(z0, 1.38, 1.43)), on(x1, z1, .004), on(x2, z2, .002), son]; D.append(serit(P, [v(.1,-1,0),v(.4,-1,0),v(.6,-1,0),v(.5,-1,-.1)], [.020,.026,.022,.014], np.array([.005,.0165,.0155,.010])*kal*t))
        G = Alan(p); G.ekle(D, .028, .09); F.F = smin_k(F.F, G.F, .002+(.016+(1-min(kk, 1))*(.022+.030*ss(p[:, 0], .080, .115)))*(1-ss(p[:, 2], 1.475, 1.52))+.010*yay*(1-ss(p[:, 2], 1.295, 1.345))*ss(p[:, 0], .030, .070))          # kola dogru soner; boyna tasmaz
    # --- kalca
    q = min(A['kalca'], (A['kalca']+A['bacak'])/2) if A['bacak'] < A['kalca'] < 1.01 else A['kalca']; w = A['popo']; F.grup([Yumru((.077*q,.056-.030*max(1-w, 0),.930), (.070*q,.064*w,.080+.030*max(1-w, 0)), don(z=-14, y=-8)), Yumru((.098*q,.022,.975), (.040*q,.058,.085), don(y=-8))], .045, .050)
    if asama < 3: return F
    K = lambda P, r, h, sert=0., c=kk: F.kabart(P, r, np.asarray(h)*c, sert)
    # --- karin: tek tek karin bogumlari (serit degil), asagi daralan kenar yayi, gobekte biten orta cizgi, duzensiz yumusak yataylar
    for x, z, r, h in ((.030,1.258,.036,.0016),(.037,1.206,.044,.0036),(.037,1.146,.050,.0038)): K([on(x-.010,z-.003), on(x+.014,z+.005)], r, [h, h*.7])
    K([on(.030,1.085), on(.026,1.02), on(.018,.955)], [.050,.056,.044], [.0030,.0044,.0006])
    K([on(0,z) for z in (1.285,1.235,1.175,1.12,1.075)], [.014,.019,.021,.019,.014], [-.0004,-.0026,-.0030,-.0018,0], 0, o)
    for a, b, c, g in (((.010,1.230),(.036,1.227),(.062,1.240),.9),((.008,1.171),(.034,1.176),(.064,1.187),1.),((.012,1.113),(.036,1.107),(.058,1.115),.5)): K([on(*a), on(*b), on(*c)], [.018,.023,.018], np.array([-.0001,-.0015,-.0001])*g, 0, o)
    K([on(.074,1.262), on(.081,1.20), on(.080,1.135), on(.069,1.07), on(.050,1.01), on(.032,.965)], [.020,.028,.034,.034,.028,.020], [-.0002,-.0017,-.0025,-.0022,-.0010,0], 0, o); K([on(0,1.090)], .011, -.0055, 0, 1)          # son: gobek
    # --- yan karin, kasik cizgisi, on kalca dikeni
    K([yn(1.19,68), yn(1.12,72), yn(1.068,78)], [.034,.040,.030], [.001,.0050,.0012]); K([yn(1.045,108), yn(1.030,80), on(.112,1.000), on(.078,.955), on(.045,.915)], [.024,.030,.028,.026,.018], [0,-.0010,-.0032,-.0028,-.0005], 0, o); K([on(.112,1.026)], .038, .0022, 0, e)
    # --- kaburga kemeri, disli kas
    K([on(.004,1.272), on(.036,1.258), on(.078,1.222), on(.112,1.178)], [.014,.020,.022,.016], [-.0004,-.0018,-.0026,-.0004], 0, o)
    for z, a in ((1.312,66),(1.280,64),(1.248,62),(1.216,62))[bool(yay):]: K([yn(z+.022,a+22), yn(z+.004,a+6), yn(z-.012,a-9)], [.012,.0145,.009] if not yay else [.016,.019,.014], [.0005,.0036,.0008] if not yay else [.0002,.0013,.0002])          # yay: yalniz belli belirsiz parmaklar
    # --- gogus ortasi, kopru kemigi, alti ve ustu cukur
    K([on(0,z) for z in (1.425,1.37,1.31)], [.022,.028,.024], [-.0006,-.0044,-.0014], 0, o*(1-yay))
    # --- sirt: belde derin, yukarida sonen omurga olugu; bele dogru kalinlasan iki kutle; kurek ucgeni; V biciminde kanat kenari
    K([ar(0,z) for z in (1.44,1.36,1.26,1.16,1.08,1.02,.985)], [.022,.030,.032,.030,.028,.026,.018], [-.0002,-.0024,-.0030,-.0050,-.0062,-.0044,-.0006], 0, o); K([ar(.027,1.27), ar(.033,1.19), ar(.040,1.10), ar(.041,1.04), ar(.036,.99)], [.022,.032,.042,.038,.026], [.0002,.0030,.0085,.0060,.0004])
    K([ar(.128,1.315), ar(.112,1.245), ar(.086,1.170), ar(.058,1.095)], [.044,.056,.048,.028], [.0016,.0088,.0066,.0002])          # kanat: yandan bele inen V
    K([ar(.110,1.150), ar(.078,1.085)], [.030,.024], [-.0020,-.0004], 0, o)
    K([ar(.068,1.425), ar(.074,1.375), ar(.084,1.325), ar(.092,1.285)], [.030,.038,.044,.034], [.0003,.0026,.0034,.0002], 0, e); K([ar(.078,1.410), ar(.112,1.424), ac+v(-.018,.034,-.010)], [.022,.026,.020], [.0004,.0030,.0008], 0, e)          # kurek ic kenari, alt ucu, dikeni
    K([ar(.072,1.285), ar(.098,1.262), ar(.128,1.272)], .036, [-.0001,-.0012,-.0001], 0, o)          # kuregin alti
    K([ar(.052,1.44), ar(.040,1.36), ar(.018,1.27)], [.040,.036,.022], [.0010,.0030,.0002])          # trapez alt ucu
    K([ar(.040,1.004)], .017, -.0032, 0, e); K([ar(0,1.492)], .018, .0035, 0, e); return F

def omuz(F, p, I, A):
    """deltoid: kopru kemigi, akromion ve kurek dikeninden kola inen uc bas; govde ile kol birlestikten sonra uste gelir"""
    L, ac, k = I.kol, I.ac, .6+.4*A['kas']; son = L.yuzey(.52, 78, -.006); ek = lambda t: L.ara(L.C, np.array([L._i(t)]))[0]; D = []; w = A['kol']
    for bas, a, r in ((ac+v(-.044,-.030,-.018), 6, .0), (ac+v(-.026,-.022,-.012), 36, .003), (ac+v(-.008,-.003,-.012), 78, .005), (ac+v(-.018,.022,-.014), 122, .002), (ac+v(-.044,.038,-.026), 158, -.002)):
        P = [bas, L.yuzey(.03, a, .003+r), L.yuzey(.19, a*.97+2, .009+r), L.yuzey(.36, a*.80+14, .003), son]; N = [birim(P[0]-I.J)]+[P[i]-ek(t) for i, t in ((1,-.05),(2,.18),(3,.36),(4,.52))]
        D.append(serit(P, N, np.array([.016,.026,.031,.023,.010])*w, np.array([.005,.012,.015,.010,.004])*k))
    T = birim(I.D-I.J); Dx = birim(v(1,0,0)-T*T[0]); D.append(Yumru(I.J+T*.040+Dx*.014, np.array([.043,.052,.070])*(.35+.65*w)*(.80+.20*min(A['kas'], 1.3)), np.c_[Dx, np.cross(T, Dx), T]))          # tek yuvarlak yumurta kutle
    G = Alan(p); G.ekle(D, .020, .07); F.F = smin_k(F.F, G.F, .013+.030*ss(p[:, 1], .005, .045))          # onde belirgin oluk, arkada yumusak: yoksa koltuk arkasi yirtik gibi durur
    F.ekle(Yumru((.112*A['omuz'],-.030,1.446-A['omuz_dus']*.6), (.036,.022,.026)), .030)          # gogus ile omuz arasinda delik kalmasin
    K = lambda P, r, h, sert=0.: F.kabart(P, r, np.asarray(h)*min(A['kemik'], 1.2), sert); m = A['omuz']; u = A['omuz_dus']
    c = [v(.016,-.050,1.459-u*.15), v(.055*m,-.059,1.462-u*.30), v(.092*m,-.050,1.466-u*.4), v(.126*m,-.026,1.473-u*.8), ac+v(-.012,-.010,-.007)]; F.ekle(Yumru((.078*m,.002,1.455-u*.5), (.046,.032,.024)), .034); F.ekle(Boru(c, np.array([(.0085,.0085),(.0075,.0075),(.007,.007),(.0075,.007),(.008,.007)])*(.3+.7*A['kemik']), n=48, kose=60), .020)          # kopru kemigi
    K([v(.074*m,-.022,1.490)], .038, -.0030); F.kabart([v(.108*m,-.064,1.448-u*.6), v(.122*m,-.064,1.415-u*.7), v(.134*m,-.062,1.375-u*.7)], [.024,.022,.018], np.array([-.0034,-.0034,-.0006])*min(A['kemik'], 1.2)*ss(A['kas'], .3, .7)*(A['gogus_yay'] == 0)); K([v(0,-.052,1.474)], .016, -.0045)
    if A['gogus_yay']: F.kabart([L.yuzey(t, a)-v(0,0,.008) for t, a in ((.16,-22),(.27,-20),(.38,-18),(.52,-16))], [.024,.030,.030,.024], [.0016,.008,.008,.0008])          # on deltoidin alt kenari kolda ikinci bir koyu kivrim birakmasin: koltuk alti tek kivrim
    if A['gogus_yay']: F.kabart([v(.112*m,-.066,1.440), v(.123*m,-.070,1.410), v(.131*m,-.070,1.378), v(.134*m,-.064,1.350)], [.022,.026,.026,.020], [-.0006,-.0024,-.0026,-.0004])          # deltoid ile gogus arasinda sig, yumusak oluk
    if A['kemik_yuz']:          # zayif govde: kopru kemigi, alti ve ustu cukur, gogus kemiginin yumusak olugu
        q, o = A['kemik_yuz'], I.on; Z = lambda P, r, h, sert=0.: F.kabart(P, r, np.array(h)*q, sert)
        Z([v(.022,-.056,1.459), v(.055*m,-.062,1.462), v(.092*m,-.053,1.467), v(.126*m,-.030,1.474)], [.013,.014,.014,.012], [.0047,.0068,.0068,.0034])
        Z([v(.026,-.074,1.432), v(.060*m,-.074,1.426), v(.096*m,-.066,1.426), v(.128*m,-.052,1.424), v(.146*m,-.046,1.404)], [.016,.026,.032,.034,.024], [-.0004,-.0025,-.0036,-.0031,-.0004])
        Z([v(.050*m,-.082,1.404), v(.090*m,-.078,1.398), v(.126*m,-.060,1.396)], [.040,.056,.040], [-.0012,-.0060,-.0018])          # cukurun alt kenari genis soner: yoksa parlak yatay bir yastik gorunur
        Z([v(.046*m,-.034,1.484), v(.080*m,-.024,1.488), v(.110*m,-.010,1.490)], [.018,.022,.018], [-.0045,-.0075,-.0037])
        Z([o(0,z) for z in (1.440,1.405,1.36,1.315,1.29)], [.0216,.0324,.0365,.0324,.0203], [-.0010,-.0031,-.0035,-.0031,-.0007])          # dar ve derin oluk gercek isikta yara izi gibi durur
    return F

def yumusak_doku(F, p, I, A):
    """yag: karin, bel yani, gogus; kadinda gogus. Yalniz butun kutleler, ayrinti yok"""
    g, b, q = A['gobek'], A['bel'], A['meme']
    if g: F.ekle(Yumru((0, -.040-g*.42, 1.055-A['sark']), (.098*b+g*.20, .060+g*.62, .105+g*.25), don(x=8)), .050+g*.3)
    if A['yan_yag']: w = A['yan_yag']; F.ekle(Yumru((.092*b, .004, 1.070), (.046*b+w, .074+w*1.5, .050+w), don(y=-6)), .060)
    if q > .6:          # kadin: damla; ustu uzun ve yumusak iner, alti belirgin doner
        y = np.cbrt(q); o = I.on(.090, 1.310); F.ekle(Boru([I.on(.112,1.405,.022), I.on(.100,1.365,.014), o+v(.002,.006,.010)], np.array([(.020,.010),(.036,.018),(.048,.030)])*y, (1, 0, 0)), .060); F.ekle(Yumru(o+v(.003, .008-.012*y, -.004), np.array([.056,.044,.050])*y, don(x=-10, z=8)), .018)
    elif q: F.ekle(Yumru(I.on(.088,1.315-A['sark'])+v(0, .012, -.004), (.064, .020+.055*q, .040+.02*q), don(z=10)), .032)          # erkekte yag: genis, yassi, asagida

def vucut_F(p, A, asama=3):
    if A['kambur']: t = np.maximum(p[:, 2]-1.12, 0)/.42; p = np.c_[p[:, 0], p[:, 1]+A['kambur']*t*t, p[:, 2]]          # sirt one egilir
    I = Iskelet(A); F = alan_govde(p, I, A, asama); K = alan_kol(p, I, A, asama); B = alan_bacak(p, I, A, asama); Y = alan_ayak(p, I, A, asama)
    B.F = smin(B.F, Y.F, .020); B.F = smin(B.F, B.F+1.8*np.abs(p[:, 0]), .045)          # bacak kendi aynasiyla da yumusak birlessin: yoksa kasik ortasinda kirik ve dugum kalir
    F.F = smin(F.F, B.F, .034); F.ekle(Yumru((0,.006,.892), (.060,.068,.047)), .040)
    if asama > 1: yumusak_doku(F, p, I, A)
    F.F = smin_k(F.F, K.F, .030+.018*ss(p[:, 2], 1.24, 1.33))          # koltuk alti: keskin kat degil yumusak cukur
    if asama > 1: omuz(F, p, I, A)
    if A['yag']: F.F -= A['yag']*ss(p[:, 2], .10, .70)*(1-ss(p[:, 2], 1.46, 1.54))
    return F.F          # boyun kesigi vucut_alani'nda, yumusatmadan SONRA: once kesilirse kenar dalgalanir

def ayarla(tip='sade', **ek): bil = set(ek)-set(B0); assert not bil, 'bilinmeyen ayar: %s' % bil; return {**B0, **TIPLER_VUCUT[tip], **ek}
def vucut_alani(tip='sade', m=2, asama=3, **ek):
    """dolu alan (yalniz x>=0 ve ayna komsusu), baslangic, aralik. m: .008/m aralik (2 taslak, 4 son)"""
    A = ayarla(tip, **ek); I = Iskelet(A); lo = (0, -.236-A['gobek']*1.1, -.016); hi = (I.kol.hi[0]+.012, .205+.04*max(A['kalca_d']*A['popo']-1, 0)+A['yag'], BOYUN_KES+.022)
    D, lo, h = izgara(lambda p: vucut_F(p, A, asama), lo, hi, m, bant=3+A['yum']*.4); x0 = int(round(-lo[0]/h)); az = bulanik(D, m//2, x0); E = bulanik(az, max(A['yum']*m*m//4-m//2, 0), x0)
    x, _, z = [lo[i]+np.arange(D.shape[i])*h for i in range(3)]; i, j = np.searchsorted(z, [.72, .92]); n = x0+int(.06/h); C = E[:n, :, i:j]; w = (ss(x[:n], .050, .012)[:, None]*(ss(z[i:j], .74, .79)*(1-ss(z[i:j], .855, .90)))[None]).astype(np.float32)[:, None]
    E[:n, :, i:j] = C*(1-w)+bulanik(C, 5*m*m, x0)*w          # kasik ortasi butunuyle duz
    w = ss(lo[2]+np.arange(D.shape[2])*h, .035, .075).astype(np.float32); return smax(E*w+az*(1-w), (lo[2]+np.arange(D.shape[2])*h-BOYUN_KES).astype(np.float32), .003), lo, h          # ayak parmaklari az yumusar

def vucut_kur(tip='sade', m=4, asama=3, ad=None, **ek):
    """govdeyi kurar, Heykel doner. Boyu A['boy'] (kafa dahil) olacak bicimde olcekler"""
    import bpy, bmesh, openvdb; from heykel import Heykel; import sahne
    A = ayarla(tip, **ek); D, lo, h = vucut_alani(tip, m, asama, **ek); x0 = int(round(-lo[0]/h)); D = D[x0:]; D = np.concatenate([D[:0:-1], D]); b = 3*h
    G = openvdb.FloatGrid(float(b)); G.copyFromArray(np.ascontiguousarray(np.clip(D, -b, b).astype(np.float32))); n = D.shape[0]//2; del D; P, Q = G.convertToQuads(isovalue=0.); P = np.asarray(P, float)*h+[-n*h, lo[1], lo[2]]
    me = bpy.data.meshes.new(ad or 'vucut'); me.from_pydata(P.tolist(), [], np.asarray(Q).tolist()); o = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(o); bm = bmesh.new(); bm.from_mesh(me)
    if bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces); bm.to_mesh(me)
    bm.free(); H = Heykel(o); H.yumusat(w=np.ones(len(H.v)), tur=2); H.v *= A['boy']/1.80; H.nor(); H.A = A; sahne.puruzsuz(o); return H

def vucut_boya(h, ten=(.62,.42,.32), bez=(.055,.065,.085)):
    """duz ten + sort (kadinda ust de). Yalniz onizleme rengi"""
    import sahne; s = h.A['boy']/1.80; p = h.v/s; x, z = np.abs(p[:, 0]), p[:, 2]; I = Iskelet(h.A); e = .0015; w = ss(z, .770-e, .770+e)*(1-ss(z+.018*(p[:, 1] < 0)*0, 1.022-e, 1.022+e))*(x < .30)
    if h.A['meme'] > .6: t = ss(z, 1.235-e, 1.235+e)*(1-ss(z+.55*np.maximum(.070-np.abs(x-.075), -.2)*0, 1.392-e, 1.392+e)); q = np.c_[x, p[:, 1:]]; t = t*np.where(x > .10, ss(I.kol.d(q)-I.govde.d(q), .004, .007), 1); w = np.maximum(w, t)          # kol, govdeden yakinsa boyanmaz: kol oyugu temiz bir egri olur
    C = np.tile(np.array(ten, float), (len(p), 1)); sahne.boya(h.o, C*(1-w[:, None])+np.array(bez)*w[:, None], .5)

def kirik(o, aci=50, yaz=True):
    """komsu iki yuzu aci dereceden sert kirilan kenarlar (boyun ve bilek kesigi haric); yerleriyle"""
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); L = [tuple(np.round(((e.verts[0].co+e.verts[1].co)/2)[:], 3)) for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > np.radians(aci)]; bm.free()
    if yaz: print('KIRIK', aci, o.name, len(L), L[:12])
    return L

def olc(D, lo, h, ad=''):
    """oranlar: kafa = .23 m. D x=0'dan baslar"""
    z = lambda q: D[:, :, int(round((q-lo[2])/h))] < 0; x = np.arange(D.shape[0])*h; y = lo[1]+np.arange(D.shape[1])*h; K = .23
    for n, q, xa in (('boyun',1.54,9),('omuz',1.43,9),('gogus',1.33,.215),('bel',1.15,.23),('kalca',.94,.3),('uyluk',.86,.3),('diz',.52,.3),('baldir',.385,.3),('bilek',.13,.3)):
        M = z(q)[x < xa]; i = np.nonzero(M.any(1))[0]; j = np.nonzero(M.any(0))[0]
        if n == 'gogus': i = i[:np.argmax(np.r_[np.diff(i) > 1, True])+1]
        print('OLCU %-7s z%.2f (tepeden %.2f kafa)  dis %.3f m = en %.2f kafa, derin %.3f m = %.2f kafa, y %.3f..%.3f, x %.3f..%.3f' % (n, q, (1.8-q)/K, x[i[-1]], 2*x[i[-1]]/K, y[j[-1]]-y[j[0]], (y[j[-1]]-y[j[0]])/K, y[j[0]], y[j[-1]], x[i[0]], x[i[-1]]))
