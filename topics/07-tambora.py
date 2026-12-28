from engine import *
ST=__import__('engine')._st
def snowfall(c,t,n=200,a=.9):
    for x,y,r,h in ST[:n]: c.drawCircle((x*W+40*math.sin(t+h*9))%W,(y*1920+t*190*(.5+r))%1920,3+7*r,P(WHITE,a*(.4+r*.6)))
def house(c,x,y,s,col):
    c.save(); c.translate(x,y); c.scale(s,s); c.drawRect(skia.Rect(-110,-130,110,0),P(col)); q=skia.Path(); q.addPoly([skia.Point(-140,-125),skia.Point(0,-250),skia.Point(140,-125)],True); c.drawPath(q,P(WHITE)); c.drawRect(skia.Rect(-26,-80,26,0),P(INK)); 
    for a in(-75,75): c.drawRect(skia.Rect(a-22,-95,a+22,-50),P(HOT))
    c.restore()
def snow(c,t,d,p):
    grad(c,0xFF5E7C92,0xFFB9CBD4)
    for i in range(3):
        q=skia.Path(); q.moveTo(-60,2000)
        for x in range(-60,W+80,20): q.lineTo(x,820+i*130+50*math.sin(x/(190-i*30)+i*2))
        q.lineTo(W+80,2000); c.drawPath(q,P([0xFF8FA9B8,0xFFC9D8DF,0xFFEFF4F5][i]))
        if i==1: house(c,330,980,1.1,0xFF8E3B32); house(c,760,1000,.85,0xFF3D5A6C)
    for i,x in enumerate([90,560,1000]): 
        q=skia.Path(); [q.addPoly([skia.Point(x-90+j*18,1060-j*80),skia.Point(x+90-j*18,1060-j*80),skia.Point(x,940-j*80)],True) for j in range(3)]; c.drawPath(q,P(0xFF2C5A48))
    snowfall(c,t)
def erupt(c,t,d,p):
    grad(c,0xFF2A0F14,0xFF7A2A1C); k=out(t/1.4); r=np.random.RandomState(5)
    for i in range(70):
        a=r.rand(); h=a*k; x=W/2+(r.rand()-.5)*(110+900*h**2.2)+12*math.sin(t*2+i); y=900-760*h; c.drawCircle(x,y,(50+110*h)*(.7+.5*r.rand())*min(1,k*2),P([0xFF2B2424,0xFF3B302E,0xFF524240][i%3],.95))
    c.drawCircle(W/2,890,110,P(HOT,.9,blur=50))
    for i in range(26): v=r.rand(3); q=(t*.7+v[0])%1; x=W/2+(v[1]-.5)*900*q; y=890-(500+300*v[2])*q+900*q*q; c.drawCircle(x,y,14*(1-q)+4,P(HOT if i%2 else RED,1-q*.6))
    q=skia.Path(); q.addPoly([skia.Point(*a) for a in [(-60,1330),(180,1190),(420,900),(480,890),(540,915),(600,890),(660,900),(900,1190),(1140,1330),(1140,2000),(-60,2000)]],True); c.drawPath(q,P(0xFF1D1618)); 
    for x0,s in((500,-1),(560,.4),(600,1)): b=skia.Path(); b.moveTo(x0,905); b.quadTo(x0+60*s,1050,x0+170*s,900+420*ease(t/2)); c.drawPath(b,P(RED,1,20)); c.drawPath(b,P(HOT,1,8))
def veil(c,t,d,p):
    grad(c,0xFF050B16,0xFF10304A); stars(c,t,.6); c.drawCircle(W/2,2050,900,P(0xFF1D5078)); c.drawCircle(W/2,2050,900,P(0xFF4FB3E8,.6,14,blur=10)); k=ease((t-.4)/1); c.drawCircle(W/2,2050,1110,P(0xFFE9D9A8,.55*k,50,blur=16)); text(c,'Sulfur veil',W/2,1010+0,54,WHITE,k)
    for i in range(6):
        x=130+i*165; q=(t*.8+i*.17)%1; y0=300; y1=2050-math.sqrt(1110**2-(x-W/2)**2); refl=i%2==0
        y=lerp(y0,y1 if refl else y1+230,min(1,q*2 if refl else q)); c.drawLine(x,y-90,x,y,P(HOT,.9 if q<.5 or not refl else 0,10))
        if refl and q>.5: u=(q-.5)*2; xx=x+140*u*(1 if x>W/2 else -1); yy=y1-600*u; c.drawLine(xx,yy,xx-20*(1 if x>W/2 else -1),yy+90,P(HOT,1-u*.7,10))
    text(c,'−0.5°C',W/2,700,190*pop((t-d*.6)/.35),0xFF9BE4FF) if t>d*.6 else None
def monster(c,t,d,p):
    fl=max(0,math.sin(t*2.1)**40+math.sin(t*3.3+1)**60); grad(c,tint(0xFF1A2438,1+1.8*fl),0xFF05080F)
    c.drawRect(skia.Rect(160,330,920,1010),P(0xFF2A1D18)); c.drawRect(skia.Rect(195,365,885,975),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,365),(0,975)],[tint(0xFF22324E,1+3*fl),tint(0xFF3C4F6B,1+2*fl)])))
    c.save(); c.clipRect(skia.Rect(195,365,885,975)); q=skia.Path(); q.addPoly([skia.Point(*a) for a in [(195,900),(330,700),(430,800),(600,620),(760,790),(885,690),(885,975),(195,975)]],True); c.drawPath(q,P(0xFF141C2B))
    if fl>.25: b=skia.Path(); b.addPoly([skia.Point(*a) for a in [(640,365),(590,480),(650,490),(560,650)]],False); c.drawPath(b,P(WHITE,fl,10)); c.drawPath(b,P(WHITE,fl*.6,40,blur=16))
    for i in range(70): x,y,r,h=ST[i]; yy=365+(y*700+t*900)%640; c.drawLine(195+x*690,yy,189+x*690,yy+34,P(WHITE,.35,3))
    c.restore(); c.drawLine(W/2,365,W/2,975,P(0xFF2A1D18,1,20)); c.drawLine(195,670,885,670,P(0xFF2A1D18,1,20)); c.drawRect(skia.Rect(-60,1130,W+60,2000),P(0xFF1E1410))
    f=1+.1*math.sin(t*17); c.drawCircle(860,1000,150*f,P(HOT,.45,blur=60)); c.drawRect(skia.Rect(838,1040,882,1140),P(WHITE)); c.drawOval(skia.Rect(846,968-10*f,874,1036),P(HOT)); c.save(); c.translate(400,1130); q=skia.Path(); q.addPoly([skia.Point(-260,0),skia.Point(-215,-90),skia.Point(215,-90),skia.Point(260,0)],True); c.drawPath(q,P(0xFFF0E4C8)); 
    n=t/d*4
    for i in range(4): u=clamp(n-i); y=-72+i*19; c.drawLine(-190-i*8,y,-190-i*8+(370+i*14)*u,y,P(0xFF4B3A36,.8*(u>0),5)); 
    i=min(3,int(n)); u=n-i; x,y=-190-i*8+(370+i*14)*clamp(u),-72+i*19; c.drawLine(x,y,x+70,y-150,P(WHITE,1,12)); c.restore()
