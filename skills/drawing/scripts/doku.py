"""Elle boyama görünümlü, iki yönde döşenen doku. Kullanım: python doku.py çıktı_klasörü [boy=1024]"""
import numpy as np, sys
from PIL import Image
hexf=lambda h:np.array([int(h[i:i+2],16) for i in (1,3,5)])/255
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mix=lambda A,B,m:A*(1-m[...,None])+B*m[...,None]
def gurultu(n,hx,rng,hy=None):                  # döşenen gürültü; hx≠hy olursa yönlü fırça izi
    hy=hy or hx; g=rng.random((hy,hx)); e=lambda h:(lambda t:(t.astype(int),ss(0,1,t%1),(t.astype(int)+1)%h))(np.arange(n)*h/n)
    ix,fx,jx=e(hx); iy,fy,jy=e(hy); fy=fy[:,None]
    return (g[np.ix_(iy,ix)]*(1-fx)+g[np.ix_(iy,jx)]*fx)*(1-fy)+(g[np.ix_(jy,ix)]*(1-fx)+g[np.ix_(jy,jx)]*fx)*fy
def tas(n=512,k=4,tohum=3,isik=(-.45,-.89)):    # isik: ekranda sol üst (y aşağı)
    r=np.random.default_rng(tohum); y,x=np.mgrid[0:n,0:n]/n
    w1=(gurultu(n,8,r)-.5)*.05; w2=(gurultu(n,8,r)-.5)*.05
    pts=np.array([((i+.5*(j%2)+r.uniform(.2,.8))/k,(j+r.uniform(.25,.75))/k) for j in range(k) for i in range(k)])
    dx=(x+w1)[...,None]-pts[:,0]; dy=(y+w2)[...,None]-pts[:,1]; dx-=np.round(dx); dy-=np.round(dy)
    d=np.maximum(abs(dx)*.75,abs(dy))*.6+np.hypot(dx,dy)*.4; s=np.argsort(d,-1)
    al=lambda A,q:np.take_along_axis(A,s[...,q:q+1],-1)[...,0]
    e=(al(d,1)-al(d,0))*k                       # kenara uzaklık, taş boyu=1
    ux,uy=al(dx,0)*k,al(dy,0)*k; fac=(ux*isik[0]+uy*isik[1])/(np.hypot(ux,uy)+1e-6)
    jit=r.uniform(-1,1,len(pts))[s[...,0]]; bn=gurultu(n,16,r); kn=gurultu(n,6,r)
    C=np.broadcast_to(hexf('#8b8791'),(n,n,3)).copy()*(1+.10*jit[...,None])      # 1 taban
    C=mix(C,hexf('#5d5a70'),.75*ss(-.05,.5,uy+(bn-.5)*.25))                      # 2 alt taraf soğuk koyu
    C=mix(C,hexf('#b7ab9f'),.6*ss(.08,.45,-uy+(bn-.5)*.3))                       # 3 üst taraf sıcak açık
    f1=gurultu(n,10,r,40); C=mix(C,C*.84,.6*ss(.62,.72,f1)); C=mix(C,C*1.10,.6*ss(.62,.72,1-f1)) # 4 yatay fırça izi
    C=mix(C,hexf('#4a4660'),.8*(1-ss(.10,.24,e))*ss(.1,.5,-fac))                 # 5 ışıksız kenar
    C=mix(C,hexf('#e0d3bd'),ss(.07,.09,e)*(1-ss(.13,.19,e))*ss(.0,.35,fac)*ss(.3,.5,kn)) # 6 kenar parlatma
    C=mix(C,hexf('#2b2838'),1-ss(.045,.085,e))                                   # 7 derz
    return np.clip(C,0,1)
def ahsap(n=512,k=4,tohum=5):                   # dikey tahta, x ve y'de döşenir
    r=np.random.default_rng(tohum); y,x=np.mgrid[0:n,0:n]/n
    xx=(x+(gurultu(n,3,r,6)-.5)*.012)%1; t=xx*k; i=np.minimum(t.astype(int),k-1); u=t-i
    kay=r.random(k)[i]; jit=r.uniform(-1,1,k)[i]; gen=gurultu(n,8,r,3)
    C=np.broadcast_to(hexf('#8a5a3c'),(n,n,3)).copy()*(1+.12*jit[...,None])       # 1 taban
    C=mix(C,hexf('#5a3431'),.7*ss(.45,1,u+(gen-.5)*.3))                           # 2 sağ yan koyu
    C=mix(C,hexf('#b9824f'),.55*(1-ss(.08,.45,u+(gen-.5)*.3)))                    # 3 sol yan açık
    dl=gurultu(n,k*14,r,3)+.25*gurultu(n,k*5,r,4)                                 # 4 damar: boyuna uzun
    dm=ss(.80,.92,dl); C=mix(C,hexf('#4a2a2a'),.75*dm); C=mix(C,hexf('#d29a63'),.45*np.roll(dm,3,1)*(1-dm))
    v=(y+kay)%1; ek=np.minimum(v,1-v)*k                                           # tahta ucu, tahta başına bir ek
    e=np.minimum(np.minimum(u,1-u),ek*1.0)+(gurultu(n,20,r)-.5)*.03
    sol=np.where(ek<np.minimum(u,1-u),v<.5,u<.5)                                  # ışık: sol kenar ve üst uç
    C=mix(C,hexf('#e8b87c'),ss(.045,.06,e)*(1-ss(.085,.12,e))*sol*ss(.25,.5,gurultu(n,8,r,14)))  # 5 kenar parlatma
    return np.clip(mix(C,hexf('#2a1a22'),1-ss(.028,.05,e)),0,1)                   # 6 aralık
def bicak(w=512,h=220):                         # metal kenar kesiti
    x=np.linspace(0,1,w); y=np.linspace(0,1,h)[:,None]
    xs=[0,.045,.05,.075,.09,.13,.16,.40,.44,.47,.49,.50,.52,.545,.57,.78,.80,.86,1]
    cs='#b0b0b0 #b0b0b0 #3a4349 #3a4349 #8e97a7 #a9aeb2 #697586 #5d6c7d #6f7c8d #b0b0b2 #aaaeb1 #3d454c #7e8a9b #808ba5 #78819a #6a7387 #2c373e #3b464a #1c2326'.split()
    P=np.stack([np.interp(x,xs,[hexf(c)[k] for c in cs]) for k in range(3)],-1); return np.repeat(P[None],h,0)
def carp(C,m,renk='#8387f0'): return C*(1-m[...,None]*(1-hexf(renk)))
def sis(C,a,renk='#b6c6de'): return C*(1-a)+hexf(renk)*a
# kullanım: Image.fromarray((tas(1024)*255).astype('uint8')).save('tas.png')
if __name__=='__main__':
    import os; y=sys.argv[1] if len(sys.argv)>1 else '.'; os.makedirs(y,exist_ok=True); n=int(sys.argv[2]) if len(sys.argv)>2 else 1024; kay=lambda a,ad:Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).resize((n,n) if a.shape[0]==a.shape[1] else (a.shape[1],a.shape[0]),Image.LANCZOS).save(f'{y}/{ad}.png')
    kay(tas(n*2),'tas'); kay(ahsap(n*2),'ahsap')
