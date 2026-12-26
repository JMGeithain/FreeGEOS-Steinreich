"""Malt den Bach fuer Steinreich: Huegel, Wald, Biberburg, Wasser, Wiese.
bach(sz) liefert ein Bild RGB uint8.
Copyright 2026 Johannes Moeller, Syhra - Apache License 2.0"""
import numpy as np, cairocffi as cairo, math
from figuren import SS,pi,hx,ell,poly,grad,rad,line,curve,cv
W1,H1 = 168,160
def tree(k,x,y,s,c1,c2,birch=False):
    line(k,[(x,y),(x+.2*s,y-5*s)],'e8e4d8' if birch else '6a4526',1.3*s if birch else 1.8*s,0)
    if birch: [line(k,[(x-.4*s,y-i*s),(x+.3*s,y-i*s-.2)],'4a4640',.35*s,0) for i in (1,2.4,3.8)]
    for dx,dy,r in ((-2.8,-7,3.2),(2.9,-7.2,3.1),(0,-9.6,3.9),(-1.4,-6.2,3.3),(1.6,-5.8,3)): ell(k,x+dx*s,y+dy*s+.6*s,r*s,r*.92*s,c2)
    for dx,dy,r in ((-3.1,-7.8,2.3),(2.3,-8.2,2.2),(-.6,-10.8,2.9),(-.8,-7.2,2.4)): ell(k,x+dx*s,y+dy*s,r*s,r*.9*s,c1)
    for dx,dy in ((-3.6,-8.6),(-1.4,-12),(1.8,-9)): ell(k,x+dx*s,y+dy*s,.9*s,.6*s,'ffffff',al=.25)
def fir(k,x,y,s,c1,c2):
    line(k,[(x,y),(x,y-2*s)],'5a3a20',1.2*s,0)
    for i in range(4):
        w = (4.4-i)*s; t = y-1.4*s-i*2.7*s; poly(k,[(x-w,t),(x,t-4.6*s),(x+w,t)],c2); poly(k,[(x-w,t),(x,t-4.6*s),(x+w*.15,t-.5*s)],c1)
def cloud(k,x,y,s):
    for dy,c,al in ((1.1,'b4cfe8',1),(0,'ffffff',1)):
        for dx,ey,r in ((-6,.8,3),(-2.4,-1.2,4.2),(2.6,-.6,3.8),(6.2,1,2.7)): ell(k,x+dx*s,y+(ey+dy)*s,r*s,r*s*.85,c,al=al)
def reed(k,x,y,h,lean):
    for j,(q,dx) in enumerate(((1,0),(.8,1.4),(.68,-1.3),(.9,.6))): curve(k,x+dx*.4,y,x+dx*.5,y-h*q*.5,x+dx+lean*.4,y-h*q*.8,x+dx*1.6+lean,y-h*q); k.set_source_rgb(*hx('4a8a34' if j%2 else '2f6a28')); k.set_line_width(.9); k.stroke()
    line(k,[(x+lean*.75,y-h*.78),(x+lean,y-h*1.02)],'7a4a20',1.9)
def grass(k,x,y,s,c):
    for a in (-.7,-.25,.2,.65): line(k,[(x,y),(x+a*3*s,y-3*s*(1-.25*abs(a)))],c,.5*s)
def flower(k,x,y,r,c,m='ffd84a'):
    line(k,[(x,y),(x,y+3*r)],'3a7a2c',.5*r); [ell(k,x+r*math.cos(i*pi/2.5),y+r*math.sin(i*pi/2.5),r*.72,r*.72,c) for i in range(5)]; ell(k,x,y,r*.6,r*.6,m)
