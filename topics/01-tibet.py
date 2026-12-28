from engine import *
def cabin(c,t,d,p):
    grad(c,0xFF1B2E44,0xFF0B1726); sh=9*math.exp(-t*1.2); c.save(); c.translate(sh*math.sin(t*50),sh*math.cos(t*43))
    for i in range(3):
        x=190+350*i; c.drawRoundRect(skia.Rect(x-120,430,x+120,790),110,110,P(0xFF2C4A66)); c.drawRoundRect(skia.Rect(x-90,460,x+90,760),85,85,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,460),(0,760)],[0xFF2F83B8,0xFFBFE3F2])))
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(x-90,460,x+90,760),85,85),True)
        for j in range(3): c.drawCircle(x+90-((t*420+j*90+i*50)%300),700+14*j,34,P(WHITE,.75))
        c.restore()
    c.drawRect(skia.Rect(-50,340,W+50,390),P(0xFF3E6484))
    for i in range(4):
        k=pop((t-.55-i*.1)/.45) if t>.55+i*.1 else 0
        if not k: continue
        x=140+266*i+14*math.sin(t*3+i); y=390+(560+40*(i%2))*k; c.drawLine(140+266*i,390,x,y,P(WHITE,.7,5)); m=skia.Path(); m.addPoly([skia.Point(x-46,y),skia.Point(x+46,y),skia.Point(x+62,y+84),skia.Point(x-62,y+84)],True); c.drawPath(m,P(HOT,1)); c.drawPath(m,P(HOT,1,16)); c.drawOval(skia.Rect(x-64,y+74,x+64,y+104),P(tint(HOT,.6)))
    c.restore(); c.drawRect(skia.Rect(-50,-50,W+50,H+50),P(RED,.16*(.5+.5*math.sin(t*9))))
def _air(c,t,d,ground,ok):
    grad(c,0xFF123A5C,0xFF7FB7D0); Y=lambda m:1190-m*.078
    for i in range(5): c.drawOval(skia.Rect.MakeXYWH((i*310-t*150)%1500-280,520+90*(i%3),230,46),P(WHITE,.25,blur=10))
    y3=Y(3000); c.drawRect(skia.Rect(-50,y3,W+50,1400),P(0xFF55D08A,.30 if ok else .14)); 
    q=skia.Path(); q.moveTo(-50,2000)
    for x in range(-50,W+60,12): v=x+t*170; q.lineTo(x,Y(ground+ (260 if ground>3000 else 120)*(math.sin(v/71)+.6*math.sin(v/31+1)+.3*math.sin(v/13))))
    q.lineTo(W+50,2000); q.close(); c.drawPath(q,P(0xFF4B3A36 if ground>3000 else 0xFF2C5A48)); c.drawPath(q,P(WHITE if ground>3000 else 0xFF63A07F,.8,7))
    c.drawLine(-50,y3,W+50,y3,P(WHITE,.95,5,dash=(26,18)))
    if ok or t<d*.6: text(c,'Safe to breathe: 3,000 m',40,y3+58,40,WHITE,anchor=0)
    lo=3000 if ok else 5900; k=ease((t-.5)/(d*.6)); m=lerp(10700,lo,k); y=Y(m); sl=k*(1-k)*4; plane(c,W*.66,y,38*sl,6.2,WHITE if ok or k<.95 else RED)
    text(c,f'{int(m/100)*100:,} m',W*.66-150,y+22,64,HOT,anchor=1,maxw=400)
def descent(c,t,d,p): _air(c,t,d,300,True)
def blocked(c,t,d,p):
    _air(c,t,d,4500,False)
    k=pop((t-d*.6)/.3) if t>d*.6 else 0
    if k: text(c,'GROUND 4,500 m',W/2,1010,86*k,RED)
