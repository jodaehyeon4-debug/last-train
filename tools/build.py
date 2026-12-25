import sys,os;sys.path.insert(0,os.path.dirname(__file__))
from zones1 import *;from zones2 import *
def build_all():
    hall();mail();clock();gears_items()
    # 톱니 C 등은 dyn 'gearL/S/M'
    W.M=[Matrix.Identity(4)]
    shed();tower();rounds();loco();coach();ending()
    W.zone='mail'
    B=[('leather',.75,.5,.3),('canvas2',.6,.42,.26),('navyc',.85,.56,.32),('oak',.55,.5,.4),('leather',.5,.36,.22),('redl',.7,.46,.28)]
    for i,(m,w,h,d) in enumerate(B):
        with dyn(f'bag{i}'): suitcase(m,w,h,d,m!='oak')
    with dyn('lantern'):
        lathe('black',0,0,0,[(0,0),(.08,0),(.085,.02),(.075,.04)],16);lathe('black',0,.17,0,[(.07,0),(.08,.01),(.05,.05),(.02,.06),(0,.06)],16)
        for k in range(4): a=pi/2*k+.4;tube('black',[(.075*math.cos(a),.03,.075*math.sin(a)),(.075*math.cos(a),.18,.075*math.sin(a))],.004,4)
        tube('steel',[(-.07,.18,0),(-.06,.28,0),(0,.31,0),(.06,.28,0),(.07,.18,0)],.004,5)
    with dyn('lanternglow'): lathe('lampglass',0,.035,0,[(0,0),(.045,.01),(.055,.06),(.04,.12),(0,.135)],12)
    with dyn('shovelcoal'):
        tube('wood',[(0,0,.5),(0,.0,-.35)],.018,8);cbox('iron',0,-.02,-.5,.24,.02,.32,.008)
        for k in range(16): s=.05+.03*(k%3);cbox('coal',-.08+.05*(k%4),.02+.03*(k//8),-.62+.08*(k//4),s,s,s,.012)
    with dyn('canister'): cyl('brass',0,0,0,.06,.24,18,bev=.01);cyl('black',0,.0,0,.066,.04,18);cyl('black',0,.2,0,.066,.04,18)
if __name__=='__main__':
    build_all();n=0
    for k,p in sorted(W.g.items()): n+=len(p.f)
    print('faces',n,'dyn',sum(len(p.f) for d in W.dyn.values() for p in d['parts'].values()),'col',len(W.col),'lights',len(W.lights),len(W.anch))
    from collections import Counter
    c=Counter()
    for k,p in W.g.items(): c[k[:2]]+=len(p.f)
    print(c);print(sorted({k[2] for k in W.g}|{m for d in W.dyn.values() for m in d['parts']}))
