from kit import *
W,H=1080,1920
N=['One','Two','Three','Four','Five']
def script():
    a=Audio(seed=11,bpm=116,key=2,mood='play');a.fx('pop')
    a.say('kobi',"Mangoes! Let's count them!",.2)
    for i,n in enumerate(N): a.mark(f'd{i}').fx('drop').wait(.42).fx('thud').fx(f'num{i+1}');a.say('kobi',n+'!',.38,f'n{i}')
    a.say('kobi','Five yummy mangoes!',.2,'five');a.mark('steal').fx('whoosh').wait(1.1)
    a.say('kobi','Hey! Where did one go?',.3,'hey');a.say('kobi','How many are left?',.3,'left').think(1.7)
    for i in range(4): a.fx(f'num{i+1}').say('kobi',N[i]+'!',.18,f'c{i}')
    a.say('kobi','Four mangoes!',.3,'four');a.mark('back').fx('whoosh').wait(.7);a.say('esi','Sorry, Kobi! Here you are!',.15,'sorry').mark('drop5').fx('thud',.35).wait(.6)
    a.say('kobi','Four, and one more, makes',.2,'makes').think(1.7).mark('win').fx('win');a.say('kobi','Five!',.5,'w5');a.say('esi',"Let's eat them together!",.3,'tog');a.say('kobi','Bye bye, friends!',.3,'bye');return a
