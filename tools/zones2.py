from props import *
MOON=['초승','상현','보름','하현','그믐']
# ───────── 승강장 x -50..50, z -41..-0.6
def shed():
    W.zone='shed';W.kind='lm';X0,X1=-50,50;Z0,Z1=-41,-.6;CZ=(Z0+Z1)/2;A=(Z1-Z0)/2;S=7;B=9.5
    fl=lambda y:(lambda u,v:(u,y,v))
    rect=lambda m,x0,z0,x1,z1,y,holes=[]:poly(m,[(x0,z0),(x1,z0),(x1,z1),(x0,z1)],holes,fl(y),flip=True)
    # 승강장 1 (z -12..-.6), 선로 1·2, 승강장 2(섬) z -33..-22, 선로 3
    rect('plat',X0,-11.2,X1,Z1,0);rect('tact',X0,-11.5,X1,-11.2,0);rect('stone',X0,-12.05,X1,-11.5,0)
    rect('plat',X0,-32.4,X1,-22.6,0);rect('stone',X0,-22.6,X1,-21.95,0);rect('stone',X0,-33.05,X1,-32.4,0)
    solid(X0,-1.5,-12.05,X1,0,Z1);solid(X0,-1.5,-33.05,X1,0,-21.95)
    for z,s in((-11.95,-1),(-22.05,1),(-32.95,-1)):
        a,b=(X1,X0) if s<0 else (X0,X1);wall('brickd',a,z,b,z,-1.15,-.12,0,col=False);mould('stone',a,z,b,z,-.14,[(0,0),(.1,.0),(.1,.14)])
    rect('ballast',X0,-21.95,X1,-12.05,-1.12);rect('ballast',X0,Z0,X1,-33.05,-1.12);solid(-60,-2,-22,X1,-1.12,-12);solid(-60,-2,Z0,X1,-1.12,-33)
    for z in(-14.4,-19.6,-35.6): track(-100,X1-2.5,z,-1.12,buf=z>-30)
    wall('brickd',X1,Z0,X1,Z1,-1.12,S+B+.2,.6,[dict(u=u,w=3.2,h=8.6,r=1.6,v0=3.6) for u in(6,13.4,20.4,27.4,34.4)],back='none')
    # 남쪽 벽(대합실 바깥)
    ops=[dict(u=x+50,w=5,h=4.5,r=2.5) for x in(-10,0,10)]+[dict(u=10,w=2.6,h=3.1)]
    wall('brickd',X1,Z1,X0,Z1,0,S+.4,0,[dict(o,u=100-o['u']) for o in ops])
    for u in(-10,0,10):
        a=[(u+2.5,0)]+[(u+2.5*math.cos(pi*i/20),4.5+2.5*math.sin(pi*i/20)) for i in range(21)]+[(u-2.5,0)]
        band('stone',a[::-1],lambda p,q,o:(p,q,Z1-o),-.4,.1)
    # 북쪽 벽: 창과 기관차고로 가는 아치(x=8)
    ops=[dict(u=58,w=6,h=3.6,r=2.6)]+[dict(u=u,w=2.6,h=4.6,r=1.3,v0=1.6) for u in(5,13,21,29,37,45,69,77,85,93)]
    wall('brickd',X0,Z0,X1,Z0,-1.12,S+.4,.6,ops,back='none')
    # 차고 통로 바닥(선로 3 위 건널판)
    box('planks',4.6,-1.12,Z0-.6,11.4,0,-33.05,0,False);solid(4.6,-1.5,-44.2,11.4,0,-33)
    solid(-60,-1.2,-33.3,4.6,1.1,-33.0) if 0 else None
    for u in(5,13,21,29,37,45,69,77,85,93):
        with nocol():
            x=X0+u
            for k in range(1,4): box('iron',x-1.3+k*.65-.02,1.6,Z0-.3,x-1.3+k*.65+.02,5.8,Z0-.26)
            for k in range(1,5): box('iron',x-1.3,1.6+k*.8-.02,Z0-.3,x+1.3,1.6+k*.8+.02,Z0-.26)
        with kind('gl'): poly('glass',archpts(x,2.6,4.6,1.3,v0=1.6),[],lambda a,b:(a,b,Z0-.32))
    for x in [X0+i*10 for i in range(11)]:
        with nocol():
            if abs(x-8)>4: box('brickd',x-.45,-1.12,Z0,x+.45,S+.2,Z0+.3,0)
            if abs(x)>14 or abs(abs(x)-5)<1: box('brickd',x-.45,0,Z1-.3,x+.45,S+.2,Z1,0)
    # 지붕
    vp=lambda x,t,d=0:(x,S+(B+d)*math.sin(t),CZ+(A+d*.6)*math.cos(t))
    G0,G1=math.radians(56),math.radians(124)
    for t0,t1,n in((0,G0,10),(G1,pi,10)): surf('roof',lambda a,b,t0=t0,t1=t1:vp(X0-6+(X1-X0+6)*a,t0+(t1-t0)*b),20,n,(106,A*(t1-t0)),flip=ROOFF)
    with kind('gl'): surf('glass',lambda a,b:vp(X0-6+(X1-X0+6)*a,G0+(G1-G0)*b),2,12,(106,20))
    with kind('vx'):
        for k in range(1,12):
            t=G0+(G1-G0)*k/12;p=vp(0,t);tube('iron',[(X0-6,p[1]-.03,p[2]),(X1,p[1]-.03,p[2])],.035,5)
        for i in range(0,54):
            x=X0-6+i*2;tube('iron',[vp(x,G0+(G1-G0)*k/10,-.05) for k in range(11)],.03,4)
        for k in(2,4,6,8): 
            for tt in(G0*k/10,pi-G0*k/10): p=vp(0,tt,-.12);box('iron',X0-6,p[1]-.08,p[2]-.06,X1,p[1]+.06,p[2]+.06,0,False)
        for i in range(12):   # 격자 아치
            x=X0-5.6 if i==0 else X0+(i-1)*10+(.4 if i==1 else (-.4 if i==11 else 0));N=26
            up=[vp(x,pi*k/N,-.2) for k in range(N+1)];lo=[vp(x,pi*k/N,-1.15) for k in range(N+1)]
            tube('iron',up,.09,6);tube('iron',lo,.08,6)
            for k in range(N): tube('iron',[up[k],lo[k+1]],.035,4);tube('iron',[lo[k],up[k+1]],.035,4)
            for k in(5,9,17,21):
                q=lo[k];
        # 섬 승강장 기둥 줄
    for x in range(-42,50,12):
        if x in(-42,-30): 
            if x==-42: continue
        ironcol(x,0,-27.5,6.6)
        with kind('vx'):
            for s in(-1,1): tube('iron',[(x,5.0,-27.5),(x,6.4,-27.5+s*1.6),(x,6.6,-27.5+s*3.6)],.05,6);tube('iron',[(x,5.0,-27.5),(x+s*1.6,6.4,-27.5),(x+s*3,6.6,-27.5)],.05,6)
            tube('iron',[(x,6.6,-31.4),(x,6.6,-23.6)],.07,6)
        for s in(-1,1): pendant(x,4.7,-27.5+s*3.4,6.6,.42,power=560)
    # 승강장 1 기둥과 등
    for x in(-44,-32,-20,-5,5,20,32,44):
        ironcol(x,0,-8.6,6.2)
        with kind('vx'):
            tube('iron',[(x,6.0,-8.6),(x,6.9,-.7)],.07,6);tube('iron',[(x,4.6,-8.6),(x,5.7,-7.2),(x,6.25,-5)],.05,6);tube('iron',[(x,5.6,-8.6),(x,6.05,-9.8),(x,5.9,-10.6)],.045,6)
        pendant(x,4.7,-10.3,5.9,.42,power=560)
        with kind('gl'): globe(x,5.0,-4,.2)
        with kind('vx'): tube('iron',[(x,6.4,-4),(x,5.2,-4)],.02,5);cyl('iron',x,5.16,-4,.1,.12,12)
        light('shed','point',x,4.95,-4,240,(1,.72,.42),.2)
    # 구름다리 x -28..-24.6
    with nocol():
        a,b=-28,-24.6
        for z0,z1,fl_ in((-2.2,-11.6,0),(-31.6,-22.6,0)): pass
    footbridge(-16.6,-13.2)
    # 의자, 짐, 역명판, 시계, 종
    for x in(-38,-27,14.5,26,38): bench(x,-3.0)
    for x in(-15,-3,9,21): bench(x,-27.5,0,3.2) if x not in(-15,) else None
    for x in(-8.5,15,40): signpost(x,-10.0 if 0 else -7.0)
    for x in(-9,27): signpost(x,-25.0)
    for i,(x,z,sz) in enumerate(((-40,-6.2,1),(-18,-6.0,0),(12.5,-24.2,3),(34,-24.2,2),(43.5,-6.2,4))): bellpost(i,x,z,sz)
    trunk('leather',-12.6,-3.4,.4);trunk('canvas2',-12,-2.6,1.3,.8,.5,.45);crate(47,0,-3,1,.1);crate(47.2,0,-4.6,.8,.5);crate(47,1,-3.1,.6,.4,False);barrel(45.6,0,-2.2);barrel(46.1,0,-1.6)
    for x,z in((-46,-28),(-45.4,-29.2),(48,-30)): barrel(x,0,z)
    crate(47.6,0,-25,1,.2);crate(46.4,0,-25.4,.8,.7)
    for i,(x,z) in enumerate(((-36,-1),(20.5,-1),(-20.5,-1),(47,-1))): framed('iron',x,2.6,-.62 if abs(x)!=20.5 else -.92,1.5,2.1,pi,f'pposter{i}',.05,.06)
    tube_station(17,-1.15,pi,'tubeP',6.8)
    # 역장실 x 24..36? 승강장 1의 동쪽 벽
    office()
    # 옆과 끝 막이
    with nocol(): pass
    rail('iron',[(-49.9,0,-.7),(-49.9,0,-12)],1.1);rail('iron',[(-49.9,0,-22),(-49.9,0,-33)],1.1)
    solid(-50.2,-2,-.6,-49.9,4,-12.1);solid(-50.2,-2,-22,-49.9,4,-33);
    # 선로 아래로 떨어지지 않게: 승강장 끝에 투명 막이
    W.col.append({'t':'b','c':[0,1.2,-17],'h':[60,3,4.75],'ry':0,'k':'edge'})
    for a,b in((-50,4.6),(11.4,50)): W.col.append({'t':'b','c':[(a+b)/2,1.2,-37],'h':[(b-a)/2,3,3.95],'ry':0,'k':'edge'})
    solid(4.4,0,-41,4.65,1.1,-33);solid(11.35,0,-41,11.6,1.1,-33);rail('iron',[(4.55,0,-41),(4.55,0,-33.1)],1.05,col=False);rail('iron',[(11.45,0,-41),(11.45,0,-33.1)],1.05,col=False)

    yard()
