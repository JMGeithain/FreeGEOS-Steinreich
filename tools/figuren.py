"""Malt Steine, Beutel, Ziffern, Tiere, Turmsteine und Libelle fuer Steinreich.
Alles in einfachen Einheiten; cv(w, h, sz) stellt den Massstab ein.
Copyright 2026 Johannes Moeller, Syhra - Apache License 2.0"""
import numpy as np, cairocffi as cairo, math
SS = 4; pi = math.pi

class cv:
    """Zeichenflaeche w x h einfache Einheiten, Massstab sz/2"""
    def __init__(s,w,h,sz):
        s.w,s.h = int(w*sz/2),int(h*sz/2); s.S = cairo.ImageSurface(cairo.FORMAT_ARGB32,s.w*SS,s.h*SS)
        s.k = cairo.Context(s.S); s.k.scale(s.w*SS/w,s.h*SS/h)
    def out(s):
        """RGBA, verkleinert; RGB nicht mit Alpha malgenommen"""
        a = np.frombuffer(s.S.get_data(),np.uint8).reshape(s.h*SS,s.w*SS,4).astype(float)
        a = a.reshape(s.h,SS,s.w,SS,4).mean((1,3)); al = a[...,3:]
        return np.concatenate([np.clip(a[...,2::-1]*255/np.maximum(al,1),0,255),al],-1)
def hx(c): return tuple(int(c[i:i+2],16)/255 for i in (0,2,4))
def ell(k,x,y,rx,ry,c,rot=0,al=1):
    k.save(); k.translate(x,y); k.rotate(rot); k.scale(rx,ry); k.arc(0,0,1,0,2*pi); k.restore()
    if c: k.set_source_rgba(*(hx(c) if isinstance(c,str) else c),al); k.fill()
def poly(k,pts,c,al=1):
    k.move_to(*pts[0]); [k.line_to(*p) for p in pts[1:]]; k.close_path(); k.set_source_rgba(*hx(c),al); k.fill()
def rr(k,x,y,w,h,r):
    k.new_sub_path(); k.arc(x+w-r,y+r,r,-pi/2,0); k.arc(x+w-r,y+h-r,r,0,pi/2); k.arc(x+r,y+h-r,r,pi/2,pi); k.arc(x+r,y+r,r,pi,1.5*pi); k.close_path()
def grad(k,x0,y0,x1,y1,*cs):
    g = cairo.LinearGradient(x0,y0,x1,y1)
    for i,c in enumerate(cs): g.add_color_stop_rgb(i/(len(cs)-1),*hx(c))
    k.set_source(g)
def rad(k,x,y,r,*cs):
    g = cairo.RadialGradient(x,y,0,x,y,r)
    for i,c in enumerate(cs): g.add_color_stop_rgb(i/(len(cs)-1),*hx(c))
    k.set_source(g)

def line(k,pts,c,w,cap=1):
    k.move_to(*pts[0]); [k.line_to(*p) for p in pts[1:]]; k.set_source_rgb(*hx(c)); k.set_line_width(w); k.set_line_cap(cap); k.set_line_join(1); k.stroke()
def curve(k,x0,y0,*q):
    k.move_to(x0,y0); [k.curve_to(*q[i:i+6]) for i in range(0,len(q),6)]

