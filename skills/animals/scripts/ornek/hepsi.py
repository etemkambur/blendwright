# asamalari tek Blender acilisinda sirayla calistirir. Ornek: hepsi.py -- form:.006,.009,f1 ayrinti:t1 ag pisir:2048,1 rig:poz yuru:1,kos fbx video:Yuru,5
# a:b,c -> is_a.py b c. Tur: HAYVAN_TUR=tilki | kedi | kendi dosyan
import os, sys, runpy, time; sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__))+"/"; L=sys.argv[sys.argv.index('--')+1:]; bas=sys.argv[:sys.argv.index('--')+1]; TUR=os.environ.get('HAYVAN_TUR','tilki')
for x in L:
    a,_,b=x.partition(':'); f=D+('kus.py' if a=='kus' else 'is_%s.py'%a); assert os.path.exists(f),'asama yok: '+a
    sys.argv=bas+(b.split(',') if b else []); t=time.time(); print('#### %s (%s)'%(x,TUR),flush=True)
    for m in ('tur',TUR,'boya_'+TUR): sys.modules.pop(m,None)
    runpy.run_path(f,run_name='__main__'); print('#### bitti %s %.0f sn'%(x,time.time()-t),flush=True)