def track(x0,x1,z,y,buf=True,sl=True):
    with kind('vx'):
        for s in(-1,1): box('rail',x0,y+.13,z+s*.75-.035,x1,y+.27,z+s*.75+.035,0,False);box('rust',x0,y+.1,z+s*.75-.08,x1,y+.135,z+s*.75+.08,0,False)
        n=int((x1-x0)/.75)
        for i in range(n):
            x=x0+.4+i*.75
            if x>-62: box('sleeper',x-.13,y-.04,z-1.3,x+.13,y+.11,z+1.3,.02 if x>-52 else 0,False)
        if buf:
            for s in(-1,1): tube('iron',[(x1-1.6,y+.2,z+s*.75),(x1,y+1.35,z+s*.75),(x1+.6,y+.2,z+s*.75)],.07,6);cyl('iron',x1-.55,y+1.35,z+s*.85,.2,.1,16,axis='x')
            box('red',x1-.2,y+1.1,z-1.3,x1+.1,y+1.6,z+1.3,.02,False)
def footbridge(a,b):
    H=6.4
    # 계단은 x 방향으로 비켜 오르게: 승강장1 z -3..-11.6 / 섬 z -32..-23.4 (z 방향)
    for z0,z1 in((-1.6,-11.4),(-32.4,-22.6)):
        n=36;stairs('tread',a,b,z0,z1,0,H,n)
        with kind('vx'):
            for x in(a+.05,b-.05):
                V=[(x-.05,.0,z0),(x+.05,.0,z0),(x+.05,H-.05,z1),(x-.05,H-.05,z1)];tube('iron',[(x,.12,z0),(x,H-.1,z1)],.14,8)
                rail('iron',[(x,.05,z0),(x,H+.02,z1)],1.0,.22,col=False)
        for x in(a,b): W.col.append({'t':'b','c':[x,3.8,(z0+z1)/2],'h':[.07,3.9,abs(z1-z0)/2],'ry':0})
    box('tread',a,H-.12,-22.6,b,H,-11.4,0,False);solid(a,H-.4,-22.6,b,H,-11.4)
    with kind('vx'):
        for x in(a+.05,b-.05):
            box('iron',x-.06,H-.5,-22.6,x+.06,H-.1,-11.4,0,False);rail('iron',[(x,H,-22.6),(x,H,-11.4)],1.05,.2)
            for z in(-11.6,-22.4): ironleg(x,z,H)
        for z in(-14,-17,-20): tube('iron',[(a,H-.3,z),(b,H-.3,z)],.06,6)
def ironleg(x,z,H):
    lathe('iron',x,0,z,[(.22,0),(.22,.12),(.13,.3),(.11,H-.5),(.2,H-.2)],12)
def signpost(x,z):
    with at(x,0,z),kind('vx'):
        for s in(-1,1): cyl('iron',s*1.5,0,0,.05,2.6,10)
        cbox('iron',0,2.05,0,3.1,.95,.07,.015,False);solid(-1.6,0,-.08,1.6,2.6,.08)
        W.anch.setdefault('names',{'l':[]})['l'].append([x,2.05,z,2.9,.8])
def bellpost(i,x,z,sz):
    r=.17+.05*sz
    with at(x,0,z):
        with kind('vx'):
            lathe('iron',0,0,0,[(.26,0),(.26,.1),(.12,.24),(.07,.4),(.06,2.6),(.09,2.65),(.03,2.75),(0,2.78)],14)
            tube('iron',bend([(0,2.5,0),(0,2.75,.0),(0,2.75,.6),(0,2.6,.62)],.12),.03,8);cbox('iron',0,1.45,.08,.44,.44,.05,.015,False)
        W.col.append({'t':'c','x':x,'z':z,'r':.26,'y0':0,'y1':2.7});anchor(f'bellsign{i}',0,1.45,.11,0)
    with dyn(f'bell{i}',x,2.6,z+.62):
        lathe('brass',0,-r*2.1,0,[(r*1.0,.0),(r*1.02,r*.1),(r*.8,r*.4),(r*.62,r*1.0),(r*.52,r*1.55),(r*.25,r*1.9),(.03,r*2.0),(.03,r*2.1)],24)
        lathe('irong',0,-r*2.1,0,[(0,r*1.7),(r*.45,r*1.5),(r*.58,r*.9),(r*.75,r*.35),(r*.98,.0)],24)
        tube('steel',[(0,-r*.4,0),(0,-r*2.0,0)],.012,6);lathe('steel',0,-r*2.25,0,[(0,0),(.05,.04),(.05,.08),(0,.12)],10);tube('canvas',[(0,-r*2.2,0),(0,-r*2.2-.35,0)],.01,5);cyl('red',0,-r*2.2-.5,0,.025,.16,10,bev=.01)
    anchor(f'bell{i}',x,2.6-r*1.6,z+.62)
