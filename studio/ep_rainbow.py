from kit import *
W,H=1920,1080
CN=['red','orange','yellow','green','blue','purple']
def script():
    a=Audio(seed=52,bpm=104,key=3,mood='play')
    a.mark('rain').fx('rain').say('narrator','Drip, drop! Drip, drop! It is raining in the village.',.4)
    a.say('narrator','Kobi and his friend Esi wait under a big leaf.',.5);a.mark('sun').fx('magic');a.say('narrator','Then the sun comes out!',.4)
    a.mark('bow');a.say('esi','Look, Kobi! A rainbow!',.4);a.say('kobi','Oh no! It has lost all its colours!',.4,'lost');a.say('esi',"Let's go and find them!",.3);a.say('kobi','Will you help us?',.7,'help')
    # 1 red: choose
    a.mark('s0').fx('whoosh');a.say('narrator','First, we need red.',.3);a.say('kobi','Can you see something red?',.1,'q0').think(2.6);a.mark('f0').fx('win');a.say('kobi','The tomato! The tomato is red!',.5,'a0')
    # 2 orange: count
    a.mark('s1').fx('whoosh');a.say('narrator','Next, we need orange.',.3);a.say('esi','Look! Oranges! Count with me!',.3)
    for i,n in enumerate(('One','Two','Three')): a.mark(f'o{i}').fx('drop').wait(.4).fx(f'num{i+1}');a.say('esi',n+'!',.4)
    a.mark('f1').fx('win');a.say('kobi','Three round oranges! They are orange!',.5,'a1')
    # 3 yellow: wake the flower
    a.mark('s2').fx('whoosh');a.say('narrator','Now we need yellow. But the sunflower is sleeping.',.3);a.say('kobi',"Let's wake her up! Say, wake up, flower!",.3,'q2').think(2.0);a.say('kobi','Wake up, flower!',.2,'wake');a.mark('f2').fx('win').wait(.8);a.say('kobi','Good morning! The sunflower is yellow!',.5,'a2')
    # 4 green: hide and seek
    a.mark('s3').fx('whoosh');a.say('narrator','Shh. Something green is hiding.',.2).fx('ribbit').wait(.9);a.say('esi','Who says ribbit?',.1,'q3').fx('ribbit',.3).think(2.0);a.mark('f3').fx('pop').fx('win');a.say('kobi','A frog! The frog is green!',.5,'a3')
    # 5 blue: splash
    a.mark('s4').fx('whoosh');a.say('narrator','Down at the river, we look for blue.',.4);a.mark('j0').fx('splash').wait(1.1);a.say('kobi','Did you see that?',.3,'q4').wait(.7);a.mark('f4').fx('splash').fx('win',.2).wait(.8);a.say('kobi','A little blue fish! Splash!',.5,'a4')
    # 6 purple: keep still
    a.mark('s5').fx('whoosh');a.say('narrator','Only one more colour. Purple!',.3);a.say('esi','A butterfly! Stay very, very still.',.2,'q5').wait(2.2);a.mark('f5').fx('win');a.say('kobi','It landed on my nose! The butterfly is purple!',.6,'a5')
    a.mark('fin').fx('whoosh');a.say('kobi','We found all the colours! Say them with me!',.4)
    for i,n in enumerate(CN): a.mark(f'k{i}').fx(f'num{i+1}');a.say('kobi',n.capitalize()+'!',.42)
    a.mark('party').fx('win');a.say('narrator','Hooray! The rainbow is back!',.4);a.say('esi','Thank you for helping us!',.3,'thx');a.say('kobi','Which colour is your favourite?',.8,'fav');a.say('kobi','Bye bye, friends!',.4,'bye');return a
def bow(c,x,y,R,w,fill,a=1):
    for i in range(6):
        r=R-i*w;c.set_line_width(w+1);c.new_path();c.arc(x,y,r,pi,2*pi);g=.90-.05*(i%2);c.set_source_rgba(g,g,g+.02,a*.9);c.stroke()
        if fill[i]>0: c.new_path();c.arc(x,y,r,pi,pi+pi*min(1,fill[i]));c.set_source_rgba(*RB[i],a);c.stroke()
