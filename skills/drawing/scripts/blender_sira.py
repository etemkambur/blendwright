# -*- coding: utf-8 -*-
"""Runs Blender in the background, a few at a time / Blender'i arka planda, sirayla calistirir.
    python blender_sira.py [--agir] [--sure 240] [--bekle 420] -- --factory-startup --python-exit-code 1 -P job.py -- arg...
--sure: time limit in seconds, --bekle: longest wait for a free slot, --agir: heavy job (Cycles render), one at a time.
'-b' and '-t' are added by themselves. If this script dies, its Blender dies too. An open Blender window is never touched.
Blender is looked up in this order: BLENDER_EXE variable, PATH, usual install folders.
Windows: at most 3 at once (heavy 1), waits for free memory. macOS/Linux: no queue, runs directly.
In your own job.py use os.path.abspath() for every file: Blender may save a relative path to the drive root. / Kendi betiginde her yolu os.path.abspath() ile ver.
BLENDWRIGHT_SKILLS (folder that holds the blendwright skills) is passed on, so a copied example still finds its libraries."""
import glob, os, pathlib, shutil, subprocess, sys, time
YER, AG, IP, ESIK = 3, 1, 4, (1.2, 3.0, 5.0)
os.environ.setdefault('BLENDWRIGHT_SKILLS', str(pathlib.Path(__file__).resolve().parents[2]))


def blender():
    e = os.environ.get('BLENDER_EXE')
    if e:
        if os.path.isfile(e): return e
        sys.exit('BLENDER_EXE: file not found / dosya yok: ' + e)
    e = shutil.which('blender')
    if e: return e
    L = []
    for k in ('ProgramFiles', 'ProgramFiles(x86)'):
        if os.environ.get(k):
            L += sorted(glob.glob(os.path.join(os.environ[k], 'Blender Foundation', 'Blender*', 'blender.exe')), reverse=True)
            L.append(os.path.join(os.environ[k], 'Steam', 'steamapps', 'common', 'Blender', 'blender.exe'))
    if os.name == 'nt': L += [d + ':/SteamLibrary/steamapps/common/Blender/blender.exe' for d in 'CDEFGH']
    L += ['/Applications/Blender.app/Contents/MacOS/Blender', '/snap/bin/blender']
    for e in L:
        if os.path.isfile(e): return e
    sys.exit('Blender not found, set BLENDER_EXE to its path / Blender bulunamadi, BLENDER_EXE ile yolunu ver')


a = sys.argv[1:]
if '--' not in a: sys.exit(__doc__)
i = a.index('--'); b, c = a[:i], a[i + 1:]; al = lambda k, v: float(b[b.index(k) + 1]) if k in b else v; sure, bekle, agir = al('--sure', 240), al('--bekle', 420), '--agir' in b
SATIR = 'import sys; [x.reconfigure(line_buffering=True) for x in (sys.stdout, sys.stderr) if hasattr(x, "reconfigure")]'      # print satirlari aninda gorunsun
KOMUT = [sys.executable] + c if os.environ.get('SIRA_DENEME') else [blender(), '-b', '-t', str(IP), '--python-expr', SATIR] + c
if os.name != 'nt':
    try: sys.exit(subprocess.run(KOMUT, timeout=sure).returncode)
    except subprocess.TimeoutExpired: sys.exit('SIRA: stopped after %.0f s, raise --sure / sure asildi, durduruldu' % sure)
import ctypes, ctypes.wintypes as w, msvcrt
D = os.environ.get('SIRA_DENEME') or os.path.join(os.environ['LOCALAPPDATA'], 'Temp', 'blender_sira'); os.makedirs(D, exist_ok=True); K = ctypes.WinDLL('kernel32', use_last_error=True)
class Bellek(ctypes.Structure): _fields_ = [('n', w.DWORD), ('yuk', w.DWORD)] + [(x, ctypes.c_ulonglong) for x in 'tbcdefg']
def bos(): m = Bellek(n=ctypes.sizeof(Bellek)); K.GlobalMemoryStatusEx(ctypes.byref(m)); return m.b / 2 ** 30
def tut(ad, n):                                             # dosya kilidi: surec olunce isletim sistemi birakir
    for j in range(n):
        f = open(os.path.join(D, '%s%d' % (ad, j)), 'a+b'); f.seek(0)
        try: msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1); return f
        except OSError: f.close()
