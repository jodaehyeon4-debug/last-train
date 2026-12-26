from props import *
# ───────── 대합실 x -24..24, z 0..26, 벽 12m, 둥근 천장 19m
def palm(name,x,z):
    """켄차야자 화분: 가운데 줄기에서 휘어 나온 잎대마다 가는 잎이 두 줄로 난다"""
    rr=np.random.default_rng(int(abs(x*31+z*7)))
    with dyn(name,x,0,z):
        lathe('stone',0,0,0,[(.33,0),(.35,.03),(.345,.075),(.30,.11),(.29,.145),(.33,.2),(.395,.42),(.45,.62),(.475,.72),(.515,.755),(.525,.79),(.515,.835),(.49,.85),(.465,.84),(.455,.80)],56);cyl('coal',0,.78,0,.46,.03,40)
        for k in range(13):
            a=k*2.4+rr.uniform(-.2,.2);up=k/12;l=.95-.35*up+rr.uniform(-.08,.08);h=1.0+.75*up;d=Vector((math.cos(a),0,math.sin(a)));sd=Vector((-math.sin(a),0,math.cos(a)))
            P=lambda t:d*(l*(t**1.25)+.05)+Vector((0,.74+h*(1.75*t-.95*t**2.3),0));T=lambda t:(P(t+.02)-P(t)).normalized()
            tube('leaf2',[tuple(P(i/9)) for i in range(10)],.0085,5)
            for i in range(17):
                t=.30+.70*i/16;p=P(min(t,.985));f=T(min(t,.96));L=.40*math.sin(pi*min(1,.18+.80*(i/16)))**.7+.05
                for s in(-1,1):
                    q=(sd*s*(.85-.45*i/16)+f*(.45+.6*i/16)).normalized();g=.10+.25*L+rr.uniform(-.03,.05);nn=q.cross(f).normalized();w=q.cross(Vector((0,1,0))).normalized()
                    pt=lambda u:p+q*(L*u)+Vector((0,-g*u*u*L*2+.05*u,0));V=[];F=[]
                    for u,ww in((0,.006),(.3,.021),(.65,.017),(1,.001)): c=pt(u);V+=[tuple(c-w*ww+Vector((0,.35*ww,0))),tuple(c),tuple(c+w*ww+Vector((0,.35*ww,0)))]
                    for j in range(3):
                        for e in(0,1): o=(j*3+e,j*3+e+1,j*3+e+4,j*3+e+3);F+=[o,o[::-1]]
                    emit('leaf',V,F,boxuv(V,F))
