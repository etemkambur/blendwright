"""Turnaround sayfası, aynı modelden dört görünüş. python ornek_turnaround.py cikti.png voksel ss [kare klasörü] [stilize]   (deneme .045 1, son .03 1; kare alırken cikti yerine - yaz)"""
import sys; from karakter import *
KIL=[('tepe',7.5),('kaş',7.5-.43),('burun altı',7.5-.71),('çene',6.5),('omuz',None),('göğüs',None),('dirsek',None),('bel / kemer',None),('kasık',None),('bilek',None),('etek ucu',None),('diz',None),('çizme üstü',None),('ayak bileği',None),('zemin',0.)]
def satirlar(i):
    d=dict(KIL); F=lambda y:float(i.F((0,(y-.06)*i.o['bas'],0))[1]); d.update({'tepe':F(1.),'kaş':F(.57),'burun altı':F(.29),'çene':F(0),'omuz':i.om[1][1],'göğüs':i.C((0,.2,0))[1],'dirsek':i.di[1][1],'bel / kemer':i.P((0,.34,0))[1],'kasık':i.P((0,-.42,0))[1],'bilek':i.bi[1][1],'etek ucu':i.uz(i.ka[1],i.dz[1],i.Rt[1],.60)[1],'diz':i.dz[1][1],'çizme üstü':i.uz(i.dz[1],i.ab[1],i.Rs[1],.28)[1],'ayak bileği':i.ab[1][1]}); return d
kolsuz=lambda P:[p for p in P if not (p.ad.endswith('_1') or p.ad.endswith('_-1'))]
kolsuzD=lambda D:[q for q in D if len(q)<4]
if __name__=='__main__':
    ad,vox,s_=cikti('d_turnaround.png',.045,1); st='stilize' in sys.argv; i=apoz(Iskelet.STILIZE if st else None); P,D=karakter(i,vox,yuz=dict(goz=1.34,burun=1.45,cene=1.12) if st else None); print('tepe birimi',round(satirlar(i)['tepe'],3)); L=(-.45,.75,.55); W,H=2860,1560; OL=176; Y0=H-90
    if len(sys.argv)>4:   # Blender/Unity referansı: aynı boyda kare, saydam zemin
        import os; from PIL import Image; os.makedirs(sys.argv[4],exist_ok=True); PX,PAY,N=290,100,2560
        for x,yaw in (('on',0),('yan',90),('yan_kolsuz',90),('arka',180),('uc_ceyrek',45)):
            Pk=kolsuz(P) if 'kolsuz' in x else P; g=np.array([0,0,-20.])@don(yaw); K=Kam(N,N,g+[0,4,0],(0,4,0),olcek=PX,kay=(0,(N-PAY)-4*PX-N/2)); K.kay=(0,(N/2-PAY)-4*PX); q=Tuval(N,N,1,'#d9d5cd'); B,C,hh=kare(Pk,kolsuzD(D) if 'kolsuz' in x else D,K,L,1); q.boya(B['var']*1.,C); w=agirlik(hh,4.6,isik=(-.5,.8),kademe=kalin(.6,**CIZGI)); q.cizgiler(w,'#1f1a20'); M=q.bos(); [q.vurus_m(M,r[0],r[1],**r[2]) for r in w]; al=np.maximum(M,B['var']); Image.fromarray(np.dstack([np.uint8(q.a*255),np.uint8(al*255)])).save(f'{sys.argv[4]}/{x}.png'); r=np.where(B['var'].any(1))[0]; print(x,r.min(),r.max(),'zemin satırı',N-PAY)
        obj_yaz(P,f'{sys.argv[4]}/kaba_govde.obj'); sys.exit()
    G2=520; t=Tuval(W,H,1,'#d9d5cd'); X=[('Önden',0,600),('Yandan',90,1290),('Yandan, kolsuz',90,1690),('Arkadan',180,2330)]; d=satirlar(i); yp=lambda y:Y0-y*OL
    for k,y in d.items(): kal=2.2 if k in('tepe','zemin') else 1.1; t.cizgiler([(np.array([[150,yp(y)],[W-30,yp(y)]]),kal,dict(giris=0,cikis=0))],'#7fa3b8',.9)
    # kafa cetveli
    t.cizgiler([(np.array([[W-52,yp(0)],[W-52,yp(d['tepe'])]]),1.6,dict(giris=0,cikis=0))]+[(np.array([[W-62,yp(k)],[W-42,yp(k)]]),1.6,dict(giris=0,cikis=0)) for k in range(int(d['tepe'])+1)],'#54707f')
    for k in range(int(d['tepe'])+1): t.yazi((W-38,yp(k)-11),str(k),16,'#54707f')
    son=-99
    for k,y in sorted(d.items(),key=lambda q:-q[1]): yy=max(yp(y)-11,son+19); son=yy; t.yazi((14,yy),k,16,'#3f5a68')
    MK={}
    for n,(x,yaw,cx) in enumerate(X):
        Pk=kolsuz(P) if 'kolsuz' in x else P; g=np.array([0,0,-20.])@don(yaw); K=Kam(W,H,g+[0,4,0],(0,4,0),olcek=OL,kay=(cx-W/2,Y0-4*OL-H/2)); K.kay=(cx-W/2,Y0-(H/2)+0-4*OL+0); Dk=kolsuzD(D) if 'kolsuz' in x else D
        a_=t; t,K=pencere(a_,K,cx-G2,60,2*G2,H-60,s_); B,C,hh=kare(Pk,Dk,K,L,s_); t.boya(B['var']*1.,C); t.cizgiler(agirlik(hh,3.0,isik=(-.5,.8),kademe=kalin(.6,**CIZGI)),'#1f1a20'); yapistir(a_,t,cx-G2,60); t=a_; t.yazi((cx,14),x,28,'#3a3a3a',orta=True); r=np.where(B['var'].any(1))[0]; MK[x]=B['var']
        print(x,'üst/alt satır',60+r.min()/s_,60+r.max()/s_)
    t.kaydet(ad)
    # sınama: satırlar aynı mı, ön ile aynalı arka tutuyor mu
    a,b=MK['Önden'],MK['Arkadan'][:,::-1]; print('ayna IoU',round((a&b).sum()/(a|b).sum(),4))
