# -*- coding: utf-8 -*-
"""Kompozitor, gecisler, donen model, sayfa. isikrender ile birlikte kullanilir.

    kompozit(parlama=.15, vinyet=.3)                  # sonraki cek() bunlarla cikar; kompozit() -> hepsini kaldirir
    dondur(nes, st, klasor, kare=48); video(klasor + '/don_*.png', 'x.mp4', fps=16)

EN: compositor (kompozit), passes, turntable (dondur, video), clay/wire views. Used together with isikrender. Full list: references/api.md."""
from isikrender import *
import glob

def _gir(n, k): return next(s for s in n.inputs if s.identifier == k)
def _mix(t, tur, a, b, f):
    n = t.nodes.new('ShaderNodeMix'); n.data_type = 'RGBA'; n.blend_type = tur
    for s, k in ((f, 'Factor_Float'), (a, 'A_Color'), (b, 'B_Color')):
        if hasattr(s, 'links'): t.links.new(s, _gir(n, k))
        else: _gir(n, k).default_value = s
    return next(s for s in n.outputs if s.identifier == 'Result_Color')
def _hazir(t, ad):
    if ad not in bpy.data.node_groups:
        y = os.path.join(bpy.utils.system_resource('DATAFILES', path='assets/nodes'), 'compositing_nodes_essentials.blend')
        with bpy.data.libraries.load(y, link=False) as (_, h): h.node_groups = [ad]
    n = t.nodes.new('CompositorNodeGroup'); n.node_tree = bpy.data.node_groups[ad]; return n
def kompozit(sis=None, parlama=0., esik=1., vinyet=0., keskin=0., gren=0., golge=None, isikli=None, yalniz_isiyan=False):
    """Sira: pus -> renk -> parlama -> vinyet -> keskinlik -> gren. sis: (baslangic m, derinlik m, azami 0-1, (r,g,b)). golge / isikli: koyu / acik tonlara (r,g,b) carpani, or. golge=(.92,1,1.12), isikli=(1.05,1,.95).
    yalniz_isiyan: parlama yalniz kendi isiyan malzemeden.
    EN: haze, colour, bloom, vignette, sharpen, grain for the next cek(); kompozit() removes all. sis: (start m, depth m, max 0-1, (r,g,b))."""
    s = sc(); [s.compositor_effects.remove(e) for e in list(s.compositor_effects)]; vl = s.view_layers[0]
    if not (sis or parlama or vinyet or keskin or gren or golge or isikli): return None
    t = bpy.data.node_groups.new('_komp', 'CompositorNodeTree'); t.interface.new_socket('Image', in_out='INPUT', socket_type='NodeSocketColor'); t.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor'); s.compositor_effects.new('_komp').node_group = t; s.render.use_compositing = True
    vl.use_pass_mist = bool(sis); vl.use_pass_emit = yalniz_isiyan; r = t.nodes.new('CompositorNodeRLayers'); r.scene = s; son = r.outputs['Image']; o = t.nodes.new('NodeGroupOutput')
    if sis:                                                        # film saydam: alfa = kenari yumusak nesne maskesi; gok (Environment gecisi) boyanmadan arkaya eklenir
        s.render.film_transparent = True; vl.use_pass_environment = True; m = s.world.mist_settings; m.start, m.depth, m.falloff = sis[0], sis[1], 'LINEAR'; k = t.nodes.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = sis[2]
        def mat(op, x, y): n = t.nodes.new('ShaderNodeMath'); n.operation = op; n.use_clamp = True; [t.links.new(v, n.inputs[i]) if hasattr(v, 'links') else setattr(n.inputs[i], 'default_value', v) for i, v in enumerate((x, y))]; return n.outputs[0]
        al = r.outputs['Alpha']; t.links.new(mat('DIVIDE', mat('SUBTRACT', r.outputs['Mist'], mat('SUBTRACT', 1., al)), mat('MAXIMUM', al, .001)), k.inputs[0])   # kenar pikselinden gogun mist = 1 payini cikar: isikli hale kalmaz
        p = _mix(t, 'MULTIPLY', (*sis[3], 1), r.outputs['Alpha'], 1.); n = _mix(t, 'MIX', son, p, k.outputs[0]); son = _mix(t, 'ADD', n, r.outputs['Environment'], 1.); q = t.nodes.new('CompositorNodeSetAlpha'); t.links.new(son, q.inputs['Image']); q.inputs['Alpha'].default_value = 1; q.inputs['Type'].default_value = 'Replace Alpha'; son = q.outputs[0]
    if golge or isikli:                                            # ASC-CDL: carpan parlakta (Slope), us koyuda (Power) etkili; Lift dogrusal isikta koyulari boyar, kullanma
        b = t.nodes.new('CompositorNodeColorBalance'); b.inputs['Type'].default_value = 'Offset/Power/Slope (ASC-CDL)'
        for ad, v in (('Power', [1 + math.log(c) / math.log(.03) for c in golge or (1, 1, 1)]), ('Slope', isikli or (1, 1, 1))): next(x for x in b.inputs if x.name == ad and x.type == 'RGBA').default_value = (*v, 1)
        t.links.new(son, b.inputs['Image']); son = b.outputs[0]
    if parlama:
        g = t.nodes.new('CompositorNodeGlare'); g.inputs['Type'].default_value = 'Bloom'; g.inputs['Quality'].default_value = 'High'; g.inputs['Threshold'].default_value = esik; g.inputs['Strength'].default_value = parlama; g.inputs['Size'].default_value = .5
        if yalniz_isiyan: t.links.new(r.outputs['Emission'], g.inputs['Image']); son = _mix(t, 'ADD', son, g.outputs['Glare'], 1.)
        else: t.links.new(son, g.inputs['Image']); son = g.outputs['Image']
    for ad, d in (('Vignette', {'Factor': vinyet}), ('Unsharp Mask', {'Radius': 2., 'Factor': keskin}), ('Film Grain', {'Factor': gren})):
        if d['Factor']: n = _hazir(t, ad); [setattr(n.inputs[k], 'default_value', v) for k, v in d.items()]; t.links.new(son, next(x for x in n.inputs if x.type == 'RGBA')); son = n.outputs[0]
    t.links.new(son, o.inputs[0]); return t

