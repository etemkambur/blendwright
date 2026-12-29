# videodan kare cikarir -> gorsel/_vNNN.png. arg: video adi
import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from yol import B
import bpy; a=sys.argv[sys.argv.index('--')+1:]; V=a[0] if a else 'yuruyus.mp4'; bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; se=sc.sequence_editor_create(); st=se.strips; s=st.new_movie('v',B+'/'+V,1,1)
sc.render.resolution_x,sc.render.resolution_y=800,560; sc.render.resolution_percentage=60; sc.view_settings.view_transform='Standard'; sc.render.image_settings.file_format='PNG'
N=s.frame_duration if hasattr(s,'frame_duration') else s.frame_final_duration
for i in sorted({min(i,N) for i in (1,5,9,14,18,22,40,80,120)}): sc.frame_set(i); sc.render.filepath=B+'/gorsel/_v%03d.png'%i; bpy.ops.render.render(write_still=True)
