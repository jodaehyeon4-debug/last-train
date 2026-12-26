# 하현역 모형 도구. 좌표는 게임 좌표(x 동, y 위, z 남), 단위 m
import math, numpy as np
from mathutils import Matrix, Vector
from mathutils.geometry import tessellate_polygon
pi=math.pi
class Part:
    __slots__=('v','f','uv')
    def __init__(s): s.v=[];s.f=[];s.uv=[]
class World:
    def __init__(s):
        s.g={}      # (zone, kind, mat) -> Part ; kind: lm(라이트맵) vx(꼭짓점 조명) gl(빛나거나 유리)
        s.dyn={}    # 이름 -> {'org':(x,y,z),'parts':{mat:Part},'zone':..}
        s.col=[];s.lights=[];s.anch={}
        s.zone=None;s.kind='lm';s.cur=None;s.M=[Matrix.Identity(4)];s.colon=True
    def part(s,m):
        if s.cur is not None: return s.dyn[s.cur]['parts'].setdefault(m,Part())
        return s.g.setdefault((s.zone,s.kind,m),Part())
W=World()
class at:
    def __init__(s,x=0,y=0,z=0,ry=0,rx=0,rz=0,sc=1): s.m=Matrix.Translation((x,y,z))@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X')@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(sc,4)
    def __enter__(s): W.M.append(W.M[-1]@s.m)
    def __exit__(s,*a): W.M.pop()
class kind:
    def __init__(s,k): s.k=k
    def __enter__(s): s.o=W.kind;W.kind=s.k
    def __exit__(s,*a): W.kind=s.o
class nocol:
    def __enter__(s): s.o=W.colon;W.colon=False
    def __exit__(s,*a): W.colon=s.o
class dyn:
    """움직이는 물건. 안에서는 물건 기준 좌표"""
    def __init__(s,name,x=0,y=0,z=0,ry=0): s.n=name;s.o=(x,y,z,ry)
    def __enter__(s):
        W.dyn.setdefault(s.n,{'org':s.o,'zone':W.zone,'parts':{}});s.p=(W.cur,W.M,W.colon);W.cur=s.n;W.M=[Matrix.Identity(4)];W.colon=False
    def __exit__(s,*a): W.cur,W.M,W.colon=s.p
def emit(m,V,F,UV):
    p=W.part(m);b=len(p.v);M=W.M[-1]
    p.v.extend([tuple(M@Vector(v)) for v in V])
    p.f.extend([tuple(b+i for i in f) for f in F]);p.uv.extend(UV)
def boxuv(V,F,o=(0,0,0)):
    out=[]
    for f in F:
        a,b,c=Vector(V[f[0]]),Vector(V[f[1]]),Vector(V[f[2]]);n=(b-a).cross(c-a)
        if n.length<1e-9 and len(f)>3: n=(c-a).cross(Vector(V[f[3]])-a)
        ax=max(range(3),key=lambda i:abs(n[i])); r=[]
        for i in f:
            x,y,z=V[i][0]+o[0],V[i][1]+o[1],V[i][2]+o[2]
            r.append((z if n[0]<0 else -z,y) if ax==0 else ((x,-z) if ax==1 else (x if n[2]>0 else -x,y)))
        out.append(r)
    return out
def wo():  # 놓인 자리만큼 무늬를 밀어 같은 무늬 반복을 피함
    t=W.M[-1].translation; return (t.x,t.y,t.z) if W.cur is None else (0,0,0)
def addcol(x0,y0,z0,x1,y1,z1):
    if not W.colon: return
    M=W.M[-1];c=M@Vector(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));e=M.to_euler('YXZ')
    W.col.append({'t':'b','c':[round(t,3) for t in c],'h':[round(abs(t)/2,3) for t in (x1-x0,y1-y0,z1-z0)],'ry':round(math.atan2(M[0][2],M[0][0]),4)})