# ------------------------------------------------------------- Steine
# Farben: 0 Tropfen blau, 1 Beere rot, 2 Ahornblatt orange, 3 Klee gruen
SUIT = [('1550b8','4f93ee'),('b8142e','f0566a'),('b85a00','ffae2a'),('0f6b2c','4fb84c')]
def emblem(k,s,x,y,r):
    """kleines Zeichen der Farbe s, damit man sie nicht nur an der Farbe erkennt"""
    k.save(); k.translate(x,y); k.scale(r,r); a,b = SUIT[s]
    if s == 0:
        curve(k,0,-1.05,.25,-.5,.75,-.05,.75,.38,.75,.85,.4,1.05,0,1.05,-.4,1.05,-.75,.85,-.75,.38,-.75,-.05,-.25,-.5,0,-1.05); grad(k,-.6,-.6,.6,1,b,a); k.fill(); ell(k,-.28,.42,.17,.30,'ffffff',.3,.85)
    elif s == 1:
        for o in (-1,1): rad(k,o*.46-.15,.3,.75,'ff9aa4',b,a); k.arc(o*.46,.42,.52,0,7); k.fill(); ell(k,o*.46-.16,.24,.13,.13,'ffffff',al=.9)
        line(k,[(-.42,0),(.05,-.85)],'0f6b2c',.17); line(k,[(.45,0),(.05,-.85)],'0f6b2c',.17); ell(k,.42,-.78,.42,.2,'2f9a40',-.25)
    elif s == 2:
        P = [(0,-1.05),(.24,-.5),(.62,-.66),(.56,-.2),(1.02,-.12),(.62,.26),(.7,.6),(.16,.5),(0,.62)]; poly(k,P+[(-x,y) for x,y in P[::-1]],b)
        poly(k,P+[(0,-1.05)],'e8860c'); line(k,[(0,-.6),(0,1.05)],a,.15)
    else:
        line(k,[(0,.1),(.12,.65),(.35,1.05)],a,.18)
        for i in range(3):
            k.save(); k.rotate(i*2*pi/3-pi/2); curve(k,0,0,.2,-.62,.75,-.62,.78,-.25,.98,-.3,.98,.3,.78,.25,.75,.62,.2,.62,0,0); rad(k,.4,0,.7,'8fd878',b,a); k.fill(); k.restore()
    k.restore()
BW,BH,SW,SH = 22,30,14,19           # Stein gross; klein (bei den Mitspielern)
def body(k,W,H,cols,edge,r):
    """gegossener Stein: dunkle Kante, unten dicker, oben ein Lichtstreif"""
    rr(k,.2,.2,W-.4,H-.4,r); k.set_source_rgb(*hx(edge)); k.fill()
    rr(k,.75,.7,W-1.5,H-2.5,r-.4); grad(k,0,0,0,H,*cols); k.fill()
    rr(k,1.3,1.2,W-2.6,.8,.4); k.set_source_rgba(1,1,1,.75); k.fill()
def tile(sz,s,big):
    W,H = (BW,BH) if big else (SW,SH); c = cv(W,H,sz); k = c.k; body(k,W,H,('fffaea','fbf0d8','eedcb8'),'a5895c',3 if big else 2)
    if big: emblem(k,s,11,22.4,3.9)
    else: emblem(k,s,7,14.2,2.3)
    return c.out()
def beetle(k,x,y,r):
    """Glueckskaefer von vorn, laechelt"""
    k.save(); k.translate(x,y); k.scale(r,r)
    for o in (-1,1):
        curve(k,o*.22,-.95,o*.3,-1.3,o*.5,-1.42,o*.62,-1.38); k.set_source_rgb(*hx('2a1c1c')); k.set_line_width(.1); k.set_line_cap(1); k.stroke(); ell(k,o*.64,-1.38,.13,.13,'2a1c1c')
        for yy in (.1,.5): line(k,[(o*.8,yy),(o*1.16,yy+.14)],'2a1c1c',.13)
    ell(k,0,-.62,.60,.50,'2a1c1c'); rad(k,-.3,-.25,1.7,'ff7a5a','e2261c','8e0c0c'); k.save(); k.scale(1,.92); k.arc(0,.18,.98,0,7); k.restore(); k.fill()
    line(k,[(0,-.62),(0,1.05)],'2a1c1c',.09)
    for px,py,q in ((.45,-.12,.2),(.62,.42,.17),(.27,.74,.15)): ell(k,px,py,q,q,'2a1c1c'); ell(k,-px,py,q,q,'2a1c1c')
    ell(k,-.5,-.38,.2,.1,'ffffff',-.6,.55)
    for o in (-1,1): ell(k,o*.24,-.72,.17,.2,'ffffff'); ell(k,o*.22,-.70,.085,.12,'101010')
    k.arc(0,-.52,.2,.3,pi-.3); k.set_source_rgb(*hx('ffffff')); k.set_line_width(.075); k.stroke(); k.restore()
