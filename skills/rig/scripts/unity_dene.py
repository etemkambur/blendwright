# -*- coding: utf-8 -*-
"""Rigli FBX'i bos bir Unity projesinde dener: Blender ile nokta nokta karsilastirir, gorsel ceker. Gercek oyun projesinde calistirma.
    python unity_dene.py <klasor: unity_kontrol.json + FBX> [normal.png] [--proje "C:/.../UnityDeneme"] [--unity "C:/.../Unity.exe"]
unity_kontrol.json tek hareketli de cok hareketli de olabilir (rig.py unity_kontrol). Sonuc klasore yazilir: unity_sonuc.txt, unity_generic.png, unity_insan.png (insan=True ise), unity.log. 15-25 sn; proje yoksa kurulumu ~2 dk."""
import argparse, glob, json, os, shutil, subprocess, sys
a = argparse.ArgumentParser(); a.add_argument('klasor'); a.add_argument('normal', nargs='?'); a.add_argument('--proje', default='blendwright_unity_deneme'); a.add_argument('--unity'); a = a.parse_args()
U = a.unity or sorted(glob.glob('C:/Program Files/Unity/Hub/Editor/6000.*/Editor/Unity.exe'))[-1]; K = os.path.abspath(a.klasor); P = os.path.abspath(a.proje); Y = os.path.dirname(os.path.abspath(__file__)); J = json.load(open(os.path.join(K, 'unity_kontrol.json'))); log = os.path.join(K, 'unity.log'); im = os.path.join(P, '.blendwright-rig-deneme')
if not os.path.isdir(os.path.join(P, 'Assets')): subprocess.run([U, '-batchmode', '-quit', '-createProject', P, '-logFile', log], timeout=580, check=True); open(im, 'w').close()
if not os.path.exists(im): sys.exit('DUR: %s bu aracin deneme projesi degil (.blendwright-rig-deneme yok). Oyun projesinde calistirma.' % P)
if os.path.exists(os.path.join(P, 'Temp', 'UnityLockfile')):
    try: os.remove(os.path.join(P, 'Temp', 'UnityLockfile'))
    except OSError: sys.exit('DUR: deneme projesi Unity\'de acik, once onu kapat.')
D = os.path.join(P, 'Assets', 'Deneme'); shutil.rmtree(D, ignore_errors=True); os.makedirs(os.path.join(D, 'Editor')); shutil.copy(os.path.join(Y, 'unity', 'YarimKemik.cs'), D); shutil.copy(os.path.join(Y, 'unity', 'Dene.cs'), os.path.join(D, 'Editor'))
shutil.copy(os.path.join(Y, 'unity', 'KapakNormal.cs'), os.path.join(D, 'Editor')); yj = os.path.splitext(J['fbx'])[0] + '.json'
for on in ('', 'insan_') if os.path.exists(os.path.join(K, yj)) else (): shutil.copy(os.path.join(K, yj), os.path.join(D, on + yj))      # FBX'ten once: iceri alirken okunur
shutil.copy(os.path.join(K, J['fbx']), D); duz = lambda L: [x for p in L for x in p]
KL = J.get('klipler') or [dict(ad='', bas=J['kare'][0], kare=J['kare'], P=J['P'])]      # eski, tek hareketli dosya
json.dump(dict(fbx=J['fbx'], ag=J['ag'], insan=bool(J.get('insan')), fps=J['fps'], durus=J.get('durus', []), klipler=[dict(ad=k['ad'], bas=k.get('bas', k['kare'][0]), ilerler=bool(k.get('ilerler')), kare=k['kare'], P=duz(k['P']), N=duz(k.get('N', []))) for k in KL], bolge=J.get('bolge', [])), open(os.path.join(P, 'dene_girdi.json'), 'w'))
if J.get('insan'): shutil.copy(os.path.join(K, J['fbx']), os.path.join(D, 'insan_' + J['fbx']))
if a.normal: shutil.copy(a.normal, os.path.join(D, 'normal.png'))
C = [f for f in ('sonuc.txt', 'unity_generic.png', 'unity_insan.png')]; [os.remove(os.path.join(P, f)) for f in C if os.path.exists(os.path.join(P, f))]
r = subprocess.run([U, '-batchmode', '-projectPath', P, '-executeMethod', 'Dene.Calis', '-logFile', log], timeout=580); T = open(log, encoding='utf-8', errors='replace').read()
if not os.path.exists(os.path.join(P, 'sonuc.txt')): sys.exit('HATA (cikis %d), %s:\n%s' % (r.returncode, log, '\n'.join(sorted({l for l in T.splitlines() if 'error CS' in l or 'Exception' in l})[:8]) or T[-800:]))
for f in C:
    if os.path.exists(os.path.join(P, f)): shutil.copy(os.path.join(P, f), os.path.join(K, f if f != 'sonuc.txt' else 'unity_sonuc.txt'))
print(open(os.path.join(K, 'unity_sonuc.txt'), encoding='utf-8').read())
