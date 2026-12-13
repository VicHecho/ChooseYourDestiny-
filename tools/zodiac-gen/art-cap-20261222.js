/* ---- The Zodiac · Capricorn art scenes. Each takes p 0..1 through the main scene; window._page is the text page. ---- */
S.bust=["....XXXX....","...XXXXXX...","...XXXXXX...","...XXXXXX...","....XXXX....",".....XX.....","..XXXXXXXX..",".XXXXXXXXXX.","XXXXXXXXXXXX","XXXXXXXXXXXX"];
S.fig2=["...XX...","...XX...","..XXXX..",".XXXXXX.","X.XXXX.X","X.XXXX.X","..XXXX..","..XXXX..","..XX.XX.","..XX.XX.","..HH.HH.","..X...X.","..X...X.",".XX...XX"];
S.leaf=["...N...","..NNN..",".NNNNN.","NNNDNNN",".NNDNN.","NNNDNNN",".NNDNN.","..NDN..","...D...","...D..."];
S.horn=["........GG","......GGG.","..GGGGGG..",".GXGXGG...","GEGNGE....",".GNEG.....","..G......."];
const K={n:'#05090B',d:'#1A2630',p:'#25B5C2',g:'#EDE3CC',e:'#E0485C',l:'#F2F6F8',s:'#A9B4C6',dk:'#0C151B',m:'#2A3A46',bg:'#03070A'};
const AD=()=>((window.EPV||{}).artData||{}),PG=()=>window._page||0;
function zt(str,x,y,size,col,align){str=String(str).replace(/([♈-♓☉☽♃♄♂☿])/g,'$1︎');cx.fillStyle=col;cx.font=Math.round(size)+'px "Press Start 2P", monospace';cx.textAlign=align||'center';cx.textBaseline='top';cx.fillText(str,x,y);cx.textAlign='left'}
function zsc(){return Math.max(2,Math.floor(Math.min(W,H)/22))}
function zbox(x,y,w,h,edge,fill){cx.fillStyle=edge;cx.fillRect(x-2,y-2,w+4,h+4);cx.fillStyle=fill||K.n;cx.fillRect(x,y,w,h)}
function zline(x0,y0,x1,y1,c,w){const n=Math.max(Math.abs(x1-x0),Math.abs(y1-y0))|0;cx.fillStyle=c;for(let i=0;i<=n;i++)cx.fillRect(Math.round(x0+(x1-x0)*i/n),Math.round(y0+(y1-y0)*i/n),w||1,w||1)}
function sparks(x,y,r,n,sc){for(let i=0;i<n;i++){if(Math.floor(T*6+i)%3===0)continue;const a=i*2.39+T*0.6,rr=r*(0.6+0.4*((i*37)%10)/10);cx.fillStyle=i%2?K.l:K.p;cx.fillRect(Math.round(x+Math.cos(a)*rr),Math.round(y+Math.sin(a)*rr),sc,sc)}}
function snow(n){const sc=Math.max(1,Math.round(zsc()/5));for(let i=0;i<n;i++){const x=((i*97)%W+Math.sin(T+i)*sc*3),y=((i*53+T*12*(1+(i%3)*0.3))%(H*0.6));cx.fillStyle=i%4?K.s:K.l;cx.fillRect(Math.round(x),Math.round(y),sc,sc)}}

function quotesScene(p){const d=AD(),k=Math.min(PG(),(d.names||['']).length-1),sc=zsc();
 const q=["XX.XX","XX.XX",".X..X","X..X."];for(const [ox,flip] of [[W*0.14,0],[W*0.66,1]])for(let r=0;r<4;r++)for(let c=0;c<5;c++)if(q[flip?3-r:r][c]==='X'){cx.fillStyle=K.p;cx.fillRect(Math.round(ox+c*sc*1.6),Math.round(H*0.10+r*sc*1.6+(flip?sc*2:0)),Math.ceil(sc*1.6),Math.ceil(sc*1.6))}
 const by=Math.round(H*0.30);zbox(Math.round(W*0.10),by,Math.round(W*0.80),Math.round(sc*7),K.s);
 zt((d.names||[''])[k],W/2,by+sc*1.6,sc*1.25,K.l);zt('☉ ♑ · '+((d.dates||[''])[k]),W/2,by+sc*4.2,sc*0.85,K.g);snow(26)}