def bugtile(sz,big):
    W,H = (BW,BH) if big else (SW,SH); c = cv(W,H,sz); k = c.k; body(k,W,H,('f4ffdc','d4f0a4','9fd070'),'6a8a3c',3 if big else 2)
    if big:
        beetle(k,11,15.4,6.6)
        for x,y in ((4.2,5),(18,6),(4.4,24.6),(17.8,24.4)): ell(k,x,y,.8,.8,'ffffff',al=.9)
    else: beetle(k,7,10.2,4.3)
    return c.out()
def backtile(sz,big):
    W,H = (BW,BH) if big else (SW,SH); c = cv(W,H,sz); k = c.k; body(k,W,H,('e8c890','d0a463','b58445'),'6e4a20',3 if big else 2)
    k.scale(W/22,H/30); k.set_line_width(1.1); k.set_source_rgba(*hx('8a5c2a'),.8)         # Schneckenlinie
    for i in range(61):
        a = i*.24; q = .4+i*.112; (k.move_to if i == 0 else k.line_to)(11+q*math.cos(a),14.6+q*math.sin(a))
    k.stroke(); return c.out()
def digit(sz,t,size,w,h,edge=False):
    """Zahl als Stufen 0 .. 9. Ohne edge: 2 .. 9 = blass .. volle Farbe; mit
    edge (Zaehler): 2 .. 9 = dunkler Rand .. weiss"""
    c = cv(w,h,sz); k = c.k; k.select_font_face('Montserrat',0,1); k.set_font_size(size); q = size*(.17 if edge else .035); k.set_line_join(1)
    adv = [k.text_extents(d)[4]-size*.07 for d in t]; tw = sum(adv)+size*.07; k.translate((w-tw)/2,h/2+size*.35)
    def path():
        x = 0
        for d,a in zip(t,adv): k.move_to(x,0); k.text_path(d); x += a
    if edge: path(); k.set_source_rgb(1,0,0); k.set_line_width(q*2); k.stroke_preserve(); k.fill(); path(); k.set_source_rgb(1,1,1); k.fill()
    else: path(); k.set_source_rgb(1,1,1); k.set_line_width(q*2); k.stroke_preserve(); k.fill()
    a = c.out(); al = a[...,3]/255; v = a[...,1]/255
    if edge: return np.where(al>.5,2+np.round(v*7),np.where(al>.2,1,0)).astype(int)
    return np.where(al>.10,2+np.round(al*7),0).astype(int)
GW,GH = 40,48
def bag(sz,fr):
    """Leinenbeutel; fr 1 = gedrueckt, einer hat hineingegriffen"""
    c = cv(GW,GH,sz); k = c.k
    if fr: k.translate(20,47); k.scale(1.05,.93); k.translate(-20,-47)
    ell(k,20,44.6,17,2.6,'000000',al=.35)
    for x,y,r,s in ((13,11.5,-.35,0),(25.5,10.5,.3,1)):                                   # Steine schauen heraus
        k.save(); k.translate(x,y); k.rotate(r); k.translate(-5,-7); k.scale(.5,.5); body(k,22,30,('fffaea','fbf0d8','eedcb8'),'a5895c',3); emblem(k,s,11,10,4.6); k.restore()
    curve(k,10,14,4,22,1,32,3,39,5,46.5,35,46.5,37,39,39,32,36,22,30,14); k.close_path(); rad(k,14,24,30,'e9b878','c4823e','8c5220'); k.fill_preserve(); k.set_source_rgb(*hx('5e3412')); k.set_line_width(1); k.stroke()
    curve(k,10,14.5,8,11,6.5,9,8,7.6,13,10,27,10,32,7.6,33.5,9,32,11,30,14.5); k.close_path(); grad(k,0,7,0,15,'f0c88c','b87434'); k.fill_preserve(); k.set_source_rgb(*hx('5e3412')); k.stroke()
    curve(k,9.6,15,15,18,25,18,30.4,15); k.set_source_rgb(*hx('b3202c')); k.set_line_width(2.4); k.stroke()
    curve(k,26,16.6,28,20,31,20,32,24); k.set_line_width(1.4); k.stroke(); ell(k,32,24.5,1.5,1.5,'b3202c')
    for x0,x1,x2 in ((12,9,9.5),(20,19.6,20),(28,30,29.5)): curve(k,x0,18.6,x1,24,x1,28,x2,31); k.set_source_rgba(*hx('7a4418'),.45); k.set_line_width(.9); k.stroke()
    rr(k,10.5,26.5,19,13.5,3); k.set_source_rgb(*hx('8a5020')); k.fill(); rr(k,11.2,27.2,17.6,12.1,2.5); k.set_source_rgb(*hx('6a3a14')); k.fill()      # Flicken fuer die Zahl
    return c.out()

