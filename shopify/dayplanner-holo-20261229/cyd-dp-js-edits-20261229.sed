s@cx\.fillStyle='#020730';cx\.fillRect(0,0,W,H);@cx.clearRect(0,0,W,H);@
s@cx\.strokeStyle='rgba(159,212,255,\.18)'@cx.strokeStyle='rgba(36,33,63,.13)'@
s@cx\.lineWidth=6;cx\.strokeStyle='#9fd4ff';cx\.shadowColor='#1238ff';cx\.shadowBlur=24;@cx.lineWidth=7;cx.strokeStyle=COL.acc;cx.shadowColor='rgba(255,255,255,.95)';cx.shadowBlur=16;@
s@cx\.fillStyle='#e8f2ff';cx\.beginPath();cx\.arc(hd\[0\],hd\[1\],10,0,7);cx\.fill();cx\.shadowBlur=0;@cx.fillStyle='#ffffff';cx.beginPath();cx.arc(hd[0],hd[1],11,0,7);cx.fill();cx.shadowBlur=0;cx.lineWidth=3;cx.strokeStyle=COL.ink;cx.stroke();@
s@cx\.font='46px "Special Elite", monospace';@cx.font='600 44px Outfit, sans-serif';@
s@cx\.fillStyle='#9fd4ff';cx\.shadowColor='#1238ff';cx\.shadowBlur=26;cx\.fillRect(pt\[0\]-w/2,pt\[1\]-38,w,62);cx\.shadowBlur=0;cx\.fillStyle='#030a3a';@cx.fillStyle=COL.ink;cx.shadowColor=COL.acc;cx.shadowBlur=22;cx.beginPath();if(cx.roundRect)cx.roundRect(pt[0]-w/2,pt[1]-38,w,62,31);else cx.rect(pt[0]-w/2,pt[1]-38,w,62);cx.fill();cx.shadowBlur=0;cx.fillStyle='#ffffff';@
s@cx\.font='30px "Special Elite", monospace';cx\.fillStyle='#7dffc4';@cx.font='600 30px Outfit, sans-serif';cx.fillStyle=COL.okc;@
s@var reduce=window\.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)')\.matches;@var reduce=window.matchMedia\&\&matchMedia('(prefers-reduced-motion: reduce)').matches; var COL={acc:'#4d40c0',ink:'#24213f',okc:'#0f7a55'};function dpCols(){try{var s=getComputedStyle($('cyd-dp'));COL.acc=s.getPropertyValue('--acc').trim()||COL.acc;COL.ink=s.getPropertyValue('--ink').trim()||COL.ink;COL.okc=s.getPropertyValue('--okc').trim()||COL.okc}catch(e){}}dpCols();@
s@function drawDay(){@function drawDay(){$('cyd-dp').setAttribute('data-dow',new Date(Y,M,sel).getDay());dpCols();@