def office():
    with at(30,0,-.6):   # 폭 12, 깊이 4 (승강장 쪽으로)
        w,d,h=12,3.8,3.9
        wall('panelg',w/2,-d,-w/2,-d,0,h,.15,[dict(u=u,w=1.7,h=2.9,v0=1.15) for u in(1.6,3.9,8.1,10.4)]+[dict(u=6,w=1.3,h=2.9)],col=False)
        wall('panelg',-w/2,-d,-w/2,0,0,h,.15,[dict(u=1.9,w=1.9,h=2.9,v0=1.15)],col=False);wall('panelg',w/2,0,w/2,-d,0,h,.15,[dict(u=1.9,w=1.9,h=2.9,v0=1.15)],col=False)
        with nocol():
            box('timber',-w/2-.3,h,-d-.5,w/2+.3,h+.18,0,.03);box('copperg',-w/2-.2,h+.18,-d-.4,w/2+.2,h+.26,0)
        solid(-w/2,0,-d,w/2,h,0)
        with kind('gl'):
            for u in(1.6,3.9,8.1,10.4):
                x=w/2-u;emit('frost',[(x-.85,1.15,-d+.06),(x+.85,1.15,-d+.06),(x+.85,2.9,-d+.06),(x-.85,2.9,-d+.06)],[(3,2,1,0)],[[(0,1),(1,1),(1,0),(0,0)]])
            for s in(-1,1): emit('frost',[(s*(w/2-.06),1.15,-d+.95),(s*(w/2-.06),1.15,-d+2.85),(s*(w/2-.06),2.9,-d+2.85),(s*(w/2-.06),2.9,-d+.95)],[(3,2,1,0) if s<0 else (0,1,2,3)],[[(0,1),(1,1),(1,0),(0,0)]])
        with kind('vx'):
            for u in(1.6,3.9,8.1,10.4):
                x=w/2-u;cbox('timber',x,2.03,-d+.03,.05,1.75,.06,0,False);cbox('timber',x,2.35,-d+.03,1.7,.05,.06,0,False);cbox('timber',x,1.1,-d-.05,1.9,.08,.2,.01,False)
            cbox('wood',0,1.42,-d+.05,1.24,2.84,.06,.01,False);cbox('brass',.45,1.25,-d-.0,.05,.2,.08,.01,False);cbox('brass',0,1.0,-d+.01,.42,.09,.03,.005,False)
        anchor('officesign',0,3.35,-d-.02,pi,w=3.4,h=.5);anchor('telegraph',-2.0+.0,1.35,-d-.25,pi);anchor('officedoor',0,1.2,-d-.1,pi)
        with kind('vx'):   # 전신기 받침
            cbox('wood',-1.05-.95+.0,.5,-d-.3,.0+.7,1.0,.45,.02,False);
        solid(-2.35,0,-d-.55,-1.65,1.05,-d)
        with kind('gl'): globe(0,3.0+.6,-d-.35,.12) if 0 else None
        light('shed','point',0,2.4,-d-.9,60,(1,.7,.4),.15)
        W.anch['mailslot']=dict(p=[30,1.0,-.6-d],ry=pi)
def yard():
    """신호소 창밖 조차장"""
    with nocol():
        with kind('vx'): surf('ballast',lambda u,v:(-130+80*u,-1.12,22-94*v),40,47,(80,94))
        def cr(P,off=.75):
            with kind('vx'):
                for s in(-1,1):
                    Q=[];
                    for i,p in enumerate(P):
                        a=P[max(0,i-1)];b=P[min(len(P)-1,i+1)];d=Vector((b[0]-a[0],0,b[1]-a[1])).normalized();Q.append((p[0]-d.z*s*off,-.9,p[1]+d.x*s*off))
                    tube('rail',Q,.05,4)
        def ease(x0,z0,x1,z1,n=14): return [(x0+(x1-x0)*i/n,z0+(z1-z0)*(3*(i/n)**2-2*(i/n)**3)) for i in range(n+1)]
        cr(ease(-62,-14.4,-82,-19.6));cr(ease(-66,-35.6,-90,-19.6));cr(ease(-72,-46,-96,-35.6));cr([(-50,-46),(-72,-46)])
        for i,(x,z) in enumerate(((-64,-12.2),(-68,-33.4),(-74,-44),(-84,-22))):
            with kind('vx'):
                tube('iron',[(x,-1.1,z),(x,5.4,z)],.08,8);
                for k in range(16): tube('iron',[(x+.12,-.8+k*.38,z-.16),(x+.12,-.8+k*.38,z+.16)],.012,4)
            with dyn(f'sema{i}',x,5.0,z): cbox('red',.0+.08,0,.65,.03,.24,1.3,.01);cbox('cream',.1,0,1.02,.012,.24,.12);cyl('black',-.05,0,-.16,.1,.2,12,axis='x')
            W.anch[f'sema{i}']=dict(p=[x,5.0,z],ry=0)
    with dyn('handcar',0,0,0):
        cbox('oak',0,.62,0,2.2,.1,1.5,.01);cbox('iron',0,.95,0,.12,.6,.12,.01);cbox('oak',0,1.35,0,1.5,.07,.07,.01)
        for a in(-1,1):
            for b in(-1,1): cyl('rust',a*.7,.28,b*.75-.05,.28,.1,18,axis='z')
        cbox('red',0,.8,.6,.3,.3,.02)
