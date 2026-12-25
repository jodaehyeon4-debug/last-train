import sys,glob,os
from PIL import Image,ImageDraw
f=sys.argv[2:];n=10;s=180
im=Image.new('RGB',(n*s,((len(f)+n-1)//n)*(s+14)));d=ImageDraw.Draw(im)
for i,p in enumerate(f):
    x,y=i%n*s,i//n*(s+14)
    try:im.paste(Image.open(p).convert('RGB').resize((s-4,s-4)),(x,y))
    except Exception as e:print(p,e)
    d.text((x+2,y+s-4),os.path.basename(p)[:-6][:28],fill='white')
im.save(sys.argv[1],quality=85)