def hall():
    W.zone='hall';W.kind='lm'
    CX=13;A=13;B=7;Y0=12
    vp=lambda x,t,d=0:(x,Y0+(B+d)*math.sin(t),CX+(A+d)*math.cos(t))
    circ=lambda r,n=64:[(math.cos(2*pi*i/n)*r,11+math.sin(2*pi*i/n)*r) for i in range(n)]
    fl=lambda y:(lambda u,v:(u,y,v))
    # 바닥
    poly('floor',[(-23.2,.8),(23.2,.8),(23.2,25.2),(-23.2,25.2)],[circ(3.6)[::-1]],fl(0),flip=True)
    poly('dark',[(-24,-.6),(24,-.6),(24,26),(-24,26)],[[(-23.2,.8),(-23.2,25.2),(23.2,25.2),(23.2,.8)]],fl(0),flip=True)
    box('dark',-24.7,-.05,4.5,-24,0,8.5,0,False)
    ring=lambda m,a,b,y=0:poly(m,circ(a),[circ(b)[::-1]],fl(y),flip=True)
    ring('brass',3.6,3.5);ring('dark',3.5,2.75);ring('brass',2.75,2.68)
    # 하현달: 왼쪽 반만 밝다
    n=32;half=[(-2.68*math.sin(pi*i/n),11-2.68*math.cos(pi*i/n)) for i in range(n+1)]
    poly('stone',half,[],fl(0),flip=True);poly('navy',[(-u,v) for u,v in half],[],fl(0),flip=True)
    for k in range(12):
        a=2*pi*k/12;c,s=math.cos(a),math.sin(a);q=[(2.85,0),(3.12,-.09),(3.4,0),(3.12,.09)]
        poly('brass',[(u*c-v*s,11+u*s+v*c) for u,v in q],[],fl(.003),flip=True)
    solid(-24,-.5,-.6,24,0,26)
    # 북쪽 벽: 승강장으로 나가는 아치 셋
    N=[dict(u=14,w=5,h=4.5,r=2.5),dict(u=24,w=5,h=4.5,r=2.5),dict(u=34,w=5,h=4.5,r=2.5)]
    wall('trav',-24,0,24,0,0,12,.6,N,back='none')
    for u in(-10,0,10):
        a=[(u+2.5,0)]+[(u+2.5*math.cos(pi*i/20),4.5+2.5*math.sin(pi*i/20)) for i in range(21)]+[(u-2.5,0)]
        band('stone',a,lambda p,q,o:(p,q,o),.42,.12)
        with at(u,7.0,.0): box('stone',-.32,-.15,0,.32,.62,.26,.03,False)
    # 남쪽 벽: 시계판, 시계실 문, 매표소, 정문
    S=[dict(u=24,w=5.2,h=8.4,r='c'),dict(u=17.6,w=1.8,h=7.3,r=.5,v0=5),dict(u=30.4,w=1.8,h=7.3,r=.5,v0=5)]
    wall('trav',24,26,-24,26,0,12,.6,S,back='none')
    band('brass',[(2.6*math.cos(-2*pi*i/64),8.4+2.6*math.sin(-2*pi*i/64)) for i in range(64)][::-1],lambda p,q,o:(p,q,26-o),.24,.16,True)
    band('stone',[(2.84*math.cos(2*pi*i/64),8.4+2.84*math.sin(2*pi*i/64)) for i in range(64)],lambda p,q,o:(p,q,26-o),.35,.09,True)
    # 서쪽(우편실 문), 동쪽(노선도)
    wall('trav',-24,26,-24,0,0,12,.7,[dict(u=19.5,w=4,h=3.0,r=1.2)],back='none')
    wall('trav',24,0,24,26,0,12,.6,[],back='none')
    a=[(6.5+2,0)]+[(6.5+2*math.cos(pi*i/16),3+1.2*math.sin(pi*i/16)) for i in range(17)]+[(4.5,0)]
    band('stone',a[::-1],lambda p,q,o:(-24+o,q,p),-.36,.1)
    # 양 끝 반원 창
    for s in(-1,1):
        O=[(A*math.cos(pi*i/40),B*math.sin(pi*i/40)) for i in range(41)]
        k=.80;I=[(A*k*math.cos(pi*i/40),.7+(B*k)*math.sin(pi*i/40)) for i in range(41)]
        f=lambda u,v,s=s:(24*s,Y0+v,CX+u);g=lambda u,v,s=s:(24.5*s,Y0+v,CX+u)
        poly('trav',O,[I[::-1]],f,flip=s<0)
        band('stone',I,lambda u,v,o,s=s:(s*(24-o),Y0+v,CX+u),.3 if s>0 else .3,.1,True)
        for kk in range(len(I)): 
            p,q=I[kk],I[(kk+1)%len(I)];V=[f(*p),f(*q),g(*q),g(*p)];emit('trav',V,[(0,1,2,3) if s<0 else (3,2,1,0)],[[(0,0),(.4,0),(.4,.5),(0,.5)]])
        with nocol():
            xx=24.25*s
            for i in range(1,12):
                u=-A*k+2*A*k*i/12;h=B*k*math.sqrt(max(0,1-(u/(A*k))**2));box('iron',xx-.06,Y0+.7,CX+u-.045,xx+.06,Y0+.7+h,CX+u+.045)
            for v in(.7,2.2,3.7,5.1):
                w=A*k*math.sqrt(max(0,1-((v-.7)/(B*k))**2));box('iron',xx-.05,Y0+v-.04,CX-w,xx+.05,Y0+v+.04,CX+w)
            for rr in(.45,): 
                P=[(xx,Y0+.7+B*rr*math.sin(pi*i/30),CX+A*rr*math.cos(pi*i/30)) for i in range(31)];tube('iron',P,.07,6)
        with kind('gl'): poly('glass',I,[],lambda u,v,s=s:(24.3*s,Y0+v,CX+u),flip=s<0)
    # 기둥 모양 벽(벽기둥)과 띠
    prof=[(0,0),(.16,0),(.16,.32),(.1,.4),(.05,.42),(.05,1.25),(.09,1.3),(.09,1.36),(0,1.4)]
    corn=[(0,-.1),(.05,-.1),(.08,.1),(.08,.55),(.16,.6),(.2,.72),(.42,.85),(.46,1.0),(.46,1.08),(0,1.12)]
    for a,b in((-24,-12.9),(-7.1,-2.9),(2.9,7.1),(12.9,24)): mould('dark',a,0,b,0,0,prof)
    mould('dark',24,26,12.6+3.2,26,0,prof);mould('dark',-15.8,26,-24,26,0,prof);mould('dark',12.2,26,8.6,26,0,prof);mould('dark',-8.6,26,-12.2,26,0,prof)
    mould('dark',-24,12,-24,8.9,0,prof);mould('dark',-24,4.1,-24,0,0,prof);mould('dark',24,0,24,12,0,prof)
    for z0,x0,z1,x1 in((0,-24,0,24),(26,24,26,-24),(26,-24,0,-24),(0,24,26,24)): mould('stone',x0,z0,x1,z1,11,corn)
    for x in(-20,-15,-5,5,15,20):
        for z,s in((0,1),(26,-1)):
            with nocol():
                box('stone',x-.62,0,z,x+.62,1.5 if s>0 else .5,z+s*.36,.03);box('trav',x-.5,1.5 if s>0 else .5,z,x+.5,10.5,z+s*.26,.025)
                box('stone',x-.6,10.5,z,x+.6,10.75,z+s*.36,.03);box('stone',x-.66,10.75,z,x+.66,11,z+s*.42,.03)
            if s>0: solid(x-.62,0,0,x+.62,11,.36)
    for z in(1.9,11,24.6) if 0 else(): pass
    # 둥근 천장
    NB=10;bw=48/NB
    for side in(0,1):
        T0,T1=(0,math.radians(71)) if side==0 else (math.radians(109),pi);K=6
        for b in range(NB):
            x0=-24+b*bw;x1=x0+bw
            for k in range(K):
                t0=T0+(T1-T0)*k/K;t1=T0+(T1-T0)*(k+1)/K;mx=.52;mt=.022
                xs=[x0,x0+mx,x1-mx,x1];ts=[t0,t0+mt,t1-mt,t1]
                def quad(m,q,uv=None):
                    v=[Vector(p) for p in q];c=sum(v,Vector())/4;nn=(v[1]-v[0]).cross(v[2]-v[0]);into=Vector((c.x,Y0+1,CX))-c
                    if nn.length<1e-9: return
                    L=(v[1]-v[0]).length;H=(v[2]-v[1]).length;uu=[(q[0][0]+q[0][2],0),(q[0][0]+q[0][2]+L,0),(q[0][0]+q[0][2]+L,H),(q[0][0]+q[0][2],H)]
                    if uv is not None: into=uv
                    if nn.dot(into)<0: q=q[::-1];uu=uu[::-1]
                    emit(m,q,[(0,1,2,3)],[uu])
                for i in range(3):
                    for j in range(3):
                        if i==1 and j==1: continue
                        quad('plaster',[vp(xs[i],ts[j]),vp(xs[i+1],ts[j]),vp(xs[i+1],ts[j+1]),vp(xs[i],ts[j+1])])
                D=.3;ix0,ix1,it0,it1=xs[1],xs[2],ts[1],ts[2];mid=Vector(vp((x0+x1)/2,(t0+t1)/2))
                quad('coffer',[vp(ix0,it0,D),vp(ix1,it0,D),vp(ix1,it1,D),vp(ix0,it1,D)])
                for q in([vp(ix0,it0),vp(ix1,it0),vp(ix1,it0,D),vp(ix0,it0,D)],[vp(ix0,it1),vp(ix1,it1),vp(ix1,it1,D),vp(ix0,it1,D)],[vp(ix0,it0),vp(ix0,it1),vp(ix0,it1,D),vp(ix0,it0,D)],[vp(ix1,it0),vp(ix1,it1),vp(ix1,it1,D),vp(ix1,it0,D)]):
                    c=sum((Vector(p) for p in q),Vector())/4;quad('stone',q,Vector(vp((x0+x1)/2,(t0+t1)/2,D/2))-c)
                with kind('vx'):
                    p=Vector(vp((x0+x1)/2,(t0+t1)/2,D-.02))
                    if k<5: lathe('brass',p.x,p.y-.1,p.z,[(0,0),(.1,.02),(.16,.1),(.1,.18)],10)
    zL,zR=vp(0,math.radians(109))[2],vp(0,math.radians(71))[2];ys=vp(0,math.radians(71))[1]
    with nocol():
        for z in(zL,zR): box('stone',-24,ys-.12,z-.2,24,ys+.5,z+.2,.02)
        for i in range(41):
            x=-24+48*i/40;b=.11 if i%4==0 else .045
            box('iron',x-b/2,ys+.25,zL,x+b/2,ys+.25+(.3 if i%4==0 else .14),zR)
        for k in range(1,5):
            z=zL+(zR-zL)*k/5;box('iron',-24,ys+.28,z-.03,24,ys+.4,z+.03)
        for i in range(0,41,4):
            x=-24+48*i/40;tube('iron',[(x,ys+.2,zL+.1),(x,ys-.25,13),(x,ys+.2,zR-.1)],.03,6)
    with kind('gl'): poly('glass',[(-24,zL),(24,zL),(24,zR),(-24,zR)],[],lambda u,v:(u,ys+.46,v))
    # 회랑(2층)
    box('stone',-24,4.55,22,24,4.98,26,0,False);box('floor2',-24,4.98,22,24,5,26,0,False);solid(-24,4.55,22,24,5,26)
    mould('stone',24,22,-24,22,4.3,[(0,0),(.05,0),(.08,.2),(.2,.3),(.22,.5),(.22,.68),(0,.7)])
    for x in(-18,-12,-6,6,12,18): column('trav',x,0,22.5,.3,4.55)
    rail('iron',[(20.4,5,22.1),(-20.4,5,22.1)])
    for z in(23,25.2):
        for x in(-9,-3,3,9): 
            if z<24:
                with kind('gl'): globe(x,4.3,z+1,.14)
                with kind('vx'): cyl('brass',x,4.42,z+1,.09,.13,12)
                light('hall','point',x,4.15,z+1,75,(1,.74,.44),.15)
    # 계단 둘
    for s in(-1,1):
        x0,x1=(-24,-20.4) if s<0 else (20.4,24);stairs('stone',x0,x1,12,22,0,5,28);xs=s*20.4
        poly('trav',[(12,0),(22,0),(22,4.55),(12.6,.25)],[],lambda u,v,xs=xs,s=s:(xs-s*.16,v,u),flip=s>0)
        poly('stone',[(12,0),(12,.45),(22,5.4),(22,5.0),(22,4.55)][::-1] if 0 else [(12,0),(22,4.55),(22,5.12),(12,.3)],[],lambda u,v,xs=xs,s=s:(xs-s*.2,v,u),flip=s>0)
        V=[(xs-s*.2,.3,12),(xs+s*.02,.3,12),(xs+s*.02,5.12,22),(xs-s*.2,5.12,22)];emit('stone',V,[(0,1,2,3) if s<0 else (3,2,1,0)],[[(0,0),(.2,0),(.2,11),(0,11)]])
        V=[(xs-s*.2,0,12),(xs+s*.02,0,12),(xs+s*.02,.3,12),(xs-s*.2,.3,12)];emit('stone',V,[(3,2,1,0) if s<0 else (0,1,2,3)],[[(0,0),(.2,0),(.2,.3),(0,.3)]])
        rail('iron',[(xs-s*.1,.3,12.1),(xs-s*.1,5.05,22)],h=.95)
        cbox('stone',xs-s*.1,.7,11.9,.42,1.4,.42,.03);
        with kind('gl'): globe(xs-s*.1,1.68,11.9,.2)
        with kind('vx'): cyl('brass',xs-s*.1,1.4,11.9,.12,.1,14)
        light('hall','point',xs-s*.5,1.75,11.6,60,(1,.74,.44),.2)
        W.col.append({'t':'b','c':[xs-s*.1,2.9,17],'h':[.1,3.0,5],'ry':0})
        # 계단 밑 막힌 뒤
    # 매표소
    with nocol():
        box('panel',-8.4,0,25.3,8.4,1.12,26,.02);box('woodd',-8.5,1.12,25.15,8.5,1.2,26,.02);box('panel',-8.4,3.2,25.3,8.4,4.3,26,.02);box('woodd',-8.55,3.08,25.2,8.55,3.24,26,.02);box('woodd',-8.55,4.24,25.15,8.55,4.45,26,.02)
        for i in range(9):
            x=-8.2+i*2.05;box('woodd',x-.14,1.2,25.25,x+.14,3.1,25.9,.02)
        box('woodd',-8.4,1.2,25.92,8.4,3.2,25.98)
        with kind('gl'):
            for i in range(1,7): x=-7.175+i*2.05;emit('frost',[(x-.88,1.25,25.85),(x+.88,1.25,25.85),(x+.88,3.05,25.85),(x-.88,3.05,25.85)],[(3,2,1,0)],[[(0,1),(1,1),(1,0),(0,0)]])
    for i in range(1,7): light('hall','point',-7.175+i*2.05,2.0,25.0,22,(1,.7,.42),.2)
    solid(-8.5,0,25.15,8.5,4.5,26)
    with kind('vx'):
        for i in range(8):
            x=-7.175+i*2.05
            if i in(0,7): cbox('panel',x,2.15,25.6,1.8,1.95,.06,.01,False);continue
            for k in range(13): tube('brass',[(x-.84+k*.14,1.45 if abs(k-6)<3 else 1.2,25.45),(x-.84+k*.14,2.9,25.45)],.011,5)
            for y in(1.75,2.9): tube('brass',[(x-.88,y,25.45),(x+.88,y,25.45)],.016,6)
            tube('brass',[(x-.42,1.45,25.45),(x-.3,1.62,25.45),(x,1.7,25.45),(x+.3,1.62,25.45),(x+.42,1.45,25.45)],.018,6)
            cbox('brass',x,1.215,25.4,.5,.03,.3,.01,False)
    anchor('ticketsign',0,3.75,25.28,pi,w=7,h=.7);anchor('ticket',0,1.6,25.2,pi)
    # 정문(잠김)
    for x in(-14,14):
        with at(x,0,26),kind('vx'):
            for s in(-1,1):
                cbox('wood',s*.78,1.6,-.08,1.5,3.2,.1,.02,False)
                for y,h in((.55,.7),): cbox('woodd',s*.78,y,-.15,1.1,h,.05,.02,False)
                for i in range(2):
                    for j in range(3): cbox('night',s*.78+(i-.5)*.54,1.35+j*.62,-.14,.48,.55,.012,0,False)
                cyl('brass',s*.14,1.2,-.24,.025,.5,10)
            cbox('stone',0,3.45,-.1,3.7,.5,.3,.03,False)
            for s in(-1,1): cbox('stone',s*1.72,1.6,-.1,.3,3.2,.3,.03,False)
            tube('iron',[(.14+.1*math.cos(t)-.14,1.42+.05*math.sin(t*2),-.27+.02*math.sin(t)) for t in [i*.5 for i in range(13)]],.018,6)
            solid(-1.8,0,-.3,1.8,4,0)
    # 배전반
    with at(-18,0,26),kind('vx'):
        cbox('dark',0,1.75,-.1,2.9,1.9,.14,.02,False)
        for s in(-1,1): cbox('woodd',s*1.5,1.6,-.12,.14,2.5,.24,.02,False);cbox('woodd',0,1.75+s*1.02,-.12,3.0,.14,.24,.02,False)
        for i in range(6):
            x=-1.0+i*.4;cbox('brass',x,2.35,-.19,.1,.05,.05,.006,False);cbox('brass',x,1.75,-.19,.1,.07,.06,.006,False);cbox('black',x,2.52,-.18,.24,.09,.02,.004,False)
        solid(-1.6,0,-.25,1.6,2.9,0)
    for x in(-.75,.75):
        with kind('vx'): pass
    W.anch['elamp']=dict(p=[-18,3.05,25.55],ry=pi);light('hall','spot',-18,3.0,25.3,160,(1,.62,.28),.06,'moon',ang=2.6);light('hall','point',-18,2.95,25.2,26,(1,.62,.28),.06,'moon');light('hall','spot',-18,3.0,25.3,140,(1,.7,.4),.06,ang=2.6)
    with dyn('elamp',-18,3.05,25.62,pi):
        cbox('brass',0,.06,.1,.5,.05,.3,.01);cbox('lampglass',0,0,.18,.4,.06,.12,.01)
    for i in range(6):
        with dyn(f'sw{i}',-17.0-i*.4,1.75,25.79,pi):   # 아래 축으로 돌아감
            for s in(-1,1): cbox('copper',s*.035,.3,0,.012,.62,.045,.003)
            cyl('black',0,.62,0,.028,.18,12,bev=.01);cbox('copper',0,.6,0,.09,.03,.04,.004)
        anchor(f'sw{i}',-17.0-i*.4,2.05,25.7,pi)
    with dyn('main',-18,1.22,25.76,pi):
        cbox('red',0,0,.1,.7,.07,.07,.02);cbox('brass',-.3,0,.03,.05,.05,.1,.01);cbox('brass',.3,0,.03,.05,.05,.1,.01)
    anchor('main',-18,1.22,25.7,pi)
    # 노선도, 출발 안내판
    framed('woodd',23.9,3.55,6.4,9.0,4.5,-pi/2,'map',.14,.2)
    with kind('vx'):
        cbox('black',0,9.35,1.3,13.4,3.9,.5,.04,False)
        for s in(-1,1): cbox('brass',0,9.35+s*1.95,1.3,13.6,.12,.62,.02,False);cbox('brass',s*6.75,9.35,1.3,.12,3.9,.62,.02,False)
        for x in(-5.5,-2,2,5.5): tube('iron',[(x,11.3,1.3),(x,16.0,1.6)],.03,6)
    anchor('board',0,9.35,1.57,0,w=13,h=3.6);anchor('clock',0,8.4,26.2,pi,r=2.6)
    for z in(3.4,6.4,9.4): task(23.9,6.15,z,-pi/2,120,1.1)
    # 안내소: 가운데 둥근 진열장 (톱니 C)
    with at(0,0,18):
        with nocol():
            lathe('panel',0,0,0,[(1.5,0),(1.5,.12),(1.42,.14),(1.42,.95),(1.55,1.0),(1.58,1.05),(1.55,1.1),(0,1.1)],32)
            cyl('velvet',0,1.1,0,1.0,.02,32)
        W.col.append({'t':'c','x':0,'z':18,'r':1.55,'y0':0,'y1':2.6})
        with kind('vx'):
            for k in range(8):
                a=2*pi*k/8;tube('brass',[(1.2*math.cos(a),1.1,1.2*math.sin(a)),(1.2*math.cos(a),2.4,1.2*math.sin(a))],.02,6)
            lathe('brass',0,2.4,0,[(1.24,-.03),(1.26,0),(1.24,.05),(1.0,.16),(.3,.35),(.1,.4),(.06,.6),(0,.62)],32);lathe('brass',0,1.1,0,[(1.16,0),(1.24,0),(1.24,.05),(1.16,.05)],32)
        anchor('case',0,1.5,0)
        with dyn('caseglass',0,1.15,18): lathe('vglass',0,0,0,[(1.19,0),(1.19,1.25)],32)
    for x in(-14.5,-8,8,14.5):
        for z in(7,15): bench(x,z,pi/2 if 0 else 0)
    for i,(x,z) in enumerate(((-16,7.5),(0,7.5),(16,7.5),(-16,18.5),(0,18.5),(16,18.5))):
        t=math.acos((z-CX)/A);chandelier(i,x,8.2,z,Y0+B*math.sin(t)+.1)
    # 화분, 짐수레, 피아노
    for x,z in((-22.8,1.3),(22.8,.9),(-19.6,20.9),(19.6,20.9)):
        with kind('vx'):
            lathe('stone',x,0,z,[(.3,0),(.32,.08),(.26,.14),(.38,.5),(.46,.72),(.5,.76),(.48,.82),(.42,.8),(0,.74)],20)
        palm(f'plant{x:.0f}{z:.0f}',x,z)
        W.col.append({'t':'c','x':x,'z':z,'r':.45,'y0':0,'y1':1})
    with at(17.6,0,19.4,pi),kind('vx'):   # 업라이트 피아노
        cbox('lacq',0,.62,-.1,1.52,1.24,.42,.015,False);cbox('lacq',0,1.27,-.1,1.58,.05,.48,.012,False);cbox('lacq',0,.66,.28,1.5,.09,.36,.012,False)
        for s in(-1,1): cbox('lacq',s*.72,.33,.38,.09,.66,.12,.02,False)
        cbox('lacq',0,1.0,.13,1.3,.3,.03,.01,False);solid(-.8,0,-.35,.8,1.3,.5)
        for i in range(36): cbox('ivory',-.665+i*.038,.72,.33,.0355,.02,.21,.003,False)
        for i in range(36):
            if i%7 in(0,1,3,4,5) and i<35: cbox('black',-.646+i*.038,.738,.29,.019,.03,.13,.003,False)
        cbox('leather',0,.48,.95,.9,.1,.36,.03,False)
        for a in(-1,1):
            for b in(-1,1): cbox('lacq',a*.38,.22,.95+b*.13,.05,.44,.05,.01,False)
        solid(-.45,0,.77,.45,.53,1.13);anchor('piano',0,.9,.35)
    trunk('leather',-20.3,9.8,.3);trunk('canvas2',-19.4,10.3,1.2,.7,.45,.4);trunk('leather',12.5,3.0,.2,.8,.5,.4)
    for i,(x,ry,z) in enumerate(((-18,0,.05),(18,0,.05),)): framed('brass',x,2.9,z,1.9,2.7,ry,f'poster{i}',.05,.07)
    framed('brass',-23.95,2.9,1.9,1.7,2.4,pi/2,'poster2',.05,.07);framed('brass',-23.95,2.6,10.4,1.5,2.0,pi/2,'poster3',.05,.07)
    anchor('spawn',0,0,8.5,pi);anchor('log',-8,.52,7.25,0)
    # 문살 대문 셋
    for g,u in enumerate((-10,0,10)):
        for s in(-1,1):
            with dyn(f'gate{g}{"LR"[(s+1)//2]}',u+s*2.46,0,-.3):
                def topy(x): d=min(2.46,abs(2.46-abs(x)));return 4.5+math.sqrt(max(0,2.44**2-d*d))
                for k in range(15):
                    x=-s*(.05+k*.169);tube('iron',[(x,.08,0),(x,topy(x)-.05,0)],.016 if k not in(0,14) else .035,6)
                    if 0<k<14: lathe('brass',x,2.3,0,[(0,-.05),(.04,0),(0,.05)],6)
                for y in(.12,1.1,2.3,4.4): cbox('iron',-s*1.22,y,0,2.4,.055,.05,.008)
                tube('iron',[(-s*(.05+k*.24),topy(-s*(.05+k*.24))-.04,0) for k in range(11)],.03,6)
                for k in range(3): 
                    P=[(-s*(.45+k*.75+.3*math.cos(t)),1.7+.42*math.sin(t),0) for t in [2*pi*i/20 for i in range(20)]];tube('iron',P,.013,5,True)
    light('hall','sun',0,0,0,1.6,(.55,.72,1),.02,'moon',dir=(-.70,-.62,.16))
