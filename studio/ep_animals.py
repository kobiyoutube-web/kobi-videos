from kit import *
W,H=1080,1920
A=[('cow','moo','A cow! A cow says moo!','COW'),('goat','bleat','A goat! A goat says meh!','GOAT'),('hen','cluck','A rooster! Cock a doodle doo!','ROOSTER'),('lion','roar','','LION')]
def ear(c,x,y,rx,ry,a,o,i):
    c.set_source_rgb(*o);ell(c,x,y,rx,ry,a);c.fill();c.set_source_rgb(*i);ell(c,x,y,rx*.6,ry*.6,a);c.fill()
def head(c,k,x,y,s,m,t,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if k=='cow':
        for q in(-1,1): c.set_source_rgb(.96,.88,.70);c.move_to(q*62,-120);c.curve_to(q*80,-190,q*130,-190,q*128,-226);c.curve_to(q*160,-170,q*130,-120,q*100,-96);c.fill();ear(c,q*165,-66,62,32,q*.3,(.30,.20,.16),(1,.70,.70))
        ball(c,0,-20,150,(1,.98,.95),(.86,.82,.80));c.save();ell(c,0,-20,150,150);c.clip();c.set_source_rgb(.30,.20,.16);ell(c,-92,-70,84,92,.3);c.fill();ell(c,120,60,60,50);c.fill();c.restore()
        c.set_source_rgb(1,.72,.72);ell(c,0,66,118,74);c.fill();c.set_source_rgb(.75,.36,.40);ell(c,-46,46,13,17);c.fill();ell(c,46,46,13,17);c.fill();dot_eye(c,-60,-46,34);dot_eye(c,60,-46,34);smile(c,0,84,66,m)
    elif k=='goat':
        for q in(-1,1): c.set_source_rgb(.62,.50,.38);c.move_to(q*36,-130);c.curve_to(q*40,-230,q*110,-260,q*150,-220);c.curve_to(q*110,-215,q*90,-170,q*84,-110);c.fill();ear(c,q*150,-20,70,30,q*.7,(.80,.62,.44),(1,.78,.72))
        ball(c,0,-40,130,(.90,.74,.56),(.72,.52,.36));c.set_source_rgb(.90,.74,.56);ell(c,0,50,88,100);c.fill();c.set_source_rgb(1,.94,.84);ell(c,0,72,72,70);c.fill()
        c.set_source_rgb(1,.96,.90);c.move_to(-34,130);c.curve_to(-26,190,-6,200,0,226);c.curve_to(6,200,26,190,34,130);c.fill();c.set_source_rgb(.45,.26,.24);ell(c,0,36,26,18);c.fill();dot_eye(c,-54,-56,33);dot_eye(c,54,-56,33);smile(c,0,82,54,m)
    elif k=='hen':
        c.set_source_rgb(.92,.18,.20)
        for q,r in((-52,46),(0,58),(52,46)): ell(c,q,-160,34,r);c.fill()
        ball(c,0,-20,140,(1,.62,.24),(.86,.36,.10));c.set_source_rgb(1,.80,.42);ell(c,0,86,120,70);c.fill()
        c.set_source_rgb(.92,.18,.20);ell(c,-20,86,22,40);c.fill();ell(c,20,86,22,40);c.fill()
        dot_eye(c,-58,-44,34);dot_eye(c,58,-44,34);o=30*m;c.set_source_rgb(.86,.46,.05);c.move_to(-40,16);c.line_to(0,56+o*1.6);c.line_to(40,16);c.fill();c.set_source_rgb(1,.80,.18);c.move_to(-48,18);c.curve_to(-30,-26,30,-26,48,18);c.line_to(0,48-o*.3);c.close_path();c.fill()
    else:
        for i in range(16): a=i*pi/8;c.set_source_rgb(*((.76,.38,.10) if i%2 else (.86,.48,.14)));ell(c,172*cos(a),-20+172*sin(a),62,62);c.fill()
        for q in(-1,1): ear(c,q*110,-140,42,42,0,(.98,.74,.34),(1,.62,.5))
        ball(c,0,-20,154,(1,.80,.38),(.94,.62,.22));c.set_source_rgb(1,.95,.84);ell(c,-36,50,52,44);c.fill();ell(c,36,50,52,44);c.fill();dot_eye(c,-62,-48,35);dot_eye(c,62,-48,35)
        c.set_source_rgb(.36,.14,.12);c.move_to(-28,8);c.curve_to(-20,-6,20,-6,28,8);c.curve_to(16,34,-16,34,-28,8);c.fill();smile(c,0,72,80,m)
    c.restore()
def script():
    a=Audio(seed=23,bpm=108,key=-2,mood='bright');a.V['hen']=('af_nova',.8,1.45);a.fx('pop')
    a.say('kobi','Shh! Listen! Who is hiding?',.35,'intro')
    for i,(k,snd,line,w) in enumerate(A):
        a.mark(f'r{i}').fx('rustle').wait(.75).mark(f's{i}')
        if k=='hen': a.say('hen','Cock a doodle doo!',.35)
        else: a.fx(snd).wait(1.65 if k!='goat' else 1.2)
        if k!='lion': a.say('kobi',['Who is that?','And who is this?','Hmm! Who says that?'][i],.1).think(1.8);a.mark(f'p{i}').fx('pop').fx('magic').wait(.25);a.say('kobi',line,.35);a.mark(f'x{i}').wait(.45)
        else: a.mark('p3',-1.0);a.say('kobi','Eek! A lion!',.35,'eek');a.say('lion','Hello, Kobi! Do you want to play?',.3,'hello');a.say('kobi','Oh! A friendly lion! Yes!',.3,'yes')
    a.mark('all').fx('win');a.say('kobi','Which animal do you like?',.3,'which');a.say('kobi','Bye bye, friends!',.3,'bye');return a
def make(T):
    B,c=canvas(W,H);sky(c,W,H,((.98,.72,.48),(1,.88,.66),(1,.96,.84)));hill(c,W,H,(960,1010,900,980),(.86,.84,.52),(.62,.74,.42));hut(c,200,1010,1.9);hut(c,470,1000,1.35,(.90,.70,.52),(.72,.48,.24));baobab(c,900,1010,1.0);hill(c,W,H,(1180,1130,1170,1120),(.66,.80,.40),(.34,.62,.30))
    c.set_source_rgb(.93,.78,.56);c.move_to(0,1500);c.curve_to(400,1420,700,1520,1080,1440);c.line_to(1080,1560);c.curve_to(700,1640,400,1540,0,1620);c.close_path();c.fill();flowers(c,0,W,1650,1890,34,12)
    bx,by=720,1420
    def draw(c,t):
        c.set_source_surface(B);c.paint();sun(c,890,210,t,1.05);clouds(c,W,t,((160,560,.9,8),(700,640,.7,6)));mk=T.mouth('kobi',t)
        for i in range(4):
            if i<3 and T.m[f'p{i}']<t<T.m[f'x{i}']: rays(c,t,T.m[f'p{i}'],bx,940,620,[(1,1,.75),(1,.95,.6)],2.2)
        rays(c,t,T.all,540,1000,1000,RB,2.6)
        for i,(k,snd,line,w) in enumerate(A):
            r0=T.m[f'r{i}'];s0=T.m[f's{i}'];p=T.m[f'p{i}'];x1=T.m.get(f'x{i}',1e9)
            if t<r0+.3 or t>x1+.5: 
                continue
            u=.42*ease((t-r0-.3)/.4)+.58*back((t-p)/.4);u*=1-ease((t-x1)/.4)
            snd_on=s0<t<s0+(1.5 if k!='goat' else 1.0);m=0
            if k=='hen': m=T.mouth('hen',t)
            elif snd_on: m=.6+.4*sin(t*20)
            if k=='lion': m=max(m,T.mouth('lion',t))
            c.save();c.rectangle(0,0,W,by-70);c.clip();head(c,k,bx+(10*sin(t*40) if snd_on else 0),by+110-600*u,1.12,m,t,.05*sin(t*3));c.restore()
        wob=.03*sin(t*38) if any(T.m[f'r{i}']<t<T.m[f'r{i}']+.75 for i in range(4)) else .006*sin(t*2)
        c.save();c.translate(bx,by+6);c.rotate(wob);bush(c,0,0,1.12);c.restore()
        fr=T.p3<t<T.hello+1.2;dy,q=hop(t,(.1,T.p3+.05,T.yes+.1,T.all),120)
        lk=(.7,-.1) if t<T.which else (.1,0)
        put(c,275,1560,.66,state(t,mk,((-1,'green'),(T.p3,'yellow'),(T.yes,'orange'),(T.all,'rainbow')),squash=.01*sin(t*2.6)+q+(.04*sin(t*50) if fr else 0),look=lk,big=1.15 if fr else 1,wave=waving(t,T.bye,T.dur),tilt=.05*sin(t*3)),dy)
        say_text(c,"Who's",540,330,170,BLUE,t,.15,T.r0+.3);say_text(c,'hiding?',540,520,200,PINK,t,.4,T.r0+.3)
        SW=['Moo!','Meh!','Cock-a-doodle-doo!','ROAR!']
        for i in range(4):
            s0=T.m[f's{i}'];p=T.m[f'p{i}'];e=s0+1.7 if i<3 else T.eek
            say_text(c,SW[i],560,440,(210,210,112,230)[i],[BLUE,(.80,.45,.12),(.90,.20,.20),(.86,.42,.05)][i],t,s0,e,.03*sin(t*30))
            if i<3:
                th=T.m[f'think{i}'];say_text(c,'Who is it?',540,360,160,BLUE,t,e+.05,p)
                for k in range(3):
                    z=t-th-.2-k*.5
                    if z>0 and t<p: star(c,430+k*110,540,48*back(z/.3),(1,1,1));star(c,430+k*110,540,37*back(z/.3),(1,.70,.10))
                big_word(c,A[i][3],540,420,(260,250,190)[i],t,p+.2,T.m[f'x{i}']+.35);confetti(c,t,p,bx,900,i,26)
        big_word(c,'LION!',540,420,260,t,T.eek,T.which,(.90,.46,.06));say_text(c,'Which one',540,350,150,BLUE,t,T.which,T.bye);say_text(c,'do YOU like?',540,520,150,PINK,t,T.which+.25,T.bye);say_text(c,'Bye bye!',540,430,200,GREEN,t,T.bye);confetti(c,t,T.all,540,900,9,50)
    return draw
if __name__=='__main__': run('kobi-short-003-animal-sounds',W,H,script,make)
