from lib import *
import random
R=random.Random(7)
def bench(x,z,ry=0,L=4):
    with at(x,0,z,ry),kind('vx'):
        for s in(-1,1):
            cbox('wood',0,.44,s*.3,L-.1,.05,.5,.02,False)
            for k in range(5):
                y=.52+k*.13;cbox('wood',0,y,s*(.07-k*.002),L-.1,.115,.035,.012,False)
        n=max(2,round(L/1.3)+1)
        for i in range(n):
            u=-L/2+L*i/(n-1);cbox('woodd',u,.6,0,.09,1.2,.12,.02,False);cbox('woodd',u,.62,0,.08,.06,1.1,.02,False);cbox('woodd',u,.05,0,.1,.1,1.05,.02,False)
            for s in(-1,1): cbox('woodd',u,.33,s*.48,.07,.62,.07,.015,False)
        cbox('woodd',0,1.2,0,L+.12,.07,.2,.02,False)
        solid(-L/2,0,-.5,L/2,1.2,.5)
def globe(x,y,z,r=.17,name=None):
    lathe('lampglass',x,y-r,z,[(r*math.sin(pi*i/10),r-r*math.cos(pi*i/10)) for i in range(11)],14)
def pendant(x,y,z,top,r=.45,zone=None,power=260,color=(1,.72,.42)):
    """에나멜 갓등"""
    with kind('vx'):
        tube('black',[(x,y+.3,z),(x,top,z)],.018,6)
        lathe('enamel',x,y,z,[(r,0),(r*.96,.05),(r*.6,.18),(r*.28,.26),(.07,.33),(0,.34)],24)
        lathe('cream',x,y,z,[(0,.31),(.06,.3),(r*.27,.23),(r*.58,.155),(r*.94,.03),(r,0)],24)
    with kind('gl'): globe(x,y+.06,z,.12)
    light(zone or W.zone,'spot',x,y-.02,z,power*2.6,color,.12,ang=2.85);light(zone or W.zone,'point',x,y-.25,z,power*.35,color,.1)
def chandelier(i,x,y,z,top):
    with kind('vx'):
        tube('brass',[(x,y,z),(x,top,z)],.035,8)
        for yy,r in((y,1.35),(y+.9,.75)):
            lathe('brass',x,yy,z,[(r-.05,-.05),(r+.05,-.05),(r+.07,0),(r+.05,.05),(r-.05,.05),(r-.07,0),(r-.05,-.05)],40)
            for k in range(4):
                a=pi/2*k+.4;tube('brass',[(x+r*math.cos(a),yy,z+r*math.sin(a)),(x,yy+.5,z)],.018,6)
        lathe('brass',x,y-.25,z,[(0,-.12),(.09,-.05),(.13,.05),(.07,.2),(.04,.3)],16)
    with dyn(f'lamp{i}',x,y,z),kind('gl'):
        for r,n,yy in((1.35,10,.0),(.75,6,.9)):
            for k in range(n):
                a=2*pi*k/n;globe(r*math.cos(a),yy+.2,r*math.sin(a),.15)
    light('hall','point',x,y+.4,z,1500,(1,.74,.44),1.0,'lamp')
def suitcase(m,w,h,d,strap=True):
    """원점: 바닥 가운데"""
    cbox(m,0,h/2,0,w,h,d,.035,False);t='woodd'
    cbox('trim',0,h/2,0,w+.008,.02,d+.008,0,False)
    for sx in(-1,1):
        if strap: cbox(t,sx*w*.28,h/2,0,.05,h+.014,d+.016,.005,False)
        cbox('brass',sx*w*.28,h*.62,d/2+.012,.07,.06,.02,.004,False)
        for sz in(-1,1):
            for sy in(0,1): cbox('brass',sx*(w/2-.03),sy*(h-.06)+.03,sz*(d/2-.03),.075,.075,.075,.012,False)
    tube(t,[(-.1,h,0),(-.09,h+.055,0),(.09,h+.055,0),(.1,h,0)],.014,6)