# ------------------------------------------------------------- Tiere
# 0 Biber, 1 Otter, 2 Waschbaer, 3 Frosch: Fell, dunkler, hell
FUR = [('a4622c','72401a','e6bd8c'),('7f5c48','523729','ecd9c2'),('9aa0ab','5e6470','f4f4f2'),('66b83c','35802a','dcf2a6')]
SEAT = [('f0b41e','a87408'),('2f74d8','1a4694'),('c23aa0','7c1c66'),('2fa04a','17682c')]    # Farbe der Mitspieler
def eyes(k,mood,ex,ey,q=1,dark='20160e',lid='ffffff'):
    for o in (-1,1):
        k.set_line_cap(1); k.set_source_rgb(*hx(dark))
        if mood == 1: k.set_line_width(1.0*q); k.arc(o*ex,ey-.4,1.9*q,.3,pi-.3); k.stroke()
        elif mood == 2: k.set_line_width(1.2*q); k.arc(o*ex,ey+1.1,2.0*q,pi+.25,2*pi-.25); k.stroke()
        else:
            ell(k,o*ex,ey,2.4*q,2.8*q,'ffffff'); x = o*(ex-.3); y = ey+(.8 if mood == 3 else .2); ell(k,x,y,1.55*q,1.95*q,'20160e'); ell(k,x-.55*q,y-.75*q,.62*q,.62*q,'ffffff')
            if mood == 3: k.set_source_rgb(*hx(dark)); k.set_line_width(.9); k.move_to(o*(ex-2),ey-4.5); k.line_to(o*(ex+2.2),ey-3.2); k.stroke()
def mouth(k,mood,y,w=2.6):
    k.set_source_rgb(*hx('3c2214')); k.set_line_width(.8); k.set_line_cap(1)
    if mood == 2: k.arc(0,y,w,.05,pi-.05); k.close_path(); k.set_source_rgb(*hx('7a1c1c')); k.fill(); ell(k,0,y+w*.68,w*.55,w*.3,'ff8a8a')
    elif mood == 3: k.arc(0,y+2.6,1.9,pi+.4,2*pi-.4); k.stroke()
    else:
        for o in (-1,1): k.arc(o*1.25,y-.1,1.3,.3,pi-.3); k.stroke()