def tower():
    """신호소: 섬 승강장 서쪽 끝 2층 x -49..-36, z -33..-22.4, 바닥 5.2"""
    W.zone='tower';W.kind='lm';X0,X1,Z0,Z1,Y,H=-49,-35.5,-32.9,-22.1,5.2,8.9
    with nocol():
        box('timber',X0,Y-.35,Z0,X1,Y-.02,Z1);
    poly('floorw',[(X0,Z0),(X1,Z0),(X1,Z1),(X0,Z1)],[],lambda u,v:(u,Y,v),flip=True);solid(X0,Y-.4,Z0,X1,Y,Z1)
    for x in(X0+.3,-42.2,X1-.3):
        for z in(Z0+.4,Z1-.4): ironcol(x,0,z,Y-.35,.13)
    sill=1.0
    def side(x0,z0,x1,z1,ops): 
        wall('panelg',x0,z0,x1,z1,Y,H,.14,ops,back='panelg',reveal='timber',ends=True)
        L=math.hypot(x1-x0,z1-z0);dx,dz=(x1-x0)/L,(z1-z0)/L;nx,nz=-dz*-1*0,0
        for o in ops:
            if o.get('door'): continue
            with nocol(),kind('vx'):
                w=o['w'];n=max(2,round(w/.9))
                for i in range(1,n):
                    u=o['u']-w/2+w*i/n;p=(x0+dx*u,z0+dz*u);tube('timber',[(p[0]+dz*.07,o['v0'],p[1]-dx*.07),(p[0]+dz*.07,o['h'],p[1]-dx*.07)],.025,4)
                a=o['u']-w/2;b=o['u']+w/2;yy=o['v0']+(o['h']-o['v0'])*.72;tube('timber',[(x0+dx*a+dz*.07,yy,z0+dz*a-dx*.07),(x0+dx*b+dz*.07,yy,z0+dz*b-dx*.07)],.025,4)
            with kind('gl'):
                a=o['u']-o['w']/2;b=o['u']+o['w']/2;q=[(x0+dx*u+dz*.08,v,z0+dz*u-dx*.08) for u,v in((a,o['v0']),(b,o['v0']),(b,o['h']),(a,o['h']))];emit('vglass',q,[(0,1,2,3)],[[(0,0),(1,0),(1,1),(0,1)]])
    lz=Z1-Z0;lx=X1-X0
    side(X0,Z0,X1,Z0,[dict(u=u,w=3.6,h=Y+2.9,v0=Y+sill) for u in(2.4,6.75,11.1)])
    side(X1,Z1,X0,Z1,[dict(u=u,w=3.6,h=Y+2.9,v0=Y+sill) for u in(2.4,6.75,11.1)])
    side(X0,Z1,X0,Z0,[dict(u=2.6,w=4.0,h=Y+2.9,v0=Y+sill),dict(u=lz-2.6,w=4.0,h=Y+2.9,v0=Y+sill)])
    side(X1,Z0,X1,Z1,[dict(u=lz/2,w=1.5,h=Y+2.3,door=1),dict(u=2.2,w=2.8,h=Y+2.9,v0=Y+sill),dict(u=lz-2.2,w=2.8,h=Y+2.9,v0=Y+sill)])
    poly('planksd',[(X0-.6,Z0-.6),(X1+.6,Z0-.6),(X1+.6,Z1+.6),(X0-.6,Z1+.6)],[],lambda u,v:(u,H,v))
    with nocol():
        box('copperg',X0-.7,H+.02,Z0-.7,X1+.7,H+.3,Z1+.7,.05)
        for x in(-46,-42.2,-38.5): box('timber',x-.08,H-.22,Z0,x+.08,H,Z1,.01)
    # 바깥 계단: 섬 승강장에서 동쪽으로 내려감 (x 방향)
    n=30;x0=X1;L=9.4;zc=(Z0+Z1)/2
    for i in range(n):
        xa=x0+1.6+L*i/n;box('tread',xa,Y-(i+1)*Y/n,zc-1.2,xa+L/n+.03,Y-(i+1)*Y/n+.05,zc+1.2,0,False)
    W.col.append({'t':'r','x0':x0+1.6,'x1':x0+1.6+L,'z0':zc-1.2,'z1':zc+1.2,'ya':Y,'yb':0,'ax':'x'})
    box('tread',x0,Y-.08,zc-1.2,x0+1.6,Y,zc+1.2,0,False);solid(x0,Y-.4,zc-1.2,x0+1.6,Y,zc+1.2)
    for s in(-1,1):
        z=zc+s*1.22;tubeP=[(x0+.1,Y,z),(x0+1.6,Y,z),(x0+1.6+L,0,z)];rail('iron',tubeP,1.0,.2,col=False)
        with kind('vx'): tube('iron',[(x0+1.6,Y-.05,z),(x0+1.6+L,0.05,z)],.1,6);ironleg(x0+1.6,z,Y-.1)
        W.col.append({'t':'b','c':[x0+.8,Y+.5,z],'h':[.8,.6,.05],'ry':0});W.col.append({'t':'b','c':[x0+1.6+L/2,3.2,z],'h':[L/2,3.2,.05],'ry':0})
    # 지렛대 틀 (북쪽? 서쪽 창 앞)
    with at(-46.2,Y,zc,pi/2):   # 앞(+z 지역)=동쪽
        with nocol():
            box('irong',-3.2,0,-.35,3.2,.5,.35,.03);box('tread',-3.1,.5,-.3,3.1,.52,.3)
        solid(-3.3,0,-.4,3.3,1.1,.4)
        for i in range(7): anchor(f'lev{i}',-2.7+i*.9,1.35,.1)
        for i in range(7):
            with kind('vx'):
                x=-2.7+i*.9
                for s in(-1,1): cyl('irong',x+s*.07,.38,0,.42,.02,28,axis='x')
    for i in range(7):
        a=-2.7+i*.9
        with dyn(f'lev{i}',-46.2,Y+.4,zc-a,pi/2):
            cbox('steel',0,.65,0,.05,1.35,.09,.012);cyl('steel',0,1.3,0,.028,.3,12,bev=.01);cbox(['blue','blue','blue','blue','blue','black','red'][i],0,.82,0,.056,.5,.1,.01);tube('steel',[(0,.72,.09),(0,1.25,.1),(0,1.42,.06)],.01,5)
    # 표시반(지렛대 위)
    framed('wood',-48.75,Y+2.15,zc,0.9,0.5,pi/2,'xx',.02,.02) if 0 else None
    with at(-47.9,Y+2.35,zc,pi/2):
        with kind('vx'):
            cbox('wood',0,0,0,5.4,1.75,.14,.02,False)
            for s in(-1,1): tube('irong',[(s*2.4,.85,0),(s*2.4,1.36,0)],.03,6)
        anchor('trackboard',0,0,.08,0,w=5.2,h=1.58)
    for q in(-2.2,0,2.2): task(-47.7,Y+3.3,zc+q,pi/2,80,1.0)
    task(-38.8,Y+2.2,Z0+.1,0,30,.7)
    with at(-38.2,Y,Z0+1.0),kind('vx'):
        box('oak',-1.4,.8,-.45,1.4,.87,.45,.01,False)
        for a in(-1,1):
            for b in(-1,1): cbox('oak',a*1.3,.4,b*.38,.08,.8,.08,.01,False)
        solid(-1.4,0,-.45,1.4,.87,.45);cbox('paper',-.6,.885,.05,.42,.02,.3,.004,False)
        cbox('black',.7,.95,0,.3,.16,.22,.02,False);cyl('brass',.7,1.03,0,.05,.06,14);anchor('rules',-.6,.92,.05)
    with at(-37,Y,Z1-1.0),kind('vx'):   # 난로
        lathe('black',0,0,0,[(.3,0),(.32,.05),(.3,.1),(.34,.35),(.34,.75),(.28,.9),(.3,.95),(.1,1.0),(.09,1.05),(.09,3.7)],20);W.col.append({'t':'c','x':-37,'z':Z1-1,'r':.4,'y0':Y,'y1':Y+2})
    bench(-41,Z1-1.0,0,2.4) if 0 else None
    pendant(-43.5,Y+2.7,zc-3.2,H,.36,power=190);pendant(-43.5,Y+2.7,zc+3.2,H,.36,power=190);pendant(-39,Y+2.7,zc,H,.36,power=190)
    anchor('towerdoor',X1,Y+1.2,zc,pi/2)