def crate(x,y,z,s,ry=0,col=True,m='oak'):
    with at(x,y,z,ry),kind('vx'):
        cbox(m,0,s/2,0,s*.96,s*.96,s*.96,0,col)
        for a in(-1,1):
            for b in(-1,1):
                cbox(m,a*s*.45,s/2,b*s*.47,s*.1,s,s*.06,.006,False);cbox(m,a*s*.47,s/2,b*s*.45,s*.06,s,s*.1,.006,False)
                cbox(m,0,s/2+b*s*.45,a*s*.475,s*.8,s*.1,s*.05,.006,False);cbox(m,a*s*.475,s/2+b*s*.45,0,s*.05,s*.1,s*.8,.006,False)
def barrel(x,y,z,r=.32,h=.9):
    with kind('vx'):
        lathe('oak',x,y,z,[(0,0),(r*.85,0),(r*.97,h*.25),(r,h*.5),(r*.97,h*.75),(r*.85,h),(r*.8,h),(r*.8,h-.03),(0,h-.03)],20)
        for k,q in((.12,.915),(.3,.985),(.7,.985),(.88,.915)): lathe('iron',x,y+h*k,z,[(r*q,-.025),(r*q+.012,-.025),(r*q+.012,.025),(r*q,.025)],20)
    addcol(x-r,y,z-r,x+r,y+h,z+r)
def sack(x,y,z,ry=0,s=1):
    with at(x,y,z,ry,sc=s),kind('vx'):
        lathe('canvas',0,0,0,[(0,0),(.3,.0),(.38,.12),(.36,.4),(.27,.62),(.1,.74),(.06,.78),(.13,.9),(.1,.92),(0,.86)],14)
def ibeam(m,x0,y,z,x1,h=.3,w=.2,axis='x'):
    if axis=='x':
        box(m,x0,y,z-.012,x1,y+h,z+.012,0,False);box(m,x0,y,z-w/2,x1,y+.025,z+w/2,0,False);box(m,x0,y+h-.025,z-w/2,x1,y+h,z+w/2,0,False)
    else:
        box(m,z-.012,y,x0,z+.012,y+h,x1,0,False);box(m,z-w/2,y,x0,z+w/2,y+.025,x1,0,False);box(m,z-w/2,y+h-.025,x0,z+w/2,y+h,x1,0,False)
def column(m,x,y,z,r,h,cap='trav',n=24):
    lathe(m,x,y,z,[(r*1.5,0),(r*1.5,.16),(r*1.4,.18),(r*1.42,.26),(r*1.3,.34),(r*1.1,.38),(r*1.08,.44),(r,.5),(r*.9,h-.62),(r*.98,h-.6),(r*.98,h-.55),(r*.9,h-.52),(r*.92,h-.42),(r*1.25,h-.2),(r*1.4,h-.16),(r*1.4,h)],n)
    W.col.append({'t':'c','x':x,'z':z,'r':r*1.35,'y0':y,'y1':y+h})
def ironcol(x,y,z,h,r=.14):
    with kind('vx'):
        lathe('iron',x,y,z,[(r*2.2,0),(r*2.2,.12),(r*1.7,.2),(r*1.7,.7),(r*1.9,.75),(r*1.2,.9),(r,1.0),(r*.9,h-.6),(r*1.3,h-.5),(r*1.1,h-.4),(r*1.9,h-.12),(r*1.9,h)],16)
    W.col.append({'t':'c','x':x,'z':z,'r':r*1.9,'y0':y,'y1':y+h})