def head(k,a,mood):
    """Kopf um 0,0, Halbmesser etwa 10; mood: 0 normal, 1 blinzelt, 2 froh, 3 traurig"""
    f,d,l = FUR[a]
    def ear(x,y,r,inn):
        for o in (-1,1): ell(k,o*x,y,r,r,d); ell(k,o*x,y+.4,r*.58,r*.58,inn)
    def ball(rx=10.2,ry=9.6): rad(k,-3,-4.5,16,f,f,d); k.save(); k.scale(rx,ry); k.arc(0,0,1,0,7); k.restore(); k.fill()
    if a == 0:
        ear(7.6,-6.8,2.7,'c98a54'); ball(); ell(k,-4,3.6,4.6,3.9,l); ell(k,4,3.6,4.6,3.9,l)
        eyes(k,mood,4.1,-2); mouth(k,mood,4.4 if mood != 2 else 4.6,2.9)
        if mood != 3: rr(k,-1.7,4.6,3.4,3.3,.7); k.set_source_rgb(*hx('fffdf0')); k.fill_preserve(); k.set_source_rgb(*hx('a8906a')); k.set_line_width(.35); k.stroke(); line(k,[(0,4.8),(0,7.6)],'a8906a',.4)
        ell(k,0,1.5,2.5,1.7,'2a1a14'); ell(k,-.6,1,.7,.4,'ffffff',al=.8)
    elif a == 1:
        ear(8.4,-5.6,2.1,'b08a72'); ball(10.6,9.2); ell(k,0,4.2,7.6,5.0,l); ell(k,-3,2.6,3.9,3.1,'fbf0e0'); ell(k,3,2.6,3.9,3.1,'fbf0e0')
        eyes(k,mood,4.3,-2.4); mouth(k,mood,3.9)
        for o in (-1,1):
            for t in (-.25,.1,.45): line(k,[(o*4.4,3+t*2),(o*10.4,2.4+t*7)],'fffaf0',.42)
        k.move_to(-2.2,.2); k.curve_to(-1,-.7,1,-.7,2.2,.2); k.curve_to(1.8,2.1,.6,2.5,0,2.6); k.curve_to(-.6,2.5,-1.8,2.1,-2.2,.2); k.set_source_rgb(*hx('2a1a14')); k.fill(); ell(k,-.7,.3,.6,.35,'ffffff',al=.8)
    elif a == 2:
        for o in (-1,1): poly(k,[(o*2.8,-7.4),(o*8.2,-12.6),(o*10,-3)],d); poly(k,[(o*4.6,-7.4),(o*7.8,-10.4),(o*8.6,-4.6)],'e8d8d8')
        ball(10.6,9.4); ell(k,0,4.6,7,4.6,l)
        for o in (-1,1): ell(k,o*5.2,-4.6,4.4,1.9,l,o*.35); ell(k,o*5.0,-1.0,4.9,3.3,'2c2e38',o*.42)
        poly(k,[(-1.3,-9.2),(1.3,-9.2),(1.7,1),(-1.7,1)],'5e6470')
        eyes(k,mood,4.4,-1.4,.92,'f4f4f2'); mouth(k,mood,4.4); ell(k,0,2.4,2.2,1.6,'1c1a20'); ell(k,-.6,1.9,.6,.4,'ffffff',al=.8)
    else:
        for o in (-1,1): ell(k,o*5.4,-6.6,4.3,4.3,d); ell(k,o*5.4,-6.4,3.9,3.9,f)
        ball(11.2,8.6); ell(k,0,4.4,8.8,4.0,l); eyes(k,mood,5.4,-6.6,1.12)
        for o in (-1,1): ell(k,o*7.6,1.4,1.9,1.2,'ff9a8a',al=.75); ell(k,o*1.1,-.6,.45,.6,d)
        k.set_source_rgb(*hx('1f5218')); k.set_line_width(.95); k.set_line_cap(1)
        if mood == 2: k.arc(0,2.2,4.6,.05,pi-.05); k.close_path(); k.set_source_rgb(*hx('8a1c22')); k.fill(); ell(k,0,5.2,2.6,1.3,'ff8a8a')
        elif mood == 3: k.arc(0,8,5,pi+.6,2*pi-.6); k.stroke()
        else: k.arc(0,-1.2,6.2,.55,pi-.55); k.stroke()