# ───────── 기관차고: 가운데 (8,-66.5), 반지름 23.5
ROOFF=True;RC=(8,-67.5);RR=24
def rounds():
    W.zone='round';W.kind='lm';cx,cz=RC;N=24;H=8.5
    P=lambda r,a,y=0:(cx+r*math.cos(a),y,cz+r*math.sin(a))
    c=lambda r,n=96:[(cx+r*math.cos(2*pi*i/n),cz+r*math.sin(2*pi*i/n)) for i in range(n)]
    corners=[(cx+RR*math.cos(2*pi*(i+.5)/N),cz+RR*math.sin(2*pi*(i+.5)/N)) for i in range(N)]
    poly('cobble',corners,[c(10.05)[::-1]],lambda u,v:(u,0,v),flip=True)
    solid(cx-26,-.5,cz-26,cx+26,0,cz+26)
    poly('stone',c(10.45),[c(10.05)[::-1]],lambda u,v:(u,.004,v),flip=True)
    for i in range(N):
        a,b=corners[i-1],corners[i];ang=2*pi*i/N   # 안쪽이 앞면이 되도록
        L=math.dist(a,b);ops=[]
        deg=round(math.degrees(ang))%360
        if deg==90: ops=[dict(u=L/2,w=5.4,h=3.6,r=2.2)]
        elif deg==180: ops=[dict(u=L/2,w=5.0,h=5.6,r=.6)]
        elif deg%30==0 or 1: ops=[dict(u=L/2,w=2.6,h=6.0,r=1.3,v0=2.6)]
        wall('brick',a[0],a[1],b[0],b[1],0,H,.6,ops,back='none')
        if deg not in(90,180):
            m=((a[0]+b[0])/2,(a[1]+b[1])/2)
            with at(m[0],0,m[1],-ang+pi/2 if 0 else -ang-pi/2),nocol():
                for k in range(1,4): box('iron',-1.3+k*.65-.02,2.6,-.32,-1.3+k*.65+.02,7.2,-.28)
                for k in range(1,6): box('iron',-1.3,2.6+k*.78-.02,-.32,1.3,2.6+k*.78+.02,-.28)
                with kind('gl'): poly('glass',archpts(0,2.6,6.0,1.3,v0=2.6),[],lambda u,v:(u,v,-.34))
        q=corners[i]
        with at(q[0],0,q[1],-(ang+pi/N)-pi/2),nocol(): box('brick',-.45,0,-.1,.45,H,.35,0);box('stone',-.52,H-.4,-.1,.52,H,.45,.03)
    # 통로 (승강장과 잇는 짧은 벽)
    with nocol():
        zc=cz+RR*math.cos(pi/N)
        for s in(-1,1): 
            x=8+s*2.7;a,b=((x,-41.0),(x,zc-.2)) if s>0 else ((x,zc-.2),(x,-41.0));wall('brick',a[0],a[1],b[0],b[1],0,6.4,0)
        wall('stone',5.3,-41,10.7,-41,0,.01,0) if 0 else None
        box('cobble',5.3,-.1,zc-.6,10.7,0.0,-41.0,0,False);surf('brick',lambda u,v:(8+2.7*math.cos(pi*u),3.6+2.4*math.sin(pi*u),zc-.6+(-41-zc+.6)*v),16,1,(8,3))
    solid(5.0,0,zc-.6,5.3,6,-41);solid(10.7,0,zc-.6,11,6,-41)
    # 지붕: 원뿔, 가운데 채광 탑
    R1=6.5;H1=14.5;roof=lambda r:H+(RR-r)/(RR-R1)*(H1-H)
    for i in range(N):
        a0=2*pi*(i-.5)/N;a1=2*pi*(i+.5)/N;K=4
        for k in range(K):
            r0=RR-(RR-R1)*k/K;r1=RR-(RR-R1)*(k+1)/K;q=[P(r0,a0,roof(r0)),P(r1,a0,roof(r1)),P(r1,a1,roof(r1)),P(r0,a1,roof(r0))]
            w0,w1=r0*2*pi/N,r1*2*pi/N;l0=(RR-r0)*1.06;l1=(RR-r1)*1.06;emit('planksd',q,[(0,3,2,1)],[[(-l0,-w0/2),(-l0,w0/2),(-l1,w1/2),(-l1,-w1/2)]])
        q=[P(R1,a0,H1),P(R1,a0,H1+2.2),P(R1,a1,H1+2.2),P(R1,a1,H1)]
        with kind('gl'): emit('glass',q,[(0,3,2,1)],[[(0,0),(1,0),(1,1),(0,1)]])
        emit('planksd',[P(R1,a0,H1+2.2),P(0,0,H1+4),P(R1,a1,H1+2.2)],[(0,2,1)],[[(0,0),(2,0),(1,6)]])
        with nocol():
            tube_=lambda pts,r=.06:tube('iron',pts,r,6)
            with kind('vx'):
                tube_([P(R1,a0,H1),P(R1,a0,H1+2.2)],.05);tube_([P(R1,a0,H1+2.15),P(0,0,H1+3.95)],.05)
                tube_([P(R1,a0,H1),P(R1,a1,H1)],.12);tube_([P(R1,a0,H1+1.1),P(R1,a1,H1+1.1)],.03);tube_([P(R1,a0,H1+2.2),P(R1,a1,H1+2.2)],.08)
                if i%2==0:
                    tube_([P(RR-.3,a0,roof(RR-.3)-.12),P(R1,a0,H1-.1)],.1);tube_([P(RR-.4,a0,H-1.4),P(15.5,a0,roof(15.5)-1.9),P(R1,a0,H1-1.1)],.07)
                    for k in range(9):
                        r0=RR-1-(RR-R1-1)*k/9;r1=RR-1-(RR-R1-1)*(k+.5)/9;lo=lambda r:(H-1.4+(RR-r)/(RR-15.5)*(roof(15.5)-1.9-H+1.4)) if r>15.5 else roof(15.5)-1.9+(15.5-r)/(15.5-R1)*(H1-1.1-roof(15.5)+1.9)
                        tube_([P(r0,a0,roof(r0)-.1),P(r1,a0,lo(r1)),P(r0-(RR-R1-1)/9,a0,roof(r0-(RR-R1-1)/9)-.1)],.03)
    for i in range(12):
        a=2*pi*(i+.5)/12+ (0)
        if True:
            p=P(16.2,a+pi/12*0);ironcol(p[0],0,p[2],roof(16.2)-1.8,.15)
    # 방사형 선로 (바닥에 묻힘) 와 정비 구덩이 대신 철판
    for deg in(-150,-120,-90,-60,-30,0,180):
        a=math.radians(deg);r1=22.3 if deg!=180 else 27
        with at(cx,0,cz,-a),nocol():
            for s in(-1,1): box('rail',10.1,-.05,s*.75-.04,r1,.012,s*.75+.04);box('dark',10.1,-.05,s*.75-.18,r1,.004,s*.75-.04) 
            if deg!=180: box('red',r1,.0,-1.2,r1+.25,.9,1.2,.03)
        if deg!=180: 
            q=P(r1+.12,a);W.col.append({'t':'b','c':[q[0],.45,q[2]],'h':[.15,.45,1.2],'ry':-a})
    # 석탄 더미 (서남쪽), 급수탑, 작업대
    a=math.radians(128)
    with at(*P(19.5,a),-a+pi/2):
        with nocol():
            for s in(-1,1): box('planks',s*2.6-.08,0,-2,s*2.6+.08,1.5,1.6,.01)
            box('planks',-2.6,0,-2.1,2.6,1.9,-1.95,.01) if 0 else box('planks',-2.6,0,1.95,2.6,1.9,2.1,.01)
        solid(-2.7,0,-.6,2.7,1.2,2.1)
        def hill(u,v):
            x=-2.5+5*u;z=-1.7+3.6*v;h=1.5*max(0,math.sin(pi*u))**.5*max(0,v)**.7*(1 if v<.95 else .97);j=math.sin(x*13.1+z*7.7)*.05+math.sin(x*5.3-z*17.9)*.05;return (x,max(0,h+j*(1 if 0<u<1 and v>0 else 0)),z)
        surf('coal',hill,34,26,(5,4),flip=True);anchor('coal',0,.9,-.6,pi)
        with kind('vx'):
            for k in range(70):
                x,z=R.uniform(-2.3,2.3),R.uniform(-2.5,.8);u=(x+2.5)/5;v=max(0,(z+1.7)/3.6);y=hill(u,v)[1] if v>0 else 0;s=R.uniform(.05,.14)
                with at(x,y,z,R.uniform(0,3),R.uniform(0,3)): cbox('coal',0,0,0,s*1.3,s,s,s*.25,False)
    for i,deg in enumerate((60,150 if 0 else 158,-105,15)):   # 밸브 넷
        a=math.radians(deg);r=22.6
        with at(*P(r,a),-a-pi/2):  # 앞(+z)=가운데 쪽
            with kind('vx'):
                cbox('irong',0,.55,-.3,.5,1.1,.3,.02,False);lathe('irong',0,1.35,-.15,[(.2,-.1),(.24,-.05),(.24,.1),(.15,.2),(.06,.22)],16,axis='z')
                cbox('stone',0,.06,-.2,.9,.12,.8,.02,False)
            solid(-.5,0,-.6,.5,1.6,.05)
            tube('irong',[(0,1.1,-.38),(0,2.75,-.38)],.03,6);task(0,2.65,-.38,0,75,.65)
            anchor(f'valve{i}',0,1.35,.15);anchor(f'vsign{i}',0,2.05,-.25,0)
        q=P(r-.12,a)
        with dyn(f'valve{i}',q[0],1.35,q[2],-a-pi/2):
            tube('red',[(.36*math.cos(t),.36*math.sin(t),.1) for t in [2*pi*k/30 for k in range(30)]],.032,8,True);cyl('steel',0,0,-.1,.035,.26,10,axis='z')
            for k in range(4): t=pi/2*k;tube('red',[(0,0,.1),(.36*math.cos(t),.36*math.sin(t),.1)],.022,6)
    # 압력계판: 기관차 자리(-60도) 옆 -45도쯤, 벽 가까이
    a=math.radians(-45);q=P(21.6,a)
    with at(q[0],0,q[2],-a-pi/2):
        with kind('vx'):
            for s in(-1,1): cbox('irong',s*1.75,1.2,-.1,.12,2.4,.12,.01,False)
            cbox('irong',0,1.75,-.08,3.6,1.3,.08,.02,False)
            for k in range(4): lathe('brass',-1.29+k*.86,1.85,-.04,[(.3,0),(.36,.0),(.37,.05),(.34,.08),(.3,.08)],30,axis='z') if 0 else tube('brass',[(-1.29+k*.86+.35*math.cos(t),1.85+.35*math.sin(t),.0) for t in [2*pi*j/36 for j in range(36)]],.035,8,True)
        [task(s*.9,2.5,-.05,0,60,.6) for s in(-1,1)];solid(-1.9,0,-.2,1.9,2.4,.05);anchor('gauges',0,1.85,-.035)
    with dyn('gneedle',0,0,0): cbox('red',0,.12,0,.016,.3,.006);cyl('black',0,0,-.004,.03,.016,12,axis='z')
    GP=[P(21.6,a) for _ in range(4)]
    # 천장 관: 밸브 i → 계기. 경로를 눈으로 따라간다
    with at(q[0],0,q[2],-a-pi/2): gp=[W.M[-1]@Vector((-1.29+k*.86,2.4,-.12)) for k in range(4)]
    vd=[60,158,-105,15];conn=[(0,(0,1)),(1,(1,2)),(2,(2,3)),(3,(3,))]
    with kind('vx'):
        for i,ks in conn:
            d=vd[i];r=19.2-.55*i;y=5.4+.42*i;a0=math.radians(d);p0=P(22.7,a0);mm=PIPEM[i]
            end=-45-3-i*1.6
            # 도는 방향: 문(90도)을 지나도 높이 5m라 괜찮다
            if d==60: ds=[d-k*3 for k in range(200) if d-k*3>-45+4+i]
            elif d==15: ds=[d-k*3 for k in range(200) if d-k*3>-45+4]
            elif d==158: ds=[d+k*3 for k in range(200) if d+k*3<315-6]
            else: ds=[d+k*3 for k in range(200) if d+k*3<-45-4]
            ring=[P(r,math.radians(e),y) for e in ds];g=[gp[k] for k in ks]
            t=ring[-1];g0=g[0];path=bend([p0:=(p0[0],1.6,p0[2]),(p0[0],y,p0[2])]+[ring[0]],.4)+ring[1:]
            tube(mm,path+[tuple(v) for v in bend([ring[-1],(g0.x,y,g0.z),(g0.x,2.4,g0.z)],.35)[1:]],.075,10)
            if len(g)>1:
                g1=g[1];m=Vector((g0.x,y-.0,g0.z)).lerp(Vector((g0.x,2.4,g0.z)),.35+.12*i);tube(mm,bend([tuple(m),(g1.x,m.y,g1.z),(g1.x,2.4,g1.z)],.2),.06,8);lathe('brass',m.x,m.y-.1,m.z,[(.08,0),(.12,.03),(.12,.17),(.08,.2)],12)
            for e in ds[::7]:
                u=P(r,math.radians(e),y);tube('iron',[u,(u[0],y+1.2,u[2])],.015,4);tube('iron',[P(r-.09,math.radians(e),y),P(r+.09,math.radians(e),y)],.09,6)
    # 물대, 작업대, 공구, 폐차륜
    b=math.radians(-15);q=P(18,b)
    with at(*P(20.8,math.radians(105)),-math.radians(105)-pi/2),kind('vx'):
        box('oak',-1.8,.85,-.5,1.8,.93,.4,.01,False)
        for s in(-1,1): box('oak',s*1.6-.06,0,-.4,s*1.6+.06,.85,.3,.01,False)
        solid(-1.8,0,-.5,1.8,.93,.4);box('planks',-1.7,1.1,-.55,1.7,2.3,-.5,.0,False)
        for k in range(9): cbox('steel',-1.5+k*.36,1.7,-.47,.05+.03*(k%3),.5+.1*(k%4),.03,.008,False)
        for k in range(6): cyl('iron',-1.3+k*.5,.93,-.1+.1*(k%2),.06+.02*(k%3),.08,14)
    for deg,r in((-168,20.5),(-135,20.5),(-15,19.5),(30,20.6)):
        q=P(r,math.radians(deg))
        if deg in(-135,-168):
            for k in range(3):
                with at(q[0],0,q[2]+.0,math.radians(-deg)),kind('vx'): 
                    for s in(-1,1): wheel('rust',-.6+k*.9,.5,s*.75,.5)
                    cyl('rust',-.6+k*.9,.5,-.8,.06,1.6,10,axis='z')
            W.col.append({'t':'c','x':q[0],'z':q[2],'r':1.3,'y0':0,'y1':1})
        else: barrel(q[0],0,q[2]);barrel(q[0]+.7,0,q[2]+.35);crate(q[0]-.4,0,q[2]+1.1,.9,.4)
    for i in range(12):
        a=2*pi*(i+.5)/12+pi/12;p=P(12.9,a)
        if i%2==0: pendant(p[0],6.6,p[2],roof(12.9)-.3,.6,power=700)
    for i in range(8):
        a=2*pi*(i+.5)/8;p=P(20.6,a);pendant(p[0],5.6,p[2],roof(20.6)-.3,.45,power=420)
    pendant(cx,9.5,cz,H1+3.9,.8,power=1100)
    # 전차대: 바닥 높이의 둥근 판
    with dyn('table',cx,0,cz):
        poly('planks',[(10*math.cos(2*pi*i/96),10*math.sin(2*pi*i/96)) for i in range(96)],[[(-9.93,-1.7),(-9.93,1.7),(9.93,1.7),(9.93,-1.7)]],lambda u,v:(u,0,v),flip=True)
        poly('treadd',[(-9.93,-1.7),(9.93,-1.7),(9.93,1.7),(-9.93,1.7)],[],lambda u,v:(u,0,v),flip=True)
        for s in(-1,1): box('rail',-9.9,-.02,s*.75-.04,9.9,.03,s*.75+.04)
        tube('yellow',[(9.96*math.cos(2*pi*i/96),.0,9.96*math.sin(2*pi*i/96)) for i in range(96)],.03,6,True)
        for s in(-1,1):   # 미는 막대
            for t in(-1,1):
                tube('irong',[(s*8.8,0,t*2.5),(s*8.8,1.05,t*2.5)],.04,8)
            tube('yellow',[(s*8.8,1.05,-4.2 if 0 else 1.9),(s*8.8,1.05,4.4)],.05,10);tube('yellow',[(s*8.8,1.05,-1.9),(s*8.8,1.05,-4.4)],.05,10)
        cbox('irong',7.2,.45,2.4,.35,.9,.35,.02);
    with dyn('tlock',0,0,0): cbox('steel',0,.45,0,.05,.9,.05,.01);cyl('red',0,.85,0,.035,.2,12,bev=.01)
    light('round','sun',0,0,0,1.0,(.55,.72,1),.02,'lamp2',dir=(-.45,-.75,.45)) if 0 else None
