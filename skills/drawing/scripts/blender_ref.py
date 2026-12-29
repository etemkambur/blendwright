"""Turnaround karelerini Blender'a ölçülü referans olarak yerleştirir, kaba gövdeyle tutuyor mu sınar.
blender -b --factory-startup --python-exit-code 1 -P blender_ref.py -- <kare klasörü> <çıktı.blend> [boy metre=1.80] [tepe birimi=7.5; stilizede turnaround'un yazdığı değer]
Klasörde: on.png yan.png arka.png (ornek_turnaround.py çıktısı), isteğe bağlı kaba_govde.obj. Boş sahnede çalışır."""
import bpy, math, os, sys, numpy as np
a=sys.argv[sys.argv.index('--')+1:]; YER,CIK=a[0],a[1]; BOY=float(a[2]) if len(a)>2 else 1.80
KAFA=BOY/(float(a[3]) if len(a)>3 else 7.5); PX,PAY,N=290,100,2560          # ornek_turnaround.py ile aynı olmalı
OLC=N/PX*KAFA; ORTA=(N/2-PAY)/PX*KAFA         # karenin metre boyu, merkezinin yüksekliği (zemin z=0)
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
S=bpy.context.scene
def duzlem(ad,dosya,yer,rz):
    im=bpy.data.images.load(os.path.join(YER,dosya)); o=bpy.data.objects.new(ad,None); S.collection.objects.link(o); o.empty_display_type='IMAGE'; o.data=im; o.empty_display_size=OLC; o.empty_image_offset=(-.5,-.5)
    o.rotation_euler=(math.radians(90),0,math.radians(rz)); o.location=(yer[0],yer[1],ORTA); o.empty_image_side='FRONT'; o.show_empty_image_perspective=False; o.use_empty_image_alpha=True; o.color[3]=.6; o.hide_select=True; return o
G=[('on',(0,2.),0),('yan',(-2.,0),90),('arka',(0,-2.),180)]
for ad,y,rz in G: duzlem('REF_'+ad,ad+'.png',y,rz)
obj=os.path.join(YER,'kaba_govde.obj')
if os.path.exists(obj):
    bpy.ops.wm.obj_import(filepath=obj); P=[o for o in bpy.context.selected_objects]; k=bpy.data.collections.new('KABA_GOVDE'); S.collection.children.link(k)
    for o in P:
        o.scale=[KAFA]*3
        for c in list(o.users_collection): c.objects.unlink(o)
        k.objects.link(o)
    bpy.context.view_layer.update(); z=[(o.matrix_world@v.co).z for o in P for v in o.data.vertices]; print('kaba gövde z',round(min(z),3),round(max(z),3),'parça',len(P))
    # model sınaması: ortografik siluet, kare maskesiyle karşılaştırılır
    S.render.engine='BLENDER_WORKBENCH'; S.render.film_transparent=True; S.render.resolution_x=S.render.resolution_y=N//2; S.render.resolution_percentage=100; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'
    c=bpy.data.objects.new('KAM',bpy.data.cameras.new('KAM')); S.collection.objects.link(c); c.data.type='ORTHO'; c.data.ortho_scale=OLC; S.camera=c
    def alfa(yol): i=bpy.data.images.load(yol); w,h=i.size; q=np.empty(w*h*4,np.float32); i.pixels.foreach_get(q); bpy.data.images.remove(i); return q.reshape(h,w,4)[...,3]>.5
    for ad,_,rz in G:
        r=math.radians(rz); c.location=(5*math.sin(r),-5*math.cos(r),ORTA); c.rotation_euler=(math.radians(90),0,r); yol=os.path.join(bpy.app.tempdir,ad+'_t.png'); S.render.filepath=yol; bpy.ops.render.render(write_still=True)
        m=alfa(yol); f=alfa(os.path.join(YER,ad+'.png'))[::2,::2]; print(ad,'model/kare IoU',round(float((m&f).sum()/(m|f).sum()),4))
    bpy.data.objects.remove(c)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(CIK))
