import os
from PIL import Image, ImageDraw, ImageFont
base=r'C:\Users\X\Desktop\ai工具\MRPORTER-App'
assets=os.path.join(base,'assets'); os.makedirs(assets,exist_ok=True)
def font(size, bold=False):
    paths=[r'C:\Windows\Fonts\georgiab.ttf' if bold else r'C:\Windows\Fonts\georgia.ttf', r'C:\Windows\Fonts\times.ttf']
    for p in paths:
        if os.path.exists(p):
            try:return ImageFont.truetype(p,size)
            except: pass
    return ImageFont.load_default()
def make(size, round_icon=False, transparent=False):
    im=Image.new('RGBA',(size,size),(0,0,0,0) if transparent else (17,17,17,255))
    d=ImageDraw.Draw(im)
    if round_icon:
        mask=Image.new('L',(size,size),0); ImageDraw.Draw(mask).ellipse((0,0,size-1,size-1),fill=255)
        bg=Image.new('RGBA',(size,size),(17,17,17,255)); im=Image.composite(bg,im,mask); d=ImageDraw.Draw(im)
    # fine border
    margin=int(size*0.075)
    d.rectangle((margin,margin,size-margin,size-margin),outline=(255,255,255,55),width=max(1,size//256))
    txt='MR PORTER'; f=font(max(12,int(size*0.14)))
    box=d.textbbox((0,0),txt,font=f); w=box[2]-box[0]; h=box[3]-box[1]
    d.text(((size-w)/2,(size-h)/2-size*0.01),txt,font=f,fill=(255,255,255,255))
    txt2='15 YEARS'; f2=font(max(8,int(size*0.045)))
    box2=d.textbbox((0,0),txt2,font=f2); w2=box2[2]-box2[0]
    d.text(((size-w2)/2,(size/2)+size*0.105),txt2,font=f2,fill=(200,200,200,255))
    return im
icon=make(1024); icon.save(os.path.join(assets,'icon-1024.png'))
make(1024,round_icon=True).save(os.path.join(assets,'icon-round-1024.png'))
for s in (48,72,96,144,192):
    make(s).save(os.path.join(assets,f'android-{s}.png'))
make(1024,transparent=True).save(os.path.join(assets,'icon-foreground-1024.png'))
print('icons done')
