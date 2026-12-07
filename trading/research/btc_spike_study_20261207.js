const fs=require('fs');const A=require('../backtest-lab/'+require('fs').readdirSync(__dirname+'/../backtest-lab').find(f=>/^engine.*\.js$/.test(f))).astro;
const rows=fs.readFileSync('btc.csv','utf8').trim().split('\n').slice(1).map(l=>{const c=l.split(',');return{d:c[0],c:+c[4]}});
const N=rows.length, ms=i=>Date.parse(rows[i].d+'T12:00:00Z');
const PH=['New Moon','Waxing Crescent','First Quarter','Waxing Gibbous','Full Moon','Waning Gibbous','Last Quarter','Waning Crescent'];
const SIGNS=['Aries','Taurus','Gemini','Cancer','Leo','Virgo','Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces'];
const dl=(a,b)=>((a-b+540)%360)-180;
// features per day
const F=rows.map((r,i)=>{const t=ms(i),f={};
 f['Moon phase: '+PH[Math.floor(((A.moonAngle(t)+22.5)%360)/45)]]=1;
 for(const p of ['Mercury','Venus','Mars']) if(dl(A.longitude(p,t),A.longitude(p,t-864e5))<0) f[p+' retrograde']=1;
 f['Month: '+r.d.slice(5,7)]=1;
 if(+r.d.slice(5,7)>=10) f['Q4 (Oct–Dec)']=1;
 f['Sun in '+SIGNS[Math.floor(A.longitude('Sun',t)/30)]]=1;
 f['Moon in '+SIGNS[Math.floor(A.longitude('Moon',t)/30)]]=1;
 for(const p of ['Mars','Jupiter','Venus']){const a=A.moonAspect(p,t,'all',8);if(a){const a2=A.moonAspect(p,t+6*36e5,'all',8);const app=a2&&a2.k===a.k&&a2.sep<a.sep;f[`Moon ${a.k==='conj'?'conjunct':a.k==='sq'?'square':a.k==='opp'?'opposite':a.k==='tri'?'trine':'sextile'} ${p} (${app?'applying':'separating'})`]=1;}}
 return f;});
// forward 7-day returns and events
const fwd=rows.map((r,i)=>i+7<N?rows[i+7].c/r.c-1:null);
function onsets(test){const o=[];let last=-99;for(let i=0;i<N;i++){if(fwd[i]!==null&&test(fwd[i])){if(i-last>7)o.push(i);last=i;}}return o;}
const spikes=onsets(x=>x>=0.15), dumps=onsets(x=>x<=-0.15), big=onsets(x=>Math.abs(x)>=0.15);
const cut=rows.findIndex(r=>r.d>='2025-01-01');
function study(ev,lo,hi,minN=4){const days=[];for(let i=lo;i<hi;i++)if(fwd[i]!==null)days.push(i);
 const evs=ev.filter(i=>i>=lo&&i<hi), keys=new Set();days.forEach(i=>Object.keys(F[i]).forEach(k=>keys.add(k)));
 const res=[];for(const k of keys){const base=days.filter(i=>F[i][k]).length/days.length;const hit=evs.filter(i=>F[i][k]).length;
  // circular-shift permutation p (one-sided: more hits than chance)
  let ge=0;const P=2000;for(let s=0;s<P;s++){const off=7+Math.floor(Math.random()*(days.length-14));let h=0;for(const i of evs){const j=days[(days.indexOf(i)+off)%days.length];if(F[j][k])h++;}if(h>=hit)ge++;}
  res.push({k,n:evs.length,hit,exp:+(base*evs.length).toFixed(1),ratio:+(hit/Math.max(1e-9,base*evs.length)).toFixed(2),p:+((ge+1)/(P+1)).toFixed(3)});}
 return {n:evs.length,res:res.filter(r=>r.exp>=1||r.hit>=minN).sort((a,b)=>a.p-b.p)};}
const out={days:N,first:rows[0].d,last:rows[N-1].d,cut:rows[cut].d,counts:{spikes:spikes.length,dumps:dumps.length,big:big.length}};
for(const [name,ev] of [['spikes',spikes],['dumps',dumps],['big',big]]){out[name+'_disc']=study(ev,0,cut);out[name+'_hold']=study(ev,cut,N);}
// regime: close vs 50-day SMA
const sma=i=>{if(i<49)return null;let s=0;for(let j=i-49;j<=i;j++)s+=rows[j].c;return s/50;};
const reg={up:[],down:[]};for(let i=49;i<N;i++){if(fwd[i]===null)continue;(rows[i].c>sma(i)?reg.up:reg.down).push(i);}
const sumR=a=>({days:a.length,avg7:+(a.reduce((s,i)=>s+fwd[i],0)/a.length*100).toFixed(2),pctUp:+(a.filter(i=>fwd[i]>0).length/a.length*100).toFixed(1),spikeOnsets:spikes.filter(i=>a.includes(i)).length,dumpOnsets:dumps.filter(i=>a.includes(i)).length});
out.regime={up:sumR(reg.up),down:sumR(reg.down)};
for(const [lab,lo,hi] of [['disc',49,cut],['hold',cut,N]]){out.regime[lab]={up:sumR(reg.up.filter(i=>i>=lo&&i<hi)),down:sumR(reg.down.filter(i=>i>=lo&&i<hi))};}
const L=N-1;out.now={date:rows[L].d,close:rows[L].c,sma50:+sma(L).toFixed(0),ret30:+((rows[L].c/rows[L-30].c-1)*100).toFixed(1),high:Math.max(...rows.map(r=>r.c)),highDate:rows.reduce((a,r)=>r.c>a.c?r:a).d};
out.spikeDates=spikes.map(i=>rows[i].d+' +'+(fwd[i]*100).toFixed(0)+'%');
fs.writeFileSync('btc_spike_study_20261207.json',JSON.stringify(out,null,1));
const show=(t,s,n=8)=>{console.log(`\n== ${t} (${s.n} events)`);s.res.slice(0,n).forEach(r=>console.log(`${r.k.padEnd(40)} hit ${r.hit} vs exp ${r.exp} (x${r.ratio}) p=${r.p}`));};
console.log(JSON.stringify(out.counts),out.cut);
show('SPIKES discovery 2015-2024',out.spikes_disc);show('DUMPS discovery',out.dumps_disc);show('BIG MOVES discovery',out.big_disc,6);
console.log('\nregime',JSON.stringify(out.regime));console.log('now',JSON.stringify(out.now));
console.log('spikes',out.spikeDates.join(' | '));
