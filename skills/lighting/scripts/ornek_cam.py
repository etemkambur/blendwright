# -*- coding: utf-8 -*-
"""Ornek: mantarli iksir sisesi; kalin cam, icinde sivi, acik ve koyu duzen. Yalniz Cycles.
    python blender_sira.py --agir --sure 300 --bekle 2400 -- --factory-startup --python-exit-code 1 -P ornek_cam.py -- <cikti> [yukseklik 700]"""
import sys, os; sys.dont_write_bytecode = True; sys.path.insert(0, os.environ['BLENDWRIGHT_SKILLS'] + '/lighting/scripts' if os.environ.get('BLENDWRIGHT_SKILLS') else os.path.dirname(os.path.abspath(__file__)))
from isikrender import *
def torna(ad, prof, m, n=128):
    """prof: (r, z) listesi; r=0 uc nokta olur. Disa bakan normaller icin bmesh ile duzeltilir."""
    import bmesh
    bm = bmesh.new(); H = []
    for r, z in prof:
        H.append([bm.verts.new((0, 0, z))] if r < 1e-6 else [bm.verts.new((r*math.cos(math.tau*i/n), r*math.sin(math.tau*i/n), z)) for i in range(n)])
    for a, b in zip(H, H[1:]):
        for i in range(n):
            j = (i+1) % n
            f = [a[i], a[j], b[j], b[i]] if len(a) > 1 and len(b) > 1 else ([a[0], b[j], b[i]] if len(a) == 1 else [a[i], a[j], b[0]])
            bm.faces.new(f)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new(ad); bm.to_mesh(me); bm.free(); me.shade_smooth(); me.materials.append(m)
    o = bpy.data.objects.new(ad, me); sc().collection.objects.link(o); return o
def yay(p, q, n, f): return [f(p + (q-p)*i/n) for i in range(n+1)]
def sise(sivi=(.62, .05, .36)):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    R, cz, kal = .066, .070, .0028
    def govde(r): # kure govde + boyun, r: kure yaricapi
        d = R - r; nb = .019 - d; a0 = math.asin(min(1, .040/r)); z1 = cz + math.sqrt(r*r - (nb+.012)**2)
        A = [(r*math.sin(a), cz - r*math.cos(a)) for a in [a0 + (math.pi - math.asin((nb+.012)/r) - a0)*i/48 for i in range(49)]]
        B = [(nb + .012*(1-math.sin(t)), z1 + .016*(1-math.cos(t))) for t in [math.pi/2*i/12 for i in range(1, 13)]]
        return A, B, nb
    A, B, nb = govde(R); zt = .218
    dis = [(0, .012), (.028, .0125), (.034, A[0][1]+.0006)] + A + B + [(nb, zt-.0135)] + [(nb + .0031 + .0031*math.cos(t), zt - .0062 + .0062*math.sin(t)) for t in [math.pi*(-.72 + 1.22*i/16) for i in range(17)]]
    A2, B2, n2 = govde(R-kal)
    ic = [(n2 + .0016*(1-math.sin(t)), zt - .0016*(1-math.cos(t))) for t in [math.pi/2*i/6 for i in range(1, 7)]] + [(n2, zt-.012)] + B2[::-1] + A2[::-1] + [(.03, .0165), (0, .0165)]
    mc = cam('cam', (.93, .98, .96), puruz=.02)
    ms = cam('sivi', sivi, 1.33, golge=(.75, .22, .5))
    gov = torna('Cam', dis + ic, mc)
    ys = .096; L = [(r+.0002, z) for r, z in A2 if z < ys]; rs = math.sqrt((R-kal)**2 - (ys-cz)**2)
    siv = torna('Sivi', [(0, .0163), (.03, .0163)] + L + [(rs+.0002, ys), (rs-.002, ys-.0012), (0, ys-.0014)], ms)
    # mantar: kaba yuzey
    mm = malzeme('mantar', (.42, .25, .12), .85); nt = mm.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); N = nt.nodes.new; t = N('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 160; t.inputs['Detail'].default_value = 5; c = N('ShaderNodeValToRGB'); c.color_ramp.elements[0].position = .38; c.color_ramp.elements[0].color = (.12, .06, .025, 1); c.color_ramp.elements[1].position = .55; c.color_ramp.elements[1].color = (.46, .29, .14, 1); tc = N('ShaderNodeTexCoord'); bu = N('ShaderNodeBump'); bu.inputs['Distance'].default_value = .0008; bu.inputs['Strength'].default_value = .6
    nt.links.new(tc.outputs['Object'], t.inputs['Vector']); nt.links.new(t.outputs[0], c.inputs[0]); nt.links.new(c.outputs[0], b.inputs['Base Color']); nt.links.new(t.outputs[0], bu.inputs['Height']); nt.links.new(bu.outputs[0], b.inputs['Normal'])
    man = torna('Mantar', [(0, .190), (n2-.0015, .190), (n2-.0002, .192), (n2-.0002, .218), (n2+.0022, .222), (n2+.003, .246), (n2+.0015, .2495), (0, .25)], mm); man.data.shade_auto_smooth(angle=.7) if hasattr(man.data, 'shade_auto_smooth') else None
    me = malzeme('pirinc', (.72, .46, .18), .22, 1.)
    zh = .176; hal = torna('Halka', [(nb+.0002, zh-.006), (nb+.0035, zh-.0055), (nb+.004, zh-.0045), (nb+.003, zh-.003), (nb+.003, zh+.003), (nb+.004, zh+.0045), (nb+.0035, zh+.0055), (nb+.0002, zh+.006), (nb+.0002, zh-.006)], me)
    return [gov, siv, man, hal]
if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]; C = os.path.abspath(a[0]); h = int(a[1]) if len(a) > 1 else 700; nes = sise(); b = dict(az=30, el=10, mm=100, boyut=(round(h * .8), h)); os.makedirs(C, exist_ok=True)
    studyo(nes, 'urun', serit=8, fonisik=.8, **b); renk('Khronos PBR Neutral', 'None'); print('AYGIT', cycles('sunum')); cam_sekme(); cek(C + '/cam_urun.png')
    studyo(nes, 'dramatik', serit=12, fonisik=1.6, **b); cycles('sunum'); cam_sekme(); cek(C + '/cam_dramatik.png')
