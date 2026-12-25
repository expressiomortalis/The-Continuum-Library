# zipcut.py cut.zip outprefix : saves whole pictures out of a ZIP whose download was cut short
import sys,zlib,struct
b=open(sys.argv[1],'rb').read();p=0
while True:
    p=b.find(b'PK\3\4',p)
    if p<0: break
    m=struct.unpack('<H',b[p+8:p+10])[0];n,x=struct.unpack('<HH',b[p+26:p+30]);f=b[p+30:p+30+n].decode('utf8','replace');s=p+30+n+x
    if m==8:
        z=zlib.decompressobj(-15)
        try:
            o=z.decompress(b[s:]);print(f,len(o),z.eof)
            if z.eof and f.endswith(('.jpg','.png')): open(sys.argv[2]+f.split('/')[-1],'wb').write(o)
        except Exception as e: print(f,e)
    p=s
