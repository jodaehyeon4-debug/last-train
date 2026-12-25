import sys
from PIL import Image
pre,n,o=sys.argv[1],int(sys.argv[2]),sys.argv[3];c=2 if n<=4 else 3;w=840 if c==2 else 640;h=w*9//16
im=Image.new('RGB',(c*w,((n+c-1)//c)*h))
for i in range(n): im.paste(Image.open(f'{pre}{i}.jpg').resize((w,h)),(i%c*w,i//c*h))
im.save(o,quality=86)
