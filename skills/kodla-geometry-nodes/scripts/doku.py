# -*- coding: utf-8 -*-
"""G10 dokuya pisirme: vat_yaz / vat_sina (yumusak VAT: 16 bit PNG + JSON + UV2 'VAT') ve flipbook (saydam kareler -> atlas)."""
import bpy, json, math, os, struct, zlib, numpy as np
U = lambda k: k @ np.array([[-1, 0, 0], [0, 0, -1], [0, 1, 0]])                              # Blender (x,y,z) -> Unity (-x,z,-y)
def png16(yol, a):                                                                         # (H,W,3) uint16, satir 0 = ust; renk yonetimi yok
    H, W, _ = a.shape; s = b''.join(b'\0' + r.astype('>u2').tobytes() for r in a); p = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d)); open(yol, 'wb').write(b'\x89PNG\r\n\x1a\n' + p(b'IHDR', struct.pack('>IIBBBBB', W, H, 16, 2, 0, 0, 0)) + p(b'IDAT', zlib.compress(s, 6)) + p(b'IEND', b''))
def ornekle(ob, kareler):
    X = []; N = []
    for f in kareler:
        bpy.context.scene.frame_set(f); e = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = e.to_mesh(); n = len(me.vertices); c = np.empty(n * 3); me.vertices.foreach_get('co', c); q = np.empty(n * 3); me.vertex_normals.foreach_get('vector', q); X.append(c.reshape(-1, 3)); N.append(q.reshape(-1, 3)); e.to_mesh_clear()
    if len({len(x) for x in X}) != 1: raise RuntimeError('kose sayisi degisiyor: VAT olmaz; flipbook ya da sabit sayili kurulum')
    return np.array(X), np.array(N)
