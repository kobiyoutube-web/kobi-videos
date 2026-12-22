import cairocffi as C, json, math, sys, subprocess, random
from math import sin,cos,pi
from kobi import *
W,H,FPS=1080,1920,30; D=sys.argv[1]; TL=json.load(open(f'{D}/timeline.json')); KX,KY,KS=412,1190,.90; FX,FY=912,850
cl=lambda x,a=0,b=1:max(a,min(b,x)); ease=lambda u:(lambda u:u*u*(3-2*u))(cl(u))
def back(u): u=cl(u);return 1+2.7*(u-1)**3+1.7*(u-1)**2
def text(c,s,x,y,size,fill,rot=0,sc=1,out=(1,1,1)):
    c.save();c.select_font_face('Baloo 2 ExtraBold');c.set_font_size(size);e=c.text_extents(s);c.translate(x,y);c.rotate(rot);c.scale(sc,sc);c.move_to(-e[2]/2-e[0],-e[1]/2-e[3]*0-e[1]*0+0)
    c.new_path();c.move_to(-e[2]/2-e[0],e[3]/2-(e[3]+e[1]));c.text_path(s);p=c.copy_path();c.set_line_join(C.LINE_JOIN_ROUND)
    c.save();c.translate(0,size*.06);c.set_source_rgba(.10,.16,.34,.35);c.set_line_width(size*.20);c.stroke();c.restore()
    c.new_path();c.append_path(p);c.set_source_rgb(*out);c.set_line_width(size*.18);c.stroke();c.new_path();c.append_path(p);c.set_source_rgb(*fill);c.fill();c.restore()
def adv(c,s,size): c.select_font_face('Baloo 2 ExtraBold');c.set_font_size(size);return c.text_extents(s)[4]
def background():
    S=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(S)
    p=C.LinearGradient(0,0,0,1300);p.add_color_stop_rgb(0,.30,.72,.96);p.add_color_stop_rgb(.7,.72,.93,.99);p.add_color_stop_rgb(1,1,.95,.80);c.set_source(p);c.paint()
    def hill(pts,a,b,y0):
        c.move_to(0,H);c.line_to(0,pts[0]);c.curve_to(W*.3,pts[1],W*.6,pts[2],W,pts[3]);c.line_to(W,H);c.close_path();p=C.LinearGradient(0,y0,0,y0+600);p.add_color_stop_rgb(0,*a);p.add_color_stop_rgb(1,*b);c.set_source(p);c.fill()
    hill((1010,860,1050,930),(.66,.88,.72),(.5,.8,.6),880)
    def baobab(x,y,s):
        c.save();c.translate(x,y);c.scale(s,s);c.set_source_rgb(.66,.50,.42);c.move_to(-46,0);c.curve_to(-30,-80,-44,-130,-34,-190);c.line_to(34,-190);c.curve_to(44,-130,30,-80,46,0);c.close_path();c.fill()
        c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(20)
        for q,r in((-100,-250),(-45,-280),(45,-285),(100,-245)): c.move_to(q*.2,-170);c.line_to(q,r);c.stroke()
        for q,r,w in((-110,-265,62),(-45,-300,70),(48,-302,72),(112,-262,60),(0,-262,60)): c.set_source_rgb(.40,.72,.45);ell(c,q,r,w,w*.62);c.fill();c.set_source_rgb(.50,.80,.50);ell(c,q-6,r-10,w*.75,w*.38);c.fill()
        c.restore()
    baobab(930,1000,.95);baobab(120,985,.6)
    # round house
    c.set_source_rgb(.95,.80,.60);c.rectangle(700,935,92,72);c.fill();c.set_source_rgb(.55,.30,.22);c.rectangle(732,957,28,50);c.fill();c.set_source_rgb(.85,.60,.28);c.move_to(676,940);c.line_to(746,868);c.line_to(816,940);c.close_path();c.fill()
    hill((1130,1010,1150,1040),(.52,.82,.46),(.34,.68,.38),1030)
    hill((1400,1290,1420,1330),(.40,.76,.38),(.18,.54,.32),1300)
    r=random.Random(5)
    for i in range(46):
        x=r.uniform(10,W-10);y=r.uniform(1480,1890);k=r.choice([(1,.45,.6),(1,.85,.3),(1,1,1),(.72,.6,1),(1,.62,.3)]);q=r.uniform(9,17)
        c.set_source_rgb(.16,.50,.28);c.set_line_width(5);c.move_to(x,y);c.line_to(x,y+q*2.6);c.stroke();c.set_source_rgb(*k)
        for a in range(5): ell(c,x+q*.8*cos(a*1.257),y+q*.8*sin(a*1.257),q*.6,q*.6);c.fill()
        c.set_source_rgb(1,.78,.2) if k!=(1,.85,.3) else c.set_source_rgb(.9,.45,.2);ell(c,x,y,q*.5,q*.5);c.fill()
    # branch
    p=C.LinearGradient(0,KY-20,0,KY+70);p.add_color_stop_rgb(0,.70,.46,.30);p.add_color_stop_rgb(1,.44,.26,.18);c.set_source(p)
    c.move_to(-20,KY+4);c.curve_to(250,KY-22,600,KY+4,860,KY-14);c.curve_to(930,KY-20,985,KY-34,1010,KY-26);c.curve_to(1020,KY-6,980,KY+18,880,KY+36);c.curve_to(600,KY+66,260,KY+40,-20,KY+92);c.close_path();c.fill()
    c.set_source_rgba(.36,.20,.14,.45);c.set_line_width(5);c.set_line_cap(C.LINE_CAP_ROUND)
    for x,y,l in((60,40,130),(330,24,160),(640,24,130),(810,8,70)): c.move_to(x,KY+y);c.curve_to(x+l*.3,KY+y-7,x+l*.6,KY+y-7,x+l,KY+y);c.stroke()
    for x,y,a in((960,KY-28,-.9),(985,KY-22,-.1),(48,KY+58,2.0),(100,KY+62,1.2)): leaf(c,x,y,a,84)
    return S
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
def splat(c,x,y,r,col):
    c.set_source_rgb(1,1,1);ell(c,x,y,r*1.16,r*1.16);c.fill()
    if col is None: c.set_source_rgba(.12,.42,.30,.35);ell(c,x,y,r*.95,r*.95);c.fill();return
    c.save();ell(c,x,y,r,r);c.clip();c.translate(x-0,y+300*.2);paint(c,col,0,0,(-r,-r*1.6,r,r)) if col!='rainbow' else None
    if col=='rainbow':
        for i in range(6): c.set_source_rgb(*RB[i]);c.rectangle(-r,-60-r+i*r/3,2*r,r/3+1);c.fill()
    else: c.paint()
    c.restore();shine(c,x-r*.35,y-r*.4,r*.2)