def dondur(nesneler, st, klasor, kare=48, on='don', adim=1):
    """Modeli dondurur, kamera ve isik durur. Kadraj donme silindirine gore kurulu olsun: studyo(..., silindir=True). Var olan kareyi atlar (yarida kalirsa surdur).
    EN: turntable frames: the model turns, camera and lights stay; existing frames are skipped."""
    P = st['P']; c = (P.min(0) + P.max(0)) / 2; p = bpy.data.objects.new('_pivot', None); kol().objects.link(p); p.location = (c[0], c[1], P[:, 2].min()); bpy.context.view_layer.update(); N = set(nesneler); kok = [o for o in [*nesneler, *(x for x in kol().objects if x.name.startswith('_tel_'))] if o.parent not in N]; eski = {o: (o.parent, o.matrix_world.copy()) for o in kok}; Y = []
    for o in kok: m = o.matrix_world.copy(); o.parent = p; o.matrix_parent_inverse = p.matrix_world.inverted(); o.matrix_world = m
    for i in range(0, kare, adim):
        y = os.path.join(klasor, '%s_%04d.png' % (on, i)); Y.append(y)
        if os.path.exists(y): continue
        p.rotation_euler[2] = math.tau * i / kare; cek(y)
    p.rotation_euler[2] = 0
    for o, (b, m) in eski.items(): o.parent = b; o.matrix_world = m
    return Y
def video(desen, cikti, fps=16, tekrar=2):
    """PNG dizisi -> H.264 MP4. Goruntu 'Standard': renk iki kez islenmesin.
    EN: PNG sequence to H.264 MP4."""
    K = sorted(glob.glob(desen)); s = bpy.data.scenes.new('_video'); r = s.render; im = bpy.data.images.load(K[0]); r.resolution_x, r.resolution_y = im.size; r.resolution_percentage = 100; r.fps = fps; s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; e = s.sequence_editor_create()
    for i in range(tekrar):
        q = e.strips.new_image('t%d' % i, K[0], channel=1, frame_start=1 + i * len(K)); [q.elements.append(os.path.basename(k)) for k in K[1:]]
    s.frame_start, s.frame_end = 1, len(K) * tekrar; r.image_settings.media_type = 'VIDEO'; f = r.ffmpeg; f.format = 'MPEG4'; f.codec = 'H264'; f.constant_rate_factor = 'HIGH'; f.gopsize = 12; f.audio_codec = 'NONE'; r.filepath = cikti; bpy.ops.render.render(animation=True, scene=s.name); bpy.data.scenes.remove(s); return cikti
