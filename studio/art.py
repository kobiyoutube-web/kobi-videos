import sys;sys.argv=['x','ep1'];from scene import *
b=dict(t=1.05,col='green',prev='green',sweep=1,head=(0,0,0),mouth=.8,lookL=(.1,-.1),lookR=(.15,-.1),blink=0)
S=C.ImageSurface(C.FORMAT_RGB24,800,800);c=C.Context(S);p=C.RadialGradient(400,380,40,400,400,560);p.add_color_stop_rgb(0,1,.93,.55);p.add_color_stop_rgb(1,1,.72,.15);c.set_source(p);c.paint()
c.save();c.translate(400,430)
for k in range(16): c.rotate(pi/8);c.set_source_rgba(1,1,1,.22);c.move_to(0,0);c.line_to(-60,-700);c.line_to(60,-700);c.close_path();c.fill()
c.restore();c.save();c.translate(190,860);c.scale(1.12,1.12);kobi(c,b);c.restore();S.write_to_png('out/Kobi profile picture.png')
BG=background();S=C.ImageSurface(C.FORMAT_RGB24,2048,1152);c=C.Context(S)
c.save();c.scale(2048/1080,2048/1080);c.set_source_surface(BG,0,-660);c.paint();c.restore()
for x,y,s in((300,170,1.5),(1700,150,1.7),(1050,110,1)): cloud(c,x,y,s)
# all key art sits in the central 1235x338 area that phones show
text(c,'KOBI',1085,480,180,(.20,.66,.26),-.02);text(c,'the Chameleon',1085,608,80,(.13,.42,.86));text(c,'Colours, counting and fun!',1085,700,46,(.90,.22,.45))
for x,col,sc,y,z in((620,'green',.47,735,.8),(1600,'rainbow',.42,735,.5),(210,'yellow',.42,860,0),(1945,'purple',.42,860,0)):
    c.save();c.translate(x,y);c.scale(sc if x<1300 else -sc,sc);kobi(c,{**b,'col':col,'mouth':z,'wave':1 if col=='green' else 0,'t':1.05});c.restore()
S.write_to_png('out/Kobi banner.png')
