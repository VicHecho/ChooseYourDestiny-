# Vic's doodle -> clean logo mark: uniform round strokes from the hand-drawn lines, pupil kept as a dot.
from PIL import Image, ImageFilter
import numpy as np, warnings
warnings.filterwarnings('ignore')
from skimage.morphology import skeletonize, remove_small_objects, disk, binary_dilation
from scipy import ndimage
from skan import Skeleton, summarize
im=Image.open('/mnt/user-data/uploads/6b79b37b-image.jpg').convert('L')
S=4
g=np.asarray(im.resize((im.width*S,im.height*S),Image.LANCZOS)).astype(float)
bg=np.asarray(Image.fromarray(g.astype('uint8')).filter(ImageFilter.GaussianBlur(60))).astype(float)
m=(bg-g)>22
m=ndimage.binary_opening(m,iterations=1); m=ndimage.binary_closing(m,structure=disk(5)); m=remove_small_objects(m,400)
m=ndimage.gaussian_filter(m.astype(float),4)>0.45
# dots: compact small components (the pupil)
lab,n=ndimage.label(m);dots=[]
for i,sl in enumerate(ndimage.find_objects(lab)):
    h,w=sl[0].stop-sl[0].start,sl[1].stop-sl[1].start
    if max(h,w)<90: dots.append(ndimage.center_of_mass(lab==i+1))
sk=skeletonize(m)
for it in range(4):
    s=Skeleton(sk); df=summarize(s,separator='_')
    short=df[(df['branch_type']==1)&(df['branch_distance']<45)]
    if len(short)==0: break
    for i in short.index:
        for (r,c) in s.path_coordinates(i): sk[int(r),int(c)]=False
    sk=skeletonize(binary_dilation(sk,disk(1)))
sk=remove_small_objects(sk,25,connectivity=2)
W=10
ink=binary_dilation(sk,disk(W))
yy,xx=np.mgrid[0:m.shape[0],0:m.shape[1]]
for (r,c) in dots: ink|=(yy-r)**2+(xx-c)**2<=(W*1.7)**2
stroke=ndimage.gaussian_filter(ink.astype(float),1.6)
a=(np.clip((stroke-0.5)*4+0.5,0,1)*255).astype('uint8')
ys,xs=np.where(a>0);pad=90
a=a[max(0,ys.min()-pad):ys.max()+pad,max(0,xs.min()-pad):xs.max()+pad]
def save(fg,bgc,name):
    rgba=np.zeros(a.shape+(4,),np.uint8);rgba[...,:3]=fg;rgba[...,3]=a;t=Image.fromarray(rgba)
    if bgc is None: t.save(name);return t
    b=Image.new('RGB',t.size,bgc);b.paste(t,(0,0),t);b.save(name);return b
t=save((255,255,255),None,'vic-doodle-logo-white-20261204.png')
save((0,0,0),None,'vic-doodle-logo-black-20261204.png')
save((255,255,255),(0,0,0),'vic-doodle-logo-white-on-black-20261204.png')
save((0,0,0),(255,255,255),'vic-doodle-logo-black-on-white-20261204.png')
# square avatar 2048 white on black
sq=Image.new('RGB',(2048,2048),(0,0,0));tt=t.copy();tt.thumbnail((1600,1600),Image.LANCZOS);sq.paste(tt,((2048-tt.width)//2,(2048-tt.height)//2),tt);sq.save('vic-doodle-logo-square-20261204.png')
print(len(dots),t.size)
