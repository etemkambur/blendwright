# -*- coding: utf-8 -*-
"""Ornek betiklerin ortak yolu. Cikti klasoru: HAYVAN_CIKTI ortam degiskeni, yoksa calisilan yerde hayvan_cikti/."""
import os, sys
Q = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.environ.get('HAYVAN_CIKTI', 'hayvan_cikti')).replace(os.sep, '/')
SK = (__import__('os').environ.get('KODLA_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[3]))
for x in [SK + '/kodla-%s/scripts' % a for a in ('retopoloji', 'rig', 'sculpt')] + [os.path.dirname(Q), Q]:
    if x not in sys.path: sys.path.insert(0, x)
for x in ('ag', 'gorsel', 'cikti'): os.makedirs(B + '/' + x, exist_ok=True)