def sirala(ad, n, bitis):                                   # agir isler de ilk gelen once girer
    b = '%sbilet%020d_%d' % (ad, time.time_ns(), os.getpid()); bl = kilitle(os.path.join(D, b))
    while True:
        f = None if onumde(b, ad + 'bilet') else tut(ad, n)
        if f:
            bl.close()
            try: os.remove(os.path.join(D, b))
            except OSError: pass
            return f
        if time.time() > bitis: sys.exit('SIRA: %.0f sn icinde yer acilmadi, sonra yeniden dene / QUEUE: no free slot in time, try again later' % bekle)
        time.sleep(1)
def kilitle(yol):
    f = open(yol, 'a+b'); f.seek(0)
    try: msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1); return f
    except OSError: f.close()
def onumde(ben, on='bilet'):                                            # benden once gelen, hala yasayan bekleyen var mi
    for x in sorted(x for x in os.listdir(D) if x.startswith(on) and x < ben):
        try: f = kilitle(os.path.join(D, x))
        except OSError: continue
        if f is None: return True
        f.close()                                           # sahibi olmus
        try: os.remove(os.path.join(D, x))
        except OSError: pass
    return False
def digeri(ben):                                            # baska yerde calisan Blender sayisi, sonuncunun yasi (sn)
    n, yas = 0, 1e9
    for j in range(YER):
        yol = os.path.join(D, 'yer%d' % j)
        if os.path.normcase(yol) == os.path.normcase(ben.name): continue
        f = kilitle(yol)
        if f is None: n += 1; yas = min(yas, time.time() - os.path.getmtime(yol))
        else: f.close()
    return n, yas
t0 = time.time(); L = [sirala('agir', AG, t0 + bekle)] if agir else []
ad = 'bilet%020d_%d' % (int(t0 * 1e9), os.getpid()); bilet = kilitle(os.path.join(D, ad)); y = None
while True:
    if not onumde(ad):
        y = tut('yer', YER)
        if y:
            n, yas = digeri(y)
            if bos() >= ESIK[n] and (n < 2 or yas > 30): os.utime(y.name); break
        if y: y.close(); y = None
    if time.time() > t0 + bekle: sys.exit('SIRA: %.0f sn icinde yer ya da bellek acilmadi (bos %.1f GB), sonra yeniden dene / QUEUE: no slot or memory in time, try again later' % (bekle, bos()))
    time.sleep(1)
L.append(y); bilet.close()
try: os.remove(os.path.join(D, ad))
except OSError: pass
if time.time() - t0 > 2: print('sirada %.0f sn beklendi / waited %.0f s in the queue' % ((time.time() - t0,) * 2), flush=True)
class Temel(ctypes.Structure): _fields_ = [('a', w.LARGE_INTEGER), ('b', w.LARGE_INTEGER), ('bayrak', w.DWORD), ('c', ctypes.c_size_t), ('d', ctypes.c_size_t), ('e', w.DWORD), ('f', ctypes.c_size_t), ('g', w.DWORD), ('h', w.DWORD)]
class Genis(ctypes.Structure): _fields_ = [('t', Temel), ('io', ctypes.c_ulonglong * 6), ('m', ctypes.c_size_t * 4)]
K.CreateJobObjectW.restype = w.HANDLE; K.SetInformationJobObject.argtypes = [w.HANDLE, ctypes.c_int, ctypes.c_void_p, w.DWORD]; K.AssignProcessToJobObject.argtypes = [w.HANDLE, w.HANDLE]
job = K.CreateJobObjectW(None, None); g = Genis(); g.t.bayrak = 0x2000; assert K.SetInformationJobObject(job, 9, ctypes.byref(g), ctypes.sizeof(g))      # kapaninca oldur
p = subprocess.Popen(KOMUT, creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS); assert K.AssignProcessToJobObject(job, int(p._handle)), ctypes.get_last_error()
try: sys.exit(p.wait(sure))
except subprocess.TimeoutExpired: p.kill(); sys.exit('SIRA: %.0f sn asildi, durduruldu. Isi bol ya da --sure ver / QUEUE: time limit reached, stopped; split the job or raise --sure' % sure)