PIPEM=['pipe','pipe','pipe','pipe']
def wheel(m,x,y,z,r,spokes=8,bal=False):
    lathe(m,x,y,z+.07,[(r-.09,0),(r+.03,0),(r+.03,.02),(r,.035),(r,.14),(r-.09,.14)] ,28,axis='z')
    lathe(m,x,y,z+.07,[(r-.09,.14),(r-.09,.0)],28,axis='z')
    cyl(m,x,y,z+.08,.13*r/.6,.17,14,axis='z',bev=.01)
    for k in range(spokes):
        a=2*pi*k/spokes;tube(m,[(x,y,z),(x+(r-.05)*math.cos(a),y+(r-.05)*math.sin(a),z)],.035,6)
def loco():
    """탱크 기관차. 원점: 레일 위 가운데, 앞=+x. 길이 10.6"""
    W.zone='round'
    with dyn('loco'):
        ax=(-1.5,.35,2.2)
        box('black',-4.9,.95,-.95,5.0,1.2,.95,.02);box('black',-4.9,1.2,-1.35,5.0,1.27,1.35,.015)      # 틀과 발판
        for s in(-1,1): box('locog',-1.9,1.27,s*.72,3.6,2.35,s*1.32,.05);tube('gold',[(-1.8,1.36,s*1.326),(3.5,1.36,s*1.326),(3.5,2.26,s*1.326),(-1.8,2.26,s*1.326)],.012,4,True)
        lathe('locog',-2.4,2.55,0,[(0,0),(.88,0),(.88,5.9)],36,axis='x');lathe('black',3.5,2.55,0,[(.88,0),(.9,.02),(.9,1.15),(.86,1.2),(.4,1.27),(0,1.28)],36,axis='x')
        for x in(-1.9,-.1,1.7,3.48): lathe('brass',x,2.55,0,[(.885,0),(.9,.01),(.9,.07),(.885,.08)],36,axis='x')
        lathe('steel',4.7,2.55,0,[(.62,0),(.62,.04),(.1,.12),(0,.12)],28,axis='x');cbox('steel',4.86,2.55,0,.04,.05,.7,.01);
        lathe('black',4.05,3.3,0,[(.32,0),(.24,.1),(.2,.25),(.2,.75),(.24,.8),(.3,.9),(.3,.96),(.22,.98),(.18,.8),(0,.75)],24)  # 굴뚝
        lathe('brass',.9,3.3,0,[(.36,0),(.33,.12),(.33,.45),(.28,.62),(.14,.72),(0,.74)],28);lathe('locog',-.8,3.35,0,[(.3,0),(.28,.08),(.28,.3),(.18,.4),(0,.42)],24)
        cyl('brass',-1.75,3.4,.12,.05,.35,12);cyl('brass',-1.75,3.4,-.12,.05,.35,12)
        # 운전실
        for s in(-1,1):
            wall('locog',(-2.4 if s>0 else -4.4),s*1.32,(-4.4 if s>0 else -2.4),s*1.32,1.27,3.55,.06,[dict(u=.62 if s>0 else 1.38,w=.7,h=3.2,v0=2.35)]) if 0 else None
            box('locog',-4.4,1.27,s*1.27,-4.15,3.55,s*1.33,.01);box('locog',-3.3,1.27,s*1.27,-2.4,2.3,s*1.33,.01);box('locog',-2.55,2.3,s*1.27,-2.4,3.55,s*1.33,.01);box('locog',-3.3,2.3,s*1.27,-3.2,3.55,s*1.33,.01);box('locog',-4.4,3.35,s*1.27,-2.4,3.55,s*1.33,.01)
            tube('brass',[(-4.1,1.35,s*1.4),(-4.1,2.8,s*1.4)],.018,6);tube('brass',[(-3.36,1.35,s*1.4),(-3.36,2.8,s*1.4)],.018,6)
            for y in(.45,.85): box('tread',-4.05,y,s*1.15,-3.4,y+.03,s*1.42)
            box('black',-4.05,.45,s*1.36,-4.0,1.25,s*1.42);box('black',-3.45,.45,s*1.36,-3.4,1.25,s*1.42)
        wall('locog',-2.42,1.27,-2.42,-1.27,1.27,3.55,.05,[dict(u=u,w=.5,h=2.95,r='c') for u in(.45,2.09)]);
        surf('black',lambda u,v:(-4.75+2.6*u,3.55+.32*math.sin(pi*v),1.45*math.cos(pi*v)),1,14,(2.6,3),flip=False);surf('black',lambda u,v:(-4.75+2.6*u,3.5+.32*math.sin(pi*v),1.45*math.cos(pi*v)),1,14,(2.6,3),flip=True)
        for xx,ff in((-4.75,0),(-2.15,1)): surf('black',lambda u,v:(xx,3.4+(.1+.37*math.sin(pi*u))*v+.0,1.45*math.cos(pi*u)),14,1,(3,.3),flip=bool(ff))
        box('black',-4.9,1.27,-1.33,-4.75,2.6,1.33,.02)   # 뒤 석탄함
        lathe('black',-2.5,2.3,0,[(0,0),(.7,0),(.72,.1)],28,axis='x')
        tube('coal',[(-4.6,2.5,-1),(-4.6,2.5,1)],.2,7)
        for z in(-.5,.5): tube('copper',[(-2.55,2.2,z),(-2.62,2.9,z*.8),(-2.55,3.3,z*.4)],.022,6)
        for k in range(3): cyl('brass',-2.6,2.95,-.4+k*.4,.1,.05,16,axis='x')
        # 앞뒤 완충 들보
        for x,s in((5.05,1),(-4.95,-1)):
            box('red',x-.07,.75,-1.3,x+.07,1.28,1.3,.015)
            for z in(-.85,.85): cyl('black',x if s>0 else x-.42,1.02,z,.1,.42,14,axis='x');cyl('steel',x+s*.42-(.05 if s<0 else 0),1.02,z,.22,.05,22,axis='x')
            tube('steel',[(x,1.0,0),(x+s*.25,.95,0),(x+s*.25,.75,0)],.04,8)
            for z in(-1.0,1.0): cyl('brass',x+(0 if s>0 else -.22),1.55,z,.13,.22,18,axis='x');cyl('brass',x+.0*s,1.29,z,.05,.16,8)
        cyl('brass',4.5,3.5,0,.2,.34,22,axis='x');
        for s in(-1,1):   # 실린더와 밸브 장치
            cyl('locog',3.35,.72,s*1.12,.3,1.1,22,axis='x',bev=.02);cyl('steel',3.3,.72,s*1.12,.31,.06,22,axis='x');cyl('steel',4.4,.72,s*1.12,.31,.06,22,axis='x');cyl('black',3.4,1.12,s*1.05,.14,1.0,14,axis='x')
            tube('steel',[(3.3,.72,s*1.2),(2.3,.72,s*1.2)],.035,8)
            tube('brass',[(-2.3,3.05,s*.78),(3.4,3.05,s*.78)],.022,6)
        box('black',-2.0,.55,-.6,2.8,.98,.6)
        for x in(3.9,-3.6): cyl('steel',x,.42,-.7,.05,1.4,10,axis='z')
    with dyn('lwheel'):
        for s in(-1,1): 
            wheel('wheelr',0,0,s*.75,.6,10);cbox('wheelr',.0,-.42,s*.75+0,.5,.16,.1,.03);cyl('steel',0,.28,s*.95-.09,.05,.18,12,axis='z')
        cyl('steel',0,0,-.8,.07,1.6,12,axis='z')
    with dyn('lpony'):
        for s in(-1,1): wheel('wheelr',0,0,s*.75,.42,9)
    with dyn('lrod'): box('steel',-2.0,-.05,-.025,1.95,.05,.025,.01);[cyl('steel',x,0,-.045,.09,.09,16,axis='z') for x in(-1.85,0,1.85)]
    with dyn('lmain'): box('steel',0,-.06,-.025,2.6,.06,.025,.01);cyl('steel',0,0,-.05,.1,.1,16,axis='z')