def deco(k,a):
    """Kopfschmuck: Strohhut, Seerose, Eichelkappe, Krone"""
    if a == 0:
        k.save(); k.translate(.4,-7.6); k.rotate(-.10); ell(k,0,.8,11.6,2.5,'b8862a'); ell(k,0,.3,11.4,2.2,'f0cc68'); curve(k,-6,.2,-5.8,-6.4,5.8,-6.4,6,.2); k.close_path(); grad(k,-6,0,6,0,'ffe490','dca83c'); k.fill()
        curve(k,-6,.4,-3,1.8,3,1.8,6,.4); k.line_to(5.9,-1.6); k.curve_to(3,-.2,-3,-.2,-5.9,-1.6); k.close_path(); k.set_source_rgb(*hx('c22a2a')); k.fill(); k.restore()
    elif a == 1:
        k.save(); k.translate(5.6,-7.8); k.rotate(.35)
        for i in range(7): t = -1.35+i*.45; ell(k,3.0*math.sin(t),-2.3*math.cos(t)+.6,1.25,2.9,'f27aa8' if i%2 else 'ffc0d6',t)
        ell(k,0,.2,1.7,1.1,'ffd84a'); k.restore()
    elif a == 2:
        k.save(); k.translate(0,-8.6); k.rotate(.12); curve(k,-6.4,1,-6.6,-4.4,6.6,-4.4,6.4,1); k.curve_to(3,2.3,-3,2.3,-6.4,1); rad(k,-2,-2,9,'b98a4a','7c5220','5a3812'); k.fill()
        for i in range(-2,3):
            for j in range(2): ell(k,i*2.3+j*1.1,-1.8+j*1.7,.75,.5,'d8ac68',al=.8)
        line(k,[(0,-3),(1,-5.8)],'5a3812',1.3); k.restore()
    else:
        k.save(); k.translate(0,-9.0); poly(k,[(-4.2,1.6),(-5.0,-4.4),(-2.3,-1.8),(0,-5.6),(2.3,-1.8),(5.0,-4.4),(4.2,1.6)],'f8c41c'); poly(k,[(0,-5.6),(2.3,-1.8),(5.0,-4.4),(4.2,1.6),(0,1.6)],'dc9a08')
        for x,y,c in ((-5,-4.6,'ffe88a'),(0,-5.8,'ffe88a'),(5,-4.6,'ffe88a'),(0,-.4,'d8203c')): ell(k,x,y,1.05,1.05,c)
        k.restore()
PW,PH = 34,38
def scarf(k,a):
    c1,c2 = SEAT[a]; curve(k,-7.4,-5,-3,-1.6,3,-1.6,7.4,-5); k.line_to(8,-2.2); k.curve_to(3,1.6,-3,1.6,-8,-2.2); k.close_path(); k.set_source_rgb(*hx(c1)); k.fill(); poly(k,[(-1.6,-1.2),(3.8,3.8),(-.4,4.8)],c2)
def portrait(sz,a,mood):
    c = cv(PW,PH,sz); k = c.k; k.translate(17,21.5); s = 1.22; k.scale(s,s); b,d,l = FUR[a]
    k.save(); k.translate(0,13.4); ell(k,0,1,9.6,7.5,b); ell(k,0,2.8,5.8,6,l); scarf(k,a); k.restore(); head(k,a,mood); deco(k,a); return c.out()
TW,TH = 24,28
def animal(sz,a,fr):
    """ganze Figur neben ihrem Turm; fr 0 steht, 1 blinzelt, 2 jubelt"""
    c = cv(TW,TH,sz); k = c.k; k.translate(12.4,11.4); b,d,l = FUR[a]
    if a == 0: k.save(); k.translate(-7,12); k.rotate(-.5); ell(k,0,0,5,3,'5a3a22'); [line(k,[(i,-2.4),(i+1,2.4)],'7e5636',.35) for i in (-3,-1.4,.2,1.8)]; k.restore()
    if a == 1: curve(k,-2,14.6,-8,15.4,-10.4,13,-10.8,10.2); k.set_source_rgb(*hx(d)); k.set_line_width(2.6); k.set_line_cap(1); k.stroke()
    if a == 2:
        for i in range(6): t = i/5; ell(k,-4-5*math.sin(t*1.7),13.2-6.5*t,2.7,2.3,'5e6470' if i%2 else 'c8ccd4')
    for o in (-1,1): ell(k,o*2.9,15,2.7,1.25,d if a != 3 else '4c9a30')
    ell(k,0,10,5.0,5.2,b); ell(k,0,10.8,3.3,4.0,l); k.set_source_rgb(*hx(d if a != 3 else '4c9a30')); k.set_line_width(2); k.set_line_cap(1)
    for o in (-1,1):
        if fr == 2: k.move_to(o*4,8); k.line_to(o*8,2.6)
        else: k.move_to(o*4,8); k.line_to(o*5.6,11.4)
        k.stroke()
    k.save(); k.translate(0,8.6); k.scale(.55,.55); scarf(k,a); k.restore(); k.save(); k.scale(.70,.70); head(k,a,(0,1,2)[fr]); deco(k,a); k.restore(); return c.out()