# ───────── 우편·수하물실 x -54..-24.7
def mail():
    W.zone='mail';W.kind='lm';X0,X1=-54,-24.7;H=8
    poly('parquet',[(X0,0),(X1,0),(X1,26),(X0,26)],[],lambda u,v:(u,0,v),flip=True);solid(X0,-.5,0,X1,0,26)
    door=[dict(u=19.5,w=4,h=3.0,r=1.2)]
    wall('plasterg',X1,0,X1,26,0,H,0,[dict(u=6.5,w=4,h=3.0,r=1.2)],col=False)
    wall('plasterg',X0,0,X1,0,0,H,.6,[dict(u=14,w=2.6,h=3.1)]+[dict(u=u,w=2.4,h=6.6,r=.5,v0=4) for u in(4,9,19,24)],back='none')
    wall('plasterg',X1,26,X0,26,0,H,.5,[],back='none');wall('plasterg',X0,26,X0,0,0,H,.5,[dict(u=u,w=2.4,h=6.6,r=.5,v0=4) for u in(5,11,17,22)],back='none')
    tl=[(0,0),(.03,0),(.03,2.3),(.07,2.32),(.07,2.42),(0,2.44)]
    for a in((X0,0,-41.35,0),(-38.65,0,X1,0),(X1,26,X0,26),(X0,26,X0,0),(X1,0,X1,4.4),(X1,8.6,X1,26)): mould('wtile',*a,0,tl);mould('dark',*a,0,[(.03,0),(.09,0),(.09,.18),(.05,.22),(.03,.22)])
    for u in(4,9,19,24):
        with nocol():
            for k in range(1,4): box('iron',X0+u-1.2+k*.6-.02,4,-.3,X0+u-1.2+k*.6+.02,7.1,-.26)
            for y in(4.8,5.6,6.4): box('iron',X0+u-1.2,y-.02,-.3,X0+u+1.2,y+.02,-.26)
        with kind('gl'): poly('glass',archpts(X0+u,2.4,6.6,.5,v0=4),[],lambda a,b:(a,b,-.32))
    for u in(5,11,17,22):
        with nocol():
            for k in range(1,4): box('iron',X0-.3,4,26-u-1.2+k*.6-.02,X0-.26,7.1,26-u-1.2+k*.6+.02)
            for y in(4.8,5.6,6.4): box('iron',X0-.3,y-.02,26-u-1.2,X0-.26,y+.02,26-u+1.2)
        with kind('gl'): poly('glass',archpts(26-u,2.4,6.6,.5,v0=4),[],lambda a,b:(X0-.32,b,a),flip=True)
    # 지붕: 널과 철 보
    sky=[(-49,-44),(-37,-32)]
    poly('planksd',[(X0,0),(X1,0),(X1,26),(X0,26)],[[(a,9),(a,17),(b,17),(b,9)] for a,b in sky],lambda u,v:(u,H,v))
    for a,b in sky:
        with nocol():
            for p,q,r,s in((a,9,b,9),(b,9,b,17),(b,17,a,17),(a,17,a,9)): 
                wall('plasterg',p,q,r,s,H,H+.8,0,col=False)
            for i in range(1,8): box('iron',a+(b-a)*i/8-.02,H+.7,9,a+(b-a)*i/8+.02,H+.8,17)
            for z in(11,13,15): box('iron',a,H+.7,z-.02,b,H+.8,z+.02)
        with kind('gl'): poly('glass',[(a,9),(b,9),(b,17),(a,17)],[],lambda u,v:(u,H+.82,v))
    with nocol():
        for x in(-51,-42.5,-38.5,-30.5,-27): 
            ibeam('iron',0,H-.45,x,26,.42,.22,'z')
        for z in(5,13,21): ibeam('iron',X0,H-.75,z,X1,.3,.18)
    for x in(-46.5,-34.5): 
        for z in(5,21): pendant(x,5.2,z,H-.7,.55,power=520)
    for x,z in((-28,13),(-40.5,13),(-52,13)): pendant(x,5.2,z,H-.7,.55,power=420)
    # 편지 분류장 (남쪽 벽, 4x3칸)
    with at(-36,0,25.95):
        with kind('vx'):
            w,h=1.35,.78;box('wood',-2*w-.12,.0,-.62,2*w+.12,.86,-.02,.015,False)
            for i in range(4): box('woodd',-2*w+i*w+.06,.12,-.66,-2*w+(i+1)*w-.06,.74,-.6,.012,False);cbox('brass',-2*w+(i+.5)*w,.45,-.68,.16,.03,.03,.006,False)
            box('wood',-2*w-.12,.86,-.7,2*w+.12,.92,-.02,.01,False);box('woodd',-2*w,.92,-.06,2*w,.92+3*h,-.02,0,False)
            for i in range(5): box('wood',-2*w+i*w-.03,.92,-.55,-2*w+i*w+.03,.92+3*h,-.04,.008,False)
            for j in range(4): box('wood',-2*w-.03,.9+j*h,-.55,2*w+.03,.95+j*h,-.04,.008,False)
            box('wood',-2*w-.2,.95+3*h,-.66,2*w+.2,1.15+3*h,0,.03,False)
            for i in range(4):
                for j in range(3):
                    cbox('brass',-2*w+(i+.5)*w,.99+j*h,-.56,.86,.11,.012,.003,False)
        solid(-2.9,0,-.7,2.9,3.6,0)
        for i in range(4):
            for j in range(3): anchor(f'slot{j*4+i}',2*w-(i+.5)*w,.95+(2-j)*h+.33,-.35,pi)
        anchor('sorttitle',0,3.4,-.68,pi,w=4,h=.17)
    for x in(-38,-36,-34): task(x,3.62,25.55,pi,60,.75)
    task(-31.6,2.1,25.95,pi,30,.5)
    with dyn('dead',-31.6,1.0,25.6,pi):
        cbox('wood',0,0,.02,.9,.4,.04,.01);cbox('oak',0,-.17,-.24,.84,.02,.48);cbox('oak',-.42,-.05,-.24,.02,.26,.48);cbox('oak',.42,-.05,-.24,.02,.26,.48);cbox('brass',0,0,.06,.2,.04,.05,.01)
    with at(-31.6,0,25.95),kind('vx'):
        box('wood',-.55,0,-.62,.55,.78,-.02,.015,False);box('wood',-.55,.78,-.36,-.47,1.22,-.02,0,False);box('wood',.47,.78,-.36,.55,1.22,-.02,0,False);box('wood',-.6,1.22,-.42,.6,1.28,-.02,.01,False);solid(-.6,0,-.62,.6,1.28,0)
    with dyn('sortbell',-32.95,.94,25.45): lathe('brass',0,0,0,[(.1,0),(.1,.02),(.085,.03),(.075,.06),(.04,.085),(.012,.09),(.012,.11),(0,.115)],20)
    anchor('sortbell',-32.95,1.02,25.4,pi)
    # 저울
    with at(-39.5,0,8.5):
        box('iron',-1.1,0,-1.1,1.1,.05,1.1,.01);box('tread',-1.0,.05,-1.0,1.0,.1,1.0,.01)
        with kind('vx'):
            box('irong',-.35,0,-1.55,.35,.25,-1.15,.02);cyl('irong',0,.25,-1.35,.1,1.6,16);lathe('irong',0,2.35,-1.45,[(.62,0),(.66,.03),(.66,.18),(.6,.22),(.56,.2),(.56,.17)],40,axis='z') if 0 else None
            tube('brass',[(.6*math.cos(t),2.4+.6*math.sin(t),-1.28) for t in [2*pi*i/40 for i in range(40)]],.045,8,True)
            lathe('irong',0,2.4,-1.3,[(.6,0),(.6,.16),(.3,.24),(0,.26)],40,axis='z')
        solid(-.4,0,-1.6,.4,2.9,-1.15);anchor('scale',0,2.4,-1.28,0,r=.56);anchor('scaletop',0,.1,0)
    with dyn('needle',-39.5,2.4,7.25): cbox('red',0,.2,0,.022,.52,.008);cyl('brass',0,0,-.004,.04,.02,14,axis='z')
    task(-39.5,3.15,7.0,0,60,.7);tube('irong',[(-39.5,2.95,7.0),(-39.5,3.15,7.0)],.03,6);task(-37.6,1.95,7.0,0,18,.35);task(-24.75,2.3,.9,-pi/2,20,.4)
    # 보관장(쇠창살 방)
    with nocol():
        for x0,z0,x1,z1 in((-46.5,16.5,-46.5,26),(-54,16.5,-51.2,16.5),(-49.2,16.5,-46.5,16.5)):
            L=math.hypot(x1-x0,z1-z0);n=int(L/.13)
            with kind('vx'):
                for i in range(n+1):
                    x=x0+(x1-x0)*i/n;z=z0+(z1-z0)*i/n;tube('irong',[(x,0,z),(x,3.2,z)],.011,5)
                for y in(.08,1.1,2.2,3.2):
                    if x0==x1: box('irong',x0-.025,y-.03,z0,x0+.025,y+.03,z1,0,False)
                    else: box('irong',x0,y-.03,z0-.025,x1,y+.03,z0+.025,0,False)
        for p in((-46.5,16.5),(-51.2,16.5),(-49.2,16.5)): cbox('irong',p[0],1.65,p[1],.12,3.3,.12,.01)
        box('irong',-51.2,3.0,16.45,-49.2,3.2,16.55)
    trunk('redl',-48.3,24.5,-.5,.72,.46,.3);solid(-46.6,0,16.5,-46.4,3.2,26);solid(-54,0,16.4,-51.2,3.2,16.6);solid(-49.2,0,16.4,-46.5,3.2,16.6)
    with dyn('cage',-51.14,0,16.5):
        for i in range(15): tube('irong',[(.05+i*.132,.05,0),(.05+i*.132,2.95,0)],.011,5)
        for y in(.08,1.1,2.2,2.94): cbox('irong',.97,y,0,1.92,.06,.05)
        cbox('brass',1.75,1.2,0,.18,.26,.1,.015)
    anchor('cage',-49.4,1.3,16.4)
    def shelf(x,z,L,ry=0,lev=3,fill=True):
        with at(x,0,z,ry),kind('vx'):
            for k in range(lev): cbox('oak',0,.25+k*.95,0,L,.05,.75,.008,False)
            for u in [-L/2+.05+i*(L-.1)/max(1,round(L/2)) for i in range(max(1,round(L/2))+1)]:
                for s in(-1,1): cbox('irong',u,1.35,s*.36,.05,2.7,.05,0,False)
            solid(-L/2,0,-.4,L/2,2.7,.4)
            if fill:
                for k in range(lev):
                    u=-L/2+.5
                    while u<L/2-.4:
                        w=R.choice((.5,.6,.7,.8));h=R.choice((.32,.4,.48,.55));mm=R.choice(('leather','leather','canvas2','canvas','oak','navyc'))
                        if R.random()<.72:
                            with at(u+w/2-.2,.275+k*.95,R.uniform(-.06,.06),R.uniform(-.06,.06)): suitcase(mm,w,h,.42,mm!='oak')
                        u+=w+R.uniform(.12,.4)
    shelf(-49.5,.95,7);shelf(-33.5,.95,7);shelf(-53.4,8,8,pi/2);shelf(-52,25.4,3.4)
    for x in(-34.5,-41.8):
        with at(x,0,17.5),kind('vx'):
            box('oak',-1.5,.86,-.75,1.5,.93,.75,.012,False);box('oak',-1.35,.72,-.62,1.35,.86,.62,0,False)
            for a in(-1,1):
                for b in(-1,1): cbox('oak',a*1.35,.43,b*.62,.09,.86,.09,.01,False)
            solid(-1.5,0,-.75,1.5,.93,.75)
            for k in range(6):
                with at(-1.2+k*.42,.93,R.uniform(-.4,.4),R.uniform(-.5,.5)): cbox('paper',0,.03+.02*(k%3),0,.26,.06+.04*(k%3),.18,.004,False)
    for x,z,r in((-27,20,0),(-27.7,20.6,1),(-26.6,21.0,2),(-27.3,21.5,.4),(-29.0,24.9,.2),(-44.8,24.9,1.1),(-45.3,24.2,2)): sack(x,0,z,r,R.uniform(.95,1.15))
    solid(-28.1,0,19.6,-26.2,.8,21.9)
    for x,z,r in((-26,11.5,.1),(-26.1,14,.3)): crate(x,0,z,.9,r)
    crate(-26.05,.9,11.6,.7,.4,False)
    with at(-31,0,11.5,.5),kind('vx'):   # 짐수레
        cbox('tread',0,.42,0,2.2,.06,1.1,.01,False)
        for s in(-1,1):
            for t in(-1,1): cyl('black',s*.75,.2,t*.45-.04,.2,.08,18,axis='z')
        tube('irong',bend([(-1.1,.42,-.45),(-1.2,1.3,-.45),(-1.2,1.3,.45),(-1.1,.42,.45)],.2),.025,8);solid(-1.2,0,-.55,1.1,.45,.55)
        with at(.4,.45,.1,.1): suitcase('leather',.8,.5,.45)
        with at(-.5,.45,-.1,-.2): suitcase('canvas2',.7,.4,.45)
    tube_station(-26.4,.45,0,'tubeM')
    with kind('vx'): tube('brass',bend([(-26.68,6.8,.57),(-26.68,7.3,.57),(-26.68,7.3,12),(-24,7.3,12)],.4),.085,10);tube('brass',bend([(-26.12,6.8,.57),(-26.12,7.1,.57),(-26.12,7.1,11),(-24,7.1,11)],.4),.085,10)
    with dyn('maildoor',-41.3,0,-.3):
        cbox('irong',1.3,1.53,0,2.58,3.05,.08,.01)
        for y in(.5,1.5,2.5): cbox('irong',1.3,y,.05,2.5,.1,.04,.01)
        cbox('brass',2.35,1.25,.08,.12,.3,.08,.01)
    anchor('maildoor',-39.2,1.25,.0)
    with dyn('door0L',-24.35,0,4.52):
        cbox('wood',0,1.98,.98,.09,3.9,1.94,.02);cbox('woodd',0,.7,.98,.13,.9,1.5,.02);cbox('woodd',0,2.3,.98,.13,1.7,1.5,.02);cbox('brass',.1,1.15,1.8,.05,.4,.06,.01);cbox('brass',-.1,1.15,1.8,.05,.4,.06,.01)
    with dyn('door0R',-24.35,0,8.48):
        cbox('wood',0,1.98,-.98,.09,3.9,1.94,.02);cbox('woodd',0,.7,-.98,.13,.9,1.5,.02);cbox('woodd',0,2.3,-.98,.13,1.7,1.5,.02);cbox('brass',.1,1.15,-1.8,.05,.4,.06,.01);cbox('brass',-.1,1.15,-1.8,.05,.4,.06,.01)
    anchor('door0',-24.2,1.35,6.3,pi/2);framed('brass',-23.93,2.2,3.0,1.1,.75,pi/2,'mailsign',.04,.05)
    with dyn('padlock',-24.2,1.35,6.5,pi/2):
        cbox('brass',0,0,.03,.24,.2,.09,.015);tube('steel',bend([(-.07,.08,.03),(-.07,.2,.03),(.07,.2,.03),(.07,.08,.03)],.07),.014,8)
    for i,(x,z,ry) in enumerate(((-47.5,3.0,.3),(-44,11,1.0),(-34,4.2,-.4),(-30.5,15,.2),(-37.5,14.5,2),(-50.5,12.5,-1))): anchor(f'bag{i}',x,0,z,ry)
    anchor('claim',-37.6,1.35,7.1,0)
    with kind('vx'): cbox('woodd',-37.6,.6,7.0,.06,1.2,.06,.01,False);cbox('woodd',-37.6,1.35,7.05,.62,.75,.04,.01,False);cbox('iron',-37.6,.02,7.0,.4,.04,.4,.01,False)