def bach(sz):
    c = cv(W1,H1,sz); k = c.k; r = np.random.default_rng(16506)
    grad(k,0,0,0,86,'3f8fe0','8cc6f4','fbeecb'); k.paint(); rad(k,134,22,44,'fff6c8','ffe9a0'); k.save()
    g = cairo.RadialGradient(134,22,0,134,22,46); g.add_color_stop_rgba(0,1,.97,.75,.95); g.add_color_stop_rgba(.2,1,.95,.7,.5); g.add_color_stop_rgba(1,1,.95,.7,0); k.set_source(g); k.paint(); k.restore(); ell(k,134,22,8,8,'fffbe0')
    cloud(k,30,17,1.35); cloud(k,84,10,.9); cloud(k,108,31,.75)
    for x in (56,61,65): curve(k,x-2,26+x%4,x-1.4,24.8+x%4,x-.4,24.8+x%4,x,26+x%4,x+.4,24.8+x%4,x+1.4,24.8+x%4,x+2,26+x%4); k.set_source_rgb(*hx('3a4a62')); k.set_line_width(.55); k.stroke()
    curve(k,0,62,20,44,44,46,66,58,88,42,116,40,138,54,150,48,160,48,168,52); k.line_to(168,90); k.line_to(0,90); k.close_path(); grad(k,0,42,0,80,'9cc4d8','b8dcc0'); k.fill()
    curve(k,0,72,30,54,54,60,82,69,108,56,136,56,168,68); k.line_to(168,100); k.line_to(0,100); k.close_path(); grad(k,0,55,0,92,'74b070','a6d070'); k.fill()
    for i in range(30):
        x = r.uniform(0,168); y = 69-6*math.sin(x/168*pi*2.2+.6)+r.uniform(0,4); fir(k,x,y+3,r.uniform(.55,.8),'4a8f58','2f6b46')
    curve(k,0,82,40,72,90,80,168,74); k.line_to(168,160); k.line_to(0,160); k.close_path(); grad(k,0,74,0,160,'a4d65c','6cb23e','3f8a30'); k.fill()
    for x,y,s,b in ((8,86,1.75,0),(22,82,1.3,1),(150,83,1.55,0),(163,88,1.9,0),(137,80,1.1,1),(38,80,1.0,0)): ell(k,x+1,y+.3,5*s,1.2*s,'3a7a2c',al=.55); tree(k,x,y,s,*(('9ed25a','5f9c3a') if b else ('6cb848','3a7f34')),birch=bool(b))
    # Bach: von hinten rechts nach vorn links
    def water(g):
        curve(k,95-g,79,91-g,84,116-g*1.2,86,112-g*1.4,93,106-g*2,102,52-g*2,100,42-g*2,113,34-g*2.4,124,20-g*2,131,-6,133)
        k.line_to(-6,151+g*1.5); q = (34,152+g*2,72+g*2,140+g,92+g*3,128+g,108+g*3,118,142+g*2,110,140+g*2,97,138+g,87,108+g,87,103+g,79); [k.curve_to(*q[i:i+6]) for i in (0,6,12)]; k.close_path()
    water(3); k.set_source_rgb(*hx('4d8f34')); k.fill(); water(1.8); k.set_source_rgb(*hx('d9c08a')); k.fill(); water(0); grad(k,0,78,0,150,'bfe6f6','5cb0e4','2c7cc8','2464ac'); k.fill_preserve(); k.save(); k.clip()
    for i in range(46):
        y = 81+r.random()**.7*66; x = r.uniform(4,140); q = .35+(y-80)/70; k.set_source_rgba(1,1,1,r.uniform(.18,.5)); k.set_line_width(.5+q*.5); k.set_line_cap(1); curve(k,x-5*q,y,x-2*q,y-1.2*q,x+2*q,y+1.0*q,x+5*q,y); k.stroke()
    for x,y in ((120,101),(66,117),(24,140)): ell(k,x,y+1,8,2.2,'1f5a98',al=.35)
    k.restore()
    # Biberburg im Wasser
    ell(k,104,110,17,3.6,'1f5a98',al=.55); curve(k,89,109.5,92,97,98,94,104,93.5,111,94,117,98,120,109.5); k.close_path(); grad(k,0,93,0,110,'a87848','6a4422'); k.fill()
    for i in range(34):
        a = r.uniform(-.55,.55); x = 104+r.uniform(-12,12); y = 108-r.random()*13*(1-((x-104)/15)**2); L = r.uniform(3,6); line(k,[(x-L*math.cos(a),y-L*math.sin(a)*.8),(x+L*math.cos(a),y+L*math.sin(a)*.8)],('c89a60','8a5c30','5c3a1c','b08048')[i%4],1.0)
    ell(k,104,108,3.6,3.4,'2c1a0c'); grass(k,109,95,1,'5a9a3a')
    # Trittsteine, Seerosen
    for x,y,s in ((58,124,1.0),(70,120.5,.9),(81,117,.8)): ell(k,x,y+1.3,5.4*s,2.2*s,'1f5a98',al=.5); ell(k,x,y,5*s,2.3*s,'7c8790'); ell(k,x-.5,y-.6,4.2*s,1.6*s,'b8c2c8')
    for x,y,s,f in ((40,133,1.2,1),(48,137.5,1,0),(126,97,.7,1),(30,139,.9,0)):
        k.save(); k.translate(x,y); k.scale(4.6*s,1.7*s); k.move_to(0,0); k.arc(0,0,1,.5,2*pi+.1); k.close_path(); k.restore(); k.set_source_rgb(*hx('3f9a44')); k.fill()
        if f: [ell(k,x+dx*s,y-1.2*s-abs(1.2-abs(dx))*.5*s,.75*s,1.5*s,'ffd0e2',dx*.4) for dx in (-1.6,-.8,0,.8,1.6)]; ell(k,x,y-.8*s,.9*s,.7*s,'ffd84a')
    for x,y,h,l in ((148,103,15,1.5),(152,106,18,2.4),(145,107,12,-1),(4,132,15,1.5),(9,130,18,2)): reed(k,x,y,h,l)
    # vorn die Wiese, auf der die Tuerme stehen
    curve(k,-2,139,40,146,92,134,112,126,136,119,156,117,170,118); k.line_to(170,162); k.line_to(-2,162); k.close_path(); grad(k,0,118,0,160,'98d050','66ae38','3d8628'); k.fill()
    for i in range(120):
        x = r.uniform(0,168); y0 = 141-max(0,x-50)*.17; y = r.uniform(y0+3,160); grass(k,x,y,r.uniform(.6,1.1),('7cc044','4f962e','a8dc60')[i%3])
    for i in range(20):
        x = r.uniform(2,166); y0 = 144-max(0,x-50)*.17; y = r.uniform(y0,157); flower(k,x,y,r.uniform(.8,1.25),('ffffff','ffd23c','f07aa8','8a9cf4')[i%4],'f0a020')
    return np.clip(np.round(c.out()[...,:3]),0,255).astype(np.uint8)
if __name__ == '__main__':
    from PIL import Image
    Image.fromarray(bach(4)).resize((1008,960)).save('/tmp/bach.png')