function cubeScene(p){const sc=zsc(),cx0=W/2,cy0=H*0.27,R=W*0.22;const V=[];for(const x of[-1,1])for(const y of[-1,1])for(const z of[-1,1])V.push([x,y,z]);const ay=T*0.6,ax=0.5+Math.sin(T*0.4)*0.2;
 const P=V.map(([x,y,z])=>{let X=x*Math.cos(ay)+z*Math.sin(ay),Z=-x*Math.sin(ay)+z*Math.cos(ay);let Y=y*Math.cos(ax)-Z*Math.sin(ax);Z=y*Math.sin(ax)+Z*Math.cos(ax);const s=R/(4-Z)*3.2;return[cx0+X*s,cy0+Y*s]});
 for(let i=0;i<8;i++)for(let j=i+1;j<8;j++){let df=0;for(let a=0;a<3;a++)if(V[i][a]!==V[j][a])df++;if(df===1)zline(...P[i],...P[j],K.p,Math.max(2,sc/4))}P.forEach(q=>{cx.fillStyle=K.g;cx.fillRect(q[0]-sc/2,q[1]-sc/2,sc,sc)});
 for(let i=0;i<3;i++)spr(cx,'mountain',Math.round(W*0.05+i*W*0.32),Math.round(H*0.50),false,Math.max(2,Math.round(sc*0.7)));
 const k=PG();zt(['EARTH · CARDINAL','PLATO: EARTH = CUBE','KEPLER 1596: ♄ ■ ♃'][Math.min(k,2)],W/2,H*0.46,sc*0.75,K.l)}

function legendScene(p){const d=AD(),sc=zsc(),fw=Math.round(W*0.56),fh=Math.round(H*0.36),x=Math.round(W/2-fw/2),y=Math.round(H*0.10);
 zbox(x,y,fw,fh,K.g,K.d);cx.fillStyle=K.n;cx.fillRect(x+sc,y+sc,fw-2*sc,fh-2*sc);
 spr(cx,'bust',Math.round(W/2-6*sc*0.9),Math.round(y+fh-10*sc*0.9-sc),false,Math.round(sc*0.9));sparks(W/2,y+fh*0.3,fw*0.45,8,Math.max(2,sc/3));
 const py=y+fh+sc*2;zbox(Math.round(W*0.10),py,Math.round(W*0.80),sc*7,K.p);
 zt(d.name||'',W/2,py+sc*1.4,sc*(String(d.name||'').length>14?1.0:1.25),K.l);zt('☉ ♑ · '+(d.born||''),W/2,py+sc*3.6,sc*0.85,K.g);zt(d.sub||'',W/2,py+sc*5.2,sc*0.62,K.e)}

function bodyScene(p){const sc=Math.round(zsc()*1.3),fx=Math.round(W/2-4*sc),fy=Math.round(H*0.08);const pulse=Math.floor(T*3)%2;
 const g=S.fig2;for(let r=0;r<g.length;r++)for(let c=0;c<g[r].length;c++){const k=g[r][c];if(k==='.')continue;cx.fillStyle=k==='H'?(pulse?K.g:K.e):K.s;cx.fillRect(fx+c*sc,fy+r*sc,sc,sc)}
 const s=zsc();zt('♈ HEAD',fx-s*2,fy+s,s*0.7,K.l,'right');zt('♑ KNEES',fx+9*sc,fy+10*sc,s*0.8,K.g,'left');zt('♓ FEET',fx-s*2,fy+13*sc,s*0.7,K.l,'right');if(PG()>=2)zt('♄ BONES',W/2,fy+14.6*sc,s*0.8,K.p)}

