# Insan kafasi: yogun sculpt -> oyun agi -> yuz iskeleti -> agirlik -> poz sinamasi -> hareket -> FBX.
# blender -b --factory-startup --python-exit-code 1 -P ornek_yuz.py -- <kafa.blend> <seyrek onbellek.npz> <cikti klasoru> [hizli]
import bpy, sys, os, json, numpy as np; sys.dont_write_bytecode = True
RT = (__import__('os').environ.get('BLENDWRIGHT_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/retopology/scripts'; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), RT]; a_ = sys.argv[sys.argv.index('--') + 1:]; C = os.path.abspath(a_[2]); os.makedirs(C, exist_ok=True); HIZLI = 'hizli' in a_
from rig import *; from yuz import *; from kafa_ag import kafa_ag, nesne; from goruntu import Goruntu
A = kafa_ag(os.path.abspath(a_[0]), os.path.abspath(a_[1])); OL, YUK = .115, .20                # kafa birimi -> metre; 23 cm kafa, bust yere yakin
[bpy.data.objects.remove(x) for x in list(bpy.data.objects)]; [bpy.data.meshes.remove(m) for m in list(bpy.data.meshes) if not m.users]; [bpy.data.materials.remove(m) for m in list(bpy.data.materials)]; bpy.context.view_layer.update()
m_ = lambda *p: V3(*p) * OL + V3(0, 0, YUK); BV = BVHTree.FromPolygons((A['DP'] * OL + V3(0, 0, YUK)).tolist(), A['DT'].tolist())
def yuzde(x, z, ice=0.): h = BV.ray_cast(Vector(m_(x, -3, z)), Vector((0, 1, 0))); return V3(h[0]) + V3(0, ice * OL, 0)
o = nesne('Kafa', A['P'] * OL + V3(0, 0, YUK), A['F'], A['C']); g = A['goz']; k = A['agiz']; KAS = [(.0, .11), (.07, .13), (.20, .18), (.36, .195), (.50, .12), (.62, .0)]
I = dict(D=2 * g['c'][0] * OL, goz=dict(g, c=m_(g['c']), R=g['R'] * OL), agiz=dict(kose=m_(k['kose']), orta=m_(k['orta'])), cene=dict(mentese=m_(0, .02, -.20), uc=m_(0, -.78, -.90)), kas=[(x * OL, z * OL + YUK) for x, z in KAS], kas_ic=yuzde(.13, .155, .03), kas_dis=yuzde(.43, .165, .03), yanak=yuzde(.33, -.30, .04), dudak_ust=yuzde(0, -.57, .04), dudak_alt=yuzde(0, -.67, .04),
         boyun=[m_(0, .30, -1.45), m_(0, .16, -.62), m_(0, .0, .95)], bogaz=m_(0, -.40, -1.05), ense=m_(0, .75, -.55), burun_alti=m_(0, 0, -.42)[2], dudak_halka=4, bolge=A['B'], _goz_kume=set(np.r_[A['B']['goz_kure'], A['B']['goz_ak']].tolist()))
arm = yuz_iskelet(I); ad, W = yuz_agirla(o, arm, I); POZ = yuz_pozlari(arm, I); print('kapatma acisi ust %.1f alt %.1f' % I['kapat']); S, SON = yuz_sina(o, arm, POZ, I); json.dump(SON, open(os.path.join(C, 'olcum.json'), 'w'), indent=1); print('YUZ TOPLAM', 'SORUN YOK' if not S else ' | '.join(S))
kapak_normali(o, arm, POZ, I)      # kapali kapakta isik; degerini LidUp'in acisi surer (Unity'de klip ya da YarimKemik.cs)
# ---- hareket ve cikis: her poz 15 karede bir, arada durus yok; ilk ve son kare durus
SIRA = ['durus', 'agiz_acik', 'gulumseme', 'goz_kirpma', 'kizgin', 'saskin', 'bakis_yan', 'bakis_asagi', 'kirp_25', 'kirp_50', 'kirp_75', 'durus']; KARE = {1 + 15 * i: POZ[a] for i, a in enumerate(SIRA)}; animasyon(arm, 'Mimik', KARE); sc = bpy.context.scene; sc.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(C, 'yuz_rig.blend'), copy=True); fbx(os.path.join(C, 'Yuz.fbx'), arm, [o], klipler=['Mimik']); sekil_json(os.path.join(C, 'Yuz.json'), o)
unity_kontrol(os.path.join(C, 'unity_kontrol.json'), o, 'Yuz.fbx', {'Mimik': list(KARE)}, normal=kapak_noktalari(o))
# ---- gorsel: poz basina bir sayfa (onden, 3/4, goz, agiz)
arm.animation_data.action = None; sifirla(arm); G = Goruntu(C, o, px=640); sc.render.engine = 'BLENDER_WORKBENCH'; h = sc.display.shading; h.light = 'STUDIO'; h.color_type = 'VERTEX'; h.show_cavity = False; h.show_specular_highlight = False; sc.display.render_aa = '8'; G.yalniz(o)
KAD = [((0, -1, 0), m_(0, -.6, -.36), 2.0 * OL), ((.75, -1, .03), m_(.06, -.5, -.36), 2.0 * OL), ((.25, -1, 0), I['goz']['c'], .46 * OL), ((.5, -1, .05), m_(.05, -.8, -.62), .75 * OL)]
if not HIZLI:
    for p in [a for a in POZ if a != 'durus' and not a.startswith('kirp')]:
        r = []; sifirla(arm); POZ[p]()
        for kd in KAD: G.kadraj['_'] = kd; G.bak('_'); r.append(G.cek())
        G.yaz([r], 'poz_' + p)
sifirla(arm); r = []
for kd in KAD: G.kadraj['_'] = kd; G.bak('_'); r.append(G.cek())
G.yaz([r], 'poz_durus')
