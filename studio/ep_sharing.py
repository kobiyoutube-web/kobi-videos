from kit import *
W,H=1080,1920
def script():
    a=Audio(seed=37,bpm=92,key=0,mood='gentle');a.fx('pop')
    a.say('kobi','Yum! A big, juicy watermelon!',.2,'yum');a.say('kobi','All for me!',.4,'allme')
    a.mark('fly').fx('whoosh').wait(1.0);a.say('esi','Hello, Kobi.',.2,'hello').fx('rumble').mark('rum').wait(1.0);a.say('esi','My tummy is so hungry.',.4,'hungry')
    a.say('kobi','Oh no. Esi is sad.',.3,'sad');a.say('kobi','What should I do?',.1,'what').think(1.9)
    a.mark('idea').fx('magic');a.say('kobi',"I know! Let's share!",.3,'share');a.mark('cut').fx('crack').fx('pop',.1).wait(.7)
    a.say('kobi','One for you, and one for me!',.3,'one');a.say('esi','Thank you, Kobi!',.2,'thanks');a.mark('eat').fx('munch').fx('munch',.9).wait(2.0)
    a.mark('glow').fx('win');a.say('kobi','Wow! Sharing makes me feel warm and happy!',.35,'wow');a.say('esi','Who do you like to share with?',.4,'who');a.say('kobi','Bye bye, friends!',.3,'bye');return a
def make(T):
    B,c=canvas(W,H);sky(c,W,H,((.46,.70,.98),(.86,.90,1),(1,.92,.86)));hill(c,W,H,(980,900,1040,950),(.66,.86,.80),(.48,.76,.66));baobab(c,540,1010,1.25);hut(c,900,1030,1.3,(.96,.80,.74),(.74,.42,.36));hill(c,W,H,(1130,1090,1140,1070),(.60,.84,.52),(.30,.64,.38))
    c.save();c.translate(540,1450);c.scale(1,.30);cols=[(.98,.76,.12),(.10,.52,.28),(.82,.14,.16),(.98,.93,.82)]
    for i,r in enumerate((470,430,390,350,150,110)): c.set_source_rgb(*cols[i%4]);ell(c,0,0,r,r);c.fill()
    c.restore();flowers(c,0,W,1640,1890,36,21)
    def draw(c,t):
        c.set_source_surface(B);c.paint();sun(c,170,220,t,1);clouds(c,W,t,((620,300,1,8),(900,610,.7,5)));mk=T.mouth('kobi',t);me=T.mouth('esi',t)
        rays(c,t,T.idea,340,1000,700,[(1,1,.7)],1.6);rays(c,t,T.glow,540,1050,1100,[(1,.75,.85),(1,.9,.7)],3.5)
        sad=T.sad<t<T.idea;dy,q=hop(t,(.1,T.idea+.05,T.glow),110);eat=T.eat<t<T.glow
        lk=(.4,.6) if t<T.fly+.4 else (.75,.0)
        if T.what_end<t<T.idea: z=t-T.what_end;lk=(.8*sin(z*3.2),-.6)
        if t>T.who: lk=(.1,0)
        st=state(t,mk,((-1,'green'),(T.sad,'blue'),(T.idea,'yellow'),(T.glow,'pink')),squash=.01*sin(t*2.6)+q,look=lk,sad=sad,wave=waving(t,T.bye,T.dur),tilt=.07 if sad else 0,big=1.12 if T.idea<t<T.cut else 1)
        if eat: st['puff']=1
        put(c,305,1400,.72,st,dy)
        if t>T.fly:
            u=ease((t-T.fly)/1.0);x=1250+(850-1250)*u;y=500+(1395-500)*u;f=u<.98;jump=-60*abs(sin((t-T.glow)*6)) if T.glow<t<T.glow+2.1 else 0
            shadow(c,850,1400,110*u);esi(c,x,y+jump,1.12,t,max(me,.5+.5*sin(t*18) if eat else 0),mood='sad' if t<T.idea else 'happy',fly=1 if f or jump<-8 else 0,look=(-.6,.3) if t<T.idea else (-.4,0))
        # melon
        if t<T.cut: 
            z=1+.04*exp(-(t)*2)*sin(t*20);melon(c,560,1400,1.0*z)
        elif t<T.bye+9:
            u=back((t-T.cut)/.5);k=1-.75*ease((t-T.eat)/1.9)
            if k>.27:
                melon(c,560-90*u,1420,.74*k+.08,1);melon(c,560+100*u,1420,.74*k+.08,1)
        if T.fly<t<T.glow and T.rum<t<T.hungry_end:
            for j in range(3): c.set_source_rgba(1,1,1,.8*(1-((t*1.5+j/3)%1)));c.set_line_width(8);c.new_path();c.arc(840,1300,130+90*((t*1.5+j/3)%1),2.6,3.7);c.stroke()
        if T.idea<t<T.cut:
            c.save();c.translate(470,640);c.scale(back((t-T.idea)/.4),back((t-T.idea)/.4));c.set_source_rgba(1,.95,.5,.45);ell(c,0,0,118,118);c.fill();c.set_source_rgb(1,.86,.25);ell(c,0,-8,66,66);c.fill();c.rectangle(-30,40,60,34);c.fill();c.set_source_rgb(.6,.6,.68);c.rectangle(-28,70,56,30);c.fill();c.restore()
        if t>T.glow:
            r=random.Random(3)
            for i in range(22):
                z=((t-T.glow)*.28+r.random())%1;x=r.uniform(60,1020)+30*sin(t*2+i);al=min(1,(t-T.glow)*1.5)*sin(z*pi)
                heart(c,x,1350-900*z,r.uniform(18,42),r.choice([(.98,.32,.45),(1,.55,.65),(1,.72,.3)]),al)
        big_word(c,'WATERMELON!',540,400,122,t,T.yum+.3,T.allme,(.92,.22,.30));say_text(c,'All for me!',540,400,170,GREEN,t,T.allme,T.fly+.3)
        say_text(c,"I'm hungry",540,400,165,BLUE,t,T.hungry,T.sad);say_text(c,'What should',540,320,150,BLUE,t,T.what,T.idea);say_text(c,'Kobi do?',540,490,170,PINK,t,T.what+.2,T.idea)
        big_word(c,'SHARE!',540,400,240,t,T.share+.4,T.one);say_text(c,'1 for you',540,320,150,PINK,t,T.one,T.thanks);say_text(c,'1 for me',540,490,150,GREEN,t,T.one+.8,T.thanks);say_text(c,'Thank you!',540,400,180,BLUE,t,T.thanks,T.eat+.3);say_text(c,'Yum yum!',540,400,190,(.92,.22,.30),t,T.eat+.35,T.glow)
        say_text(c,'Sharing',540,320,190,PINK,t,T.glow,T.who);say_text(c,'feels good!',540,500,170,(.96,.50,.10),t,T.glow+.3,T.who);say_text(c,'Who do YOU',540,320,150,BLUE,t,T.who,T.bye);say_text(c,'share with?',540,490,150,PINK,t,T.who+.2,T.bye);say_text(c,'Bye bye!',540,400,200,GREEN,t,T.bye)
    return draw
if __name__=='__main__': run('kobi-short-004-sharing',W,H,script,make)
