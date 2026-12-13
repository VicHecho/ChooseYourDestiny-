# Builds the Capricorn engine (cap-engine-20261222.html) from the Sagittarius Ep2 engine.
import re
SRC = '/home/claude/chooseyourdestiny-/the-zodiac/2026-12-03/The Zodiac Sag Ep2 Jupiters Metal Tin 20261203.html'
h = open(SRC, encoding='utf-8').read()

def rep(old, new, count=1):
    global h
    assert old in h, old[:80]
    h = h.replace(old, new, count)

def rep_between(start, end, new):
    global h
    i = h.index(start); j = h.index(end, i)
    h = h[:i] + new + h[j:]

rep_between('/* VOICE', ':root{', '''/* VOICE  handheld-RPG codex of the Sea-Goat: patient, wintry, built to last
   IDEA   same 2D handheld game as Sagittarius; Capricorn's own print, palette and codex
   PICTURE sea-goat climbing from the waves to the summit; codex with degree wheel, earth trine, spinning cube, lead tile, Saturn scope
   COLOUR night #05090B, slate #1A2630, sea teal #25B5C2, horn bone #EDE3CC, garnet #E0485C, ice #F2F6F8, lead #A9B4C6
   TYPE   Press Start 2P labels, Pixelify Sans dialog. LAYOUT full-bleed print; windows dock top, middle, bottom */
''')
rep(':root{--n:#0A071C;--d:#2B1F5C;--p:#9D7BFF;--g:#FFC94D;--e:#FF6A3D;--l:#F4F2FA;--m:#A7A3B8;',
    ':root{--n:#05090B;--d:#1A2630;--p:#25B5C2;--g:#EDE3CC;--e:#E0485C;--l:#F2F6F8;--m:#A9B4C6;')
rep('aria-label="Animated Sagittarius pixel print"', 'aria-label="Animated Capricorn pixel print"')
rep('<span><b>♐&#xFE0E; SAGITTARIUS</b> · 240°–270°</span><span><i>LV 9</i> · FIRE · MUTABLE</span>',
    '<span><b>♑&#xFE0E; CAPRICORN</b> · 270°–300°</span><span><i>LV 10</i> · EARTH · CARDINAL</span>')
rep_between('   <h1>SAGITTARIUS</h1>', '  </div>\n  <div class="win scene" data-s="codex"', '''   <h1>CAPRICORN</h1>
   <div class="row"><span>RULER</span><span>♄&#xFE0E; SATURN · SAT</span></div>
   <div class="row"><span>PLANET TONE</span><span>147.85 HZ · D</span></div>
   <div class="row"><span>SIGN NOTE</span><span>A</span></div>
   <div class="row"><span>EARTH</span><span>TRINE △</span></div><div class="bar e"><i style="width:75%"></i></div>
   <div class="row"><span>CLIMB</span><span>MAX</span></div><div class="bar"><i style="width:100%"></i></div>
   <div class="row"><span>FOCUS · ♄ SQUARE</span><span>3×3 = 15</span></div><div class="bar p"><i style="width:88%"></i></div>
   <div class="row"><span>ITEM</span><span>HORN · HORSETAIL</span></div>
   <div class="row"><span>BODY</span><span>KNEES · BONES</span></div>
''')
rep("THE ARCHER'S NUMBERS", "THE SEA-GOAT'S NUMBERS")
rep('<b>240°–270°</b> · DECANS ☿&#xFE0E; ☽&#xFE0E; ♄&#xFE0E; · FIRE TRINE', '<b>270°–300°</b> · DECANS ♃&#xFE0E; ☉&#xFE0E; · EARTH TRINE'.replace('♃&#xFE0E; ☉', '♃&#xFE0E; ♂&#xFE0E; ☉'))
rep('<b>TETRAHEDRON</b> · FIRE · KEPLER: BETWEEN ♃&#xFE0E; AND ♂&#xFE0E;', '<b>CUBE</b> · EARTH · KEPLER: BETWEEN ♄&#xFE0E; AND ♃&#xFE0E;')
rep('<span class="z">50</span><span class="sym">Sn</span><span class="nm">TIN · 118.71<br>METAL OF JUPITER</span>',
    '<span class="z">82</span><span class="sym">Pb</span><span class="nm">LEAD · 207.2<br>METAL OF SATURN</span>')