def make(T):
    B,c=canvas(W,H);sky(c,W,H,((.36,.78,.98),(.80,.95,.98),(1,.96,.82)));hill(c,W,H,(980,900,1000,930),(.70,.88,.62),(.52,.80,.52));hut(c,900,1010,1.5);baobab(c,120,1010,.7);hill(c,W,H,(1110,1060,1090,1050),(.56,.83,.46),(.26,.62,.34))
    # mango tree crown
    c.set_source_rgb(.50,.34,.24);c.move_to(930,0);c.curve_to(900,200,960,500,880,1385);c.line_to(1080,1400);c.line_to(1080,0);c.close_path();c.fill()
    r=random.Random(2)
    for sh in(.72,.86,1):
        for i in range(17): x=i*70-20;c.set_source_rgb(.22*sh,.60*sh,.28*sh);ell(c,x,60+190*sh*.5*(1+.3*sin(i*1.9))+(1-sh)*190,92,86);c.fill()
    for i in range(46): leaf(c,r.uniform(0,W),r.uniform(20,230),r.uniform(0,6),58,(.36,.74,.36))
    # table
    c.set_source_rgb(.42,.25,.16);c.rectangle(90,1440,46,330);c.rectangle(944,1440,46,330);c.fill();p=C.LinearGradient(0,1390,0,1480);p.add_color_stop_rgb(0,.80,.55,.34);p.add_color_stop_rgb(1,.58,.36,.22);c.set_source(p);c.rectangle(40,1392,1000,66);c.fill()
    cols=[(.98,.76,.12),(.10,.52,.28),(.82,.14,.16),(.10,.10,.13)]
    for i in range(34): c.set_source_rgb(*cols[i%4]);c.rectangle(40+i*30,1458,30,34);c.fill();c.set_source_rgb(*cols[(i+2)%4]);c.rectangle(48+i*30,1468,14,14);c.fill()
    flowers(c,0,W,1560,1890,40,8)
    sx=[160+190*i for i in range(5)];hx=[150,360,560,740,900]
    def draw(c,t):
        c.set_source_surface(B);c.paint();clouds(c,W,t,((200,640,.9,9),(760,560,.7,6)));mk=T.mouth('kobi',t);me=T.mouth('esi',t)
        rays(c,t,T.win,540,700,900,RB,2.4)
        dy,q=hop(t,(.1,T.five,T.win+.05),110);sad=T.hey<t<T.left
        look=(0,-.5) if t<T.n4 else ((.5,.5) if T.hey<t<T.c0 else (.1,.1))
        if T.back<t<T.makes: look=(.7,-.4)
        put(c,390,1400,.80,state(t,mk,((-1,'green'),(T.five,'yellow'),(T.hey,'green'),(T.win,'orange')),squash=.01*sin(t*2.6)+q,look=look,wave=max(waving(t,.3,2),waving(t,T.bye,T.dur)),big=1.12 if T.hey<t<T.hey+1.2 else 1,tilt=.10*sin(t*4) if T.think0<t<T.c0 else 0),dy)
        c.set_source_surface(B);c.rectangle(0,1388,W,120);c.fill()
        # Esi's flight
        def fly(a,b,x0,y0,x1,y1): u=ease((t-a)/(b-a));return x0+(x1-x0)*u,y0+(y1-y0)*u-120*sin(u*pi)
        ex=None;carry=0;s=T.steal
        if s<t<s+1.3:
            if t<s+.6: ex=fly(s,s+.6,1200,700,sx[4]+10,1290)
            else: ex=fly(s+.6,s+1.3,sx[4]+10,1290,1250,300);carry=1
        elif t>T.back:
            if t<T.drop5: ex=fly(T.back,T.back+.8,1200,500,890,1010);carry=1
            else: ex=(890,1010)
        for i in range(5):
            f=(t-T.m[f'd{i}'])/.42
            if f<0: mango(c,hx[i],300+8*sin(t*2+i),.92,.06*sin(t*2+i));continue
            if i==4 and t>s+.6:
                if t<T.drop5: continue
                f=(t-T.drop5)/.35;x=lerp((880,),(sx[4],),cl(f))[0];y=1090+(1318-1090)*cl(f)**2
            else: x=hx[i]+(sx[i]-hx[i])*cl(f);y=300+(1318-300)*cl(f)**2
            if f>1: y-=26*exp(-(f-1)*1.6)*abs(sin((f-1)*4))
            on=any(k in T.m and T.m[k]<t<T.m[k]+.45 for k in(f'n{i}',f'c{i}'));mango(c,x,y,1.12 if on else .92,(1-cl(f))*2)
            vis=(T.m[f'n{i}']<t<T.steal) or (T.m.get(f'c{i}',1e9)<t) or (i==4 and t>T.win)
            if vis: text(c,str(i+1),x,y+150 if False else 1478,92,(1,1,1),0,1,(.13,.42,.86))
        if ex: esi(c,ex[0],ex[1]+150,.88,t,me,fly=1,flip=1);
        if ex and carry: mango(c,ex[0],ex[1]+190,.92,.2*sin(t*9))
        # numbers and words
        for i in range(5):
            a=T.m[f'n{i}'];z=T.m[f'n{i+1}']-.4 if i<4 else T.five
            if a<t<z: rays(c,t,a,540,520,420,[(1,1,.8)],.9);text(c,str(i+1),540,540,330,RB[i],.05*sin(t*6),pop(t,a,z))
        say_text(c,'Count with',540,470,120,BLUE,t,.15,T.d0+.2);big_word(c,'KOBI!',540,630,200,t,.4,T.d0+.2,GREEN)
        big_word(c,'5 MANGOES!',540,540,140,t,T.five+.1,T.steal+.4)
        say_text(c,'Oh no!',540,540,170,PINK,t,T.hey,T.left);say_text(c,'How many now?',540,540,130,BLUE,t,T.left,T.c0)
        for i in range(4):
            a=T.m[f'c{i}'];z=T.m[f'c{i+1}'] if i<3 else T.four
            if a<t<z: text(c,str(i+1),540,540,300,RB[i],.05*sin(t*6),pop(t,a,z,.08))
        big_word(c,'4',540,540,330,t,T.four,T.back+.5,RB[3])
        if T.makes<t<T.win: say_text(c,'4 + 1 = ?',540,540,190,BLUE,t,T.makes,T.win)
        big_word(c,'4+1=5!',540,540,190,t,T.win,T.bye);confetti(c,t,T.win,540,700,4,44);say_text(c,'Bye bye!',540,540,180,GREEN,t,T.bye)
    return draw
if __name__=='__main__': run('kobi-short-002-counting-mangoes',W,H,script,make)