def solid(x0,y0,z0,x1,y1,z1): addcol(min(x0,x1),min(y0,y1),min(z0,z1),max(x0,x1),max(y0,y1),max(z0,z1))
def ramp(x0,z0,x1,z1,ya,yb,ax):
    W.col.append({'t':'r','x0':min(x0,x1),'x1':max(x0,x1),'z0':min(z0,z1),'z1':max(z0,z1),'ya':ya,'yb':yb,'ax':ax,'fl':int(ax=='z' and z0>z1)})
def box(m,x0,y0,z0,x1,y1,z1,bev=0,col=True,skip=''):
    x0,x1=min(x0,x1),max(x0,x1);y0,y1=min(y0,y1),max(y0,y1);z0,z1=min(z0,z1),max(z0,z1)
    if bev<=0:
        V=[(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1),(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)]
        F={'d':(0,1,2,3),'u':(7,6,5,4),'n':(0,4,5,1),'s':(2,6,7,3),'e':(1,5,6,2),'w':(3,7,4,0)}
        F=[f for k,f in F.items() if k not in skip]
    else:
        b=min(bev,(x1-x0)*.49,(y1-y0)*.49,(z1-z0)*.49);V=[];ix={}
        for sx in(0,1):
            for sy in(0,1):
                for sz in(0,1):
                    for a in range(3):
                        p=[(x0,x1)[sx]+(0 if a==0 else (b,-b)[sx]),(y0,y1)[sy]+(0 if a==1 else (b,-b)[sy]),(z0,z1)[sz]+(0 if a==2 else (b,-b)[sz])]
                        ix[sx,sy,sz,a]=len(V);V.append(tuple(p))
        F=[]
        def q(*k):
            f=[ix[i] for i in k];a,b_,c=[Vector(V[i]) for i in f[:3]];n=(b_-a).cross(c-a);o=sum((Vector(V[i]) for i in f),Vector())/len(f)-Vector(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2))
            F.append(tuple(f) if n.dot(o)>0 else tuple(f[::-1]))
        for a in range(3):
            for s in(0,1):
                r=[]
                for u,v in((0,0),(1,0),(1,1),(0,1)):
                    k=[u,v];k.insert(a,s);r.append((*k,a))
                q(*r)
            o=[i for i in range(3) if i!=a]
            for u in(0,1):
                for v in(0,1):
                    k0=[0,0,0];k0[o[0]]=u;k0[o[1]]=v;k1=list(k0);k1[a]=1
                    q((*k0,o[0]),(*k1,o[0]),(*k1,o[1]),(*k0,o[1]))
        for sx in(0,1):
            for sy in(0,1):
                for sz in(0,1): q((sx,sy,sz,0),(sx,sy,sz,1),(sx,sy,sz,2))
    emit(m,V,F,boxuv(V,F,wo()))
    if col: addcol(x0,y0,z0,x1,y1,z1)
def cbox(m,x,y,z,sx,sy,sz,bev=0,col=True): box(m,x-sx/2,y-sy/2,z-sz/2,x+sx/2,y+sy/2,z+sz/2,bev,col)
def lathe(m,x,y,z,prof,n=20,a0=0,a1=2*pi,axis='y',us=1):
    """prof [(반지름,높이)] 아래에서 위로, 바깥쪽이 앞면"""
    full=abs(a1-a0-2*pi)<1e-6;k=n if full else n+1;V=[];F=[];UV=[]
    L=[0]
    for i in range(1,len(prof)): L.append(L[-1]+math.dist(prof[i],prof[i-1]))
    rm=max(p[0] for p in prof) or 1
    for r,h in prof:
        for j in range(k):
            a=a0+(a1-a0)*j/n;c,s=r*math.cos(a),r*math.sin(a)
            V.append((x+c,y+h,z+s) if axis=='y' else ((x+c,y+s,z-h) if axis=='z' else (x+h,y+c,z+s)))
    for i in range(len(prof)-1):
        for j in range(n):
            a,b=i*k+j,i*k+(j+1)%k if full else i*k+j+1;c,d=b+k,a+k
            u0,u1=(a0+(a1-a0)*j/n)*rm*us,(a0+(a1-a0)*(j+1)/n)*rm*us
            if prof[i][0]<1e-6: F.append((a,d,c));UV.append([(u0,L[i]),(u0,L[i+1]),(u1,L[i+1])])
            elif prof[i+1][0]<1e-6: F.append((a,d,b));UV.append([(u0,L[i]),(u0,L[i+1]),(u1,L[i])])
            else: F.append((a,d,c,b));UV.append([(u0,L[i]),(u0,L[i+1]),(u1,L[i+1]),(u1,L[i])])
    if axis=='x': F=[f[:1]+f[:0:-1] for f in F];UV=[q[:1]+q[:0:-1] for q in UV]   # x축으로 눕히면 앞뒷면이 뒤집힌다
    emit(m,V,F,UV)