def places():
    L=[]
    G=((.66,.88,.62),(.48,.78,.50));N=((.54,.83,.46),(.24,.60,.33))
    def base(sk=None,far=G,near=N,y=700):
        S,c=canvas(W,H);sky(c,W,H,*( [sk] if sk else []));hill(c,W,H,(y-60,y-140,y+10,y-80),*far,400);return S,c
    S,c=base();baobab(c,220,690,1.1);hut(c,1500,680,1.6);hut(c,1700,690,1.2,(.90,.70,.52),(.72,.48,.24));hill(c,W,H,(790,740,800,750),*N,350);flowers(c,0,W,960,1070,40,2);L.append(S)
    # garden
    S,c=base(((.46,.80,.98),(.80,.95,.96),(1,.97,.84)));hut(c,260,690,1.8);hill(c,W,H,(770,740,770,740),*N,350)
    for k in range(5): c.set_source_rgb(.52,.34,.22);ell(c,1000+190*k,900,86,24);c.fill()
    c.set_source_rgb(.80,.62,.42)
    for k in range(14): c.rectangle(860+k*80,660,18,110);c.fill()
    c.rectangle(850,690,1070,14);c.rectangle(850,735,1070,14);c.fill();flowers(c,0,W,980,1070,34,3);L.append(S)
    # market
    S,c=base(((1,.80,.56),(1,.90,.70),(1,.96,.86)),((.94,.84,.64),(.86,.72,.50)),y=720);hut(c,180,700,1.7,(.98,.82,.72),(.60,.36,.30));hut(c,1790,700,1.7,(.80,.88,.78),(.80,.52,.26));hill(c,W,H,(800,780,800,780),(.94,.80,.58),(.80,.62,.40),350)
    c.set_source_rgb(.50,.31,.20);c.rectangle(930,380,26,470);c.rectangle(1614,380,26,470);c.fill();c.set_source_rgb(.72,.47,.29);c.rectangle(890,770,790,130);c.fill();c.set_source_rgb(.58,.36,.22);c.rectangle(890,770,790,18);c.fill()
    for k in range(10):
        c.set_source_rgb(*((.90,.24,.26) if k%2 else (1,.97,.90)));c.rectangle(880+k*81,330,81,90);c.fill();c.new_path();c.arc(880+k*81+40.5,420,40.5,0,pi);c.fill()
    L.append(S)
    # sunflower field
    S,c=base(((.40,.76,1),(.78,.94,1),(1,.96,.78)),((.86,.88,.50),(.68,.78,.40)));baobab(c,1720,690,1.2);hill(c,W,H,(780,740,790,750),(.64,.84,.42),(.32,.64,.30),350);flowers(c,0,W,960,1070,60,6);L.append(S)
    # pond grass
    S,c=base(((.56,.84,.90),(.82,.96,.92),(.98,.98,.84)),((.56,.82,.66),(.40,.70,.54)));baobab(c,260,690,1.3);hill(c,W,H,(770,740,770,740),(.48,.80,.46),(.20,.56,.34),350)
    c.set_source_rgb(.42,.76,.90);ell(c,1330,960,520,86);c.fill();c.set_source_rgb(.60,.87,.96);ell(c,1300,945,400,50);c.fill()
    for x,q in((1010,960),(1640,975),(1460,930)): c.set_source_rgb(.26,.62,.34);ell(c,x,q,70,20);c.fill();c.set_source_rgb(1,.72,.84);ell(c,x+10,q-12,20,14);c.fill()
    L.append(S)
    # river
    S,c=base(((.40,.74,.98),(.78,.93,1),(.96,.98,.94)),y=640);hut(c,1650,600,1.4);baobab(c,1300,610,.9);p=C.LinearGradient(0,660,0,1080);p.add_color_stop_rgb(0,.52,.82,.98);p.add_color_stop_rgb(1,.12,.48,.82);c.set_source(p);c.rectangle(0,670,W,H);c.fill()
    c.set_source_rgb(.44,.76,.40);c.move_to(0,760);c.curve_to(300,740,660,800,800,900);c.curve_to(880,960,860,1040,840,1080);c.line_to(0,1080);c.close_path();c.fill();flowers(c,20,640,980,1070,22,9);L.append(S)
    # purple meadow evening
    S,c=base(((.60,.56,.94),(.96,.76,.88),(1,.90,.78)),((.70,.72,.86),(.56,.62,.76)));baobab(c,1640,690,1.3);hut(c,240,690,1.5,(.96,.84,.86),(.60,.40,.58));hill(c,W,H,(780,740,790,750),(.52,.76,.56),(.26,.52,.42),350);flowers(c,0,W,950,1070,70,14);L.append(S)
    L.append(L[0]);return L