function skyScene(p){const d=AD(),sc=zsc(),bx=W*0.06,by=H*0.06,bw=W*0.88,bh=H*0.46;zbox(Math.round(bx),Math.round(by),Math.round(bw),Math.round(bh),K.d,K.bg);
 const P=(d.stars||[]).map(s=>[bx+s[0]*bw,by+s[1]*bh,s[2]||'',s[3]]);const k=PG();
 for(let i=0;i<40;i++){cx.fillStyle=K.m;cx.fillRect(Math.round(bx+((i*71)%100)/100*bw),Math.round(by+((i*37)%100)/100*bh),1,1)}
 (d.lines||[]).forEach(([a,b])=>{if(P[a]&&P[b])zline(P[a][0],P[a][1],P[b][0],P[b][1],K.m,Math.max(1,sc/4))});
 if(d.goat){const gs=Math.max(2,Math.round(sc*0.45));cx.globalAlpha=0.25;spr(cx,'goat',Math.round(bx+bw*0.30),Math.round(by+bh*0.20),false,gs*2);cx.globalAlpha=1}
 P.forEach((s,i)=>{const lit=s[3]===k||s[3]==='all';const tw=Math.floor(T*2+i)%5===0;cx.fillStyle=lit?K.g:(tw?K.p:K.l);const z=lit?sc*1.5:sc;cx.fillRect(Math.round(s[0]-z/2),Math.round(s[1]-z/2),Math.round(z),Math.round(z));if(lit&&s[2])zt(s[2],s[0],s[1]+sc*1.4,sc*0.55,K.g)});
 if(d.title)zt(d.title,W/2,by+bh+sc*1.5,sc*0.8,K.l)}

function gemScene(p){const d=AD(),sc=zsc(),k=PG();let col;if(d.cycle){col=d.cycle[Math.floor(T*0.8)%d.cycle.length]}else col=(d.colors||[K.e])[Math.min(k,(d.colors||[1]).length-1)];
 const cx0=W/2,cy0=H*0.26,w=W*0.30,h=H*0.16,top=[[cx0-w*0.6,cy0-h*0.35],[cx0-w*0.25,cy0-h*0.75],[cx0+w*0.25,cy0-h*0.75],[cx0+w*0.6,cy0-h*0.35]],bot=[cx0,cy0+h];
 cx.fillStyle=col;for(let y=Math.round(cy0-h*0.75);y<cy0+h;y+=1){let half;if(y<cy0-h*0.35){const t=(y-(cy0-h*0.75))/(h*0.4);half=w*(0.25+0.35*t)}else{const t=(y-(cy0-h*0.35))/(h*1.35);half=w*0.6*(1-t)}cx.fillRect(Math.round(cx0-half),y,Math.round(half*2),1)}
 zline(...top[0],...top[3],K.n,2);[0,1,2,3].forEach(i=>zline(...top[i],...bot,K.n,1));zline(...top[1],cx0,cy0-h*0.35,K.n,1);zline(...top[2],cx0,cy0-h*0.35,K.n,1);
 const sx=cx0-w+((T*60)%(w*2.4));cx.fillStyle='#FFFFFF';cx.globalAlpha=0.5;cx.fillRect(Math.round(sx),Math.round(cy0-h*0.7),sc,Math.round(h*1.5));cx.globalAlpha=1;sparks(cx0,cy0,w*0.9,10,Math.max(2,sc/3));
 zt((d.labels||[''])[Math.min(k,(d.labels||[1]).length-1)],W/2,cy0+h+sc*3,sc*1.0,K.l)}

function decansScene(p){const d=AD(),sc=zsc(),k=PG(),cw=Math.round(W*0.27),ch=Math.round(H*0.36),gap=Math.round(W*0.035),x0=Math.round(W/2-(cw*3+gap*2)/2),y0=Math.round(H*0.10);
 (d.cards||[]).forEach((c,i)=>{const on=(k===i+1)||(k===0);const x=x0+i*(cw+gap),bob=on&&k?Math.round(Math.sin(T*3)*sc/2):0;zbox(x,y0+bob,cw,ch,on?K.g:K.d);
  zt(c[0],x+cw/2,y0+bob+sc,sc*0.8,on?K.g:K.s);zt(c[1],x+cw/2,y0+bob+ch*0.22,sc*2.2,K.l);
  for(let j=0;j<c[2];j++){const r=Math.round(sc*0.75),row=Math.floor(j/2),inRow=Math.min(2,c[2]-row*2),cx1=Math.round(x+cw/2+((j%2)-(inRow-1)/2)*r*2.8),cy1=Math.round(y0+bob+ch*0.66+row*r*2.8);cx.fillStyle=K.p;cx.fillRect(cx1-r,cy1-r,r*2,r*2);cx.fillStyle=K.n;cx.fillRect(cx1-r/3,cy1-r/3,Math.ceil(r*2/3),Math.ceil(r*2/3))}
  zt(c[3],x+cw/2,y0+bob+ch*0.46,sc*0.6,K.l)})}

