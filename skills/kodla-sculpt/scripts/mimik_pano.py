# -*- coding: utf-8 -*-
"""mimik_pano.py -- <mimik.blend> <cikis klasoru> <ad> [mod: pano|yakin|gri|yakingri|yan] [ifadem.json]   notr ve alti ifade (ya da json'daki ifadeler), onden ve 3/4"""
import sys, os, json; sys.dont_write_bytecode = True; a = sys.argv[sys.argv.index('--') + 1:]
import bpy; bpy.ops.wm.open_mainfile(filepath=a[0]); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from goz_cevresi import *
mod = a[3] if len(a) > 3 else 'pano'; kafa = next(o for o in bpy.data.objects if 'mimik_ifade' in o); IF = {'Nötr': {}, **json.loads(kafa['mimik_ifade'])}; KB = kafa.data.shape_keys.key_blocks; kafa.data.shape_keys.animation_data.action = None
# goz isigi: yalniz kornea
al, hr = (bpy.data.collections.new(x) for x in ('goz_isigi_alir', 'isik_haric'))
for o in bpy.data.objects:
    if o.name.startswith('kornea'): al.objects.link(o); hr.objects.link(o); o.visible_shadow = False
for q in hr.collection_objects: q.light_linking.link_state = 'EXCLUDE'
def kur(K):
    for k in KB:
        if not k.name.startswith(('ara_', 'duz_', 'Basis')): k.value = K.get(k.name, 0.)
    bpy.context.view_layer.update()
N = [o for o in bpy.data.objects if o.type == 'MESH']; C = (0, 0, -.12); G3 = (.275, -.70, .03); AZ = (0, -.85, -.56); TUM = IF
SEC = dict(pano=(430, 540, [('on', ON, C, .50), ('34', UCCEYREK, C, .50)], True), gri=(430, 540, [('on', ON, C, .50), ('34', UCCEYREK, C, .50)], False),
           yakin=(520, 440, [('goz', ON, G3, .19), ('goz34', UCCEYREK, G3, .19), ('agiz', ON, AZ, .24), ('agiz34', UCCEYREK, AZ, .24)], True), yakingri=(520, 440, [('goz', ON, G3, .19), ('goz34', UCCEYREK, G3, .19), ('agiz', ON, AZ, .24), ('agiz34', UCCEYREK, AZ, .24)], False),
           yan=(430, 540, [('yan', YAN, C, .50), ('alt', (.45, -.75, -.55), C, .50)], True))
for md in mod.split(','):
    W, H, D, rk = SEC[md]; g = Goruntu(a[1], W, H); ad = a[2] + ('' if md == 'pano' else '_' + md); IF = TUM if len(a) < 5 else {'Nötr': {}, **json.loads(open(a[4], encoding='utf8').read())}
    for j, (k, K) in enumerate(IF.items()): kur(K); g.cek('_%s_%d' % (ad, j), N, D, renkli=rk, kolon=len(D)); print('PANO', md, j, k, flush=True)
    json.dump(list(IF), open(os.path.join(a[1], '_%s.json' % ad), 'w', encoding='utf8'))
    for l in g.isik: bpy.data.objects.remove(l)
