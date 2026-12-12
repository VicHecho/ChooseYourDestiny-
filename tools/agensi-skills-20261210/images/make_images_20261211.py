"""Agensi listing images from the Choosebot glitch still pool (2026-12-11).
Logo 512x512 (pictogram on black with faint digit rain + RGB split) and cover 1280x720."""
import os, random
from PIL import Image, ImageDraw, ImageFont, ImageChops
U=open('/tmp/pool-list.txt').read().split('\n')
P=lambda i: '/home/claude/htm/pipeline/'+U[i]
R='/home/claude/chooseyourdestiny-'
PS=R+'/tools/sky-gen/PressStart2P-Regular.ttf'; PX=R+'/tools/sky-gen/PixelifySans-wght.ttf'
SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
GREEN=(34,197,94); WHITE=(244,242,250)
S=[('freelance-client-launch-kit','Freelance Client Launch Kit','$29',76),
('ai-documentary-series-pipeline','AI Documentary Series Pipeline','$19',25),
('book-to-daily-video-series','Book to Daily Video Series','$19',6),
('daily-astrology-carousel','Daily Astrology Carousel','$19',0),
('shorts-to-longform-compiler','Shorts to Long-Form Compiler','$19',5),
('sleep-subliminal-producer','Sleep Subliminal Producer','$12',64),
('retro-os-explainer-episodes','Retro-OS Explainer Episodes','$12',95),
('gameplay-clip-farm','Gameplay Clip Farm','$12',84),
('multi-platform-scheduler-rules','Multi-Platform Scheduler Rules','$12',79),
('vertical-news-show','Vertical News Show','$12',3),
('pixel-zodiac-series','Pixel Zodiac Series','$12',16),
('handwriting-glyph-font-kit','Handwriting Glyph Font Kit','$12',61),
('wallpaper-pack-maker','Wallpaper Pack Maker','$9',62),
('persona-id-card','Persona ID Card','$9',29),
('printful-merch-mockup-listing','Printful Merch Mockup + Listing','$9',42),
('event-flyer-to-events-page','Event Flyer to Events Page','$9',86),
('honest-divination-readings','Honest Divination Readings','$9',41),
('roblox-new-game-launch-kit','Roblox New Game Launch Kit','$9',94),
('one-minute-promo-cutter','One-Minute Promo Cutter','$9',45),
('daily-content-guard','Daily Content Guard','$9',98),
('cover-image-system','Cover Image System','$9',63),
('pinterest-daily-lookbook','Pinterest Daily Lookbook','$9',11),
('big-file-phone-delivery','Big File Phone Delivery','$5',89),
('roblox-update-release-checklist','Roblox Update Release Checklist','$5',58),
('printful-embroidery-separator','Printful Embroidery Separator','FREE',52)]
assert len({s[3] for s in S})==len(S)
def rain(w,h,seed):
    im=Image.new('RGB',(w,h),(0,0,0)); d=ImageDraw.Draw(im); r=random.Random(seed); f=ImageFont.truetype(PX,16)
    for x in range(0,w,22):
        y0=r.randrange(-h,h); n=r.randrange(6,24)
        for k in range(n):
            y=y0+k*20
            if 0<=y<h: d.text((x,y),r.choice('0123456789'),font=f,fill=(0,int(40+50*k/n),20))
    return im
def glitch(img,size,shift):
    a=img.convert('RGB').resize((size//6,size//6),Image.NEAREST).resize((size,size),Image.NEAREST)
    r,g,b=a.split(); r=ImageChops.offset(r,shift,0); b=ImageChops.offset(b,-shift,0)
    return Image.merge('RGB',(r,g,b))
def paste_lighten(bg,fg,xy):
    region=bg.crop((xy[0],xy[1],xy[0]+fg.width,xy[1]+fg.height)); bg.paste(ImageChops.lighter(region,fg),xy)
def fit(text,path,size,maxw):
    while ImageFont.truetype(path,size).getlength(text)>maxw and size>14: size-=2
    return ImageFont.truetype(path,size)
os.makedirs('out',exist_ok=True)
for slug,name,price,idx in S:
    st=Image.open(P(idx))
    # logo
    L=rain(512,512,idx); paste_lighten(L,glitch(st,440,4),(36,36)); L.save(f'out/{slug}-logo-20261211.png')
    # cover
    C=rain(1280,720,idx+500); paste_lighten(C,glitch(st,560,6),(60,80)); d=ImageDraw.Draw(C)
    x=680; words=name.split(); lines=[];cur=''
    ft=ImageFont.truetype(SERIF,56)
    for w in words:
        t=(cur+' '+w).strip()
        if ft.getlength(t)>540 and cur: lines.append(cur); cur=w
        else: cur=t
    lines.append(cur)
    y=360-len(lines)*35-40
    d.rectangle([x,y-60,x+16+fit('AGENT SKILL',PS,18,400).getlength('AGENT SKILL')+16,y-24],fill=GREEN)
    d.text((x+16,y-52),'AGENT SKILL',font=ImageFont.truetype(PS,18),fill=(0,0,0))
    for ln in lines: d.text((x,y),ln,font=ft,fill=WHITE); y+=70
    d.text((x,y+20),price,font=ImageFont.truetype(PS,40),fill=GREEN)
    d.text((x,640),'chooseyourdestiny.us',font=ImageFont.truetype(PX,28),fill=(169,180,198))
    C.save(f'out/{slug}-cover-20261211.jpg',quality=92)
print('ok',len(S))
