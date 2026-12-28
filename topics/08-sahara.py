from engine import *
ST=__import__('engine')._st
def leafy(c,x,y,s,t,k=1):
    c.save(); c.translate(x,y); c.scale(s,s); c.drawRect(skia.Rect(-16,-190*k,16,0),P(0xFF5B4030))
    for dx,dy,r,col in[(-70,-210,74,0xFF2F7D55),(70,-215,78,0xFF2A6E4B),(0,-280,96,0xFF3C9A68),(-30,-235,60,0xFF4DB07A)]: c.drawCircle(dx*k+4*math.sin(t*1.5+dx),dy*k,r*k,P(col))
    c.restore()
def soil(c,t,d,p):
    grad(c,0xFF3D6B70,0xFF1F3F44); 
    for i,x in enumerate([130,400,690,960]): leafy(c,x,800,1.0+.12*(i%2),t)
    c.drawRect(skia.Rect(-60,795,W+60,2000),P(0xFF4A3024)); c.drawRect(skia.Rect(-60,795,W+60,825),P(0xFF2F7D55)); c.drawRect(skia.Rect(-60,1090,W+60,2000),P(0xFF1D5078))
    for i in range(80): x,y,r,h=ST[i]; yy=(y*900+t*1300)%860-40; c.drawLine(x*W,yy,x*W-8,yy+46,P(WHITE,.4,4))
    for i in range(26):
        x,y,r,h=ST[i+90]; q=(t*.28+h)%1; yy=850+q*330; c.drawCircle(60+x*960+14*math.sin(t*2+i),yy,15,P(HOT,1-max(0,q-.75)*4)); text(c,'P',60+x*960+14*math.sin(t*2+i),yy+8,22,INK,1-max(0,q-.75)*4,stroke=False)
def diatoms(c,t,d,p):
    grad(c,0xFF8A6A3C,0xFF3A2A18); c.drawCircle(W/2,790,400,P(INK)); c.save(); q=skia.Path(); q.addCircle(W/2,790,380); c.clipPath(q,True); c.drawRect(skia.Rect(0,300,W,1300),P(0xFF14405A))
    for i in range(16):
        x,y,r,h=ST[i+30]; cx=180+x*720+20*math.sin(t+i); cy=430+y*720+16*math.cos(t*.8+i); s=36+44*r; c.save(); c.translate(cx,cy); c.rotate(h*360+t*14)
        if i%3: 
            c.drawCircle(0,0,s,P(0xFFBFE8E6,.35)); c.drawCircle(0,0,s,P(0xFFE8FBF7,1,5)); [c.drawLine(s*.3*math.cos(a),s*.3*math.sin(a),s*.9*math.cos(a),s*.9*math.sin(a),P(0xFFE8FBF7,.8,3)) for a in [j*math.pi/6 for j in range(12)]]
        else:
            c.drawOval(skia.Rect(-s*1.5,-s*.45,s*1.5,s*.45),P(HOT,.4)); c.drawOval(skia.Rect(-s*1.5,-s*.45,s*1.5,s*.45),P(0xFFFFE2A6,1,5)); [c.drawLine(j*s*.25,-s*.3,j*s*.25,s*.3,P(0xFFFFE2A6,.8,3)) for j in range(-4,5)]
        c.restore()
    c.restore(); c.drawCircle(W/2,790,390,P(WHITE,1,20))
def tree(c,t,d,p):
    k=pop(t/1.2) if t<1.2 else 1; grad(c,0xFFE0A850,0xFF8FB7A0); 
    for x,y,r,h in ST[:150]: c.drawCircle((x*1400+t*260*(.5+r))%1300-100,330+y*640,2+5*r,P(0xFFFFE9B8,.8))
    q=skia.Path(); q.moveTo(-60,2000)
    for x in range(-60,W+80,20): q.lineTo(x,1010+26*math.sin(x/170))
    q.lineTo(W+80,2000); c.drawPath(q,P(0xFF24583F)); leafy(c,190,1050,1.1,t,max(.2,k)); leafy(c,900,1060,1.2,t,max(.2,k)); leafy(c,W/2,1080,2.0,t,max(.2,k))
