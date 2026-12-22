# Kobi the Chameleon: original character, drawn in code
import cairocffi as C, math
from math import pi,sin,cos
PAL={'green':((.36,.80,.33),(.20,.62,.27),(.80,.95,.62)),'yellow':((1,.83,.16),(.93,.64,.06),(1,.95,.66)),
'red':((.96,.27,.25),(.78,.13,.18),(1,.73,.66)),'purple':((.62,.38,.88),(.43,.22,.70),(.88,.76,1)),
'orange':((1,.58,.15),(.90,.40,.05),(1,.85,.6)),'blue':((.25,.58,.96),(.12,.38,.80),(.75,.90,1)),'pink':((1,.5,.72),(.88,.3,.55),(1,.83,.9))}
RB=[(.96,.27,.25),(1,.58,.15),(1,.83,.16),(.36,.80,.33),(.25,.58,.96),(.62,.38,.88)]
def lerp(a,b,u): return tuple(x+(y-x)*u for x,y in zip(a,b))
def ell(c,x,y,rx,ry,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(rx,ry);c.new_sub_path();c.arc(0,0,1,0,2*pi);c.restore()
def paint(c,col,sh,phase=0,g=(-250,-620,300,60)):
    if col=='rainbow':
        p=C.LinearGradient(-330,-560,330,-60); n=12
        for i in range(n+1): 
            a=RB[int(i+phase)%6];b=RB[int(i+phase+1)%6];p.add_color_stop_rgb(i/n,*lerp(a,b,(phase%1)))
    else:
        m,d,l=PAL[col]; m,d=(m,d) if not sh else (lerp(m,d,.55),d)
        p=C.LinearGradient(*g);p.add_color_stop_rgb(0,*lerp(m,(1,1,1),.12));p.add_color_stop_rgb(.55,*m);p.add_color_stop_rgb(1,*lerp(m,d,.75))
    c.set_source(p)
def limb(c,pts,w):
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(w)
    c.move_to(*pts[0]);c.curve_to(*pts[1],*pts[2],*pts[3]);c.stroke()
def dark(col): return (.45,.32,.75) if col=='rainbow' else PAL[col][1]
def light(col): return (1,.96,.86) if col=='rainbow' else PAL[col][2]
def tail(c,col,t,ph):
    pts=[];n=150
    for i in range(n):
        u=i/(n-1)
        if u<.34:
            q=u/.34; x=-150-190*q; y=-120+60*sin(q*pi*.9)-0*q; r=50-14*q
        else:
            q=(u-.34)/.66; R=118*(1-q)**.8+10; a=pi*.42+q*pi*3.5+.06*sin(t*2)
            x0,y0=-340,-120+60*sin(pi*.9); cx=x0-118*cos(pi*.42)-10;cy=y0-128*sin(pi*.42)
            x=cx+R*cos(a);y=cy+R*sin(a); r=36-22*q
        pts.append((x,y,r))
    # dark edge separates the curls
    for j in range(n):
        x,y,r=pts[j]
        c.set_source_rgb(*dark(col)); 
        c.new_path(); c.arc(x,y,r+5,0,2*pi)
        c.fill()
        for k in range(max(0,j-6),j+1):
            x,y,r=pts[k]
            if j==n-1 or k==j-6 or j<6: paint(c,col,0,ph,(-560,-330,-150,0));c.new_path();c.arc(x,y,r,0,2*pi);c.fill()
def skin(c,col,s):
    t=s['t'];ph=t*1.2;br=sin(t*2.6)*5
    tail(c,col,t,ph)
    # far limbs
    wavearm(c,col,s); limb(c,[(-60,-120),(-20,-110),(0,-60),(-10,-8)],54)
    ell(c,2,-2,44,24);c.fill()
    # crest bumps
    paint(c,col,1,ph) if col!='rainbow' else c.set_source_rgb(*dark(col))
    for i in range(7):
        a=pi*(1.08+.085*i);ell(c,-30+212*cos(a),-190+(168+br)*sin(a),27,27);c.fill()
    # body
    paint(c,col,0,ph);ell(c,-30,-185,212,165+br,-.10);c.fill()
    c.save();ell(c,-30,-185,212,165+br,-.10);c.clip()
    c.set_source_rgba(*light(col),.95);ell(c,40,-60,190,105,-.12);c.fill()
    c.set_source_rgba(*dark(col),.30)
    for x,y,r in((-150,-235,26),(-95,-290,18),(-90,-205,16),(-175,-165,15),(-35,-262,20)): ell(c,x,y,r,r);c.fill()
    c.restore()
    # near hind leg
    paint(c,col,1,ph);ell(c,-120,-105,76,82,.3);c.fill();limb(c,[(-130,-80),(-160,-50),(-130,-30),(-108,-10)],56)
    ell(c,-92,-2,52,28);c.fill()
    # head: casque then face
    hx,hy,rot=s['head'];c.save();c.translate(150+hx,-400+hy);c.rotate(rot)
    paint(c,col,1,ph) if col!='rainbow' else c.set_source_rgb(*dark(col))
    c.move_to(-165,-20);c.curve_to(-215,-150,-190,-265,-95,-288);c.curve_to(-20,-300,60,-215,110,-120);c.close_path();c.fill()
    paint(c,col,0,ph,(-150,-220,170,220))
    c.move_to(-150,-20);c.curve_to(-190,-135,-160,-225,-92,-238);c.curve_to(-30,-245,40,-190,90,-110);c.close_path();c.fill()
    ell(c,0,0,205,172);c.fill();ell(c,30,62,190,122);c.fill()
    c.restore()
def eye(c,x,y,r,look,blink,col,big):
    rr=r*1.24
    c.set_source_rgb(*(dark(col)));ell(c,x,y+4,rr+4,rr+4);c.fill()
    paint(c,col,0,0,(x-r,y-r*1.6,x+r,y+r*1.6));ell(c,x,y,rr,rr);c.fill()
    c.save();ell(c,x,y,r,r);c.clip();c.set_source_rgb(1,1,1);c.paint()
    px,py=x+look[0]*r*.34,y+look[1]*r*.34;p=r*.60*big
    c.set_source_rgb(.16,.10,.20);ell(c,px,py,p,p);c.fill()
    c.set_source_rgb(.38,.22,.16);ell(c,px,py+p*.45,p*.62,p*.38);c.fill()
    c.set_source_rgb(1,1,1);ell(c,px-p*.32,py-p*.38,p*.32,p*.32);c.fill();ell(c,px+p*.36,py+p*.30,p*.15,p*.15);c.fill()
    if blink>0:
        paint(c,col,1,0,(x-r,y-r,x+r,y+r*2)) if col!='rainbow' else c.set_source_rgb(*dark(col))
        c.rectangle(x-r*1.1,y-r*1.1,r*2.2,r*2.2*blink);c.fill()
    c.restore()
def scarf(c):
    # little woven scarf: his constant, whatever colour he turns
    c.save();c.move_to(-20,-268);c.curve_to(40,-205,170,-190,268,-250);c.line_to(284,-196);c.curve_to(190,-130,40,-140,-46,-214);c.close_path()
    c.clip_preserve();c.set_source_rgb(.98,.76,.12);c.fill()
    cols=[(.10,.52,.28),(.98,.76,.12),(.82,.14,.16),(.10,.10,.13)]
    for i in range(12):
        x=-60+i*30;c.set_source_rgb(*cols[i%4]);c.move_to(x,-290);c.line_to(x+22,-290);c.line_to(x+10,-110);c.line_to(x-12,-110);c.close_path();c.fill()
        c.set_source_rgb(*cols[(i+2)%4]);c.rectangle(x,-218+18*sin(i*.6),13,20);c.fill()
    c.restore()
    c.save();c.translate(205,-190);c.rotate(-.12);c.rectangle(-28,0,56,96);c.clip()
    for i in range(6): c.set_source_rgb(*cols[(i*3+1)%4]);c.rectangle(-28,i*16,56,16);c.fill();c.set_source_rgb(*cols[(i*3+3)%4]);c.rectangle(-9,i*16+3,18,10);c.fill()
    c.restore()
def face(c,col,s):
    hx,hy,rot=s['head'];c.save();c.translate(150+hx,-400+hy);c.rotate(rot)
    c.set_source_rgba(1,.42,.50,.50);ell(c,-112,62,36,25);c.fill();ell(c,176,58,32,24);c.fill()
    m=s['mouth'];ink=(.36,.10,.16)
    if s.get('puff'):
        c.set_source_rgb(*ink);c.set_line_width(11);c.set_line_cap(C.LINE_CAP_ROUND);w=8*sin(s['t']*22);c.move_to(-20,94+w);c.curve_to(15,76-w,55,112+w,90,94-w);c.stroke()
    elif s.get('sad') and m<.08:
        c.set_source_rgb(*ink);c.set_line_width(12);c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(-30,106);c.curve_to(0,76,70,76,98,104);c.stroke()
    elif m<.08:
        c.set_source_rgb(*ink);c.set_line_width(12);c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(-62,74);c.curve_to(-20,138,90,138,128,70);c.stroke()
    else:
        h=26+82*m;c.move_to(-56,72);c.curve_to(-10,86,80,86,122,70);c.curve_to(112,84+h,-40,86+h,-56,72);c.close_path()
        c.set_source_rgb(*ink);c.fill_preserve();c.save();c.clip();c.set_source_rgb(1,.45,.52);ell(c,36,92+h*.80,66,h*.42);c.fill();c.restore()
    c.set_source_rgba(*dark(col),.7);ell(c,24,34,6,5);c.fill();ell(c,62,33,6,5);c.fill()
    eye(c,-66,-58,78,s['lookL'],s['blink'],col,s.get('big',1));eye(c,122,-60,72,s['lookR'],s['blink'],col,s.get('big',1))
    c.restore()
def arm(c,col,s):
    paint(c,col,1,s['t']*1.2) if col!='rainbow' else c.set_source_rgb(*dark(col))
    limb(c,[(30,-150),(50,-110),(70,-60),(72,-10)],54);ell(c,84,-2,52,28);c.fill()
def wavearm(c,col,s):
    w=s.get('wave',0);t=s['t'];a=.45*sin(t*10)*w
    c.set_source_rgb(*dark(col))
    if w<=0: limb(c,[(110,-150),(150,-110),(165,-60),(160,-8)],52);ell(c,172,-2,44,24);c.fill();return
    hx,hy=lerp((170,-6),(345+38*a,-196-10*abs(a)),w)
    limb(c,[(110,-140),lerp((150,-110),(190,-70),w),lerp((165,-60),(290,-70),w),(hx,hy)],50)
    for d in(-.75,0,.75): ell(c,hx+38*sin(d+a+.2),hy-38*cos(d+a+.2),17,23,d+a+.2);c.fill()
    ell(c,hx,hy,34,32);c.fill()
def kobi(c,s):
    """s: t,col,prev,sweep(0..1),head,mouth,lookL,lookR,blink,wave,squash"""
    q=s.get('squash',0);c.save();c.scale(1+q*.5,1-q)
    def one(col): skin(c,col,s);scarf(c);arm(c,col,s);face(c,col,s)
    if s['sweep']<1:
        one(s['prev'])
        if s['sweep']>0:
            c.save();c.new_path();c.arc(60,-230,20+760*s['sweep'],0,2*pi);c.clip();one(s['col']);c.restore()
    else: one(s['col'])
    c.restore()
def mouth_xy(s):
    hx,hy,r=s['head'];x,y=36,96;return 150+hx+x*cos(r)-y*sin(r),-400+hy+x*sin(r)+y*cos(r)
