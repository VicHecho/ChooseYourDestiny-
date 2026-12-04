# Libra pixel-print wallpaper (same system as The Zodiac prints): 640x360 art units, scaled x3 nearest to 1920x1080.
from PIL import Image, ImageDraw, ImageFont
G0='#0F0B14'; PINK='#FF9EC7'; MINT='#6FE3D2'; LAV='#E9E4F5'; DIAG='#1C1424'; DIM='#3A2B45'; NUMC='#FF9EC7'
C={'X':PINK,'P':MINT,'L':LAV,'D':'#2E8F84','N':'#7A6A8C'}
S={
'glyph':["....XXXX....","...X....X...","..X......X..","..X......X..","...X....X...","XXXXX..XXXXX","............","XXXXXXXXXXXX"],
'scales':[".......L.......","......LLL......","LLLLLLLLLLLLLLL",".P.....L.....P.","P.P....L....P.P","P..P...L...P..P","PPPPP..L..PPPPP",".PPP...L...PPP.",".......L.......","......LLL......","....LLLLLLL...."],
'venus':["..XXX..",".X...X.","X.....X","X.....X",".X...X.","..XXX..","...X...",".XXXXX.","...X...","...X..."],
'leaf':["..PPPPP..",".PPPPPPP.","PPPPDPPPP","PPPPDPPPP","PDPPDPPDP","PPDPDPDPP",".PPDDDPP.","..PPDPP..","....D....","....D...."],
'daynight':["..LLNNN..",".LLLNNNN.","LLLLNNNNN","LLLLNNNNN","LLLLNNNNN","LLLLNNNNN",".LLLNNNN.","..LLNNN.."],
'arc':["..XXXXX..",".X.....X.","X.......X"],
'star':[".L.","LLL",".L."],
}
NUMS=['VII','7','180°','221.23','Cu29','F#','210°','♀']
TILE=64
CELLS=[('glyph',4,6),('scales',34,4),('leaf',22,28),('venus',50,34),('daynight',4,44),('arc',26,50),('star',18,20),('star',58,58),('star',42,56),('num',38,24)]
W,H=480,270
im=Image.new('RGB',(W,H),G0);d=ImageDraw.Draw(im)
font=ImageFont.truetype('/mnt/skills/examples/canvas-design/canvas-fonts/Silkscreen-Regular.ttf',8)
def spr(name,x,y):
    for r,row in enumerate(S[name]):
        for c,k in enumerate(row):
            if k!='.': d.point((x+c,y+r),fill=C[k])
off=8
for ty in range(-1,H//TILE+2):
    for tx in range(-1,W//TILE+2):
        ox,oy=tx*TILE+off,ty*TILE+(off if tx%2 else 0)  # alternate columns offset: balanced, not diagonal
        seed=((tx*7+ty*13)%7+7)%7
        for i in range(0,TILE,2): d.point((ox+i,oy+TILE-1),fill=DIAG)   # one horizon line per tile
        for n,x,y in CELLS:
            if n=='num': d.text((ox+x,oy+y),NUMS[(seed+tx+ty+80)%len(NUMS)].replace('♀','7'),font=font,fill=NUMC); continue
            if n=='star' and (seed+x)%4==0: continue
            spr(n,ox+x,oy+y)
im.resize((1920,1080),Image.NEAREST).save('libra-pixel-desktop-20261204.png')
print('ok')
