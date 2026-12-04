import sys,os,re
sys.path.insert(0,'.')
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from episodes_cap_20261222 import EPS
PX='/mnt/skills/examples/canvas-design/canvas-fonts/PixelifySans-Medium.ttf'
SYM='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
REPO='/home/claude/chooseyourdestiny-/the-zodiac'
wall=Image.open('cap-kit/capricorn-pixel-phone-20261222.png').convert('RGB')
base=wall.crop((0,210,1080,2130));base=Image.blend(base,Image.new('RGB',base.size,(5,9,11)),0.35)
NAVY=(5,9,11);TEAL=(37,181,194);BONE=(237,227,204);GAR=(224,72,92);ICE=(242,246,248);SLATE=(26,38,48);LEAD=(169,180,198)
def f(sz,p=PX):return ImageFont.truetype(p,sz)
def ctext(d,y,t,font,fill,shadow=True):
    w=d.textlength(t,font=font);x=(1080-w)/2
    if shadow:d.text((x+5,y+5),t,font=font,fill=NAVY)
    d.text((x,y),t,font=font,fill=fill)
def wrap(d,t,font,maxw):
    words=t.split();lines=[];cur=''
    for w in words:
        s=(cur+' '+w).strip()
        if d.textlength(s,font=font)<=maxw:cur=s
        else:lines.append(cur);cur=w
    lines.append(cur);return lines
os.makedirs(REPO+'/covers',exist_ok=True)
for e in EPS:
    n,date,title=e['n'],e['date'],e['title'];ymd=date.replace('-','')
    im=base.copy();d=ImageDraw.Draw(im);x0,y0,x1,y1=90,560,990,1380
    glow=Image.new('RGBA',im.size,(0,0,0,0));gd=ImageDraw.Draw(glow);gd.rectangle((x0-30,y0-30,x1+30,y1+30),fill=TEAL+(110,))
    glow=glow.filter(ImageFilter.GaussianBlur(28));im.paste(glow,(0,0),glow);d=ImageDraw.Draw(im)
    d.rectangle((x0-18,y0-18,x1+18,y1+18),fill=NAVY);d.rectangle((x0-12,y0-12,x1+12,y1+12),fill=TEAL);d.rectangle((x0,y0,x1,y1),fill=NAVY)
    d.rectangle((x0,y0,x1,y0+110),fill=SLATE)
    ctext(d,y0+22,'THE ZODIAC',f(70),ICE,False)
    ctext(d,y0+150,'♑',f(64,SYM),BONE,False)
    ctext(d,y0+235,'CAPRICORN',f(52),TEAL,False)
    ctext(d,y0+330,'EPISODE %d'%n,f(60),GAR,False)
    T=title.upper().replace("'",'’');tf=f(92);lines=wrap(d,T,tf,x1-x0-80)
    if len(lines)>2:tf=f(72);lines=wrap(d,T,tf,x1-x0-80)
    y=y0+440+(2-len(lines))*50
    for L in lines:ctext(d,y,L,tf,BONE,False);y+=tf.size+18
    ctext(d,300,'NEW EPISODE EVERY DAY',f(54),ICE)
    ctext(d,1560,'CHOOSEYOURDESTINY.US',f(58),BONE)
    im.save(REPO+'/covers/the-zodiac-cap-ep%02d-cover-%s.jpg'%(n,ymd),quality=92)
    # personal TikTok preview
    first=re.split(r'(?<=[.!?])\s+(?=[A-Z])',e['main'])[0]
    tags=e['tags']+' #capricornseason'
    txt=('THE ZODIAC · CAPRICORN · EP %d · %s\nPreview for your personal TikTok (copy everything below the line)\n----------------------------------------\n'
         '%s 🐐\n\nNew from my series The Zodiac, Capricorn episode %d: %s. %s\n\n%s\n\n'
         'A new episode every day on @chooseyourdestiny.us. Which sign do you want next? 👇\n\n%s\n')%(n,date,e['hook'],n,title,first,' '.join(e['bump']),tags)
    open('%s/%s/the-zodiac-cap-ep%d-preview-%s.txt'%(REPO,date,n,ymd),'w').write(txt)
print('done',len(EPS))
