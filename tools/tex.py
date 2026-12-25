import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mats import M
import numpy as np
from PIL import Image
os.makedirs('../out/t',exist_ok=True)
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.power(np.maximum(c,1e-9),1/2.4)-.055)
done={};out={}
BIG={'floor_tiles_06','marble_01','church_bricks_03','red_brick','granite_tile_04','wooden_panels','rosewood_veneer1','herringbone_parquet','wood_floor_worn','floor_pattern_02','blue_metal_plate','corrugated_iron_02'}
for k,(t,s,c,r,m,g,n) in M.items():
    if not t: out[k]=dict(c=c,r=r,m=m,alb=c);continue
    key=t+('_g' if g else '')
    if key not in done:
        im=Image.open(f'../tex/{t}_c.jpg').convert('RGB');sz=1024 if t in BIG else 512
        a=lin(np.asarray(im.resize((sz,sz),Image.LANCZOS)).astype(np.float32)/255)
        if g: l=a@np.array([.2126,.7152,.0722]);l=l/l.mean()*.5;l=np.clip(.5+(l-.5)*.8,0,1);a=np.repeat(l[...,None],3,2)
        done[key]=a.reshape(-1,3).mean(0);Image.fromarray((srgb(a)*255+.5).clip(0,255).astype(np.uint8)).save(f'../out/t/{key}.webp',quality=84,method=5)
        nn=np.asarray(Image.open(f'../tex/{t}_n.jpg').convert('RGB').resize((sz,sz),Image.LANCZOS)).copy()
        ro=np.asarray(Image.open(f'../tex/{t}_m.jpg').convert('RGB').resize((sz,sz),Image.LANCZOS))[...,1];nn[...,2]=ro
        if not os.path.exists(f'../out/t/{t}_n.webp'): Image.fromarray(nn).save(f'../out/t/{t}_n.webp',quality=86,method=5)
    k2=2 if g else 1
    out[k]=dict(t=key,b=t+'_n',s=s,c=[round(x*k2,4) for x in c],r=r,m=m,n=n,alb=[float(min(.9,x*k2*y)) for x,y in zip(c,done[key])])
json.dump(out,open('../out/mats.json','w'));print(len(out))
