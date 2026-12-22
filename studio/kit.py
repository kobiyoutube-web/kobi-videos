# Shared kit for every Kobi video: drawing helpers, props, friends, sound, rendering
import cairocffi as C, json, math, sys, os, subprocess, random
from math import sin,cos,pi,exp
from kobi import *
FPS=30
cl=lambda x,a=0,b=1:max(a,min(b,x)); ease=lambda u:(lambda u:u*u*(3-2*u))(cl(u))
def back(u): u=cl(u);return 1+2.7*(u-1)**3+1.7*(u-1)**2
def text(c,s,x,y,size,fill,rot=0,sc=1,out=(1,1,1)):
    c.save();c.select_font_face('Baloo 2 ExtraBold');c.set_font_size(size);e=c.text_extents(s);c.translate(x,y);c.rotate(rot);c.scale(sc,sc);c.move_to(-e[2]/2-e[0],-e[1]/2-e[3]*0-e[1]*0+0)
    c.new_path();c.move_to(-e[2]/2-e[0],e[3]/2-(e[3]+e[1]));c.text_path(s);p=c.copy_path();c.set_line_join(C.LINE_JOIN_ROUND)
    c.save();c.translate(0,size*.06);c.set_source_rgba(.10,.16,.34,.35);c.set_line_width(size*.20);c.stroke();c.restore()
    c.new_path();c.append_path(p);c.set_source_rgb(*out);c.set_line_width(size*.18);c.stroke();c.new_path();c.append_path(p);c.set_source_rgb(*fill);c.fill();c.restore()
def adv(c,s,size): c.select_font_face('Baloo 2 ExtraBold');c.set_font_size(size);return c.text_extents(s)[4]
def leaf(c,x,y,a,l,col=(.30,.70,.32)):
    c.save();c.translate(x,y);c.rotate(a);c.move_to(0,0);c.curve_to(l*.3,-l*.38,l*.8,-l*.26,l,0);c.curve_to(l*.8,l*.26,l*.3,l*.38,0,0);c.set_source_rgb(*col);c.fill();c.set_source_rgba(1,1,1,.35);c.set_line_width(4);c.move_to(l*.12,0);c.line_to(l*.82,0);c.stroke();c.restore()
