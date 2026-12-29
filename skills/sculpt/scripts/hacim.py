"""Hacim araclari: yuze eklenen parcayi firca darbesiyle degil, isaretli uzaklik alani olarak kurar (icerisi eksi). kulak.py bunu kullanir.

smin(a,b,k) yumusak birlesim    smax_(a,b,k) yumusak kesisim (oymak icin b=-delik)
zincir(p,K,r) egri boyunca degisen yaricapli boru    yumru(p,c,r) elipsoit
alandan_ag(f,lo,hi,dx) alani dortgen aga cevirir

EN: volume tools: builds added parts as a signed distance field (inside negative); used by kulak.py.
smin smooth union, smax_ smooth intersection, zincir tube of varying radius along a curve, yumru ellipsoid, alandan_ag field -> quad mesh
"""
import numpy as np, openvdb
from heykel import egri
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def smax_(a,b,k): return -smin(-a,-b,k)
def zincir(p,K,r,n=14,olcu=(1,1,1)):
    """egri boyunca degisen yaricapli kapsul"""
    o=np.asarray(olcu,float); K=np.asarray(K,float); Q=egri(K,n)*1.; t=np.linspace(0,1,len(Q)); R=np.interp(t,np.linspace(0,1,len(r)),r); d=np.full(len(p),9.); q=p/o; Q=Q/o
    for a,b,ra,rb in zip(Q[:-1],Q[1:],R[:-1],R[1:]):
        e=b-a; u=np.clip(((q-a)@e)/max(e@e,1e-9),0,1); d=np.minimum(d,np.linalg.norm(q-a-u[:,None]*e,axis=1)-(ra+(rb-ra)*u))
    return d
def yumru(p,c,r): r=np.asarray(r,float); q=(p-np.asarray(c,float)); k0=np.linalg.norm(q/r,axis=1); k1=np.linalg.norm(q/r**2,axis=1); return k0*(k0-1)/np.maximum(k1,1e-6)
def alandan_ag(f,lo,hi,dx):
    n=np.ceil((np.asarray(hi)-lo)/dx).astype(int)+1; g=np.stack(np.meshgrid(*[lo[i]+dx*np.arange(n[i]) for i in range(3)],indexing='ij'),-1).reshape(-1,3); d=f(g).reshape(n).astype(np.float32); G=openvdb.FloatGrid(float(dx*4)); G.copyFromArray(np.clip(d,-dx*4,dx*4)); v,q=G.convertToQuads(isovalue=0); return v*dx+lo,q