def kil_malzeme(renk=(.42, .40, .38)): return malzeme('_kil', renk, .55)
def gorunus(nesneler, tur, kalinlik=.0012):
    """tur 'kil': dokusuz gri; 'tel': kil + dortgen tel; 'doku': aslina don. Render oncesi cagir.
    EN: 'kil' clay, 'tel' clay + wire, 'doku' back to the original materials."""
    vl = sc().view_layers[0]; [bpy.data.objects.remove(o) for o in list(kol().objects) if o.name.startswith('_tel_')]; vl.material_override = None
    if tur == 'doku': return
    S = float(np.ptp(noktalar(nesneler), axis=0).max()); kil = bpy.data.materials.get('_kil') or kil_malzeme(); tel = bpy.data.materials.get('_tel') or malzeme('_tel', (.02, .02, .025), isik=1.)
    for o in nesneler:
        for y in o.material_slots: y.link = 'OBJECT'; y.material = kil
        if tur == 'tel':
            k = o.copy(); k.data = o.data.copy(); k.name = '_tel_' + o.name; kol().objects.link(k); k.data.materials.clear(); k.data.materials.append(tel); [setattr(y, 'link', 'DATA') for y in k.material_slots]; w = k.modifiers.new('w', 'WIREFRAME'); w.thickness = kalinlik * S; w.use_even_offset = False; k.visible_shadow = False
def aslina(nesneler):
    for o in nesneler:
        for y in o.material_slots: y.link = 'DATA'
    gorunus(nesneler, 'doku')
GECIS = {'Emission': 'emit', 'Mist': 'mist', 'Normal': 'normal', 'Depth': 'z', 'Ambient Occlusion': 'ambient_occlusion', 'Diffuse Direct': 'diffuse_direct', 'Diffuse Indirect': 'diffuse_indirect', 'Diffuse Color': 'diffuse_color', 'Glossy Direct': 'glossy_direct', 'Glossy Indirect': 'glossy_indirect', 'Glossy Color': 'glossy_color', 'Environment': 'environment'}
def gecis_kaydet(klasor, adlar, exr=False):
    """Sonraki render'da secilen gecisleri ayri dosyaya yazar: klasor/<ad>0001.png (kare no eklenir). exr=True: 32 bit dogrusal. Var olan kompozit()'i siler.
    EN: writes chosen render passes as separate files on the next render."""
    s = sc(); kompozit(); t = bpy.data.node_groups.new('_gecis', 'CompositorNodeTree'); t.interface.new_socket('Image', in_out='INPUT', socket_type='NodeSocketColor'); t.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor'); s.compositor_effects.new('_gecis').node_group = t; s.render.use_compositing = True; vl = s.view_layers[0]
    for a in adlar:
        if a in GECIS: setattr(vl, 'use_pass_' + GECIS[a], True)
    r = t.nodes.new('CompositorNodeRLayers'); r.scene = s; o = t.nodes.new('NodeGroupOutput'); t.links.new(r.outputs['Image'], o.inputs[0]); n = t.nodes.new('CompositorNodeOutputFile'); n.directory = klasor; n.file_name = ''; f = n.format; f.media_type = 'IMAGE'; f.file_format = 'OPEN_EXR' if exr else 'PNG'; f.color_mode = 'RGB'; f.color_depth = '32' if exr else '8'
    for a in adlar:
        if a in r.outputs and r.outputs[a].enabled: n.file_output_items.new('RGBA', a.replace(' ', '_')); t.links.new(r.outputs[a], n.inputs[a.replace(' ', '_')])
        else: print('UYARI gecis bu motorda yok:', a)
def gorunum_kaydet(yol, gorunum='AgX', bakis='None', ev=0.):
    """Son render'i yeniden cekmeden baska gorunumle PNG yazar.
    EN: saves the last render again with another view transform."""
    v = sc().view_settings; e = (v.view_transform, v.look, v.exposure); renk(gorunum, bakis, ev); i = sc().render.image_settings; i.media_type = 'IMAGE'; i.file_format = 'PNG'; i.color_mode = 'RGB'; i.color_depth = '8'; bpy.data.images['Render Result'].save_render(yol, scene=sc()); renk(*e); return yol
