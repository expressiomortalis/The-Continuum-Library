# mini.py BRANCHFILE from to : small contact sheet (9 a row) of the chosen pictures -> /tmp/m.png
import sys
from PIL import Image,ImageOps,ImageDraw
Image.MAX_IMAGE_PIXELS=None
L=[l.split('|') for l in open(sys.argv[1]) if l.startswith('I|')][int(sys.argv[2]):int(sys.argv[3])]
c=Image.new('RGB',(9*200,-(-len(L)//9)*215),'#444')
for n,l in enumerate(L):
    try: i=Image.open('raw/'+l[2].strip().replace(' ','_').replace('/','_'));i.draft('RGB',(400,400)) if i.format=='JPEG' else None;i=ImageOps.exif_transpose(i).convert('RGB');i.thumbnail((196,196))
    except Exception as e: print(l[2],e);continue
    c.paste(i,(n%9*200,n//9*215+15));ImageDraw.Draw(c).text((n%9*200+2,n//9*215+2),l[1])
c.save('/tmp/m.png')