# --------------------------------------------- Turmsteine, Libelle, Glitzern
ROCK = [(26,10,'9aa4ae','5c6670'),(23,9,'c8a68a','84644c'),(20,9,'8fae9c','4e6e5e'),(16,8,'d8c8a4','94805a'),(13,8,'b49cc0','6c5478')]
def rock(sz,i):
    w,h,c1,c2 = ROCK[i]; c = cv(w,h,sz); k = c.k; r = np.random.default_rng(i+3); k.translate(w/2,h/2); k.scale(w/2-.2,h/2-.2)
    p = [(math.cos(t)*(1-.06*r.random()),math.sin(t)*(1-.08*r.random())) for t in np.linspace(0,2*pi,11)[:-1]]
    def shape():
        for j in range(10):
            a,b = p[j],p[(j+1)%10]; m = ((a[0]+b[0])/2,(a[1]+b[1])/2)
            if j == 0: k.move_to(*m)
            else: k.curve_to(*a,*a,*m)
        k.curve_to(*p[0],*p[0],(p[0][0]+p[1][0])/2,(p[0][1]+p[1][1])/2); k.close_path()
    shape(); rad(k,-.35,-.6,1.7,'ffffff',c1,c2); k.fill_preserve(); k.set_source_rgb(*hx(c2)); k.set_line_width(.09); k.stroke(); shape(); k.clip()
    for _ in range(12): ell(k,r.uniform(-.8,.8),r.uniform(-.7,.8),.05,.07,c2,al=.6)
    ell(k,-.1,1.0,1.0,.34,c2,al=.55)
    if i in (1,3): curve(k,-1,.1,-.4,-.25,.3,.35,1,0); k.set_source_rgba(1,1,1,.65); k.set_line_width(.13); k.stroke()
    return c.out()
def dragonfly(sz,fr):
    c = cv(24,16,sz); k = c.k; k.translate(12,9.6)
    for o,q in ((-1,.55),(-1,.1),(1,.55),(1,.1)):
        t = -q-(.45 if fr else 0)
        k.save(); k.scale(o,1); k.translate(1,-1.4); k.rotate(t); ell(k,5,0,5.2,1.5,'d8f4ff',al=.9); k.move_to(0,0); k.line_to(9.6,0); k.set_source_rgb(*hx('6ab0d0')); k.set_line_width(.5); k.stroke(); k.restore()
    for i in range(6): ell(k,0,i*1.25-.6,1.15-.1*i,.95,'1c9ad8' if i%2 else '0c5a9c')
    ell(k,0,-1.8,1.7,1.9,'1478b8')
    for o in (-1,1): ell(k,o*1.15,-3.8,1.35,1.35,'2ac8a0'); ell(k,o*1.0,-4.1,.45,.45,'ffffff')
    return c.out()
def glint(sz,fr):
    """Lichtstreif auf dem Bach; Gruen = heller"""
    c = cv(14,4,sz); w = (3,6,4)[fr]
    ell(c.k,7,2,w,.75,(0,1,0)); return c.out()
def star(sz,r):
    c = cv(2*r,2*r,sz); k = c.k; k.translate(r,r); pts = []
    for i in range(8): a = i*pi/4; q = r if i%2 == 0 else r*.26; pts.append((q*math.cos(a),q*math.sin(a)))
    poly(k,pts,'fffbd0'); ell(k,0,0,r*.3,r*.3,'ffffff'); return c.out()