def shine(c,x,y,r): c.set_source_rgba(1,1,1,.55);ell(c,x,y,r,r*.62,-.6);c.fill()
def fruit(c,k,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if k=='banana':
        for d,(a,b) in enumerate((((.93,.66,.08),(1,.80,.15)),((.97,.72,.10),(1,.88,.25)))):
            c.save();c.rotate(-.35+.42*d);c.move_to(-14,-100);c.curve_to(-120,-20,-90,90,62,112);c.curve_to(78,112,82,92,66,86);c.curve_to(0,60,-10,-20,20,-98);c.close_path();c.set_source_rgb(*a);c.fill()
            c.move_to(-12,-96);c.curve_to(-96,-20,-66,66,58,100);c.curve_to(-10,60,-30,-20,8,-96);c.close_path();c.set_source_rgb(*b);c.fill();c.set_source_rgb(.45,.30,.12);ell(c,68,100,11,13);c.fill();c.restore()
        c.set_source_rgb(.45,.42,.12);c.rectangle(-16,-128,34,40);c.fill()
    elif k=='tomato':
        p=C.RadialGradient(-30,-30,10,0,0,115);p.add_color_stop_rgb(0,1,.45,.36);p.add_color_stop_rgb(1,.88,.14,.14);c.set_source(p);ell(c,-30,8,80,84);c.fill();ell(c,30,8,80,84);c.fill();ell(c,0,12,92,86);c.fill()
        for a in range(5): leaf(c,0,-66,.35+a*.62,58,(.24,.62,.28))
        c.set_source_rgb(.24,.55,.25);c.rectangle(-7,-104,14,40);c.fill();shine(c,-46,-22,20)
    elif k=='grapes':
        c.set_source_rgb(.45,.34,.18);c.rectangle(-6,-126,12,44);c.fill()
        for j,row in enumerate((4,3,3,2,1)):
            for i in range(row):
                X=(i-(row-1)/2)*50;Y=-62+j*42;p=C.RadialGradient(X-10,Y-12,3,X,Y,32);p.add_color_stop_rgb(0,.80,.58,1);p.add_color_stop_rgb(1,.48,.24,.76);c.set_source(p);ell(c,X,Y,31,31);c.fill();shine(c,X-10,Y-12,7)
        leaf(c,0,-98,-.35,84);leaf(c,0,-98,pi+.35,84)
    else:
        fruit(c,'banana',-62,10,.72,-.1);fruit(c,'grapes',62,24,.70);fruit(c,'tomato',0,-46,.68)
    c.restore()
def cloud(c,x,y,s):
    c.set_source_rgba(1,1,1,.92)
    for a,b,r in((-70,8,44),(-22,-18,58),(38,-8,50),(82,12,36)): ell(c,x+a*s,y+b*s,r*s,r*s);c.fill()
    c.rectangle(x-74*s,y+6*s,156*s,46*s);c.fill()
def star(c,x,y,r,col,a=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot)
    for i in range(10): q=r if i%2==0 else r*.48;c.line_to(q*sin(i*pi/5),-q*cos(i*pi/5))
    c.close_path();c.set_source_rgba(*col,a);c.fill();c.restore()

BLUE=(.13,.42,.86);PINK=(.90,.22,.45);GREEN=(.20,.66,.26)
def pop(t,a,b=1e9,out=.2): return max(.001,back((t-a)/.4)*ease((b-t)/out)) if a<t<b else 0
def say_text(c,s,x,y,sz,col,t,a,b=1e9,rot=0):
    q=pop(t,a,b)
    if q>0: text(c,s,x,y,sz,col,rot+.02*sin(t*3),q)
def big_word(c,w,x,y,sz,t,a,b,col=None):
    if not a<t<b: return
    tw=sum(adv(c,ch,sz) for ch in w)*1.05;X=x-tw/2
    for k,ch in enumerate(w):
        ad=adv(c,ch,sz)*1.05;q=t-a-k*.05
        if q>0: text(c,ch,X+ad/2,y+sz*.05*sin(t*7+k*.8),sz,col or RB[k%6],.05*sin(t*5+k),max(.01,back(q/.35)*ease((b-t)/.15)))
        X+=ad
def confetti(c,t,a,x,y,seed=1,n=34,cols=None,spread=640):
    q=t-a
    if not 0<q<2.2: return
    r=random.Random(seed)
    for k in range(n):
        an=r.uniform(0,2*pi);d=r.uniform(.35,1)*spread*(1-exp(-q*2.6));star(c,x+d*cos(an),y+d*sin(an)+130*q*q,r.uniform(14,32)*ease(q/.15),(cols or RB)[k%len(cols or RB)],cl((2.2-q)/.6),q*3+k)
def rays(c,t,a,x,y,R,cols,dur=1.9):
    q=t-a
    if not 0<q<dur: return
    al=cl(1-q/dur)*.75;R*=ease(q/.4);c.save();c.translate(x,y);c.rotate(q*.5)
    for k in range(14):
        c.rotate(2*pi/14);cc=cols[k%len(cols)];p=C.RadialGradient(0,0,0,0,0,max(1,R));p.add_color_stop_rgba(0,*cc,al);p.add_color_stop_rgba(1,*cc,0);c.set_source(p);c.move_to(0,0);c.line_to(-R*.11,-R);c.line_to(R*.11,-R);c.close_path();c.fill()
    c.restore()
def heart(c,x,y,r,col=(.98,.32,.45),a=1):
    c.save();c.translate(x,y);c.scale(r,r);c.move_to(0,.9);c.curve_to(-1.5,-.1,-.8,-1.1,0,-.35);c.curve_to(.8,-1.1,1.5,-.1,0,.9);c.set_source_rgba(*col,a);c.fill();c.restore()
# ---- places
def canvas(W,H): S=C.ImageSurface(C.FORMAT_RGB24,W,H);return S,C.Context(S)
def sky(c,W,H,cols=((.30,.72,.96),(.72,.93,.99),(1,.95,.80)),end=.68):
    p=C.LinearGradient(0,0,0,H*end);[p.add_color_stop_rgb(o,*k) for o,k in zip((0,.7,1),cols)];c.set_source(p);c.paint()
def hill(c,W,H,y,a,b,d=600):
    c.move_to(0,H);c.line_to(0,y[0]);c.curve_to(W*.3,y[1],W*.6,y[2],W,y[3]);c.line_to(W,H);c.close_path();p=C.LinearGradient(0,min(y),0,min(y)+d);p.add_color_stop_rgb(0,*a);p.add_color_stop_rgb(1,*b);c.set_source(p);c.fill()
def baobab(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.set_source_rgb(.66,.50,.42);c.move_to(-46,0);c.curve_to(-30,-80,-44,-130,-34,-190);c.line_to(34,-190);c.curve_to(44,-130,30,-80,46,0);c.close_path();c.fill();c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(20)
    for q,r in((-100,-250),(-45,-280),(45,-285),(100,-245)): c.move_to(q*.2,-170);c.line_to(q,r);c.stroke()
    for q,r,w in((-110,-265,62),(-45,-300,70),(48,-302,72),(112,-262,60),(0,-262,60)): c.set_source_rgb(.40,.72,.45);ell(c,q,r,w,w*.62);c.fill();c.set_source_rgb(.50,.80,.50);ell(c,q-6,r-10,w*.75,w*.38);c.fill()
    c.restore()
def hut(c,x,y,s,wall=(.95,.80,.60),roof=(.85,.60,.28)):
    c.save();c.translate(x,y);c.scale(s,s);c.set_source_rgb(*wall);c.rectangle(-46,-72,92,72);c.fill();c.set_source_rgb(.55,.30,.22);c.rectangle(-14,-50,28,50);c.fill();c.set_source_rgb(*roof);c.move_to(-70,-67);c.line_to(0,-140);c.line_to(70,-67);c.close_path();c.fill()
    c.set_source_rgba(.5,.3,.1,.35);c.set_line_width(3)
    for k in(-40,-14,14,40): c.move_to(k*.2,-125);c.line_to(k,-70);c.stroke()
    c.restore()
def flowers(c,x0,x1,y0,y1,n,seed=5):
    r=random.Random(seed)
    for i in range(n):
        x=r.uniform(x0,x1);y=r.uniform(y0,y1);k=r.choice([(1,.45,.6),(1,.85,.3),(1,1,1),(.72,.6,1),(1,.62,.3)]);q=r.uniform(9,17)
        c.set_source_rgb(.16,.50,.28);c.set_line_width(5);c.move_to(x,y);c.line_to(x,y+q*2.6);c.stroke();c.set_source_rgb(*k)
        for a in range(5): ell(c,x+q*.8*cos(a*1.257),y+q*.8*sin(a*1.257),q*.6,q*.6);c.fill()
        c.set_source_rgb(.95,.62,.2);ell(c,x,y,q*.5,q*.5);c.fill()
def sun(c,x,y,t,s=1):
    c.save();c.translate(x,y);c.scale(s,s);c.save();c.rotate(t*.25);c.set_source_rgba(1,.88,.35,.55)
    for i in range(12): c.rotate(pi/6);c.move_to(-16,-110);c.line_to(0,-158);c.line_to(16,-110);c.close_path();c.fill()
    c.restore();c.set_source_rgb(1,.84,.22);ell(c,0,0,92,92);c.fill();c.set_source_rgb(1,.93,.5);ell(c,-10,-12,66,66);c.fill();c.restore()
def clouds(c,W,t,L):
    for x,y,s,v in L: cloud(c,(x+v*t+200)%(W+400)-200,y,s)
def bush(c,x,y,s,col=(.28,.64,.32),wob=0):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(wob)
    for sh,dy in((.78,8),(1,-6)):
        c.set_source_rgb(*[v*sh for v in col])
        for q,r,w in((-190,-70,92),(-100,-140,105),(10,-165,115),(115,-135,105),(200,-68,90),(0,-70,150)): ell(c,q,r+dy,w,w*.88);c.fill()
        c.rectangle(-270,-70+dy,540,72);c.fill()
    for q,r in((-150,-110),(-40,-190),(80,-120),(150,-160),(-60,-80),(190,-70)): leaf(c,q,r,-.6+q*.004,46,(.42,.78,.42))
    c.restore()
def shadow(c,x,y,rx): c.set_source_rgba(.05,.2,.1,.22);ell(c,x,y,rx,rx*.1);c.fill()
# ---- props
def ball(c,x,y,r,col,sh):
    p=C.RadialGradient(x-r*.35,y-r*.4,r*.1,x,y,r*1.15);p.add_color_stop_rgb(0,*lerp(col,(1,1,1),.35));p.add_color_stop_rgb(.5,*col);p.add_color_stop_rgb(1,*sh);c.set_source(p);ell(c,x,y,r,r);c.fill()
def mango(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);p=C.LinearGradient(-60,-70,60,80);p.add_color_stop_rgb(0,.98,.42,.28);p.add_color_stop_rgb(.45,1,.70,.18);p.add_color_stop_rgb(1,1,.84,.28);c.set_source(p)
    c.move_to(0,-78);c.curve_to(75,-88,92,10,48,62);c.curve_to(12,98,-62,82,-74,18);c.curve_to(-84,-42,-46,-74,0,-78);c.fill();shine(c,-34,-28,16)
    c.set_source_rgb(.42,.30,.16);c.rectangle(-5,-100,10,26);c.fill();leaf(c,2,-88,-.35,58);c.restore()
def orange(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);ball(c,0,0,80,(1,.58,.12),(.88,.40,.04));c.set_source_rgba(.8,.35,0,.4)
    for i in range(9): ell(c,46*cos(i*2.1),20+34*sin(i*1.7),3.5,3.5);c.fill()
    leaf(c,0,-76,-.4,50);c.restore()
def melon(c,x,y,s,cut=0):
    c.save();c.translate(x,y);c.scale(s,s)
    if not cut:
        c.save();ell(c,0,0,190,135);c.clip();c.set_source_rgb(.30,.68,.30);c.paint();c.set_source_rgb(.13,.44,.20);c.set_line_width(20)
        for k in(-150,-90,-30,30,90,150): c.move_to(k*.35,-140);c.curve_to(k*1.25,-60,k*1.25,60,k*.35,140);c.stroke()
        c.restore();shine(c,-90,-70,30)
    else:
        for r,col in((170,(.16,.50,.24)),(154,(.85,.96,.75)),(140,(.97,.28,.32))): c.new_path();c.arc(0,-60,r,0,pi);c.close_path();c.set_source_rgb(*col);c.fill()
        c.set_source_rgb(.15,.08,.10)
        for a,q in((.4,95),(.9,60),(1.35,105),(1.8,65),(2.3,100),(2.75,95),(1.57,30)): ell(c,q*cos(a),-52+q*sin(a),6,10,a-1.57);c.fill()
    c.restore()
def sunflower(c,x,y,s,open_,t):
    c.save();c.translate(x,y);c.scale(s,s);c.set_source_rgb(.25,.58,.28);c.set_line_width(22);b=14*sin(t*2)+(1-open_)*70;c.move_to(0,0);c.curve_to(0,-120,b*.3,-240,b,-330+(1-open_)*50);c.stroke();leaf(c,2,-110,-.5,110);leaf(c,-2,-160,pi+.5,110)
    c.translate(b,-330+(1-open_)*50);c.rotate((1-open_)*.9);n=16
    for k in range(n): c.save();c.rotate(k*2*pi/n+.05*sin(t*2));c.set_source_rgb(1,.80 if k%2 else .72,.12);ell(c,0,-(70+48*open_),25,25+42*open_);c.fill();c.restore()
    ball(c,0,0,84,(.62,.38,.20),(.42,.24,.12))
    for q in(-28,28):
        if open_>.6: c.set_source_rgb(.12,.08,.1);ell(c,q,-8,10,14);c.fill();c.set_source_rgb(1,1,1);ell(c,q-3,-13,4,4);c.fill()
        else: c.set_source_rgb(.15,.08,.08);c.set_line_width(6);c.set_line_cap(C.LINE_CAP_ROUND);c.new_path();c.arc(q,-10,12,.2,pi-.2);c.stroke()
    c.set_source_rgb(.15,.08,.08);c.set_line_width(7);c.new_path();c.arc(0,14,22 if open_>.6 else 9,.25,pi-.25);c.stroke();c.restore()
def dot_eye(c,x,y,r,lx=0,ly=0):
    c.set_source_rgb(1,1,1);ell(c,x,y,r,r);c.fill();c.set_source_rgb(.14,.09,.18);ell(c,x+lx*r*.3,y+ly*r*.3,r*.62,r*.62);c.fill();c.set_source_rgb(1,1,1);ell(c,x-r*.2+lx*r*.3,y-r*.25,r*.22,r*.22);c.fill()
def smile(c,x,y,w,m=0):
    c.set_source_rgb(.36,.10,.16);c.set_line_width(max(5,w*.13));c.set_line_cap(C.LINE_CAP_ROUND)
    if m<.08: c.new_path();c.arc(x,y-w*.35,w*.6,.45,pi-.45);c.stroke()
    else: c.new_path();c.arc(x,y,w*.55,0,pi);c.close_path();c.save();c.scale(1,1);c.fill();c.restore();c.set_source_rgb(1,.45,.52);ell(c,x,y+w*.36,w*.28,w*.14);c.fill()
def frog(c,x,y,s,m=0,t=0):
    c.save();c.translate(x,y);c.scale(s,s);g=(.36,.78,.30);d=(.20,.58,.22)
    for q in(-1,1): c.set_source_rgb(*d);ell(c,q*92,-46,62,46,q*.5);c.fill();ell(c,q*118,-8,46,16);c.fill()
    ball(c,0,-80,104,g,d);c.set_source_rgb(.85,.96,.62);ell(c,0,-46,72,52);c.fill()
    for q in(-1,1): ball(c,q*56,-172,40,g,d);dot_eye(c,q*56,-174,28)
    smile(c,0,-96,74,m);c.restore()
def fish(c,x,y,s,rot,t):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.set_source_rgb(.10,.36,.80);w=14*sin(t*18);c.move_to(-84,0);c.line_to(-150,-52+w);c.line_to(-134,0);c.line_to(-150,52+w);c.close_path();c.fill();c.move_to(-20,-58);c.line_to(20,-98);c.line_to(46,-50);c.close_path();c.fill()
    c.save();c.scale(1.45,1);ball(c,0,0,68,(.28,.62,.98),(.10,.38,.82));c.restore();c.set_source_rgba(1,1,1,.4)
    for q in(-34,-4): c.new_path();c.arc(q,0,30,-1,1);c.set_line_width(6);c.stroke()
    dot_eye(c,52,-16,18,.3);smile(c,66,18,26);c.restore()
def butterfly(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);f=.35+.65*abs(cos(t*7))
    for q in(-1,1):
        c.save();c.scale(q*f,1);c.set_source_rgb(.58,.32,.86);ell(c,52,-36,54,46,-.5);c.fill();c.set_source_rgb(.72,.50,.95);ell(c,42,34,38,34,.5);c.fill();c.set_source_rgb(1,.86,.4);ell(c,58,-40,18,16);c.fill();c.set_source_rgb(1,.7,.85);ell(c,44,34,12,12);c.fill();c.restore()
    c.set_source_rgb(.25,.14,.32);ell(c,0,0,10,48);c.fill();ell(c,0,-52,15,15);c.fill();c.set_line_width(4)
    for q in(-1,1): c.move_to(0,-60);c.curve_to(q*6,-84,q*18,-90,q*24,-94);c.stroke();ell(c,q*24,-94,5,5);c.fill()
    c.restore()
# ---- Esi the little bird, Kobi's friend
def esi(c,x,y,s,t,m=0,mood='happy',fly=0,flip=1,look=(-.4,0)):
    c.save();c.translate(x,y);c.scale(s*flip,s);T=(.16,.74,.76);D=(.06,.50,.58);bl=((t+1.4)%2.9)<.12;b=5*sin(t*3)
    if not fly:
        c.set_source_rgb(.96,.58,.14);c.set_line_width(11);c.set_line_cap(C.LINE_CAP_ROUND)
        for q in(-34,30):
            c.move_to(q,-50);c.line_to(q,-8);c.stroke()
            for w in(-20,0,20): c.move_to(q,-8);c.line_to(q+w,4);c.stroke()
    c.set_source_rgb(*D)
    for a in(-.35,0,.35): ell(c,122+16*cos(a),-128+60*a,62,20,-.35+a);c.fill()
    ball(c,0,-138+b,118,T,D);c.set_source_rgb(1,.96,.84);ell(c,-22,-104+b,80,72);c.fill()
    for a,l in((-.5,42),(0,56),(.5,42)): c.save();c.translate(6,-250+b);c.rotate(a);c.set_source_rgb(*T);ell(c,0,-l*.6,13,l);c.fill();c.restore()
    # woven headband, matching Kobi's scarf
    cols=[(.98,.76,.12),(.82,.14,.16),(.10,.52,.28),(.10,.10,.13)];c.save();ell(c,0,-138+b,119,119);c.clip();c.translate(0,-232+b)
    for i in range(13): c.set_source_rgb(*cols[i%4]);c.rectangle(-120+i*19,-6+((i-6)**2)*.55,20,26);c.fill()
    c.restore()
    w=sin(t*24)*.9 if fly else (.10*sin(t*3));c.save();c.translate(44,-150+b);c.rotate(-w-(.5 if fly else 0));p=C.LinearGradient(0,-30,60,70);p.add_color_stop_rgb(0,*lerp(T,(1,1,1),.18));p.add_color_stop_rgb(1,*D);c.set_source(p);ell(c,38,24,74,42,.45);c.fill();c.restore()
    c.set_source_rgba(1,.45,.5,.5);ell(c,-88,-112+b,18,14);c.fill();ell(c,34,-112+b,18,14);c.fill()
    for q,r in((-66,33),(12,35)):
        if bl: c.set_source_rgb(*D);c.set_line_width(7);c.set_line_cap(C.LINE_CAP_ROUND);c.new_path();c.arc(q,-160+b,r*.6,.2,pi-.2);c.stroke()
        else: dot_eye(c,q,-160+b,r,*look)
        if mood=='sad': c.set_source_rgb(*D);c.set_line_width(8);c.set_line_cap(C.LINE_CAP_ROUND);k=-1 if q<0 else 1;c.move_to(q-20*k*-1,-196+b+(12 if k<0 else 12)*0);c.line_to(q+24*k,-190+b+10);c.stroke()
    o=22*m;c.set_source_rgb(.85,.42,.06);c.move_to(-52,-126+b);c.line_to(-30,-104+b+o*1.3);c.line_to(-6,-126+b);c.close_path();c.fill();c.set_source_rgb(1,.68,.16);c.move_to(-62,-128+b);c.curve_to(-50,-150+b,-14,-150+b,-2,-128+b);c.line_to(-32,-106+b+(0 if m<.05 else -10));c.close_path();c.fill();c.restore()
# ---- animated state for Kobi
def state(t,m=0,cols=((-1,'green'),),**o):
    prev=col='green';sw=1
    for a,k in cols:
        if t>=a: prev,col,sw=col,k,cl((t-a)/.6)
    s=dict(t=t,prev=prev,col=col,sweep=sw,mouth=.25+.75*m if m>.04 else 0,wave=0,squash=.012*sin(t*2.6),blink=cl(1-abs((t+.6)%3.3-.09)/.09),head=(0,5*sin(t*2.6)-10*m,.03*sin(t*1.7)),lookL=(.35*sin(t*.9),-.05),lookR=(.35*sin(t*.9),-.05))
    if 'look' in o: s['lookL']=s['lookR']=o.pop('look')
    if 'tilt' in o: h=s['head'];s['head']=(h[0],h[1],h[2]+o.pop('tilt'))
    s.update(o);return s
def hop(t,times,h=90):
    y=0;q=0
    for a in times:
        d=t-a
        if 0<=d<1.2: y-=h*max(0,sin(cl(d/.5)*pi));q+=-.13*exp(-d*4)*cos(d*17)
    return y,q
def put(c,x,y,sc,s,dy=0,flip=1): shadow(c,x,y+4,270*sc*(1+dy/600));c.save();c.translate(x,y+dy);c.scale(sc*flip,sc);kobi(c,s);c.restore()
def waving(t,a,b): return ease((t-a)/.3)*ease((b-t)/.3)
# ---- sound
class Audio:
    V={'kobi':('af_heart',.73,1.17),'esi':('af_bella',.68,1.32),'narrator':('bf_emma',.86,1.0),'lion':('am_onyx',.85,.86)}
    def __init__(s,seed=3,bpm=112,key=0,mood='bright'):
        import numpy as np;s.np=np;s.T=.35;s.lines=[];s.v=[];s.f=[];s.m={};s.seed,s.bpm,s.key,s.mood=seed,bpm,key,mood
        from kokoro_onnx import Kokoro
        s.k=Kokoro('/home/claude/voice/kokoro.onnx','/home/claude/voice/voices.bin')
    def say(s,who,text,gap=.25,mark=None):
        np=s.np;from_=text.replace('Kobi','Koby').replace('Esi','Essie');v,sp,pi_=s.V[who];a,sr=s.k.create(from_,voice=v,speed=sp,lang='en-gb' if v[0]=='b' else 'en-us')
        from scipy.signal import resample_poly
        a=np.trim_zeros(np.where(abs(a)<.004,0,a));a=resample_poly(a,48000,int(sr*pi_));a=a/abs(a).max()*.8
        if mark: s.m[mark]=s.T
        s.v.append((s.T,a,who));s.lines.append([s.T,s.T+len(a)/48000,who,text]);s.T+=len(a)/48000;
        if mark: s.m[mark+'_end']=s.T
        s.T+=gap;return s
    def wait(s,d): s.T+=d;return s
    def mark(s,n,d=0): s.m[n]=s.T+d;return s
    def fx(s,n,d=0,g=1): s.f.append((s.T+d,n,g));return s
    def think(s,d=1.8):
        s.mark('think%d'%len([k for k in s.m if k.startswith('think')]));[s.fx('tick%d'%i,.2+i*.5) for i in range(3)];s.T+=d;return s
    def tone(s,n):
        np=s.np;SR=48000;mf=lambda k:440*2**((k-69)/12)
        def sw(f0,f1,d,dec=3): n=int(SR*d);u=np.linspace(0,1,n);f=f0*(f1/f0)**u;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-dec*u)*np.minimum(1,np.arange(n)/200)*np.minimum(1,(1-u)*20)
        def mar(f): t=np.arange(int(SR*.6))/SR;return(np.sin(2*np.pi*f*t)*np.exp(-t*8)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*26))*np.minimum(1,t/.002)
        def join(L,step):
            o=np.zeros(int(SR*(step*len(L)+1)))
            for i,a in enumerate(L): j=int(i*step*SR);a=a[:len(o)-j];o[j:j+len(a)]+=a
            return o
        def noise(d,lo,hi):
            from scipy.signal import butter,sosfilt
            return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),np.random.default_rng(1).normal(size=int(SR*d)))
        def beast(f0,f1,d,forms,trem=0,rough=0):
            from scipy.signal import butter,sosfilt
            n=int(SR*d);u=np.linspace(0,1,n);tt=np.arange(n)/SR;f=f0+(f1-f0)*u+(f0*.04*np.sin(2*np.pi*trem*tt) if trem else 0);ph=np.cumsum(f)/SR;x=2*(ph%1)-1+rough*np.random.default_rng(2).normal(size=n)
            y=sum(g*sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x) for a,b,g in forms);env=np.minimum(1,u*9)*np.minimum(1,(1-u)*5)
            if trem: env=env*(.55+.45*np.sin(2*np.pi*trem*tt))
            y=y*env;return y/abs(y).max()
        if n.startswith('tick'): return .22*mar(mf(76+int(n[4:])*3))
        if n.startswith('num'): return .35*np.concatenate([mar(mf(72+[0,2,4,5,7,9,11][int(n[3:])-1]))])
        return {'pop':lambda:.3*sw(300,900,.18),'drop':lambda:.3*sw(1300,500,.35,1),'thud':lambda:.6*sw(190,70,.18,3),'magic':lambda:.28*join([mar(mf(k)) for k in(84,88,91,96)],.07),'win':lambda:.32*join([mar(mf(k)) for k in(72,76,79,84,79,84,88)],.1),
        'slurp':lambda:.22*np.concatenate([sw(500,1700,.2,1),sw(1500,400,.2,1)]),'gulp':lambda:.5*sw(420,150,.2,2),'munch':lambda:.25*join([noise(.09,900,4000)*np.exp(-np.linspace(0,5,int(SR*.09))) for _ in range(5)],.2),
        'whoosh':lambda:.25*noise(.5,500,2500)*np.sin(np.linspace(0,np.pi,int(SR*.5))),'rustle':lambda:.22*noise(.8,1800,7000)*abs(np.sin(np.linspace(0,np.pi*4,int(SR*.8)))),'crack':lambda:.5*noise(.12,300,5000)*np.exp(-np.linspace(0,7,int(SR*.12))),
        'rumble':lambda:.5*beast(62,48,1.0,((40,200,1),(200,420,.5)),7),'moo':lambda:.55*beast(150,112,1.5,((90,380,1),(500,950,.45))),'bleat':lambda:.45*beast(420,350,1.0,((500,1000,1),(1500,2400,.7)),9),'roar':lambda:.6*beast(110,64,1.4,((60,400,1),(500,1200,.7)),0,.9),
        'splash':lambda:.35*noise(.7,600,6000)*np.exp(-np.linspace(0,5,int(SR*.7))),'ribbit':lambda:.4*join([beast(230,330,.16,((300,900,1),(1200,2200,.5)),0,.2)]*2,.2),'rain':lambda:.07*noise(6.5,1500,9000)*np.minimum(1,np.linspace(0,8,int(SR*6.5)))*np.minimum(1,np.linspace(6,0,int(SR*6.5)))}[n]()
    def finish(s,out,tail=1.0):
        np=s.np;import soundfile as sf;from scipy.signal import butter,sosfilt
        SR=48000;D=round((s.T+tail)*30)/30;N=int(round(D*SR));tr={};V=np.zeros(N)
        for t,a,w in s.v:
            i=int(t*SR);a=a[:N-i];V[i:i+len(a)]+=a;tr.setdefault(w,np.zeros(N))[i:i+len(a)]+=a
        F=np.zeros(N)
        for t,n,g in s.f: y=s.tone(n);i=int(t*SR);y=y[:max(0,N-i)];F[i:i+len(y)]+=y*g
        rng=np.random.default_rng(s.seed);M=np.zeros((N+SR*3,2));m=lambda n:440*2**((n+s.key-69)/12)
        def pl(f,br=.5): t=np.arange(int(SR*.9))/SR;return sum(a*np.sin(2*np.pi*f*h*t*(1+.0004*h*h))*np.exp(-t*(4+3.2*h*br)) for h,a in enumerate([1,.55,.28,.14,.07],1))*np.minimum(1,t/.003)
        def ma(f): t=np.arange(int(SR*.6))/SR;return(np.sin(2*np.pi*f*t)*np.exp(-t*8)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*26))*np.minimum(1,t/.002)
        def ba(f): t=np.arange(int(SR*.45))/SR;return(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*5)*np.minimum(1,t/.006)
        so=butter(2,6000,'high',fs=SR,output='sos')
        def add(t,y,g,p=0):
            i=int(t*SR)
            if i+len(y)<=len(M): M[i:i+len(y),0]+=y*g*(1-p*.5);M[i:i+len(y),1]+=y*g*(1+p*.5)
        P={'bright':[(60,64,67),(65,69,72),(67,71,74),(60,64,67)],'play':[(60,64,67),(57,60,64),(65,69,72),(67,71,74)],'gentle':[(60,64,67),(67,71,74),(57,60,64),(65,69,72)]}[s.mood]
        pent=[72,74,76,79,81,84,86,88];b=60/s.bpm;t=0;bar=0
        mel=[]                                    # a tune of its own for every seed
        for q in range(8):
            i=int(rng.integers(1,6));row=[]
            for j in range(8): row.append(pent[i] if rng.random()<(.62 if j%2==0 else .34) else None);i=int(np.clip(i+rng.integers(-2,3),0,7))
            mel.append(row)
        while t<D:
            ch=P[bar%4]
            for j in range(8):
                tt=t+j*b/2
                if s.mood=='gentle': add(tt,pl(m(ch[(0,1,2,1,0,2,1,2)[j]]+12)),.11,-.3)
                else:
                    if j in(1,3,4,6,7): add(tt,pl(m(ch[(j*2)%3]+12)),.10,-.6)
                    if j in(0,3,6): add(tt+.004,pl(m(ch[j%3]),.8),.10,.5)
                    y=sosfilt(so,rng.normal(size=2880))*np.exp(-np.arange(2880)/SR*60);add(tt,y,.05 if j%2 else .025,.3)
                n=mel[(bar%4)+(4 if (bar//8)%2 else 0)][j]
                if n and (bar//4)%2==1 or (n and bar<1): add(tt,ma(m(n)),.09,.2)
            for j,o in((0,0),(1.5,7),(2,0),(3,7)): add(t+j*b,ba(m(ch[0]-24+o)),.18)
            t+=4*b;bar+=1
        M=M[:N];e=np.convolve(abs(V),np.ones(4800)/4800,'same');du=np.convolve(1-.5*np.clip(e/.08,0,1),np.ones(9600)/9600,'same');fa=np.minimum(1,(N-np.arange(N))/SR)
        X=(V[:,None]*.95+M*du[:,None]*.75+F[:,None]*.75)*fa[:,None];os.makedirs(out,exist_ok=True);sf.write(out+'/raw.wav',X/max(1,abs(X).max()/.95),SR)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',out+'/raw.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=8','-ar','48000',out+'/mix.wav'],check=True)
        fr=round(D*30);mo={}
        for w,x in tr.items():
            r=np.sqrt((x[:fr*1600].reshape(fr,1600)**2).mean(1));mx=np.percentile(r[r>.01],90);mo[w]=[round(float(min(1,q/mx)),3) if q>.012 else 0 for q in r]
        json.dump(dict(dur=D,m=s.m,lines=s.lines,mouth=mo),open(out+'/tl.json','w'));print(out,D)
class TLine:
    def __init__(s,p): d=json.load(open(p+'/tl.json'));s.dur=d['dur'];s.m=d['m'];s.mo=d['mouth'];s.lines=d['lines']
    def __getattr__(s,k): return s.m[k]
    def mouth(s,w,t): L=s.mo.get(w,[0]);return L[min(len(L)-1,int(t*FPS))]
def run(name,W,H,script,make_draw):
    """python3 ep.py audio | stills t t t | render"""
    out='build/'+name;cmd=sys.argv[1]
    if cmd=='audio': script().finish(out);return
    T=TLine(out);S,c=canvas(W,H);draw=make_draw(T)
    if cmd=='stills':
        for i,t in enumerate(sys.argv[2:]):
            t=T.m[t.split('+')[0]]+float((t.split('+')+['0'])[1]) if t[0].isalpha() else float(t)
            draw(c,t);S.write_to_png(f'{out}/s{i:02d}.png')
    elif cmd=='part':
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b): draw(c,i/FPS);S.flush();p.stdin.write(bytes(S.get_data()))
        p.stdin.close();assert p.wait()==0;os.rename(o+'.tmp.mp4',o)
    elif cmd=='render':
        n=round(T.dur*30);P=[subprocess.Popen([sys.executable,sys.argv[0],'part',str(a),str(b),f'{out}/p{i}.mp4']) for i,(a,b) in enumerate(((0,n//2),(n//2,n)))]
        assert all(p.wait()==0 for p in P);open(out+'/l.txt','w').write("file p0.mp4\nfile p1.mp4\n")
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i',out+'/l.txt','-i',out+'/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'../videos/{name}.mp4'],check=True);print('done',name)