def cyl(m,x,y,z,r,h,n=20,axis='y',bev=0,r2=None,col=False):
    r2=r if r2 is None else r2
    p=[(0,0),(r-bev,0),(r,bev),(r2,h-bev),(r2-bev,h),(0,h)] if bev else [(0,0),(r,0),(r,1e-4),(r2,h-1e-4),(r2,h),(0,h)]
    lathe(m,x,y,z,p,n,axis=axis)
    if col and W.colon:
        c=W.M[-1]@Vector((x,y,z));W.col.append({'t':'c','x':round(c.x,3),'z':round(c.z,3),'r':max(r,r2),'y0':c.y,'y1':c.y+h})
def tube(m,P,r,n=8,closed=False):
    P=[Vector(p) for p in P];V=[];F=[];UV=[];N=len(P);up=None;L=0;Ls=[]
    for i,p in enumerate(P):
        t=((P[(i+1)%N]-P[i-1]) if closed else (P[min(i+1,N-1)]-P[max(i-1,0)])).normalized()
        if up is None: up=Vector((0,1,0)) if abs(t.y)<.9 else Vector((1,0,0))
        s=t.cross(up).normalized();up=s.cross(t).normalized()
        k=1.0
        if 0<i<N-1:
            c=(P[i+1]-P[i]).normalized().dot((P[i]-P[i-1]).normalized());k=1/max(.5,math.sqrt(max(0,(1+c)/2)))
        for j in range(n):
            a=2*pi*j/n;V.append(tuple(p+(s*math.cos(a)+up*math.sin(a))*r*k))
        if i: L+=(P[i]-P[i-1]).length
        Ls.append(L)
    for i in range(N if closed else N-1):
        for j in range(n):
            a,b=i*n+j,i*n+(j+1)%n;c,d=((i+1)%N)*n+(j+1)%n,((i+1)%N)*n+j
            F.append((a,b,c,d));u0,u1=j/n*2*pi*r,(j+1)/n*2*pi*r;l1=Ls[i+1] if i+1<N else Ls[i]+1
            UV.append([(u0,Ls[i]),(u1,Ls[i]),(u1,l1),(u0,l1)])
    if not closed: F+= [tuple(range(n))[::-1],tuple(range((N-1)*n,N*n))];UV+=[[(0,0)]*n,[(0,0)]*n]
    emit(m,V,F,UV)
def bend(P,r=.3,k=5):
    """꺾인 관을 둥글게"""
    P=[Vector(p) for p in P];o=[P[0]]
    for i in range(1,len(P)-1):
        a,b,c=P[i-1],P[i],P[i+1];d=min(r,(a-b).length*.45,(c-b).length*.45);s=b+(a-b).normalized()*d;e=b+(c-b).normalized()*d
        for j in range(k+1): t=j/k;o.append(s*(1-t)**2+b*2*t*(1-t)+e*t*t)
    return o+[P[-1]]
def surf(m,f,nu,nv,uv,flip=False):
    V=[tuple(f(i/nu,j/nv)) for j in range(nv+1) for i in range(nu+1)];F=[];U=[]
    for j in range(nv):
        for i in range(nu):
            a=j*(nu+1)+i;q=[a,a+1,a+nu+2,a+nu+1];t=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]
            if flip:q=q[::-1];t=t[::-1]
            F.append(tuple(q));U.append([(x/nu*uv[0],y/nv*uv[1]) for x,y in t])
    emit(m,V,F,U)
