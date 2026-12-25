import sys;from fontTools import subset;from fontTools.ttLib import TTFont;from fontTools.merge import Merger
pre,w,out=sys.argv[1:];ch=set(open('/tmp/chars.txt',encoding='utf8').read());fs=[]
for s in('korean','latin'):
    f=TTFont(f'{pre}-{s}-{w}-normal.woff2');c=[ord(x) for x in ch if ord(x) in f.getBestCmap() and not(s=='latin' and fs and ord(x) in done)];done=set(c)
    o=subset.Options();o.layout_features=['kern'];o.hinting=False;q=subset.Subsetter(o);q.populate(unicodes=c);q.subset(f);f.flavor=None;p=f'/tmp/sub_{s}.ttf';f.save(p);fs.append(p)
try: f=Merger().merge(fs)
except Exception as e: print('merge',e);f=TTFont(fs[0])
f.flavor='woff2';f.save(out);print(out,len(f.getBestCmap()))