def vat_yaz(ob, kareler, yol, maks=1024, ad=None):
    """Doku: ust yari konum farki (min/aralik), alt yari normal. Satir(ustten) = kare*satir + kose//en. Donen: dinlenme agi nesnesi (UV2 'VAT')."""
    kareler = list(kareler); X, Nn = ornekle(ob, kareler); F, N, _ = X.shape; Y = U(X - X[0]); Nn = U(Nn); lo = Y.min((0, 1)); ar = np.where(np.ptp(Y, axis=(0, 1)) > 1e-9, np.ptp(Y, axis=(0, 1)), 1); W = min(maks, 2 ** math.ceil(math.log2(math.sqrt(N * F * 2)))); sat = math.ceil(N / W); H = 2 ** math.ceil(math.log2(2 * F * sat))
    if H > 4096: raise RuntimeError(f'doku {W}x{H}: kose ({N}) ya da kare ({F}) azalt')
    T = np.zeros((H, W, 3)); v = np.arange(N)
    for f in range(F): T[f * sat + v // W, v % W] = (Y[f] - lo) / ar; T[H // 2 + f * sat + v // W, v % W] = Nn[f] * .5 + .5
    png16(yol + '_vat.png', np.rint(T * 65535).astype('u2')); B = U(X.reshape(-1, 3)); sc = bpy.context.scene; json.dump(dict(min=lo.tolist(), aralik=ar.tolist(), kare=F, satir=sat, en=W, boy=H, fps=sc.render.fps, kose=N, sinirMin=B.min(0).tolist(), sinirMax=B.max(0).tolist()), open(yol + '_vat.json', 'w'), indent=1)
    sc.frame_set(kareler[0]); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); M = [m for m in dict.fromkeys(me.materials) if m]; me.materials.clear(); [me.materials.append(m) for m in M]
    if len(M) == 1: me.polygons.foreach_set('material_index', [0] * len(me.polygons))
    if not me.uv_layers: me.uv_layers.new(name='UVMap')
    uv = me.uv_layers.new(name='VAT'); vi = np.empty(len(me.loops), 'i4'); me.loops.foreach_get('vertex_index', vi); uv.data.foreach_set('uv', np.stack([(vi % W + .5) / W, 1 - (vi // W + .5) / H], 1).astype('f4').ravel()); o = bpy.data.objects.new(ad or ob.name + '_VAT', me); o.data.name = o.name; sc.collection.objects.link(o); return o, X, Nn
def vat_sina(o, yol, X, Nn):
    """Unity shader mantigini numpy'da taklit eder: PNG + JSON + UV2 -> konum/normal. (en buyuk konum hatasi mm, normal derece)"""
    J = json.load(open(yol + '_vat.json')); im = bpy.data.images.load(yol + '_vat.png', check_existing=False); im.colorspace_settings.name = 'Non-Color'; W, H = im.size; A = np.empty(W * H * im.channels, 'f'); im.pixels.foreach_get(A); A = A.reshape(H, W, -1)[..., :3]; me = o.data; u = np.empty(len(me.loops) * 2, 'f'); me.uv_layers['VAT'].uv.foreach_get('vector', u); p = np.floor(u.reshape(-1, 2) * (W, H)).astype(int); vi = np.empty(len(me.loops), 'i4'); me.loops.foreach_get('vertex_index', vi); P0 = U(X[0])[vi]; e = 0; a = 0
    for f in range(J['kare']):
        y = p[:, 1] - f * J['satir']; d = A[y, p[:, 0]] * J['aralik'] + J['min']; n = A[y - H // 2, p[:, 0]] * 2 - 1; n /= np.linalg.norm(n, axis=1, keepdims=True); e = max(e, np.abs(P0 + d - U(X[f])[vi]).max()); a = max(a, np.degrees(np.arccos(np.clip((n * Nn[f][vi]).sum(1), -1, 1))).max())
    bpy.data.images.remove(im); return round(float(e) * 1000, 4), round(float(a), 3), (W, H)
def flipbook(kareler, sutun, satir, yol, boy=128):
    """Sahnedeki kamerayla saydam render -> atlas (sol ustten saga). Kenar payi ve bos son kare denetlenir. Alfa DUZ yazilir, saydam piksele komsu renk yayilir (koyu hale olmasin)."""
    sc = bpy.context.scene; r = sc.render; r.resolution_x = r.resolution_y = boy; r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; sc.view_settings.view_transform = 'Standard'; K = []; gec = yol + '_gecici.png'; s = []
    for f in list(kareler)[:sutun * satir]:
        sc.frame_set(f); r.filepath = os.path.abspath(gec); bpy.ops.render.render(write_still=True); im = bpy.data.images.load(gec, check_existing=False); a = np.empty(boy * boy * 4, 'f'); im.pixels.foreach_get(a); bpy.data.images.remove(im); K.append(a.reshape(boy, boy, 4)[::-1].copy())
    os.remove(gec)
    for i, k in enumerate(K):
        A = k[..., 3]; kn = max(A[:3].max(), A[-3:].max(), A[:, :3].max(), A[:, -3:].max()); s += [f'kare {i}: kenara degiyor'] if kn > .02 else []; dolu = A > .02
        for _ in range(8):                                                                    # renk yay
            P = np.pad(k[..., :3] * dolu[..., None], ((1, 1), (1, 1), (0, 0))); D = np.pad(dolu, 1).astype('f'); t = sum(np.roll(P, q, (0, 1)) for q in ((0, 1), (0, -1), (1, 0), (-1, 0)))[1:-1, 1:-1]; n = sum(np.roll(D, q, (0, 1)) for q in ((0, 1), (0, -1), (1, 0), (-1, 0)))[1:-1, 1:-1]; y = ~dolu & (n > 0); k[y, :3] = t[y] / n[y][:, None]; dolu |= y
    if K[-1][..., 3].max() > .5: s.append('son kare bos degil')
    T = np.zeros((satir * boy, sutun * boy, 4), 'f')
    for i, k in enumerate(K): q, c = divmod(i, sutun); T[q * boy:(q + 1) * boy, c * boy:(c + 1) * boy] = k
    im = bpy.data.images.new('atlas', sutun * boy, satir * boy, alpha=True); im.pixels.foreach_set(T[::-1].ravel()); im.filepath_raw = yol; im.file_format = 'PNG'; im.save(); bpy.data.images.remove(im); return s or ['SORUN YOK']
