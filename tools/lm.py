# 라이트맵: 잡티 제거 → 제곱근 부호화 → webp
import sys,os,glob,numpy as np,pyoidn
from pyoidn import *
from PIL import Image
O='/root/w/train/out/';os.makedirs(O+'lm',exist_ok=True)
from pyoidn import denoise
def fill(a,m):
    if min(a.shape[:2])<=4 or m.all(): return a
    H,W=a.shape[:2];h,w=H//2,W//2;aa=(a*m[...,None])[:h*2,:w*2].reshape(h,2,w,2,3).sum((1,3));mm=m[:h*2,:w*2].reshape(h,2,w,2).sum((1,3)).astype(np.float32)
    lo=aa/np.maximum(mm,1)[...,None];lo=fill(lo,mm>0);up=np.repeat(np.repeat(lo,2,0),2,1);up=np.pad(up,((0,H-h*2),(0,W-w*2),(0,0)),'edge');o=a.copy();o[~m]=up[~m];return o
def pyoidn_dn(a): return np.maximum(0,denoise(np.ascontiguousarray(a),filter_type=OIDN_FILTER_TYPE_RT_LIGHTMAP))
for f in sorted(glob.glob(O+'raw_*.npy')):
    n=os.path.basename(f)[4:-4]
    if len(sys.argv)>1 and not any(n.startswith(x) for x in sys.argv[1:]): continue
    a=np.load(f).astype(np.float32);m=a.sum(2)>0;a=fill(a,m)
    b=pyoidn_dn(a) if 'pyoidn_dn' in globals() else a
    e=np.sqrt(np.clip(b/6,0,1));rng=np.random.default_rng(1);im=Image.fromarray((e*255+rng.random(e.shape[:2])[...,None]*.9).clip(0,255).astype(np.uint8));im.save(O+f'lm/{n}.webp',quality=90,method=4);print(n,a.shape,'mean',a[m].mean().round(3) if m.any() else 0,'max',a.max().round(2),os.path.getsize(O+f'lm/{n}.webp')//1024,'KB')
