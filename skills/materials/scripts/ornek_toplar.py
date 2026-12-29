# -*- coding: utf-8 -*-
"""Hazir malzemeler, kure uzerinde.   blender -b --factory-startup -P ornek_toplar.py -- <cikti> [render_px 360] [tur,tur...]"""
import bpy, sys, os; sys.dont_write_bytecode = True; sys.path.insert(0, os.environ['BLENDWRIGHT_SKILLS'] + '/materials/scripts' if os.environ.get('BLENDWRIGHT_SKILLS') else os.path.dirname(os.path.abspath(__file__)))
from malzeme import *; from sahne import *; import esya
a = sys.argv[sys.argv.index('--') + 1:]; [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]; S = Sahne(os.path.abspath(a[0]), int(a[1]) if len(a) > 1 else 360, 48); t = esya.top()
for k in a[2].split(',') if len(a) > 2 else TABLO: m = hazir(k, boy=.1, yog=2048); t.material_slots[0].material = m.bitir(); print(k, denetle(m) or 'tamam'); S.bak(t, (1, -1.6, .55)); S.cek(k)
