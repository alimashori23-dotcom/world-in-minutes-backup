from engine import *
def everest(c,t,d,p):
    grad(c,0xFF1D86B4,0xFF02070E); Y=lambda m:360+m*.075; q=skia.Path(); q.addPoly([skia.Point(*a) for a in [(-60,Y(3000)),(180,Y(3600)),(330,Y(7600)),(430,Y(10935)),(650,Y(10935)),(760,Y(7800)),(900,Y(3900)),(1140,Y(3200)),(1140,2000),(-60,2000)]],True); 
    k=pop(t/1.1) if t<1.1 else 1; y0=lerp(-900,0,k); m=skia.Path(); m.addPoly([skia.Point(a,Y(b)+y0) for a,b in [(330,10935),(420,6400),(470,5300),(505,3700),(545,2086),(590,3500),(620,4600),(660,6300),(750,10935)]],True)
    c.drawPath(m,P(0xFF8FA6B5)); s=skia.Path(); s.addPoly([skia.Point(a,Y(b)+y0) for a,b in [(505,3700),(545,2086),(590,3500),(565,3900),(545,3500),(525,4000)]],True); c.drawPath(s,P(WHITE)); c.drawPath(q,P(0xFF1B2A33)); c.drawPath(q,P(0xFF46606E,1,6))
    c.drawLine(-50,360,W+50,360,P(WHITE,.9,6)); text(c,'Sea level',50,335,44,anchor=0)
    a=ease((t-1.3)/.5)
    if a: c.drawLine(545,372,545,lerp(372,Y(2086)-10,a),P(HOT,1,9)); text(c,'~2 km of water',585,Y(1250),58,HOT,a,anchor=0,maxw=440)
    text(c,'Everest',W/2,Y(9000),60,WHITE,ease((t-.8)/.4))
def creature(c,t,d,p):
    grad(c,0xFF04101C,0xFF010306)
    for i,(x,y,r,h) in enumerate(__import__('engine')._st[:90]): c.drawCircle(x*W,(y*1920+t*18*(.4+r))%1920,1+3*r,P(WHITE,.1+.3*r))
    c.drawCircle(W/2,790,420,P(0xFFFFF0B8,.13,blur=90))
    for n,(ox,oy,s) in enumerate([(W/2-20,790,1.25),(240,420,.45),(850,1120,.55)]):
        c.save(); c.translate(ox+30*math.sin(t*1.3+n),oy+18*math.sin(t*2+n*2)); c.rotate(-8+4*math.sin(t*2+n)); c.scale(s,s)
        for i in range(9): a=-.9+i*.24; x,y=-250+i*58,-90*math.sin((i+1)/10*3.1)+40; w=.5*math.sin(t*9+i*.9); c.drawLine(x,y+30,x-34+30*w,y+130+10*w,P(0xFFE8C3A4,1,9))
        for i in range(10): x,y=-280+i*58,-90*math.sin((i+.6)/10*3.1)+40; r=34+36*math.sin((i+1)/11*3.1); c.drawOval(skia.Rect(x-44,y-r,x+44,y+r),P(0xFFF3D9C2)); c.drawOval(skia.Rect(x-44,y-r,x+44,y+r),P(0xFFC98F72,.9,4))
        c.drawCircle(262,16,13,P(INK))
        for j in(-1,1): b=skia.Path(); b.moveTo(285,10); b.quadTo(380,-50*j-30,450+20*math.sin(t*3+j),-20*j); c.drawPath(b,P(0xFFE8C3A4,1,7))
        c.restore()