def poly(m,outer,holes,f,flip=False,uvo=(0,0)):
    """평면 도형(구멍 가능). f(u,v)->자리. 반시계가 앞면"""
    R=[[Vector((u,v,0)) for u,v in outer]]+[[Vector((u,v,0)) for u,v in h] for h in holes]
    P=[p for r in R for p in r];T=tessellate_polygon(R);V=[tuple(f(p.x,p.y)) for p in P];F=[];U=[]
    for t in T:
        a,b,c=[P[i] for i in t]
        if abs((b-a).cross(c-a).z)<1e-9: continue
        if ((b-a).cross(c-a).z<0)!=flip: t=t[::-1]
        F.append(tuple(t));U.append([(P[i].x+uvo[0],P[i].y+uvo[1]) for i in t])
    emit(m,V,F,U)
def archpts(u,w,h,rise,n=14,v0=0):
    """아치 구멍 윤곽 (반시계). h: 기둥 높이, rise: 아치 높이"""
    if rise=='c': return [(u+w/2*math.cos(2*pi*i/48),h+w/2*math.sin(2*pi*i/48)) for i in range(48)]
    P=[(u-w/2,v0),(u+w/2,v0)]
    if rise<=0: return P+[(u+w/2,h),(u-w/2,h)]
    return P+[(u+w/2*math.cos(pi*i/n),h+rise*math.sin(pi*i/n)) for i in range(n+1)]
def wall(m,x0,z0,x1,z1,y0,y1,th,ops=[],back=None,reveal=None,col=True,ends=False,front=True):
    """(x0,z0)-(x1,z1) 선이 앞면. 앞면은 진행 방향의 왼쪽(위에서 볼 때 x→ 이면 +z쪽... front 방향 = 진행×위). ops: dict(u,w,h,r,v0)"""
    d=Vector((x1-x0,0,z1-z0));L=d.length;d/=L;n=d.cross(Vector((0,1,0)))  # x+ 진행이면 n=+z
    o=Vector((x0,0,z0));H=[]
    ops=[dict(p,v0=p.get('v0',y0+1)) if p.get('r')=='c' else p for p in ops]
    outer=[(0,y0),(L,y0),(L,y1),(0,y1)];bottom=[]
    for p in ops:
        v0=p.get('v0',y0);a=archpts(p['u'],p['w'],p['h'],p.get('r',0),p.get('n',14),v0)
        if v0<=y0+1e-6: bottom.append((p['u'],a))
        else: H.append(a)
    if bottom:
        bottom.sort();outer=[(0,y0)]
        for u,a in bottom: outer+=[a[0]]+a[2:][::-1]+[a[1]]
        outer+=[(L,y0),(L,y1),(0,y1)]
    ff=lambda u,v:o+d*u+Vector((0,v,0));fb=lambda u,v:o+d*u+Vector((0,v,0))-n*th
    uo=(x0*abs(d.x)+z0*abs(d.z),0)
    if front: poly(m,outer,H,ff,uvo=uo)
    if th>0 and back!='none': poly(back or m,outer,H,fb,flip=True,uvo=uo)
    rv=reveal or m
    if th>0:
        for a in [b[1] for b in bottom]+H:
            q=a[1:]+[a[0]] if a in [b[1] for b in bottom] else a+[a[0]]
            l=0;V=[];F=[];U=[]
            for i,(u,v) in enumerate(q):
                if i:l+=math.dist(q[i-1],q[i])
                V+=[tuple(ff(u,v)),tuple(fb(u,v))]
                if i:F.append((2*i-2,2*i-1,2*i+1,2*i));l0=l-math.dist(q[i-1],q[i]);U.append([(0,l0),(th,l0),(th,l),(0,l)])
            emit(rv,V,F,U)
        V=[ff(0,y1),ff(L,y1),fb(L,y1),fb(0,y1)];emit(rv,[tuple(v) for v in V],[(0,1,2,3)],[[(0,0),(L,0),(L,th),(0,th)]])
        if ends:
            for u,fl in((0,1),(L,0)):
                q=[tuple(ff(u,y0)),tuple(fb(u,y0)),tuple(fb(u,y1)),tuple(ff(u,y1))];emit(rv,q,[(0,1,2,3) if not fl else (3,2,1,0)],[[(0,y0),(th,y0),(th,y1),(0,y1)]])
    if col and W.colon:
        t=max(th,.4)
        def seg(a,b,ya,yb):
            if b-a<.02: return
            c=o+d*((a+b)/2)-n*(t/2);M=W.M[-1];c=M@Vector((c.x,(ya+yb)/2,c.z));dd=M.to_3x3()@d
            W.col.append({'t':'b','c':[round(k,3) for k in c],'h':[round((b-a)/2,3),round((yb-ya)/2,3),round(t/2,3)],'ry':round(math.atan2(-dd.z,dd.x),4)})
        e=0
        for u,a in bottom:
            p=[q for q in ops if q['u']==u and q.get('v0',y0)<=y0+1e-6][0];seg(e,u-p['w']/2,y0,y1);seg(u-p['w']/2,u+p['w']/2,p['h']+p.get('r',0)*.6,y1);e=u+p['w']/2
        seg(e,L,y0,y1)
