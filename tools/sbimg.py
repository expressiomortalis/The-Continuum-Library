import sys
from PIL import Image
B=sys.argv[1]
a=[Image.open(f'/tmp/sb_{B}_{w}_{k}.png').convert('RGB') for w in(1440,390) for k in(0,1,2)]
W=Image.new('RGB',(1500,840))
for i in range(3): W.paste(a[i].resize((740,411)),((i%2)*750,(i//2)*420))
for i in range(3): W.paste(a[3+i].resize((185,400)),(760+i*200,425))
W.save(f'/tmp/sb-{B}.png')