def make(T):
    P=places();S0=[T.s0,T.s1,T.s2,T.s3,T.s4,T.s5,T.fin];F=[T.m[f'f{i}'] for i in range(6)];COL=[(-1,'green')]+[(F[i]+.1,CN[i]) for i in range(6)]+[(T.party,'rainbow')]
    COL=[(a,'green' if k=='green' else k) for a,k in COL]
    def draw(c,t):
        n=sum(t>=x for x in S0)
        lt=t-([0]+S0)[n];c.set_source_surface(P[n]);c.paint();mk=T.mouth('kobi',t);me=T.mouth('esi',t)
        if n not in(0,): sun(c,150,150,t,.9)
        if n==0 and t>T.sun: 
            c.save();sun(c,150,150+300*(1-ease((t-T.sun)/1)),t,.9);c.restore()
        clouds(c,W,t,((500,190,1,9),(1250,150,1.2,6),(1750,300,.8,11)))
        if n==0:
            g=1-ease((t-T.sun)/1.2);fill=[0]*6
            if t>T.bow: bow(c,1130,800,560,44,fill,ease((t-T.bow)/.8))
        if n==7:
            fill=[ease((t-T.m[f'k{i}'])/.6) for i in range(6)];rays(c,t,T.party,960,760,1500,RB,4);bow(c,960,860,760,58,fill)
        dy,q=hop(t,[f+.05 for f in F]+[T.party+.1+.8*j for j in range(4)],100);kx,ky,ks=430,930,.80;lk=(.6,-.1);ex,ey=780,930;x={}
        for f in F: rays(c,t,f,1250,640,1100,[(1,1,.8),lerp(PAL[CN[F.index(f)]][2],(1,1,1),.1)],2)
        if n==0: lk=(.3,-.7) if t<T.sun else ((.7,-.6) if t<T.help else (.1,0))
        if n==7: kx=720;ex=1200;ky=850;ey=850;lk=(.1,-.4) if t<T.fav else (.1,0)
        if T.lost<t<T.lost_end: x['big']=1.12
        if n==3 and t<F[2]: lk=(.7,-.2)
        if n==6 and T.q5_end<t<F[5]: lk=(.4,-.2);q=0
        # behind-character props
        if n==1:
            k=t-S0[0]
            for i,(kd,xx) in enumerate((('banana',1040),('tomato',1330),('grapes',1620))):
                z=max(.01,back((k-.5-i*.2)/.4));up=0
                if i==1 and t>F[0]: z*=1.45;up=-60-20*abs(sin((t-F[0])*4))
                fruit(c,kd,xx,770+up+6*sin(t*2+i),z*1.25*(1 if i==1 or t<F[0] else .85),.06*sin(t*2+i))
        if n==2:
            for i in range(3):
                f=(t-T.m[f'o{i}'])/.4
                if f>0: y=440+(700-440)*cl(f)**2;y-=(24*exp(-(f-1)*1.5)*abs(sin((f-1)*4)) if f>1 else 0)+(26*abs(sin(t*5+i)) if t>F[1] else 0);orange(c,1070+215*i,y,1.05,(1-cl(f))*2);f>1 and text(c,str(i+1),1070+215*i,835,84,(1,1,1),0,1,(.13,.42,.86))
        if n==3: 
            o=ease((t-F[2])/.7);sunflower(c,1330,930,1.55,o,t)
            if t<F[2]:
                for j in range(3): z=(t*.5+j/3)%1;text(c,'z',1520+60*z+10*sin(t*3+j),560-190*z,50+50*z,(.36,.46,.80),.2*sin(t*2+j),1)
        if n==4:
            u=back((t-F[3])/.45);wob=.03*sin(t*30) if t<F[3] and (int(t*1.4)%2==0) else .006*sin(t*2)
            if t>F[3]-0: frog(c,1330,850-190*u-40*abs(sin((t-F[3])*5))*(t>F[3]+.5),1.35,.3+.3*sin(t*9),t)
            c.save();c.translate(1330,930);c.rotate(wob);bush(c,0,0,1.15);c.restore()
        if n==5:
            c.set_source_rgba(1,1,1,.35);c.set_line_width(7);c.set_line_cap(C.LINE_CAP_ROUND)
            for i in range(9): xx=900+((i*173+t*40)%1000);yy=740+i*36;c.move_to(xx,yy);c.curve_to(xx+25,yy-12,xx+55,yy+12,xx+80,yy);c.stroke()
            for a0,du,x0,hh,vis in((T.j0,.7,1500,120,.6),(F[4],1.5,1000,440,1.5),(T.a4+1.1,1.4,1050,380,1.4)):
                z=(t-a0)/du
                if 0<z<1:
                    xx=x0+(180 if vis<1 else 620)*z;yy=880-hh*4*z*(1-z);c.save();c.rectangle(0,0,W,890);c.clip();fish(c,xx,yy,vis,-1.0+2.0*z,t);c.restore()
                    for zz,xc in((z,x0),(1-z,x0+(180 if vis<1 else 620))):
                        if zz<.35:
                            for d in range(8): an=-pi*(d+.5)/8;c.set_source_rgba(.85,.96,1,1-zz/.35);ell(c,xc+170*zz*3*cos(an)*vis*.7,885+230*zz*2.2*sin(an)*vis*.7,12,16);c.fill()
        if n==0 and t<T.sun+1.4:
            c.save();c.translate(600,230-500*ease((t-T.sun-.3)/1));c.set_source_rgb(.24,.54,.28);c.set_line_width(26);c.move_to(60,20);c.curve_to(110,250,130,500,90,760);c.stroke();c.set_source_rgb(.30,.70,.34);c.move_to(-520,90);c.curve_to(-380,-130,360,-170,560,110);c.curve_to(300,60,-240,40,-520,90);c.fill();c.set_source_rgb(.20,.56,.28);c.set_line_width(9);c.move_to(-500,86);c.curve_to(-240,-30,260,-50,540,104);c.stroke();c.restore()
        s=state(t,mk,COL,squash=.01*sin(t*2.6)+q,look=lk,wave=max(waving(t,T.help,T.help_end+.4),waving(t,T.bye,T.dur)),**x)
        if n==6 and t<F[5]+3.5: s['blink']=0
        put(c,kx,ky,ks,s,dy)
        jump=-50*abs(sin(t*6)) if t>T.party and t<T.thx else 0;fin=lt<.9 and n in range(1,8);u=ease(lt/.9) if fin else 1
        exx=ex-900*(1-u);eyy=ey-300*(1-u);shadow(c,exx,ey,100);esi(c,exx,eyy+jump,.98,t,me,fly=1 if fin or jump<-8 else 0,flip=-1 if n and n<7 else 1,look=(-.5,-.2) if n<7 else (-.3,-.3))
        if n==0 and t<T.sun+1.4:   # rain and the big leaf
            c.set_source_rgba(.22,.30,.46,.42*g);c.paint();r=random.Random(4);c.set_source_rgba(.78,.90,1,.75*g);c.set_line_width(6);c.set_line_cap(C.LINE_CAP_ROUND)
            for i in range(120):
                xx=r.uniform(0,W+200);yy=(r.uniform(0,H)+t*1300*r.uniform(.8,1.2))%(H+80)-40
                if 90<xx<1130 and yy>250: continue
                c.move_to(xx,yy);c.line_to(xx-8,yy+38);c.stroke()
        if n==6:
            f=F[5];mx,my=kx+(150+30)*ks,ky+dy-(400-50)*ks
            if t<f: z=ease((t-S0[5]-1.2)/(f-S0[5]-1.2));bx_=1500+(mx-1500)*z+90*sin(t*2.1)*(1-z);by_=420+(my-420)*z+70*cos(t*2.7)*(1-z)
            else: bx_,by_=mx,my+4*sin(t*3)
            if t>S0[5]+.6: butterfly(c,bx_,by_,1.15 if t<f else .85,t if t<f else t*.35)
        # rainbow tracker
        if 1<=n<=6:
            c.save();c.translate(1725,210);c.set_source_rgba(1,1,1,.86);c.new_path();c.arc(0,0,168,pi,2*pi);c.line_to(168,30);c.line_to(-168,30);c.close_path();c.set_line_join(C.LINE_JOIN_ROUND);c.fill();bow(c,0,8,140,17,[ease((t-F[i]-.5)/.8) for i in range(6)]);c.restore()
        # words
        big_word(c,'THE LOST RAINBOW',960,120,120,t,.3,4.6) if n==0 else None
        if n==0: say_text(c,'Oh no!',1130,260,150,PINK,t,T.lost,T.lost_end+.3)
        TX=1130;Q=[('Find RED!',T.q0,F[0]),('Count!',S0[1]+1.8,T.o0),('Wake up, flower!',T.q2+.8,F[2]),('Ribbit?',T.q3,F[3]),('Splash!',T.j0,T.q4),('Shh... stay still',T.q5+1,F[5])]
        for w,a,b in Q: say_text(c,w,TX-(60 if len(w)>12 else 0),130,108 if len(w)>12 else 130,BLUE,t,a,b)
        for i in range(3): 
            if n==2: say_text(c,('One','Two','Three')[i],TX,170,170,RB[i+3],t,T.m[f'o{i}']+.35,(T.m[f'o{i+1}'] if i<2 else F[1]))
        for i,w in enumerate(('RED','ORANGE','YELLOW','GREEN','BLUE','PURPLE')):
            big_word(c,w,TX,160,190,t,F[i]+.2,(S0[i+1])-.05,RB[i]);confetti(c,t,F[i],1280,600,i,34,[RB[i],lerp(RB[i],(1,1,1),.5),(1,1,1)],760)
            if n==7: say_text(c,w,960,985,170,RB[i],t,T.m[f'k{i}'],T.m[f'k{i+1}'] if i<5 else T.party)
        if n==7:
            say_text(c,'Say the colours!',960,985,140,BLUE,t,T.fin+.4,T.k0);big_word(c,'HOORAY!',960,985,180,t,T.party,T.fav);confetti(c,t,T.party,960,500,8,70,None,1100);confetti(c,t,T.party+1.5,960,500,9,70,None,1100)
            say_text(c,'What is YOUR',470,985,88,BLUE,t,T.fav,T.bye);say_text(c,'favourite colour?',1190,985,96,PINK,t,T.fav+.2,T.bye);say_text(c,'Bye bye!',960,985,170,GREEN,t,T.bye)
        # soft wipe between places
        for x0 in S0:
            d=t-x0
            if -.3<d<.35:
                z=1-abs(d-.0)/.35;c.set_source_rgba(1,1,1,cl(z*1.2));c.paint()
    return draw
if __name__=='__main__': run('kobi-story-001-lost-rainbow',W,H,script,make)
