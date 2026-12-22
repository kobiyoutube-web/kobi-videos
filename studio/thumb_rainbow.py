from kit import *
S,c=canvas(1280,720);sky(c,1280,720);hill(c,1280,720,(560,500,570,520),(.54,.83,.46),(.24,.60,.33),300)
for i in range(6): c.set_line_width(48);c.new_path();c.arc(820,640,560-i*46,pi,2*pi);c.set_source_rgb(*(RB[i] if i<3 else (.88,.88,.92)));c.stroke()
put(c,850,670,.72,state(.5,.9,((-1,'yellow'),),look=(-.3,-.3)));esi(c,1130,680,.95,.6,.6,look=(-.5,-.2))
text(c,'LOST',300,180,190,PINK,-.05);text(c,'RAINBOW?',335,370,132,BLUE,-.03);S.write_to_png('../art/thumb-story-001.png')
