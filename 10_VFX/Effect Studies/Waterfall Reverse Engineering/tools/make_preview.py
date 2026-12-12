import sys,glob,os
from PIL import Image, ImageDraw
root=sys.argv[1]
def prev(path,h=420):
    im=Image.open(path).convert('RGBA'); 
    s=h/im.height; im=im.resize((max(1,int(im.width*s)),h),Image.LANCZOS)
    bg=Image.new('RGBA',im.size,(10,14,20,255)); bg.alpha_composite(im); return bg.convert('RGB')
def sheet(files,out,cols=4,h=420):
    ims=[(os.path.basename(f)[:-4],prev(f,h)) for f in files]
    rows=[ims[i:i+cols] for i in range(0,len(ims),cols)]
    W=max(sum(i.width+10 for _,i in r) for r in rows); H=len(rows)*(h+26)
    S=Image.new('RGB',(W,H),(24,24,28)); d=ImageDraw.Draw(S); y=0
    for r in rows:
        x=0
        for n,i in r: S.paste(i,(x,y+22)); d.text((x+4,y+4),n,fill=(200,220,230)); x+=i.width+10
        y+=h+26
    S.save(out)
for k in ('white','A_turquoise','B_blue'):
    fs=sorted(glob.glob(f'{root}/{k}/*.png')); sheet(fs,f'{root}/preview/sheet_{k}.png',cols=4 if k!='white' else 4)