# ───────── 시계실 (2층, 시계판 뒤) x -9..9, z 26.6..40, y 5..15
def clock():
    W.zone='clock';W.kind='lm';X=9;Z0,Z1=26.6,40;Y=5;H=15
    poly('floorw',[(-X,Z0-.6),(X,Z0-.6),(X,Z1),(-X,Z1)],[],lambda u,v:(u,Y,v),flip=True);solid(-X,Y-.5,Z0-.6,X,Y,Z1)
    wall('brick',-X,Z0,X,Z0,Y,H,0,[dict(u=9,w=5.2,h=8.4,r='c'),dict(u=2.6,w=1.8,h=7.3,r=.5),dict(u=15.4,w=1.8,h=7.3,r=.5)],col=False)
    wall('brick',X,Z1,-X,Z1,Y,H,.6,[dict(u=u,w=2.6,h=11.5,r=1.3,v0=6.4) for u in(4,9,14)],back='none')
    wall('brick',-X,Z1,-X,Z0,Y,H,.5,back='none');wall('brick',X,Z0,X,Z1,Y,H,.5,back='none')
    for u in(4,9,14):
        x=X-u
        with nocol():
            for k in range(1,4): box('iron',x-1.3+k*.65-.025,6.4,Z1+.3,x-1.3+k*.65+.025,12.8,Z1+.35)
            for k in range(1,7): box('iron',x-1.3,6.4+k*.95-.025,Z1+.3,x+1.3,6.4+k*.95+.025,Z1+.35)
        with kind('gl'): poly('glass',archpts(x,2.6,11.5,1.3,v0=6.4),[],lambda a,b:(a,b,Z1+.36))
    poly('planksd',[(-X,Z0),(X,Z0),(X,Z1),(-X,Z1)],[],lambda u,v:(u,H,v))
    with nocol():
        for x in(-6,-2,2,6): box('timber',x-.16,H-.4,Z0,x+.16,H,Z1,.02)
        for z in(30,34,38): box('timber',-X,H-.75,z-.18,X,H-.38,z+.18,.02)
        for x in(-8.7,8.7):
            for z in(30,34,38): box('timber',x-.18,Y,z-.18,x+.18,H-.4,z+.18,.02)
    # 시계 틀
    for x in(-5.2,5.2):
        with nocol(): box('irong',x-.12,Y,28.6,x+.12,11.8,28.9,.02);box('irong',x-.12,Y,30.6,x+.12,11.8,30.9,.02);box('irong',x-.14,11.6,28.5,x+.14,11.9,31,.02)
        solid(x-.15,Y,28.5,x+.15,11,31)
    with nocol():
        for z in(28.75,30.75):
            for y in(5.35,11.75): box('irong',-5.2,y-.13,z-.09,5.2,y+.13,z+.09,.02)
        box('irong',-5.3,5.0,28.5,5.3,5.18,31,.02)
    solid(-5.3,Y,28.5,5.3,5.5,31)
    for i,(x,y) in enumerate(((-3.62,8.4),(-1.95,8.4),(-.45,8.4),(1.5,8.4),(3.45,8.4))): pass
    # 축과 받침은 톱니 배치(game과 같은 값)
    for i,x in enumerate(AX):
        with kind('vx'):
            cyl('steel',x,8.0,28.75 if 0 else 30.86,.06,2.2,14,axis='z');cbox('irong',x,6.72,30.75,.16,2.9,.12,.02,False);cyl('brass',x,8.0,30.95,.14,.12,18,axis='z')
        anchor(f'ax{i}',x,8.0,29.75,pi)
    with kind('vx'):
        cyl('steel',0,8.4,31.0,.045,4.6,12,axis='z');tube('steel',[(AX[4],8.0,29.6),(AX[4],8.0,28.2),(0,8.4,28.2)] ,.045,8)
    gear('gd0',.62,AX[0],8.0,29.75);gear('gd1',.62,AX[4],8.0,29.75)
    gear('gd2',1.25,-3.9,10.1,29.0,m='irong');gear('gd3',.8,3.6,10.2,29.0,m='irong');gear('gd4',.5,2.0,10.6,29.0)
    for x in(-3,0,3): task(x,11.55,31.0,0,110,.8)
    # 태엽 손잡이, 시각 맞춤 바퀴, 지렛대
    with at(0,Y,33):
        with kind('vx'): box('irong',-.6,0,-.35,.6,.95,.35,.03,False);box('brass',-.62,.95,-.37,.62,1.0,.37,.01,False);cyl('steel',0,.62,.5,.04,.2,12,axis='z')
        solid(-.6,0,-.35,.6,1,.35);anchor('settime',0,.62,.5);anchor('rule',0,1.02,0)
    with dyn('setwheel',0,Y+.62,33.52):
        tube('brass',[(.42*math.cos(t),.42*math.sin(t),0) for t in [2*pi*i/36 for i in range(36)]],.035,10,True);cyl('brass',0,0,.04,.08,.1,16,axis='z')
        for k in range(5):
            a=2*pi*k/5+pi/2;tube('brass',[(0,0,0),(.42*math.cos(a),.42*math.sin(a),0)],.02,8)
        cyl('wood',.0,.42,.16,.03,.15,12,axis='z')
    with at(-3.2,Y,33.4),kind('vx'): cbox('irong',0,.3,0,.5,.6,.5,.03);
    with dyn('clutch',-3.2,Y+.55,33.4): cbox('steel',0,.5,0,.06,1.0,.04,.01);cyl('red',0,.95,0,.04,.24,14,bev=.01)
    anchor('clutch',-3.2,Y+1.2,33.4)
    with dyn('pendulum',6.9,12.6,31.5):
        cbox('brass',0,-2.6,0,.05,5.2,.03);lathe('brass',0,-5.3,.0,[(0,-.09),(.3,-.06),(.46,0),(.3,.06),(0,.09)],36,axis='z')
    with nocol(): box('timber',6.0,12.5,31.3,7.8,12.8,31.7,.02);box('timber',6.0,12.5,Z0,6.3,12.8,31.7,.02);box('timber',7.5,12.5,Z0,7.8,12.8,31.7,.02)
    solid(6.2,Y,31.2,7.6,Y+2.4,31.8)
    with nocol():
        box('timber',6.1,Y,31.1,6.25,Y+.9,31.9,.01);box('timber',7.55,Y,31.1,7.7,Y+.9,31.9,.01)
    with kind('vx'):
        for x in(-7.0,-6.2): tube('steel',[(x,H-.4,30),(x,8.6 if x<-6.5 else 7.2,30)],.012,5);cyl('iron',x,7.4 if x<-6.5 else 6.0,30,.24,1.2,22,bev=.03)
        solid(-7.3,Y,29.7,-5.9,9,30.3)
    with at(-6.8,Y,37.5),kind('vx'):
        box('oak',-1.4,.82,-.5,1.4,.9,.5,.01,False)
        for a in(-1,1):
            for b in(-1,1): cbox('oak',a*1.25,.41,b*.4,.1,.82,.1,.01,False)
        solid(-1.4,0,-.5,1.4,.9,.5)
        for k in range(7): cyl('brass',-1.1+k*.33,.9,R.uniform(-.3,.3),.05+.03*(k%3),.03,16)
    anchor('memo1',-6.6,Y+.92,37.4,0)
    trunk('leather',7.3,36.5,.4,y=Y);crate(7.5,Y,38.6,.9,.2);barrel(5.9,Y,38.9)
    pendant(-4.5,9.3,35.5,H-.4,.5,power=330);pendant(4.5,9.3,35.5,H-.4,.5,power=330);pendant(0,12.2,31.6,H-.3,.4,power=240)
    for x in(-6.4,6.4): anchor('cdoor'+('W' if x<0 else 'E'),x,6.2,26.2)
