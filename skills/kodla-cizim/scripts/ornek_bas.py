"""Loomis yapısı ve bitmiş baş; önden, 3/4, yandan. python ornek_bas.py cikti.png voksel ss   (deneme .018 1, son .013 2)"""
import sys; from cizim import *; from kafa import *
if __name__=='__main__':
    ad,vox,s_=cikti('c_bas.png',.018,1); W,H=2200,1640; t=Tuval(W,H,s_,'#f6f3ec'); L=(-.55,.65,.55); ACI=((0,0),(38,3),(90,0))
    P0,D0,_=bas(vox,sakal=False,sac=False); P1,D1,_=bas(vox)
    for sat,(P,D) in enumerate(((P0,D0),(P1,D1))):
        for n,(yaw,pit) in enumerate(ACI):
            g=np.array([0,0,-9.])@don(yaw,pit); K=Kam(W,H,g+[0,.45,0],(0,.45,0),olcek=560,kay=((n-1)*715,-440 if sat==0 else 330)); B=sahne(P,K,s_); nd=isikT(B['N'],L); C=np.stack([.52+.45*nd]*3,-1)*rk('#fff1e4'); yb=yuz_boya(B,np.ones_like(C)); m=sec(B,'yuz'); C[m]*=(degerL(yb[m])/60)[:,None].clip(.6,1.05); C[sec(B,'sac')]*=.60; goz_boya(B,C,'#7a7a7a')
            if sat==0: C=C*.35+.62
            t.boya(B['var']*1.,C); hh=hatlar(B,eps=.02,enaz=16,detay=D); w=agirlik(hh,5,isik=(-.5,.8),kademe=KALIN); t.cizgiler(w,'#1b1a20' if sat else '#8d8890')
            if sat==0:   # Loomis yapısı: top, yan kesik, üçte birler, orta çizgi
                th=np.linspace(0,2*np.pi,200); r=.43; c=np.array([0,.57,.0]); Q=[]; v=K.R[2]; hal=lambda u,w,rr,o:o+rr*(np.cos(th)[:,None]*u+np.sin(th)[:,None]*w); X,Y,Z=np.eye(3)
                Q.append((hal(K.R[0],K.R[1],r,c),1.)); 
                for s in (1,-1): x=(r*r-(r*2/3)**2)**.5; Q.append((hal(Z,Y,r*2/3,c+[s*x,0,0]),.6 if s*v[0]<0.1 else 0))
                for y in (.86,.57,.29,.0): ax=(.33,.37,.31,.10)[(.86,.57,.29,.0).index(y)]; b=(.36,.43,.43,.34)[(.86,.57,.29,.0).index(y)]; a=np.linspace(-1.45,1.45,90); q=np.c_[ax*np.sin(a),np.full(90,y),-b*np.cos(a)]; Q.append((q[(np.c_[np.sin(a)/ax,0*a,-np.cos(a)/b]@v)<.15],1.))
                Q.append((np.array([[0,y,z] for y,z in ((.99,-.1),(.86,-.37),(.7,-.42),(.57,-.435),(.43,-.45),(.29,-.44),(.15,-.42),(0,-.35))]),1.))
                t.cizgiler([(egri(K.iz(q)[:,:2],adim=3),3.2*k,dict(giris=0,cikis=0)) for q,k in Q if k>.05],'#2f7fb5',.85)
    for n,x in enumerate(('Önden','3/4','Yandan')): t.yazi((W/2+(n-1)*715,16),x,30,'#555',orta=True)
    t.yazi((24,24),'yapı',26,'#2f7fb5'); t.yazi((24,790),'bitmiş',26,'#333'); t.kaydet(ad)