def rail(m,P,h=1.0,step=.14,r=.012,top='brass',col=True):
    """난간: 점들을 잇는 손잡이와 살"""
    with kind('vx'):
        tube(top,[(p[0],p[1]+h,p[2]) for p in P],.032,8);tube(m,[(p[0],p[1]+.1,p[2]) for p in P],.018,6)
        for a,b in zip(P,P[1:]):
            a,b=Vector(a),Vector(b);L=(b-a).length;n=max(1,int(L/step))
            for i in range(n+1):
                q=a.lerp(b,i/n);big=i%10==0
                if big: cbox(m,q.x,q.y+h/2,q.z,.05,h,.05,0,False)
                else: tube(m,[(q.x,q.y+.1,q.z),(q.x,q.y+h,q.z)],r,4)
            if col and abs(a.y-b.y)<.01:
                e=.06;addcol(min(a.x,b.x)-e,a.y,min(a.z,b.z)-e,max(a.x,b.x)+e,a.y+h,max(a.z,b.z)+e)
def stairs(m,x0,x1,z0,z1,y0,y1,n):
    """z0에서 z1로 갈수록 높아짐"""
    dz=(z1-z0)/n;dy=(y1-y0)/n
    for i in range(n):
        a=z0+dz*i;box(m,x0,y0+dy*i-.0,a,x1,y0+dy*(i+1),z1 if False else a+dz*1.0,0,False,skip='d')
        nose=.03*(1 if dz<0 else -1);box('stone',x0,y0+dy*(i+1)-.035,a+nose,x1,y0+dy*(i+1)+.002,a+dz,0,False,skip='d')
    ramp(x0,z0,x1,z1,y0,y1,'z')
def framed(m,x,y,z,w,h,ry,name,d=.05,fw=.09,**k):
    """벽에 걸린 액자. 그림은 anchor(name)"""
    with at(x,y,z,ry),kind('vx'):
        for s in(-1,1): cbox(m,s*(w/2+fw/2),0,0,fw,h+2*fw,d,.012,False);cbox(m,0,s*(h/2+fw/2),0,w,fw,d,.012,False)
        anchor(name,0,0,.01,0,w=w,h=h,**k)
def trunk(m,x,z,ry,w=1.0,h=.6,d=.55,y=0):
    with at(x,y,z,ry),kind('vx'):
        suitcase(m,w,h,d);solid(-w/2,0,-d/2,w/2,h,d/2)
def tube_station(x,z,ry,name,top=7):
    """압축공기 우편관"""
    with at(x,0,z,ry),kind('vx'):
        cbox('woodd',0,.45,.3,1.1,.9,.6,.02);cbox('brass',0,.92,.3,1.16,.04,.66,.01,False)
        for i,u in enumerate((-.28,.28)):
            tube('brass',bend([(u,.94,.3),(u,1.75,.3),(u,2.6,.12),(u,top,.12)],.3),.085,12)
            lathe('brass',u,.94,.3,[(.13,0),(.13,.05),(.1,.08),(.1,.5),(.12,.52),(.12,.58),(.09,.6)],16)
            for y in(3.2,5): lathe('brass',u,y,.12,[(.085,0),(.115,.02),(.115,.08),(.085,.1)],12)
        anchor(name,-.28,1.2,.42)

def task(x,y,z,ry=0,power=70,reach=.5,pas='lamp',zone=None,color=(1,.74,.45)):
    """작업등: 벽이나 기둥에서 뻗어 아래를 비춤 (앞=+z)"""
    with at(x,y,z,ry):
        with kind('vx'):
            tube('brass',bend([(0,-.1,0),(0,.12,reach*.35),(0,.1,reach)],.15),.014,6)
            lathe('enamel',0,-.04,reach,[(.13,0),(.125,.02),(.08,.1),(.03,.14),(0,.145)],18);lathe('cream',0,-.04,reach,[(0,.135),(.028,.13),(.075,.09),(.12,.015),(.13,0)],18)
        with kind('gl'): globe(0,.0,reach,.045)
        light(zone or W.zone,'spot',0,-.06,reach,power,color,.05,pas,ang=2.7);light(zone or W.zone,'point',0,-.12,reach,power*.12,color,.05,pas)