def mould(m,x0,z0,x1,z1,y,prof,caps=True):
    """벽을 따라가는 몰딩. prof [(앞으로 나온 정도, 높이)] 아래에서 위로"""
    d=Vector((x1-x0,0,z1-z0));L=d.length;d/=L;n=d.cross(Vector((0,1,0)));o=Vector((x0,y,z0));V=[];F=[];U=[];k=len(prof);l=0
    for i,(a,h) in enumerate(prof):
        p=o+n*a+Vector((0,h,0));V+=[tuple(p),tuple(p+d*L)]
        if i:
            l2=l+math.dist(prof[i-1],prof[i]);F.append((2*i-2,2*i-1,2*i+1,2*i));U.append([(0,l),(L,l),(L,l2),(0,l2)]);l=l2
    if caps: F+=[tuple(2*i for i in range(k)),tuple(2*i+1 for i in range(k))[::-1]];U+=[[(p[0],p[1]) for p in prof],[(p[0],p[1]) for p in prof][::-1]]
    emit(m,V,F,U)
def light(zone,typ,x,y,z,power,color=(1,.78,.5),size=.2,pas='lamp',**k): 
    c=W.M[-1]@Vector((x,y,z));W.lights.append(dict(zone=zone,typ=typ,p=tuple(c),power=power,color=color,size=size,pas=pas,**k))
def anchor(name,x,y,z,ry=0,**k):
    c=W.M[-1]@Vector((x,y,z));W.anch[name]=dict(p=[round(t,3) for t in c],ry=round(ry+math.atan2(W.M[-1][0][2],W.M[-1][0][0]),4),**k)

def band(m,P,f,w,d,closed=False):
    """2차원 길 P를 따라 폭 w, 앞으로 d 나온 띠 (바깥쪽=진행 오른쪽). f(u,v,out)->자리"""
    N=len(P);O=[]
    for i in range(N):
        a=P[(i-1)%N] if (closed or i) else P[i];b=P[(i+1)%N] if (closed or i<N-1) else P[i];t=Vector((b[0]-a[0],b[1]-a[1])).normalized();O.append((P[i][0]+t.y*w,P[i][1]-t.x*w))
    V=[];F=[];U=[];l=0
    for i in range(N): V+=[tuple(f(*P[i],0)),tuple(f(*P[i],d)),tuple(f(*O[i],d)),tuple(f(*O[i],0))]
    for i in range(N if closed else N-1):
        a,b=i*4,((i+1)%N)*4;s=math.dist(P[i],P[(i+1)%N])
        for k,wd in((0,d),(1,w),(2,d)): F.append((a+k,a+k+1,b+k+1,b+k));U.append([(l,k),(l,k+wd),(l+s,k+wd),(l+s,k)])
        l+=s
    if not closed: F+=[(3,2,1,0),((N-1)*4,(N-1)*4+1,(N-1)*4+2,(N-1)*4+3)];U+=[[(0,0),(w,0),(w,d),(0,d)]]*2
    emit(m,V,F,U)
