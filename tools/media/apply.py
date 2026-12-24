# apply.py ID : media/ID.final.json + downloaded pictures -> images/ID-n.jpg on the site and the event's "media" in state.json
import json,sys
from PIL import Image,ImageOps
i=sys.argv[1];M='/home/claude/data/r2/media/';S='/home/claude/data/r2/state.json';d=json.load(open(S));raw=open(S).read();f=json.load(open(M+i+'.final.json'));out=[]
for n,im in enumerate(f['images'],1):
    name=im['commons'].replace(' ','_');p=ImageOps.exif_transpose(Image.open(M+'raw/'+name.replace('/','_')))
    if p.mode in('RGBA','LA','P'): p=p.convert('RGBA');b=Image.new('RGBA',p.size,im.get('back','#14141c'));p=Image.alpha_composite(b,p)
    p=p.convert('RGB')
    if im.get('crop'): w,h=p.size;a=im['crop'];p=p.crop((int(a[0]*w),int(a[1]*h),int(a[2]*w),int(a[3]*h)))
    p.thumbnail((1400,1400),Image.LANCZOS);file=f'images/{i}-{n}.jpg';p.save('/home/claude/site/'+file,quality=84,optimize=False);print(file,p.size)
    out.append(dict(type='image',file=file,caption=im['caption'],credit=im['credit']+(' (cropped)' if im.get('crop') else ''),link=im.get('link','https://commons.wikimedia.org/wiki/File:'+name)))
for v in f['videos']: out.append(dict(type='video',id=v['id'],title=v['title'],credit=v['credit'],start=v['start'],end=v['end']))
e=[e for k in d if k!='links' for e in d[k] if e['id']==i][0];e['media']=out
ind=None if '\n' not in raw.strip() else len(raw.split('\n')[1])-len(raw.split('\n')[1].lstrip())
json.dump(d,open(S,'w'),ensure_ascii='\\u' in raw[:200000],indent=ind)
