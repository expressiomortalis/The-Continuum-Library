# sheet.py file file ... : downloaded pictures (raw/) side by side -> /tmp/s.png, to look at before writing captions
import sys
from PIL import Image,ImageOps,ImageDraw
Image.MAX_IMAGE_PIXELS=None
I=[]
for f in sys.argv[1:]:
    try: i=ImageOps.exif_transpose(Image.open(f)).convert('RGB');z=i.size;i.thumbnail((440,440));I.append((i,f.split('/')[-1][:44],z))
    except Exception as e: print(f,e)
c=Image.new('RGB',(4*450,-(-len(I)//4)*465),'#444')
for n,(i,f,z) in enumerate(I): c.paste(i,(n%4*450,n//4*465+18));ImageDraw.Draw(c).text((n%4*450+4,n//4*465+3),f'{n+1} {f} {z}')
c.save('/tmp/s.png')
