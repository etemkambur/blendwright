# secili tur: HAYVAN_TUR ortam degiskeni (tilki, kedi ya da kendi dosyan). T = tur dosyasi, R = boya dosyasi, AD = nesne adi on eki
import os, importlib
TUR=os.environ.get('HAYVAN_TUR','tilki'); T=importlib.import_module(TUR); AD=TUR.capitalize()
def olculer():
    """formu hesaplamadan yalniz olculeri doldurur: T.P (tutam, kip, goz, kapak, kuyruk)"""
    A=T.Alan; T.Alan=type('Bos',(),dict(__init__=lambda s,*a:None,ekle=lambda s,p,k=0:p,oy=lambda s,p,k=0:p,duzle=lambda s,z=0:0)); T.kur(.1); T.Alan=A; return T.P
boya=lambda:importlib.import_module('boya_'+TUR)
