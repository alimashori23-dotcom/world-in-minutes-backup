from engine import *
def waves(c,y,t,col,a=1):
    q=skia.Path(); q.moveTo(-60,2100)
    for x in range(-60,W+80,20): q.lineTo(x,y+12*math.sin(x/70+t*2)+6*math.sin(x/33-t*3))
    q.lineTo(W+80,2100); q.close(); c.drawPath(q,P(col,a))
def phone(c,t,d,p):
    grad(c,0xFF7FB7D0,0xFFBFE0EA); waves(c,620,t,0xFF2B86B0); waves(c,660,t+1,0xFF12486F); c.drawRect(skia.Rect(-60,900,W+60,2000),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,700),(0,1500)],[0xFF12486F,0xFF030A12])))
    q=skia.Path(); q.moveTo(-60,1150); q.cubicTo(250,1060,560,1260,W+60,1130); q.lineTo(W+60,2000); q.lineTo(-60,2000); q.close(); c.drawPath(q,P(0xFF2A3A3D)); b=skia.Path(); b.moveTo(-60,1140); b.cubicTo(250,1050,560,1250,W+60,1120); c.drawPath(b,P(INK,1,30)); c.drawPath(b,P(HOT,1,14)); m=skia.PathMeasure(b,False)
    for i in range(6): pos=m.getPosTan(((t*.45+i/6)%1)*m.getLength()); pt=pos[0] if isinstance(pos,tuple) else pos; c.drawCircle(pt.x(),pt.y(),22,P(WHITE,.6,blur=10)); c.drawCircle(pt.x(),pt.y(),9,P(WHITE))
    k=pop(t/.4); c.save(); c.translate(W/2,470); c.rotate(-6+3*math.sin(t*2)); c.scale(k,k); c.drawRoundRect(skia.Rect(-115,-210,115,210),34,34,P(INK)); c.drawRoundRect(skia.Rect(-100,-192,100,192),22,22,P(0xFF1D5078)); q=skia.Path(); q.addPoly([skia.Point(-34,-46),skia.Point(-34,46),skia.Point(48,0)],True); c.drawPath(q,P(HOT)); c.drawPath(q,P(HOT,1,12)); c.restore()
def cable(c,t,d,p):
    grad(c,0xFF0A1A2D,0xFF10304A); L=[(250,0xFF1A222B,'Plastic jacket'),(195,0xFFB9C4CC,'Steel wires'),(120,0xFFC9803F,'Copper tube'),(70,0xFF2F6E8F,'Gel'),(26,0xFFFFFFFF,'Glass fibers')]; cy=740
    for i,(r,col,l) in enumerate(L):
        k=pop((t-i*.42)/.45) if t>i*.42 else 0
        if not k: continue
        c.drawCircle(370,cy,r*k,P(col)); c.drawCircle(370,cy,r*k,P(INK,.5,5))
        if i==1:
            for j in range(18): a=j*math.pi/9; c.drawCircle(370+157*math.cos(a),cy+157*math.sin(a),25*k,P(0xFF7F8E99)); c.drawCircle(364+157*math.cos(a),cy-6+157*math.sin(a),9*k,P(WHITE,.6))
        if i==4:
            c.drawCircle(370,cy,50*k,P(0xFF2F6E8F))
            for j in range(6): a=j*math.pi/3+t; c.drawCircle(370+26*math.cos(a),cy+26*math.sin(a),16,P(HOT,.7,blur=9)); c.drawCircle(370+26*math.cos(a),cy+26*math.sin(a),7,P(WHITE))
        y=470+i*135; rr=[225,157,96,60,26][i]; dy=clamp((y-cy)/rr,-.9,.9)*rr; c.drawLine(370+math.sqrt(rr*rr-dy*dy),cy+dy,660,y-14,P(HOT if i==4 else WHITE,.8*clamp(k),4)); text(c,l,675,y,46,HOT if i==4 else WHITE,clamp(k),anchor=0,maxw=380)
def light(c,t,d,p):
    grad(c,0xFF02060C,0xFF0B1B30)
    for i in range(7):
        y=430+i*115; q=skia.Path(); q.moveTo(-60,y)
        for x in range(-60,W+80,30): q.lineTo(x,y+22*math.sin(x/190+i))
        c.drawPath(q,P(0xFF4FB3E8,.22,26)); 
        for j in range(4):
            x=((t*1500+j*330+i*170)%(W+500))-250
            for e in range(14): xx=x-e*13; c.drawCircle(xx,y+22*math.sin(xx/190+i),11-e*.6,P(HOT if e else WHITE,1-e/14))
    text(c,'~30 ms',W/2,880,230*pop((t-d*.45)/.35),HOT) if t>d*.45 else None
def repair(c,t,d,p):
    grad(c,0xFF7FB7D0,0xFFBFE0EA); waves(c,640,t+2,0xFF2B86B0); y=8*math.sin(t*2); k=ease(t/(d*.8)); c.save(); c.translate(0,y); q=skia.Path(); q.addPoly([skia.Point(170,560),skia.Point(900,560),skia.Point(840,700),skia.Point(240,700)],True); c.drawPath(q,P(0xFFB23A2E)); c.drawRect(skia.Rect(600,430,800,560),P(WHITE)); c.drawRect(skia.Rect(630,460,770,500),P(0xFF16324A)); c.drawRect(skia.Rect(690,340,740,430),P(HOT)); c.drawLine(330,560,215,400,P(INK,1,18)); c.drawCircle(215,400,26,P(HOT)); c.drawCircle(420,520,48,P(INK)); c.drawCircle(420,520,48,P(HOT,1,8)); c.restore()
    waves(c,672,t,0xFF12486F); c.drawRect(skia.Rect(-60,900,W+60,2000),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,700),(0,1500)],[0xFF12486F,0xFF030A12]))); top=lerp(1190,470,k); q=skia.Path(); q.moveTo(-60,1200); q.cubicTo(80,1200,150,1190,215,top); c.drawPath(q,P(HOT,1,14)); q=skia.Path(); q.moveTo(215,top); q.cubicTo(300,1190,500,1230,W+60,1200); c.drawPath(q,P(HOT,1,14)); c.drawLine(215,400+y,215,top,P(INK,1,6)); c.drawCircle(215,top,20,P(RED))