function squareScene(p){const d=AD(),sc=zsc(),M=d.M||[[4,9,2],[3,5,7],[8,1,6]],n=M.length,cell=Math.round(W*0.22),x0=Math.round(W/2-cell*n/2),y0=Math.round(H*0.07);
 const lines=[];for(let i=0;i<n;i++){lines.push(M[i].map((_,j)=>[i,j]));lines.push(M.map((_,j)=>[j,i]))}lines.push(M.map((_,i)=>[i,i]));lines.push(M.map((_,i)=>[i,n-1-i]));
 const L=lines[Math.floor(T*1.2)%lines.length],lit=new Set(L.map(a=>a.join()));
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){const on=lit.has(i+','+j);zbox(x0+j*cell+2,y0+i*cell+2,cell-4,cell-4,on?K.g:K.d,on?K.d:K.n);zt(String(M[i][j]),x0+j*cell+cell/2,y0+i*cell+cell*0.33,sc*1.4,on?K.g:K.l)}
 zt('= '+(d.sum||15),W/2,y0+cell*n+sc*1.5,sc*1.6,K.g);spr(cx,'sat',Math.round(W*0.06),Math.round(y0+cell*n+sc),false,Math.max(2,Math.round(sc*0.5)))}

function herbsScene(p){const d=AD(),sc=zsc(),labs=d.labels||[],cw=W*0.42,chh=H*0.2;
 labs.forEach((l,i)=>{const x=Math.round(W*0.06+(i%2)*(cw+W*0.04)),y=Math.round(H*0.09+Math.floor(i/2)*(chh+H*0.03)),on=Math.floor(T*0.7)%labs.length===i;zbox(x,y,Math.round(cw),Math.round(chh),on?K.g:K.d);
  const sp=(d.sprites||[])[i]||'leaf';spr(cx,sp,Math.round(x+cw/2-4*sc*0.4),Math.round(y+sc*0.6+(on?Math.sin(T*4)*sc/3:0)),false,Math.max(2,Math.round(sc*0.4)));zt(l,x+cw/2,y+chh-sc*1.6,sc*(l.length>9?0.5:0.62),on?K.g:K.l)});
 spr(cx,'sat',Math.round(W/2-5*sc*0.5),Math.round(H*0.53),false,Math.max(2,Math.round(sc*0.5)))}

function planetScene(p){const d=AD(),sc=zsc(),cx0=W/2,cy0=H*0.25,R=Math.round(W*0.17);
 const ring=(front)=>{for(let i=0;i<220;i++){const a=i/220*2*Math.PI,x=Math.cos(a)*R*2.0,y=Math.sin(a)*R*0.42;if((y>0)!==front)continue;for(const k of[0,0.12,0.24]){cx.fillStyle=k===0.12?K.s:K.g;cx.fillRect(Math.round(cx0+x*(1-k*0.5)),Math.round(cy0+y*(1-k*0.5)),Math.max(2,sc/4),Math.max(2,sc/4))}}};
 ring(false);for(let y=-R;y<=R;y++){const hw=Math.round(Math.sqrt(R*R-y*y)),band=Math.floor((y+R)/(R/4))%3;cx.fillStyle=band===0?K.g:band===1?K.s:'#C9B98F';cx.fillRect(Math.round(cx0-hw),Math.round(cy0+y),hw*2,1)}ring(true);
 const RR=W*0.44;for(let i=0;i<12;i++){const a=(-90+i*30)*Math.PI/180;cx.fillStyle=i===9?K.e:K.d;cx.fillRect(Math.round(cx0+Math.cos(a)*RR-sc/2),Math.round(cy0+Math.sin(a)*RR*0.85-sc/2),sc,sc)}
 const a=(-90+((T*4)%360))*Math.PI/180;spr(cx,'sat',Math.round(cx0+Math.cos(a)*RR-sc),Math.round(cy0+Math.sin(a)*RR*0.85-sc),false,Math.max(2,Math.round(sc*0.3)));
 zt(d.text||'29.5 YEARS · ~2.5 YRS / SIGN',W/2,cy0+RR*0.85+sc*2,sc*0.62,K.l)}

