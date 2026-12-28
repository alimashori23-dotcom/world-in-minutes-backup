from engine import *
from importlib import import_module
def light8(c,t,d,p):
    grad(c,0xFF020409,0xFF0A1424); stars(c,t); k=clamp(t/(d*.92)); c.drawCircle(W/2,470,120,P(MUTE,.5,5,dash=(16,14))); text(c,'Sun: gone',W/2,488,44,MUTE)
    y=lerp(600,1130,k)
    for i in range(26): yy=y-i*24; c.drawLine(W/2-34*(1-i/40),yy,W/2+34*(1-i/40),yy,P(HOT,(1-i/26)*(yy>600),12)) 
    c.drawCircle(W/2,y,30,P(HOT,.8,blur=20)); c.drawCircle(W/2,1210,72,P(0xFF1D5078)); c.save(); c.clipPath((lambda q:(q.addCircle(W/2,1210,72),q)[1])(skia.Path()),True); c.drawOval(skia.Rect(480,1160,560,1220),P(0xFF3E8F63)); c.drawOval(skia.Rect(545,1210,610,1270),P(0xFF3E8F63)); c.restore(); s=int(500*k); text(c,f'{s//60}:{s%60:02d}',800,860,120,HOT,maxw=300)
def cold(c,t,d,p):
    grad(c,0xFF10304A,0xFF04101C); u=clamp(t/(d*.9)); T=lerp(15,-18,ease(u/.45)) if u<.55 else lerp(-18,-70,ease((u-.55)/.4)); Y=lambda v:1010-(v+80)*5.8; hot=(T+80)/100; col=HOT if T>0 else 0xFF6CC6F2
    c.drawRoundRect(skia.Rect(300,400,400,1080),50,50,P(INK)); c.drawRoundRect(skia.Rect(300,400,400,1080),50,50,P(WHITE,1,8)); c.drawCircle(350,1100,86,P(WHITE)); c.drawCircle(350,1100,76,P(col)); c.drawRoundRect(skia.Rect(322,Y(T),378,1100),26,26,P(col))
    for v in(20,0,-20,-40,-60): c.drawLine(410,Y(v),440,Y(v),P(MUTE,1,5))
    text(c,f'{T:.0f}°C'.replace('-','−'),740,770,170,col,maxw=520); text(c,'Now' if u<.05 else 'After a week' if u<.6 else 'After a year',740,870,60,WHITE)
    for i,(x,y,r,h) in enumerate(__import__('engine')._st[:110]): c.drawCircle((x*W+30*math.sin(t+h*9)),(y*1920+t*160*(.5+r))%1920,2+5*r,P(WHITE,.7*u*(.4+r*.6)))
def ice(c,t,d,p):
    k=ease(t/(d*.5)); grad(c,0xFF050B16,0xFF050B16); stars(c,t); c.drawRect(skia.Rect(-60,560,W+60,2000),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,560),(0,1700)],[0xFF1B6C94,0xFF06182A]))); h=200*k; c.drawRect(skia.Rect(-60,560,W+60,560+h),P(0xFFCDEBF5)); 
    q=skia.Path(); q.moveTo(-60,556+h)
    for x in range(-60,W+100,45): q.lineTo(x,560+h+22*k*math.sin(x*.05)+14*k*math.sin(x*.13))
    q.lineTo(W+60,560); q.lineTo(-60,560); c.drawPath(q,P(0xFFCDEBF5)); r=np.random.RandomState(2)
    for i in range(12): x,y=r.rand()*W,560+r.rand()*h*.8; c.drawLine(x,y,x+60*r.randn(),y+30,P(0xFF7FB9D0,.8*k,4))
    text(c,'Ice',W/2,560+h*.62+10,80,WHITE,clamp(k*2-1)); text(c,'Still liquid water',W/2,1080,76,WHITE,ease((t-d*.5)/.5))
    for i in range(3): f=((t*90+i*420)%1500)-200; y=880+90*(i%2); c.drawOval(skia.Rect(f-44,y-20,f+44,y+20),P(HOT)); q=skia.Path(); q.addPoly([skia.Point(f-34,y),skia.Point(f-74,y-24+6*math.sin(t*12)),skia.Point(f-74,y+24)],True); c.drawPath(q,P(HOT)); c.drawCircle(f+24,y-4,5,P(INK))
