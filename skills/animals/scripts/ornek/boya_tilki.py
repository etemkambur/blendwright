# tilki boyasi: nokta rengi, H=1 olcusunde. Yer bilgisi tilki.P'den ve form.kapak alanindan gelir
from form import *; from sahne import ss, mix, boya, boru
import tilki
yan_gogus=lambda K:K[0][2]>.9 and -.16<K[0][1]<0 and K[-1][2]<.80      # yatik (kabart) yan gogus tutami: krem kalsin, dibinde turuncu iz birakmasin
def renkler(v,n,kab,P):
    KL_=tilki.KULAK
    X,Y,Z=np.abs(v[:,0]),v[:,1],v[:,2]; A=np.c_[X,Y,Z]; tir=.016*np.sin(X*95+Y*70)+.010*np.sin(Y*160-X*60)      # sinirlari tirtikli yapar: duz kesik boya gibi durmasin
    TUR,KOYU,KREM,CORAP,BUR=(.72,.175,.028),(.50,.095,.014),(.86,.76,.62),(.050,.024,.018),(.012,.010,.012)
    C=np.tile(TUR,(len(v),1)); C=mix(C,KOYU,ss(n[:,2],.35,.95)*ss(Z,.78,.95)*(Y>-.25)*.75)
    kafa=(Y<-.20)&(Z>.86)
    zl=np.interp(Y,[-.90,-.78,-.62,-.52,-.42,-.30,-.18],[1.052,1.060,1.075,1.085,1.105,1.135,1.150])+.10*ss(X,.12,.26); C=mix(C,KREM,(1-ss(Z+tir*.5,zl-.010,zl+.012))*kafa*(X<.45))                      # yanak, agiz alti, bogaz
    d=np.sqrt((X/np.interp(Z,[.80,.96],[.150,.235]))**2+((Y+.32)/np.interp(Z,[.84,.98],[.20,.34]))**2+((Z-.78)/.30)**2); C=mix(C,KREM,(1-ss(d+tir*1.5,.92,1.04))*(1-ss(Y,np.interp(Z,[.84,.98],[-.13,-.04]),np.interp(Z,[.84,.98],[-.12,.0]))))                                                                                           # gogus
    C=mix(C,KREM,ss(-n[:,2],.35,.75)*(1-ss(X+tir,.05,.11))*(Z>.45)*(1-ss(Z,.64,.72))*ss(Y,-.16,-.02)*(1-ss(Y,.40,.5))*.9)                                                                                                                # karin
    C=mix(C,CORAP,(1-ss(Z+.034*np.sin(np.arctan2(X-.135,Y-np.where(Y<.2,-.03,.50))*6),.31,.35))*(Y<.72))                                                                                                                                                    # corap
    dq,t=boru(v,egri(np.array(P['kuyruk']),160),1.,sim=False); ku=(Y>.60)&(Z>.45); aci=np.arctan2(v[:,0],Z-.8); C=mix(C,KREM,ss(t+.028*np.sin(aci*7+1),.735,.765)*ku); C=mix(C,KOYU,ss(t+.03*np.sin(aci*6),.50,.72)*(t<.75)*ku*.6)      # kuyruk ucu
    q0,q1=KL_['q0'],KL_['q1']; y=bir(q1-q0); f=bir(V3(.35,-1,0)-y*(V3(.35,-1,0)@y)); s=np.cross(f,y); u=((A-q0)@y)/np.linalg.norm(q1-q0); a=np.abs((A-q0)@s)/KL_['en']; kl=(Z>1.30)&(u>.02)&(u<1.2)&(np.abs((A-q0)@f)<.12)
    ic=kl*ss(n@f if False else (n*[1,1,1]*np.c_[np.sign(v[:,0]),np.ones(len(v)),np.ones(len(v))])@f,.15,.5)*(1-ss(a/np.interp(u,[0,.3,.65,1],[.62,.66,.44,.08]),.80,1.02))*ss(u,.12,.24); C=mix(C,CORAP,kl*ss(u+.05*np.sin(a*9),.50,.66)*(1-ic)); C=mix(C,(.74,.46,.34),ic)      # kulak: ucu koyu, ici pembe
    for K_,w_,b_,s_ in P['tutam']:                                     # ayri tutam tek renk: arkasi baska renk pisince kenarda sacak kalir
        Q=egri(np.c_[np.asarray(K_),np.broadcast_to(w_,len(K_))],24); lo,hi=Q[:,:3].min(0)-.08,Q[:,:3].max(0)+.08; i=np.flatnonzero(((A>lo)&(A<hi)).all(1)&(np.abs(A[:,2])>.40))
        if not len(i): continue
        D=np.linalg.norm(A[i][:,None]-Q[None,:,:3],axis=2); j=D.argmin(1); t_=j/23; m=D[np.arange(len(i)),j]<1.12*Q[j,3]+.004; on_=m&(t_>.45)
        if on_.sum()<8: continue
        r_=C[i[on_]]; kr=(np.abs(r_-KREM).sum(1)<.5).mean()>.35 or yan_gogus(K_); C[i]=mix(C[i],KREM if kr else np.median(r_,0),m*ss(t_,.22,.34))
    gc,R,b=P['goz']; gd=np.linalg.norm(A-gc,axis=1); w=np.zeros(len(v)); i=gd<1.7*R; w[i]=(1-ss(P['kapak'](A[i]),.07,.13)); C=mix(C,(.030,.014,.012),w*(Y<-.4))
    C=mix(C,BUR,1-ss(np.sqrt(((X)/.047)**2+((Y+.838)/.040)**2+((Z-1.070)/.036)**2),.92,1.06))
    return np.clip(C*(.90+.22*np.clip(kab/.012,0,1))[:,None],0,1)
def goz_rengi(x,y,r,yu,mx,ss,G):
    """goz dokusu: x,y piksel, r merkezden uzaklik (1 = kenar), yu yukari"""
    c=np.ones((G,G,3))*(.90,.88,.84); kehr=np.array((.80,.36,.05))
    c=mx(c,(.05,.02,.01),1-ss(r,.70,.735)); c=mx(c,kehr,1-ss(r,.62,.66)); c=mx(c,(.95,.62,.14),(1-ss(r,.35,.64))*(1-ss(yu,.35,.62))); c=mx(c,(.010,.007,.007),1-ss(np.hypot((x-G/2)/.82,y-G/2)/(G/2),.36,.385)); c=mx(c,(.25,.10,.02),(1-ss(r,.62,.68))*ss(yu,.55,.9)*.7)
    return c
