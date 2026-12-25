# duo.py a.png b.png ... : several look sheets one below the other, smaller -> /tmp/s.png (top row and phone only)
import sys
from PIL import Image
I=[Image.open(f).convert('RGB') for f in sys.argv[1:]];I=[i.crop((0,0,i.width,i.height)) for i in I]
c=Image.new('RGB',(1950,sum(i.height for i in I)));y=0
for i in I: c.paste(i,(0,y));y+=i.height
c.thumbnail((1300,3000));c.save('/tmp/s.png')