def coach():
    """객차. 원점: 레일 위 가운데, 길이 16, 앞=+x"""
    W.zone='shed';L=16;z=1.42
    with dyn('coach'):
        box('black',-L/2,.85,-1.2,L/2,1.12,1.2,.02);n=6;ww=1.25
        us=[2.55+i*(L-5.1)/(n-1) for i in range(n)]
        for s in(-1,1):
            a,b=((-L/2,L/2) if s>0 else (L/2,-L/2))
            ops=[dict(u=u,w=ww,h=3.0,r=.12,n=6,v0=2.05) for u in us]+[dict(u=u,w=.6,h=2.95,v0=2.1) for u in(.75,L-.75)]
            wall('coachb',a,s*z,b,s*z,1.12,1.95,.06,[]);wall('coachc',a,s*z,b,s*z,1.95,3.35,.06,ops,back='none',reveal='woodd')
            for p in ops:   # 창틀, 손잡이, 발판
                q=archpts(p['u'],p['w'],p['h'],p.get('r',0),6,p['v0']);X=lambda u:a+(b-a)/L*u;tube('gold',[(X(u),v,s*(z+.006)) for u,v in q],.016,6,True)
                if p['w']>1: box('woodd',X(p['u'])-ww/2,2.80,s*(z-.05),X(p['u'])+ww/2,2.835,s*(z-.02))
                else:
                    tube('gold',[(X(p['u'])-.2,1.78,s*(z+.045)),(X(p['u'])-.06,1.78,s*(z+.045))],.012,6)
                    for y,o in((.32,.24),(.66,.12)): cbox('black',X(p['u']),y,s*(z-.06+o/2),.66,.03,.26,.006);[box('black',X(p['u'])+t*.32-.012,y,s*(z-.12),X(p['u'])+t*.32+.012,1.12,s*(z-.09)) for t in(-1,1)]
            for y,h,m in((1.93,.05,'gold'),(3.28,.05,'gold'),(1.2,.03,'gold')): box(m,-L/2,y,s*z,L/2,y+h,s*(z+.018))
            for u in(.35,1.15,L-.35,L-1.15): x=-L/2+u;tube('brass',[(x,1.5,s*(z+.06)),(x,2.6,s*(z+.06))],.016,6)
            for u in(.35,1.15,L-.35,L-1.15): x=-L/2+u;box('gold',x-.012,1.2,s*z,x+.012,3.28,s*(z+.012))
            box('wood',-L/2,1.12,s*(z-.08),L/2,1.95,s*(z-.06))
        surf('roofg',lambda u,v:(-L/2-.15+(L+.3)*u,3.35+.55*math.sin(pi*v)**.8,1.5*math.cos(pi*v)),1,20,(16,4))
        for x,fl in((-L/2,0),(L/2,1)):
            ys=[(1.5*math.cos(pi*i/20),3.35+.55*math.sin(pi*i/20)**.8) for i in range(21)];P=[(-z,1.12),(z,1.12)]+[(max(-z,min(z,p[0])),p[1]) for p in ys]
            poly('coachb',P,[[(-.45,1.15),(-.45,2.95),(.45,2.95),(.45,1.15)]],lambda u,v,x=x:(x,v,u),flip=not fl);poly('wood',P,[[(-.45,1.15),(-.45,2.95),(.45,2.95),(.45,1.15)]],lambda u,v,x=x,fl=fl:(x-(.05 if fl else -.05),v,u),flip=bool(fl))
            s=1 if fl else -1
            for zz in(-.85,.85): cyl('black',x if s>0 else x-.3,1.0,zz,.09,.3,12,axis='x');cyl('steel',x+s*.3-(.04 if s<0 else 0),1.0,zz,.2,.04,20,axis='x')
            box('black',x,1.2,-.6,x+s*.28,3.0,-.5);box('black',x,1.2,.5,x+s*.28,3.0,.6);box('black',x,2.95,-.6,x+s*.28,3.1,.6)
        for x in(-5.5,-2,2,5.5): lathe('black',x,3.85,0,[(.16,0),(.16,.15),(.22,.2),(.2,.26),(0,.3)],14)
        for x in(-5.3,5.3):    # 대차
            for a in(-1,1):
                for s in(-1,1): wheel('iron',x+a*.9,.42,s*.72,.42,9)
                cyl('steel',x+a*.9,.42,-.75,.05,1.5,10,axis='z')
            for s in(-1,1): box('black',x-1.3,.42,s*.92,x+1.3,.62,s*1.0,.02);[cyl('steel',x+a*.9,.42,s*.96-.05,.12,.12,12,axis='z') for a in(-1,1)];tube('steel',[(x-.3,.7,s*.96),(x+.3,.7,s*.96)],.07,8)
        for s in(-1,1): tube('iron',[(-3.6,.95,s*1.1),(-2.6,.45,s*1.1),(2.6,.45,s*1.1),(3.6,.95,s*1.1)],.03,6)
        cyl('black',-1.2,.6,.3,.22,2.4,16,axis='x')
    with dyn('coachin'):   # 불 켜진 객차 안. 따로 따뜻한 빛을 받는다
        surf('cream',lambda u,v:(-L/2+L*u,3.3+.5*math.sin(pi*v)**.8,1.42*math.cos(pi*v)),1,14,(16,4),flip=True)
        poly('floorw',[(-L/2,-1.36),(L/2,-1.36),(L/2,1.36),(-L/2,1.36)],[],lambda u,v:(u,1.13,v),flip=True)
        for s in(-1,1):
            a,b=((L/2,-L/2) if s>0 else (-L/2,L/2));zi=z-.062
            wall('panel',a,s*zi,b,s*zi,1.13,3.35,0,ops)
        for x in(-L/2+1.55,L/2-1.55): 
            for f in(0,1): poly('panel',[(-1.36,1.13),(1.36,1.13),(1.36,3.6),(-1.36,3.6)],[[(-.36,1.14),(-.36,3.0),(.36,3.0),(.36,1.14)]],lambda u,v,x=x,f=f:(x+f*.02,v,u),flip=not f)
        for i in range(n):
            x=-L/2+us[i]
            for s in(-1,1):
                for t in(-1,1):
                    cbox('velvet',x+t*.62,1.62,s*.88,.42,.14,.92,.04);cbox('velvet',x+t*.86,2.05,s*.88,.12,.85,.92,.04);cbox('wood',x+t*.93,1.9,s*.88,.04,1.5,.96,.01);cbox('wood',x+t*.62,1.35,s*.88,.4,.42,.06,.01)
                    cbox('canvas',x+t*.80,2.33,s*.88,.02,.24,.5,.008)
                    for f in(0,1): surf('velvet',lambda u,v,x=x,s=s,t=t:(x+t*(ww/2+.03-(.30-.13*math.exp(-((v-.38)/.16)**2))*u),2.04+1.06*v,s*(1.30+.022*math.sin(u*22))),16,10,(.3,1),flip=(f==0)==(s*t>0))
                    cbox('gold',x+t*(ww/2-.07),2.44,s*1.30,.2,.025,.075,.008)
                for f in(0,1): surf('velvet',lambda u,v,x=x,s=s:(x-ww/2-.03+(ww+.06)*u,2.98+.14*v-.03*abs(math.sin(u*pi*5))*(1-v),s*(1.32+.012*math.sin(u*70))),40,2,(1.3,.15),flip=(f==0)==(s>0))
                cbox('woodd',x,1.98,s*1.02,.46,.035,.6,.01);cyl('gold',x,1.13,s*.95,.025,.85,10);cyl('gold',x,2.0,s*1.12,.045,.02,14);cyl('gold',x,2.02,s*1.12,.01,.1,8)
    with dyn('coachglow'):
        for i in range(n):
            for s in(-1,1): lathe('lampglass',-L/2+us[i],2.11,s*1.12,[(.075,0),(.04,.10)],14);lathe('lampglass',-L/2+us[i],2.11,s*1.12,[(0,.0),(.074,.001)],14)
        for s in(-1,1):
            for u in(.75,L-.75): x=-L/2+u;emit('vglass',[(x-.3,2.1,s*1.40),(x+.3,2.1,s*1.40),(x+.3,2.95,s*1.40),(x-.3,2.95,s*1.40)],[(0,1,2,3) if s>0 else (3,2,1,0)],[[(0,0),(1,0),(1,1),(0,1)]])
        for u in [2.55+i*(L-5.1)/(n-1) for i in range(n)]: lathe('lampglass',-L/2+u,3.5,0,[(0,0),(.12,.04),(.14,.12),(.08,.2)],12)
    with dyn('dest'):   # 행선 두루마리 틀(객차 옆 가운데 위)
        cbox('black',0,0,0,2.3,.46,.1,.015);cbox('brass',0,.25,0,2.36,.03,.14,.006);cbox('brass',0,-.25,0,2.36,.03,.14,.006)
        cyl('brass',1.28,0,-.0,.03,.1,10,axis='z')