rep('<b>183.58 HZ</b> ♃&#xFE0E; · DECANS 141.27 · 210.42 · 147.85', '<b>147.85 HZ</b> ♄&#xFE0E; · DECANS 183.58 · 144.72 · 126.22')
rep('<span class="on">♐&#xFE0E;</span><span class="nx">♑&#xFE0E;</span><span class="">♒&#xFE0E;</span>',
    '<span class="">♐&#xFE0E;</span><span class="on">♑&#xFE0E;</span><span class="nx">♒&#xFE0E;</span>')
rep('<div class="pt">SAGITTARIUS</div><div class="phone"><img src="wall-phone.png" alt="Sagittarius pixel wallpaper">',
    '<div class="pt">CAPRICORN</div><div class="phone"><img src="wall-phone.png" alt="Capricorn pixel wallpaper">')
rep('<div class="pu">PHONE + DESKTOP · CHOOSEYOURDESTINY.US</div>', '<div class="pu">FREE · PHONE + DESKTOP · CHOOSEYOURDESTINY.US</div>')

# palette + sprites
rep_between("const C={'.':null", 'const NUMS=', r'''const C={'.':null,X:'#A9B4C6',D:'#1A2630',G:'#EDE3CC',E:'#E0485C',L:'#F2F6F8',R:'#E0485C',P:'#25B5C2',N:'#5FBF77'};
const S={
glyph:["X...X.......","X...X.......","X...X.......",".X.X.X......",".X.X.X......","..X...X..XX.","......X.X..X","......XX...X","......X.X..X",".....XX..XX.","....X.......","...X........"],
goat:["..G.G...........",".G.G............",".XXX............","XXXXX...........",".XXXXXXXXXX.....","..XXXXXXXXXXX...","..X.X..XXXXXXP..","..X.X....PPPPP..","..X.X.....PPP...","...........PP...","..........PPPP..",".........PP..PP.","........PP....PP"],
mountain:[".....L.....","....LLL....","...LXLXX...","..XXXXXXX..",".XXXXXXXXX.","XXXXXXXXXXX"],
sat:[".G........","GGG.......",".G........",".G.GGG....",".GG...G...",".G....G...",".G...G....","....G.....","....G.....",".....GGG.."],
horsetail:["...N...","..NNN..","N..N..N",".N.N.N.","...D...","N..N..N",".N.N.N.","...D...","N..N..N",".N.N.N.","...N..."],
wave:["..PP....PP..",".P..P..P..P.","P....PP....P"],
cube:["...GGGGG.","..G...GG.",".G...G.G.","GGGGG..G.","G...G..G.","G...G.G..","G...GG...","GGGGG...."],
star:[".L.","LLL",".L."]
};
''')
rep("const NUMS=['IX','9','4','34','240°','183.58','Sn50','G#'];", "const NUMS=['X','10','3','15','270°','147.85','Pb82','A'];")
rep("const TILE=64,CELLS=[['glyph',4,6],['flame',36,4],['leaf',22,30],['centaur',44,34],['bow',6,44],['jup',28,52],['acorn',52,14],['tet',52,2],['star',18,20],['star',58,58],['num',40,26]];",
    "const TILE=64,CELLS=[['glyph',4,6],['goat',36,4],['horsetail',22,30],['mountain',44,42],['wave',4,50],['sat',28,52],['cube',53,1],['star',18,20],['star',58,58],['num',40,26]];")