function scopeScene(p){const d=AD(),sc=zsc(),bx=Math.round(W*0.06),by=Math.round(H*0.08),bw=Math.round(W*0.88),bh=Math.round(H*0.36);zbox(bx,by,bw,bh,K.d,K.bg);
 for(let x=bx;x<bx+bw;x+=sc*2)for(let y=by;y<by+bh;y+=sc*2){cx.fillStyle=K.dk;cx.fillRect(x,y,1,1)}
 let prev=null;for(let x=0;x<bw;x++){const y=by+bh/2-bh*0.32*Math.sin(x/bw*2*Math.PI*1.4785+T*1.6)-bh*0.06*Math.sin(x/bw*2*Math.PI*4.4+T*2.4);if(prev!==null)zline(bx+x-1,prev,bx+x,y,K.p,Math.max(2,sc/4));prev=y}
 zt(d.hz||'147.85 HZ · D',W/2,by+bh+sc*1.5,sc*1.1,K.g);zt(d.note||'♑ SIGN NOTE · A',W/2,by+bh+sc*4,sc*0.8,K.l);if(d.extra&&PG()>=(d.extraAt||3))zt(d.extra,W/2,by+bh+sc*6,sc*0.75,K.e)}

function wheelScene(p){const sc=zsc(),cx0=W/2,cy0=H*0.30,R1=W*0.34,R2=W*0.42;const reach=270+Math.min(30,p*45);
 for(let d=0;d<360;d+=0.5){const a=(180-d)*Math.PI/180;const lit=d>=270&&d<reach;for(let r=R1;r<=R2;r+=1){cx.fillStyle=lit?(d<280?K.p:d<290?K.l:K.g):(Math.abs(d%30)<0.6?K.l:K.d);cx.fillRect(Math.round(cx0+r*Math.cos(a)),Math.round(cy0-r*Math.sin(a)),1,1)}}
 const g=['♈','♉','♊','♋','♌','♍','♎','♏','♐','♑','♒','♓'];for(let i=0;i<12;i++){const a=(180-(i*30+15))*Math.PI/180;zt(g[i],cx0+(R1-sc*2.2)*Math.cos(a),cy0-(R1-sc*2.2)*Math.sin(a)-sc*0.6,sc*1.1,i===9?K.g:i===10&&p>0.6?K.l:K.m)}
 zt(Math.floor(reach)+'°',cx0,cy0-sc,sc*1.6,K.g);if(p>0.6)zt('AQUARIUS',cx0,cy0+sc*1.4,sc*0.8,K.l)}

function tropicScene(p){const sc=zsc(),k=PG(),cx0=W/2,cy0=H*0.27,R=Math.round(W*0.30);
 for(let y=-R;y<=R;y++){const hw=Math.round(Math.sqrt(R*R-y*y));cx.fillStyle=(Math.floor((y+R)/sc)%2)?'#103038':'#0E2A31';cx.fillRect(Math.round(cx0-hw),Math.round(cy0+y),hw*2,1)}
 for(let i=0;i<9;i++){const yy=Math.round(cy0+Math.sin(i*1.3)*R*0.6),xx=Math.round(cx0+Math.cos(i*2.1+T*0.2)*R*0.5);cx.fillStyle='#2E6B4F';cx.fillRect(xx,yy,sc*2,sc)}
 const eq=cy0,tr=Math.round(cy0+R*Math.sin(23.44*Math.PI/180));const hwE=R,hwT=Math.round(Math.sqrt(R*R-(tr-cy0)**2));
 zline(cx0-hwE,eq,cx0+hwE,eq,K.s,2);zline(cx0-hwT,tr,cx0+hwT,tr,K.e,Math.max(2,sc/3));zt('EQUATOR',cx0+R+sc,eq-sc*0.4,sc*0.5,K.s,'left');zt('23.4° S',cx0+R+sc,tr-sc*0.2,sc*0.55,K.e,'left');
 if(k>=1){const sx=cx0,sy=Math.round(tr-R*0.9-Math.abs(Math.sin(T))*sc);cx.fillStyle=K.g;cx.fillRect(sx-sc,sy-sc,sc*2,sc*2);zline(sx,sy+sc,sx,tr,K.g,1)}
 if(k>=2)zt(k>=3?'♐ NOW':'♑ THEN',W/2,cy0+R+sc*2,sc*1.1,k>=3?K.s:K.g)}

