#!/usr/bin/env python3
"""Programmsymbol von Steinreich: Turm aus Bachkieseln und zwei Spielsteine.

Erzeugt Steinreich/sricon.goh (64x40, 48x30, 32x20, 15x15 - 4 Bit mit
Maske), icon/steinr-64x40.pcx zum Nachbearbeiten im Icon-Editor und
icon/vorschau.png.   Aufruf: python3 tools/make_icon.py
Copyright 2026 Johannes Moeller, Syhra - Apache License 2.0"""
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np
EGA = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),(170,170,170),
       (85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),(255,85,255),(255,255,85),(255,255,255)]
S = 8
def small(p,w,h):
    """auf Zielgroesse: haeufigste Farbe je Punkt, 255 = durchsichtig"""
    a = np.array(p).reshape(h,S,w,S).transpose(0,2,1,3).reshape(h,w,S*S); out = np.zeros((h,w),int)
    for y in range(h):
        for x in range(w): v,c = np.unique(a[y,x],return_counts=True); out[y,x] = v[np.argmax(c)]
    return np.where(out == 255,-1,out)
def tile(p,cx,cy,w,h,ang,col,text):
    """Spielstein mit Zahl, gedreht"""
    a,b = np.cos(np.radians(ang)),np.sin(np.radians(ang)); d = ImageDraw.Draw(p)
    def q(pts): return [((cx+x*a-y*b)*S,(cy+x*b+y*a)*S) for x,y in pts]
    def r(g): return q([(-w/2-g,-h/2-g),(w/2+g,-h/2-g),(w/2+g,h/2+g),(-w/2-g,h/2+g)])
    d.polygon(r(1),fill=0); d.polygon(r(0),fill=6); d.polygon(q([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2-1.2),(-w/2,h/2-1.2)]),fill=15)
    for pts in text: d.polygon(q([(x*w,y*h) for x,y in pts]),fill=col)
SEVEN = [[(-.32,-.32),(.32,-.32),(.32,-.16),(-.32,-.16)],[(.08,-.18),(.32,-.18),(.04,.28),(-.20,.28)]]
ONE = [[(-.06,-.32),(.16,-.32),(.16,.28),(-.06,.28)],[(-.30,-.12),(-.06,-.32),(-.06,-.10)]]
def stone(d,cx,y,w,h,c,dark):
    """Turmstein: Mitte, Unterkante"""
    d.ellipse([(cx-w/2-.9)*S,(y-h-.9)*S,(cx+w/2+.9)*S,(y+.9)*S],fill=0); d.ellipse([(cx-w/2)*S,(y-h)*S,(cx+w/2)*S,y*S],fill=dark)
    d.ellipse([(cx-w/2)*S,(y-h)*S,(cx+w/2-w*.06)*S,(y-h*.25)*S],fill=c); d.ellipse([(cx-w*.28)*S,(y-h*.88)*S,(cx-w*.02)*S,(y-h*.66)*S],fill=15)
def icon(w,h):
    p = Image.new('L',(w*S,h*S),255); d = ImageDraw.Draw(p); f = h/40
    if w == 15:
        for q in ((7.5,14,12.5,4.6,7,8),(7.3,10,9.5,4,14,6),(7.6,6.6,6.5,3.6,7,8)): stone(d,*q)
        return small(p,w,h)
    d.ellipse([1*f*S,33*f*S,63*f*S,39.6*f*S],fill=2)
    for cx,y,a,b,c,e in ((18,37.5,31,9.5,7,8),(18.6,29,25,8.5,12,4),(17.4,21.5,19.5,7.5,11,3),(18.4,15,14,6.6,14,6),(17.8,9.4,8.6,5.2,13,5)): stone(d,cx*f,y*f,a*f,b*f,c,e)
    tile(p,42.5*f,23*f,14.5*f,21*f,-11,4,SEVEN); tile(p,54*f,25*f,14.5*f,21*f,9,1,ONE)
    return small(p,w,h)
def raw(p):
    """unkomprimiertes 4-Bit-Bitmap mit Maske, je Zeile Maske und Punkte"""
    out = []; h,w = p.shape
    for r in p:
        out += [int(''.join('1' if v >= 0 else '0' for v in r[x:x+8]).ljust(8,'0'),2) for x in range(0,w,8)]
        v = [max(int(q),0) for q in r]+[0]*(w&1); out += [v[i]<<4|v[i+1] for i in range(0,len(v),2)]
    return out
root = Path(__file__).resolve().parent.parent
out = ['/* Erzeugt von tools/make_icon.py - Steinreich-Symbol */\n\n']; pics = []
for name,size,style,w,h in (('SRLargeIconMoniker','large','icon',64,40),('SRSmallIconMoniker','standard','icon',48,30),
                            ('SRTinyIconMoniker','tiny','icon',32,20),('SRMiniIconMoniker','tiny','tool',15,15)):
    p = icon(w,h); pics.append(p); d = raw(p)
    out.append('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n    color = color4;\n'
               '    cachedSize = %d, %d;\n    gstring {\n\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
               '%s,\n\tGSEndString()\n    }\n}\n\n'%(name,size,style,w,h,len(d)+6,w,h,
               ',\n'.join('\t\t'+', '.join('0x%02x'%v for v in d[i:i+16]) for i in range(0,len(d),16))))
(root/'Steinreich/sricon.goh').write_text(''.join(out),newline='\n')
im = Image.fromarray(np.where(pics[0] < 0,15,pics[0]).astype(np.uint8),'P'); im.putpalette(sum(map(list,EGA),[])+[0]*720)
im.save(root/'icon/steinr-64x40.pcx')
sheet = Image.new('RGB',(840,176),(170,170,170)); x = 8
for p in pics:
    a = np.array(EGA,np.uint8)[np.maximum(p,0)]; a[p < 0] = 170
    i = Image.fromarray(a).resize((p.shape[1]*4,p.shape[0]*4),0); sheet.paste(i,(x,8)); x += i.width+20
sheet.crop((0,0,x,176)).save(root/'icon/vorschau.png')