WC={'yellow':(.98,.74,.05),'red':(.92,.18,.18),'purple':(.52,.27,.80)}
def frame(c,BG,t,TLX=TL):
    c.set_source_surface(BG);c.paint()
    # sun, clouds
    c.save();c.translate(160,190);c.rotate(t*.25);c.set_source_rgba(1,.88,.35,.55)
    for i in range(12): c.rotate(pi/6);c.move_to(-16,-110);c.line_to(0,-158);c.line_to(16,-110);c.close_path();c.fill()
    c.restore();c.set_source_rgb(1,.84,.22);ell(c,160,190,92,92);c.fill();c.set_source_rgb(1,.93,.5);ell(c,150,178,66,66);c.fill()
    for x,y,s,v in((300,640,.9,9),(820,190,1.15,6),(980,560,.7,12)): cloud(c,(x+v*t+200)%(W+400)-200,y,s)
    foods=TLX['food'];prev='green';col='green';sweep=1;cur=None
    for f in foods:
        if t>=f['turn']: prev,col,sweep=col,f['col'],cl((t-f['turn'])/.6)
        if f['enter']<=t<f['end']+.75: cur=f
    i=min(len(TLX['mouth'])-1,int(t*FPS));mo=TLX['mouth'][i]
    s=dict(t=t,prev=prev,col=col,sweep=sweep if sweep<1 else 1,mouth=.25+.75*mo if mo>.04 else 0,blink=0,wave=0,squash=.012*sin(t*2.6))
    bl=(t+.6)%3.3;s['blink']=cl(1-abs(bl-.09)/.09);hy=5*sin(t*2.6)-10*mo;hr=.03*sin(t*1.7);lookL=lookR=(.35*sin(t*.9),-.1)
    if t<1.0: s['squash']=.22*math.exp(-t*4)*cos(t*16)
    s['wave']=max(ease(t/.3)*ease((2.4-t)/.3), ease((t-TLX['outro']-1.5)/.3) if t>TLX['outro'] else 0)
    toneq=None;yo=0
    if cur:
        f=cur;fall=back((t-f['enter'])/.55);sway=.07*sin(t*2.4);fy=FY-900*(1-fall);e=t-f['eat']
        if t<f['eat']+.5:
            lookL=lookR=(.85,-.15);hr-=.05
            if f['think']<t<f['eat']-.35: # chameleon eyes wander on their own while thinking
                q=t-f['think'];lookL=(.9*cos(q*4.2),.8*sin(q*4.2));lookR=(-.9*cos(q*3.4),-.7*sin(q*3.4));hr+=.09*sin(q*3);s['big']=1
        if e<.23:
            c.save();c.translate(FX,fy-900);c.rotate(0);c.set_source_rgb(.30,.58,.28);c.set_line_width(10);c.move_to(0,-400);c.curve_to(20*sin(t*2),200,-20*sin(t*2),500,0,810);c.stroke()
            for k in range(6): leaf(c,0,120+k*115,.5 if k%2 else pi-.5,52)
            c.restore();fruit(c,f['kind'],FX,fy,1.0,sway)
        if e>=.23:
            u=ease((e-.0)/.5);c.save();c.translate(FX,-60*ease(e/.8)*6);c.set_source_rgb(.30,.58,.28);c.set_line_width(10);c.move_to(0,-400);c.line_to(0,FY-90);c.stroke()
            for k in range(6): leaf(c,0,FY-780+k*115,.5 if k%2 else pi-.5,52)
            c.restore()
        if 0<=e<.5: s['mouth']=1;hr-=.03
        elif .5<=e<1.0: s['puff']=1;hy+=6*sin(t*30)*.5;s['squash']=.05*sin((e-.5)*2*pi*4);s['big']=.8;lookL=lookR=(.1,.2)
        if e>=1.0:
            q=e-1;s['squash']+=-.16*math.exp(-q*4)*cos(q*17);yo=-90*max(0,sin(cl(q/.5)*pi)) -40*max(0,sin(cl((q-.5)/.4)*pi));s['big']=1.12;lookL=lookR=(0,-.1) if q<.9 else (.2,0)
    s['head']=(0,hy,hr);s['lookL'],s['lookR']=lookL,lookR
    if t>TLX['outro']: s['lookL']=s['lookR']=(.15,.05)
    # burst behind Kobi
    if cur and t>cur['turn']:
        q=t-cur['turn'];a=cl(1-q/1.9)*.55;cc=PAL.get(cur['col'],PAL['yellow'])[2];c.save();c.translate(KX+40,KY-330);c.rotate(q*.5);R=1100*ease(q/.4)
        for k in range(14):
            c.rotate(2*pi/14);cc2=RB[k%6] if cur['col']=='rainbow' else cc;p=C.RadialGradient(0,0,0,0,0,max(1,R));p.add_color_stop_rgba(0,*cc2,a*1.4);p.add_color_stop_rgba(1,*cc2,0);c.set_source(p);c.move_to(0,0);c.line_to(-R*.11,-R);c.line_to(R*.11,-R);c.close_path();c.fill()
        c.restore()
    # sparkles
    if cur and t>cur['turn']:
        q=t-cur['turn'];r=random.Random(cur['kind'])
        for k in range(26):
            a=r.uniform(0,2*pi);v=r.uniform(260,640);d=v*(1-math.exp(-q*2.6));x=KX+60+d*cos(a);y=KY-330+d*sin(a)+130*q*q;cc=RB[k%6] if cur['col']=='rainbow' else ((1,1,1) if k%3==0 else PAL[cur['col']][k%3-1]);al=cl((1.9-q)/.6)
            if al>0: star(c,x,y,r.uniform(16,34)*ease(q/.15),cc,al,q*3+k)
    c.set_source_rgba(.25,.12,.08,.25);ell(c,KX-10,KY+14,250*(1+yo/500),20);c.fill()
    c.save();c.translate(KX,KY+6+yo);c.scale(KS,KS);kobi(c,s)
    if cur and 0<=t-cur['eat']<.5:
        e=t-cur['eat'];u=ease(e/.23) if e<.23 else 1-ease((e-.23)/.24);mx,my=mouth_xy(s);tx=(FX-KX)/KS;ty=(FY-KY-6-yo)/KS;X=mx+(tx-mx)*u;Y=my+(ty-my)*u
        c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(34);c.set_source_rgb(.85,.25,.38);c.move_to(mx,my);c.curve_to(mx+(X-mx)*.4,my+50*u,mx+(X-mx)*.7,Y+40*u,X,Y);c.stroke();c.set_line_width(24);c.set_source_rgb(1,.45,.55);c.move_to(mx,my);c.curve_to(mx+(X-mx)*.4,my+50*u,mx+(X-mx)*.7,Y+40*u,X,Y);c.stroke()
        if e>=.23: fruit(c,cur['kind'],X,Y,.25+.95*u,(1-u)*2)
        c.set_source_rgb(1,.45,.55);ell(c,X,Y,36,32);c.fill();shine(c,X-10,Y-10,9)
    c.restore()
    # colour pots
    n=len(foods);gap=205
    for k,f in enumerate(foods):
        x=W/2-60+(k-(n-1)/2)*gap;y=1400;done=t>f['turn']+.5;p=1+.35*math.exp(-(t-f['turn']-.5)*5)*cos((t-f['turn']-.5)*14) if done else 1
        c.save();c.translate(x,y);c.scale(p,p);splat(c,0,0,66,f['col'] if done else None);c.restore()
        if not done and cur is f and f['think']<t: text(c,'?',x,y,92,(1,1,1),.1*sin(t*6),1,(.15,.45,.35))
    # words
    if t<4.35:
        u=back((t-.5)/.4)*ease((4.35-t)/.25)
        if t>.5: text(c,"Hi! I'm",560,265,120,(.13,.42,.86),-.04,u);
        if t>1.2: 
            u=back((t-1.2)/.4)*ease((4.35-t)/.25);text(c,"KOBI",560,425,230,(.20,.66,.26),.03*sin(t*4),max(.01,u))
    elif t>TLX['outro']+.1:
        q=t-TLX['outro']-.1
        for k,(w,sz,y) in enumerate((("What colour",112,265),("do YOU like?",136,410))): text(c,w,560,y,sz,((.13,.42,.86),(.90,.22,.45))[k],0,max(.01,back((q-k*.2)/.4)))
    elif cur:
        f=cur
        if t<f['turn']:
            if t>f['enter']+.5: text(c,"What colour?",540,330,138,(.13,.42,.86),.02*sin(t*3),max(.01,back((t-f['enter']-.5)/.4)*ease((f['turn']-t)/.2)))
            for k in range(3):
                q=t-f['think']-.25-k*.5
                if q>0 and t<f['eat']+.3: star(c,430+k*110,500,44*back(q/.3)*ease((f['eat']+.3-t)/.2),(1,1,1),1,.2*sin(t*5+k));star(c,430+k*110,500,34*back(q/.3)*ease((f['eat']+.3-t)/.2),(1,.80,.15),1,.2*sin(t*5+k))
        else:
            w=f['word'];sz=250 if len(w)<7 else 190;tw=sum(adv(c,ch,sz) for ch in w)*1.05;x=540-tw/2
            for k,ch in enumerate(w):
                a=adv(c,ch,sz)*1.05;q=t-f['turn']-.25-k*.05;fc=WC.get(f['col']) or RB[k%6]
                if q>0: text(c,ch,x+a/2,370+14*sin(t*7+k*.8),sz,fc,.06*sin(t*5+k),max(.01,back(q/.35)*ease((f['end']+.75-t)/.15)))
                x+=a
def surf(): S=C.ImageSurface(C.FORMAT_RGB24,W,H);return S,C.Context(S)
if __name__=='__main__':
    BG=background();S,c=surf()
    if sys.argv[2]=='stills':
        for t in map(float,sys.argv[3:]): frame(c,BG,t);S.write_to_png(f'/tmp/s_{t:05.2f}.png')
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b): frame(c,BG,i/FPS);S.flush();p.stdin.write(bytes(S.get_data()))
        p.stdin.close();assert p.wait()==0;import os;os.rename(o+'.tmp.mp4',o)