AR=[.62,1.05,.55,.8,.62]   # 톱니 반지름: 고정, 큰, 작은, 가운데, 고정
AX=[-3.86];
for a,b in zip(AR,AR[1:]): AX.append(AX[-1]+a+b)
def gear(name,r,x=0,y=0,z=0,m='brass',ry=0,mod=.1):
    n=round(2*pi*r/(mod*pi));n=max(8,n)
    with dyn(name,x,y,z,ry):
        P=[]
        for i in range(n):
            a=2*pi*i/n;s=2*pi/n
            for t,q in((0,-.055),(.26,-.055),(.36,.05),(.64,.05),(.74,-.055)):P.append(((r+q)*math.cos(a+s*(t-.5)),(r+q)*math.sin(a+s*(t-.5))))
        hub=max(.12,r*.2);inn=r-.16;k=5 if r>.7 else 4;H=[]
        if inn-hub>.12:
            for i in range(k):
                a0=2*pi*i/k+.16/ inn+.05;a1=2*pi*(i+1)/k-.16/inn-.05;b0=2*pi*i/k+.07/hub*.55+.05;b1=2*pi*(i+1)/k-.07/hub*.55-.05
                H.append([(inn*math.cos(a0+(a1-a0)*j/8),inn*math.sin(a0+(a1-a0)*j/8)) for j in range(9)]+[((hub+.05)*math.cos(b1+(b0-b1)*j/3),(hub+.05)*math.sin(b1+(b0-b1)*j/3)) for j in range(4)])
        t=.06
        poly(m,P,[h[::-1] for h in H],lambda u,v:(u,v,t));poly(m,P,[h[::-1] for h in H],lambda u,v:(u,v,-t),flip=True)
        for q,fl in [(P,0)]+[(h,1) for h in H]:
            N=len(q);V=[];F=[]
            for u,v in q: V+=[(u,v,t),(u,v,-t)]
            for i in range(N):
                j=(i+1)%N;f=(2*i,2*i+1,2*j+1,2*j);F.append(f if not fl else f[::-1])
            emit(m,V,F,boxuv(V,F))
        lathe(m,0,0,t,[(hub,0),(hub,.03),(hub*.6,.05),(.07,.05)],20,axis='z') if 0 else None
        cyl('steel',0,0,.13,hub*.8,.26,20,axis='z',bev=.015)
def gears_items():
    W.zone='clock'
    for n,r in(('gearL',1.05),('gearS',.55),('gearM',.8)): gear(n,r)