def ending():
    """그믐역: 작은 간이역"""
    W.zone='end';W.kind='lm';ox,oz=0,400
    with at(ox,0,oz),nocol():
        poly('plat',[(-22,-3.4),(22,-3.4),(22,3),(-22,3)],[],lambda u,v:(u,0,v),flip=True);poly('stone',[(-22,3),(22,3),(22,3.6),(-22,3.6)],[],lambda u,v:(u,0,v),flip=True);wall('brickd',-22,3.55,22,3.55,-1.12,0,0)
        for a in((-22,-3.4,-22,3.6),): pass
        with kind('vx'):
            surf('ballast',lambda u,v:(-90+180*u,-1.12,20-16.5*v),60,8,(180,16));surf('grass',lambda u,v:(-90+180*u,-1.12+.5*min(1,v*8) if v>0 else -1.12,3.5-60*v),60,24,(180,60))
        wall('timber',22,-3.4,-22,-3.4,-.6,0,0) if 0 else None
        wall('planksd',-4,-2.6,4,-2.6,0,2.9,.12,[dict(u=2,w=1.2,h=2.1,v0=1.0),dict(u=6,w=1.2,h=2.1,v0=1.0)]);
        for x in(-4,4): box('timber',x-.08,0,-2.7,x+.08,3.2,-2.5);box('timber',x-.08,0,.4,x+.08,2.8,.56)
        V=[(-4.6,3.35,-2.9),(4.6,3.35,-2.9),(4.6,2.75,.9),(-4.6,2.75,.9)];emit('roofg',V,[(3,2,1,0)],[[(0,4),(9,4),(9,0),(0,0)]]);emit('timber',V,[(0,1,2,3)],[[(0,0),(9,0),(9,4),(0,4)]])
        bench(0,-1.9,0,3)
        with kind('vx'):
            lathe('iron',6.5,0,1.2,[(.2,0),(.2,.1),(.08,.3),(.05,.5),(.045,3.3),(.09,3.35),(0,3.45)],12)
            for s in(-1,1): cyl('iron',9.5+s*1.4,0,0,.05,2.4,10)
            cbox('iron',9.5,1.9,0,2.9,.9,.07,.01,False);box('oak',-22,.0,-3.5,22,.05,-3.4,0,False)
            for i in range(23):
                x=-22+i*2;cbox('oak',x,.5,-3.4,.09,1.0,.09,.01,False)
            for y in(.45,.9): cbox('oak',0,y,-3.4,44,.09,.04,0,False)
            for i in range(160):
                x=R.uniform(-60,60);zz=R.uniform(-30,-4);h=R.uniform(.3,.9)
                V=[(x-.25,-.6,zz),(x+.25,-.6,zz),(x+.1,h-.6,zz+.1)];emit('grass',V,[(0,1,2),(2,1,0)],[[(0,0),(1,0),(1,1)]]*2)
        with kind('gl'): globe(6.5,3.1,1.2,.2) if 0 else globe(6.5,3.62,1.2,.2)
        light('end','point',6.5,3.62,1.2,260,(1,.72,.42),.2);light('end','point',0,2.4,-1,50,(1,.72,.42),.1)
        with kind('gl'): globe(0,2.55,-1,.1)
        track(-80,80,5.4,-1.12,False)
