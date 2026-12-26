import cairo
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1280,720); c=cairo.Context(s)
c.set_source_rgb(0.012,0.004,0.024); c.paint()
def img(p,x,y,k):
    i=cairo.ImageSurface.create_from_png(p); c.save(); c.translate(x,y); c.scale(k,k); c.set_source_surface(i,0,0); c.paint(); c.restore()
img('shots/block/047.png',40,-95,1.75)
g=cairo.LinearGradient(0,0,900,0); g.add_color_stop_rgba(0,0.01,0.0,0.02,0.98); g.add_color_stop_rgba(0.6,0.01,0,0.02,0.85); g.add_color_stop_rgba(1,0,0,0,0)
c.set_source(g); c.rectangle(0,0,900,720); c.fill()
c.select_font_face('Inter',0,1)
def word(t,x,y,size,col):
    c.set_font_size(size); c.move_to(x,y); c.text_path(t); c.set_source_rgb(0,0,0); c.set_line_width(14); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
word('"IT\'S JUST',50,190,112,(1,1,1))
word('HEARTBURN..."',50,315,96,(1,.82,.08))
c.set_source_rgb(.86,.05,.08); c.rectangle(40,420,700,210); c.fill()
word('IT WAS A',70,505,72,(1,1,1))
word('HEART ATTACK',70,600,84,(1,1,1))
# circle and arrow on the blocked artery
bx,by=40+506*1.75,-95+270*1.75
c.set_source_rgb(1,.85,.05); c.set_line_width(11); c.arc(bx,by,62,0,6.3); c.stroke()
ax,ay=bx+210,by-190
c.set_line_width(20); c.set_line_cap(1); c.move_to(ax,ay); c.line_to(bx+75,by-55); c.stroke()
c.move_to(bx+52,by-35); c.line_to(bx+75,by-100); c.line_to(bx+120,by-48); c.close_path(); c.fill()
s.write_to_png('/home/user/YouTube_Pilot/LongForm/1_Thumbnail_v2.png')