rep("cx.fillStyle='#0A071C';cx.fillRect(0,0,W,H);const off", "cx.fillStyle='#05090B';cx.fillRect(0,0,W,H);const off")
rep("cx.fillStyle='#120D2E';for(let i=0;i<TILE;i+=2)", "cx.fillStyle='#0C151B';for(let i=0;i<TILE;i+=2)")
rep("cx.fillStyle='#FF6A3D';cx.fillText(NUMS", "cx.fillStyle='#E0485C';cx.fillText(NUMS")
rep("spr(cx,n,ox+x,oy+y+(n==='centaur'?Math.round(Math.sin(T*3+seed)):0),n==='flame'&&Math.floor(T*4+seed)%2);",
    "spr(cx,n,ox+x+(n==='wave'?Math.round(Math.sin(T*2+seed)*2):0),oy+y+(n==='goat'?Math.round(Math.sin(T*3+seed)):0));")
rep("if(alt&&n==='flame')k=k==='E'?'G':k==='G'?'E':k;", "")

# myth (sea-goat climbs from the sea to the summit) + lead tile
rep_between('function mythScene(p)', 'function draw(){', r'''function mythScene(p){ // p 0..1: the sea-goat climbs from the waves to the summit
 const sc=Math.max(2,Math.floor(Math.min(W,H)/22)),d=(window.EPV||{}).artData||{};
 const ms=Math.max(2,Math.round(sc*1.25)),mx=Math.round(W*0.42),my=Math.round(H*0.14);spr(cx,'mountain',mx,my,false,ms);
 const ws=Math.max(2,Math.round(sc*0.6)),sy=Math.round(my+6*ms-ws);for(let i=-1;i<Math.ceil(W/(12*ws))+1;i++)spr(cx,'wave',Math.round(i*12*ws+((T*14)%(12*ws))),sy,false,ws);
 const gs=Math.max(2,Math.round(sc*0.55)),q=Math.min(1,Math.max(0,(p-0.12)/0.72));
 const x0=Math.round(W*0.04),y0=sy-9*gs,x1=mx+5*ms-6*gs,y1=my-7*gs;
 spr(cx,'goat',Math.round(x0+(x1-x0)*q),Math.round(y0+(y1-y0)*q+Math.sin(T*2)*gs/2),false,gs);
 spr(cx,'sat',Math.round(W*0.06),Math.round(H*0.05),false,Math.max(2,Math.round(sc*0.55)));
 if(d.extra==='horn'){spr(cx,'horn',Math.round(W*0.70),Math.round(H*0.05),false,Math.max(2,Math.round(sc*0.6)));cx.fillStyle='#EDE3CC';const s2=sc*(1+(Math.floor(T*3)%2)*0.4);cx.fillRect(Math.round(W*0.30-s2/2),Math.round(H*0.06-s2/2),Math.round(s2),Math.round(s2))}
 if(d.extra==='stone'){cx.fillStyle='#1A2630';for(let i=0;i<4;i++)cx.fillRect(Math.round(W*0.68),Math.round(H*0.04+i*sc*0.4),Math.round(W*0.26),2);cx.fillRect(Math.round(W*0.68),Math.round(H*0.04),2,Math.round(sc*7));cx.fillRect(Math.round(W*0.94),Math.round(H*0.04),2,Math.round(sc*7))}
 if(d.label){cx.font=Math.round(sc*0.8)+'px "Press Start 2P", monospace';cx.textAlign='center';cx.textBaseline='top';cx.fillStyle='#EDE3CC';cx.fillText(d.label,W/2,Math.round(H*0.50));cx.textAlign='left'}
}
function tinScene(p){ // lead tile, Saturn glyph, slow heavy drops
 const sc=Math.max(2,Math.floor(Math.min(W,H)/22));const tw=22*sc/2,th=25*sc/2;const x0=Math.round(W*0.5-tw/2),y0=Math.round(H*0.25-th/2)+Math.round(Math.sin(T*1.2)*sc/3);
 cx.fillStyle='#1A2630';cx.fillRect(x0-sc,y0-sc,tw+2*sc,th+2*sc);cx.fillStyle='#05090B';cx.fillRect(x0,y0,tw,th);
 cx.fillStyle='#A9B4C6';cx.fillRect(x0,y0,tw,sc);cx.fillRect(x0,y0+th-sc,tw,sc);cx.fillRect(x0,y0,sc,th);cx.fillRect(x0+tw-sc,y0,sc,th);
 cx.textBaseline='top';cx.textAlign='left';cx.fillStyle='#E0485C';cx.font=(sc*2)+'px "Press Start 2P", monospace';cx.fillText('82',x0+sc*2,y0+sc*2);
 cx.fillStyle='#F2F6F8';cx.font=(sc*6)+'px "Press Start 2P", monospace';cx.textAlign='center';cx.fillText('Pb',x0+tw/2,y0+th*0.32);
 cx.fillStyle='#EDE3CC';cx.font=Math.max(6,Math.round(sc*1.3))+'px "Press Start 2P", monospace';cx.fillText('LEAD',x0+tw/2,y0+th*0.68);cx.fillText('207.2',x0+tw/2,y0+th*0.80);cx.textAlign='left';
 spr(cx,'sat',Math.round(W*0.5-5*sc*0.7),Math.round(y0+th+sc*3),false,Math.max(2,Math.round(sc*0.7)));
 for(let i=0;i<8;i++){const x=x0-sc*4+((i*53)%Math.round(tw+sc*8)),y=y0+((T*sc*3+i*37)%(th+sc*6));if(Math.floor(T*2+i)%4===0)continue;cx.fillStyle=i%2?'#A9B4C6':'#25B5C2';cx.fillRect(Math.round(x),Math.round(y),sc,sc)}
}
''')
rep("if(!VID){const ax=((T*40)%(W+80))-40,ay=H-((T*40)%(W+80))*H/(W+80);cx.fillStyle='#FFC94D';for(let i=0;i<10;i++)cx.fillRect(ax-i,ay+i,1,1)}",
    "if(!VID){for(let i=0;i<30;i++){const x=(i*97+T*6)%W,y=(i*53+T*(10+i%5))%H;cx.fillStyle=i%3?'#A9B4C6':'#F2F6F8';cx.fillRect(Math.round(x),Math.round(y),1,1)}}")