function gateScene(p){const sc=zsc(),k=PG(),gy=Math.round(H*0.15),gh=Math.round(H*0.24),gw=Math.round(W*0.34);
 for(let i=0;i<70;i++){const x=(i/70)*W,y=H*0.03+Math.sin(i*0.4)*sc*1.5;cx.fillStyle=i%3?K.m:K.s;cx.fillRect(Math.round(x),Math.round(y),sc,sc)}
 const G=[[W*0.08,'♋','GATE OF MEN',1],[W*0.58,'♑','GATE OF GODS',-1]];
 G.forEach(([x,gl,lab,dir],i)=>{const on=k===0||k===i+1||k>=3;zbox(Math.round(x),gy,gw,gh,on?K.g:K.d,K.bg);cx.fillStyle=K.n;cx.fillRect(Math.round(x+gw*0.25),gy+gh*0.3,Math.round(gw*0.5),Math.round(gh*0.7));
  zt(gl,x+gw/2,gy+sc,sc*1.8,on?K.g:K.s);zt(lab,x+gw/2,gy+gh+sc*1.2,sc*0.6,on?K.l:K.s);
  if(on)for(let j=0;j<5;j++){const t=((T*0.4+j/5)%1),yy=dir>0?gy-sc*4+t*(gh+sc*8):gy+gh+sc*4-t*(gh+sc*8);cx.fillStyle=dir>0?K.s:K.g;cx.fillRect(Math.round(x+gw/2-sc/2),Math.round(yy),sc,sc)}})}

function tarotScene(p){const d=AD(),sc=zsc(),k=PG(),cards=d.cards||[],hl=(d.hl||[])[k]||[0],cw=Math.round(W*0.36),ch=Math.round(H*0.42),gap=Math.round(W*0.06),x0=Math.round(W/2-(cw*cards.length+gap*(cards.length-1))/2),y0=Math.round(H*0.07);
 cards.forEach((c,i)=>{const on=hl.includes(i),x=x0+i*(cw+gap),bob=on?Math.round(Math.sin(T*2.5)*sc/2):0;zbox(x,y0+bob,cw,ch,on?K.g:K.d,K.bg);cx.fillStyle=on?K.d:K.n;cx.fillRect(x+sc,y0+bob+sc,cw-2*sc,ch-2*sc);
  zt(c[0],x+cw/2,y0+bob+sc*1.6,sc*1.0,on?K.g:K.s);zt(c[1],x+cw/2,y0+bob+ch*0.32,sc*3.2,on?K.l:K.m);zt(c[2],x+cw/2,y0+bob+ch-sc*2.6,sc*0.55,on?K.g:K.s);
  if(on&&i===0&&k===1){for(let j=0;j<2;j++){const lx=x+cw*(0.3+j*0.4),ly=y0+bob+ch*0.72;zline(lx,ly,lx,ly+sc*3,K.s,2);zt('○',lx,ly+sc*3,sc*0.6,K.s)}}})}

function listScene(p){const d=AD(),sc=zsc(),k=PG(),rows=d.rows||[],rh=Math.round(H*0.095),x0=Math.round(W*0.08),w=Math.round(W*0.84),y0=Math.round(H*0.09);
 rows.forEach((r,i)=>{const on=(d.hl?(d.hl[k]||[]).includes(i):i===k);const y=y0+i*(rh+sc);zbox(x0,y,w,rh,on?K.g:K.d,on?K.d:K.n);
  zt(r[0],x0+sc*2.2,y+rh/2-sc*0.9,sc*1.7,on?K.g:K.s);zt(r[1],x0+sc*5,y+rh/2-sc*1.1,sc*0.75,on?K.l:K.s,'left');zt(r[2]||'',x0+sc*5,y+rh/2+sc*0.4,sc*0.7,on?K.e:K.m,'left')})}

const ART_ALL={goat:mythScene,lead:tinScene,quotes:quotesScene,cube:cubeScene,legend:legendScene,body:bodyScene,sky:skyScene,gem:gemScene,decans:decansScene,square:squareScene,herbs:herbsScene,planet:planetScene,scope:scopeScene,wheel:wheelScene,tropic:tropicScene,gate:gateScene,tarot:tarotScene,list:listScene};
