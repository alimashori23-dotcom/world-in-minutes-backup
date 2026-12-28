from engine import *
def man(c,x,y,s=1,sy=1,col=WHITE):
    c.save(); c.translate(x,y); c.scale(s,s*sy)
    for r in [(-17,-10,17,34),(-38,-8,-19,22),(19,-8,38,22),(-17,32,-2,68),(2,32,17,68)]: c.drawRoundRect(skia.Rect(*r),8,8,P(col))
    c.restore(); c.save(); c.translate(x,y-28*s*sy); c.scale(s,s*(1+(sy-1)*.35)); c.drawCircle(0,0,22,P(col)); c.drawRoundRect(skia.Rect(-14,-10,14,9),9,9,P(0xFF16324A)); c.restore()
def horizon(c,t,d,p):
    grad(c,0xFF020409,0xFF070B16); stars(c,t); c.drawCircle(W/2,800,300,P(HOT,.5,50,blur=50)); c.drawCircle(W/2,800,290,P(0xFF000000)); c.drawCircle(W/2,800,295,P(HOT,1,8,dash=(36,20,-t*60)))
    for i in range(16):
        a=i*math.pi/8+.2; q=(t*.55+i*.37)%1; esc=i%2==0
        if esc: r0,r1=330+q*600,330+q*600+70; x,y=math.cos(a),math.sin(a); c.drawLine(W/2+x*r0,800+y*r0,W/2+x*r1,800+y*r1,P(WHITE,1-q,8))
        else:
            for j in range(12): r=285-abs(math.sin((q+j*.012)*math.pi))*0-(q+j*.012)*270; b=a+(q+j*.012)*3.2; c.drawCircle(W/2+math.cos(b)*max(r,0),800+math.sin(b)*max(r,0),6,P(RED,(1-q)*.8))
def clocks(c,t,d,p):
    grad(c,0xFF050B16,0xFF10304A)
    for y,sp,l,col in[(540,2.6,'Far away',WHITE),(1010,.35,'Near the edge',HOT)]:
        c.drawCircle(W/2,y,160,P(INK)); c.drawCircle(W/2,y,160,P(col,1,12)); 
        for i in range(12): a=i*math.pi/6; c.drawLine(W/2+130*math.cos(a),y+130*math.sin(a),W/2+144*math.cos(a),y+144*math.sin(a),P(col,.8,6))
        a=t*sp-1.57; c.drawLine(W/2,y,W/2+118*math.cos(a),y+118*math.sin(a),P(col,1,9)); b=t*sp/12-.6; c.drawLine(W/2,y,W/2+72*math.cos(b),y+72*math.sin(b),P(col,1,14)); c.drawCircle(W/2,y,12,P(col)); text(c,l,W/2,y+232,54,col)
def spaghetti(c,t,d,p):
    grad(c,0xFF020409,0xFF070B16); stars(c,t); c.drawCircle(W/2,1720,560,P(HOT,.7,60,blur=60)); c.drawCircle(W/2,1720,540,P(0xFF000000)); c.drawCircle(W/2,1720,544,P(HOT,1,8)); k=ease(t/(d*.9)); man(c,W/2,lerp(600,640,k),2.6*(1-.45*k),1+3.6*k)
    for i,x in enumerate([-250,250]):
        n=1+2*k; c.drawLine(W/2+x,420,W/2+x,470,P(MUTE,1,8)); c.drawLine(W/2+x,860,W/2+x,900+120*n*.7,P(HOT,1,16)); y=900+120*n*.7; q=skia.Path(); q.addPoly([skia.Point(W/2+x-30,y),skia.Point(W/2+x+30,y),skia.Point(W/2+x,y+44)],True); c.drawPath(q,P(HOT)); q=skia.Path(); q.addPoly([skia.Point(W/2+x-16,470),skia.Point(W/2+x+16,470),skia.Point(W/2+x,494)],True); c.drawPath(q,P(MUTE))
