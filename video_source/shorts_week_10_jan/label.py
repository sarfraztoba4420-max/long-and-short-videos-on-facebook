import cairo,math,random
def bolt(c,x,y,s): 
    P=[(.10,-1),(-.55,.12),(-.06,.12),(-.22,1),(.52,-.22),(.04,-.22),(.36,-1)]; c.new_path(); [c.line_to(x+a*s,y+b*s) for a,b in P]; c.close_path()
def txt(c,s,x,y,sz,col): c.select_font_face('Inter Display Black',0,1); c.set_font_size(sz); e=c.text_extents(s); c.move_to(x-e.x_advance/2,y); c.set_source_rgb(*col); c.show_text(s)
W=2048
for n in('energy','soda'):
    H=1380 if n=='energy' else 1040
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); r=random.Random(2)
    g=cairo.LinearGradient(0,0,0,H); a,b=((.02,.02,.03),(.05,.06,.09)) if n=='energy' else ((.96,.36,.05),(.80,.10,.04)); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b); c.set_source(g); c.paint()
    for k in range(2):
        x=W*(k+.5)/2
        if n=='energy':
            for i in range(26): xx=x-512+i*41; c.set_source_rgba(.65,1,.05,.05+.05*(i%3)); c.move_to(xx,H); c.line_to(xx+340,0); c.line_to(xx+352,0); c.line_to(xx+12,H); c.fill()
            bolt(c,x,560,430); c.set_source_rgb(.72,1,.04); c.fill(); txt(c,'ENERGY',x,1180,138,(1,1,1)); txt(c,'16 FL OZ',x,1285,58,(.72,1,.04))
        else:
            for i in range(70): q=r.uniform(8,46); c.arc(x+r.uniform(-512,512),r.uniform(0,H),q,0,7); c.set_source_rgba(1,.85,.4,.20); c.set_line_width(5); c.stroke()
            c.set_source_rgba(1,1,1,.95); c.move_to(x-512,650); c.curve_to(x-250,420,x-60,880,x+512,560); c.line_to(x+512,650); c.curve_to(x-20,960,x-250,520,x-512,740); c.fill(); txt(c,'SODA',x,490,215,(1,1,1)); txt(c,'12 FL OZ',x,930,60,(1,.92,.6))
    s.write_to_png(f'tex/{n}.png')