# codex: wheel 270-300, earth trine, cube, Saturn scope
rep_between('function codex(){', 'function loop(ms)', r'''function codex(){
 wh.fillStyle='#03070A';wh.fillRect(0,0,96,96);const cx0=48,cy0=48;
 for(let d=0;d<360;d+=1){const a=(180-d)*Math.PI/180;const lit=d>=270&&d<300,dec=lit&&(d===280||d===290);
  for(let r=34;r<=42;r++)px(wh,cx0+r*Math.cos(a),cy0-r*Math.sin(a),dec?'#05090B':lit?(d<280?'#25B5C2':d<290?'#F2F6F8':'#EDE3CC'):(d%30===0?'#F2F6F8':'#1A2630'))}
 const earth=[30,150,270].map(d=>{const a=(180-d-15)*Math.PI/180;return[cx0+30*Math.cos(a),cy0-30*Math.sin(a)]});
 for(let i=0;i<3;i++)line(wh,...earth[i],...earth[(i+1)%3],'#E0485C');
 const sweep=(T*12)%360,a=(180-sweep)*Math.PI/180;line(wh,cx0,cy0,cx0+44*Math.cos(a),cy0-44*Math.sin(a),'#2A3A46');
 spr(wh,'glyph',cx0-6,cy0-6);
 te.fillStyle='#03070A';te.fillRect(0,0,96,96);const V=[];for(const x of[-1,1])for(const y of[-1,1])for(const z of[-1,1])V.push([x,y,z]);const ay2=T*0.6,ax2=0.5;
 const P=V.map(([x,y,z])=>{let X=x*Math.cos(ay2)+z*Math.sin(ay2),Z=-x*Math.sin(ay2)+z*Math.cos(ay2);let Y=y*Math.cos(ax2)-Z*Math.sin(ax2);Z=y*Math.sin(ax2)+Z*Math.cos(ax2);const s=22/(4-Z)*3;return[48+X*s,48+Y*s]});
 for(let i=0;i<8;i++)for(let j=i+1;j<8;j++){let df=0;for(let k=0;k<3;k++)if(V[i][k]!==V[j][k])df++;if(df===1)line(te,...P[i],...P[j],'#25B5C2')}P.forEach(p=>{te.fillStyle='#EDE3CC';te.fillRect(p[0]-1,p[1]-1,3,3)});
 sp.fillStyle='#03070A';sp.fillRect(0,0,96,96);for(let x=0;x<96;x+=8)for(let y=0;y<96;y+=8)px(sp,x,y,'#1A2630');
 let prev=null;for(let x=0;x<96;x++){const y=48-24*Math.sin(x/96*2*Math.PI*1.4785+T*1.6)-5*Math.sin(x/96*2*Math.PI*4.4+T*2.4);if(prev)line(sp,x-1,prev,x,y,'#25B5C2');prev=y}
 sp.fillStyle='#EDE3CC';sp.font='7px "Press Start 2P"';sp.fillText('D',4,10);
}
''')

# interactive page content
rep_between('const EP=[', '];\nconst menu=', '''const EP=[
 {k:'MYTH',t:'MYTH · THE SEA-GOAT',pages:['A goat in front, a fish behind: the sea-goat, climbing out of the deep onto the mountain.','Babylon called it the goat-fish, the animal of Ea, god of the deep waters and of wisdom.','The Greeks told of Pan, half-changed into a fish as he fled the monster Typhon.'],s:'ALLEN, STAR-NAMES (1899) PP.135–142 · HYGINUS, ASTRONOMICA 2.28'},
 {k:'STARS & CODES',t:'STARS & CODES',pages:['Deneb Algedi, the tail of the goat, is the brightest star. Algedi, the kid, marks the horns.','Capricorn holds 270° to 300° of the wheel, in three faces: Jupiter, Mars, then the Sun.','Earth is the cube. Saturn’s metal is lead, Pb 82. Its tone is 147.85 Hz: the D under this music.'],s:'ALLEN PP.138–142 · PLATO, TIMAEUS · KEPLER (1596) · COUSTO, THE COSMIC OCTAVE (1978)'},
 {k:'BODY & HERBS',t:'BODY & HERBS',pages:['The old physician-astrologers gave Capricorn the knees, and Saturn the bones.','Culpeper filed horsetail, holly, ivy and comfrey under Saturn. History only, not medical advice.'],s:'PTOLEMY, TETRABIBLOS III.12 · CULPEPER, THE COMPLETE HERBAL (1653)'},
 {k:'LEGEND',t:'LEGEND · JOHANNES KEPLER',pages:['Johannes Kepler, born December 27, 1571, Sun in Capricorn: he found the laws of the planets.','In The Harmony of the World, 1619, he gave every planet a melody.'],s:'KEPLER, HARMONICES MUNDI (1619)'}
''')
rep_between('const CODEX_LINES=[', '];\n', "const CODEX_LINES=['Capricorn holds 270° to 300° of the zodiac wheel. Earth, cardinal, ruled by Saturn.','Earth’s solid is the cube. Saturn’s metal: lead, Pb 82. Its tone: 147.85 Hz, the D under this music.'")

# leftover Sagittarius colours anywhere else (promo/book CSS etc.)
for a, b in [('#0A071C', '#05090B'), ('#2B1F5C', '#1A2630'), ('#9D7BFF', '#25B5C2'), ('#FFC94D', '#EDE3CC'), ('#FF6A3D', '#E0485C'),
             ('#F4F2FA', '#F2F6F8'), ('#07051A', '#03070A'), ('#14102e', '#0C151B'), ('#3B2F7A', '#2A3A46'), ('#FF2E4D', '#E0485C')]:
    h = h.replace(a, b)
rep('<title>Sagittarius · The Zodiac · Ep 2 · Tin 20261203</title>', '<title>Capricorn · The Zodiac · engine 20261222</title>')
for bad in ['SAGITTARIUS', 'Sagittarius', 'centaur', 'Jupiter’s metal']:
    if bad in h: print('left:', bad, [m.start() for m in re.finditer(bad, h)][:5])
open('/home/claude/zgen/cap-engine-20261222.html', 'w', encoding='utf-8').write(h)
print('ok', len(h))
