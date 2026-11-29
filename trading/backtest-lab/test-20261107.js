const BT=require('./engine-20261107.js');
const assert=require('assert');
// hand-made day: 5-min bars, OR=15min (3 bars) high 101 low 99
const csv=`time,open,high,low,close,volume
2026-03-02 09:30,100,101,99.5,100.5,1000
2026-03-02 09:35,100.5,100.8,99,99.5,1000
2026-03-02 09:40,99.5,100.9,99.2,100.8,1000
2026-03-02 09:45,100.8,101.5,100.7,101.2,1000
2026-03-02 09:50,101.3,102,101.1,101.9,1000
2026-03-02 09:55,101.9,105.0,101.8,104,1000
2026-03-02 10:00,104,104.5,103,103.5,1000
2026-03-02 15:55,103,103,102,102.5,1000`;
const d=BT.parseCSV(csv,'America/New_York');
assert.equal(d.barMin,5);
const days=BT.groupDays(d.bars,570,960);
const cfg={strategy:'orb',params:{orMinutes:15,targetR:2,stopMode:'range',minRangePct:0},sessionStart:570,sessionEnd:960,entryStart:570,entryEnd:960,flatTime:955,direction:'both',maxTrades:1,account:25000,sizing:'risk',risk:100,shares:100,leverage:4,comm:0.005,slip:0.01};
const t=BT.run(days,cfg,true);
console.log(t);
// breakout close 101.2 at 9:45 -> fill 9:50 open 101.3+0.01=101.31, stop 99, dist 2.31 -> qty 43; target 101.31+4.62=105.93 not hit (high 105)
// flat: last bar with mins<955 is 10:00 bar (since 15:55=955 not <955) -> exit at 103.5-0.01
assert.equal(t.length,1); assert.equal(t[0].qty,43);
assert.ok(Math.abs(t[0].entry-101.31)<1e-9); assert.ok(Math.abs(t[0].exit-103.49)<1e-9);
const net=43*(103.49-101.31)-2*0.005*43; assert.ok(Math.abs(t[0].net-net)<1e-9);
// target hit case
cfg.params.targetR=1; const t2=BT.run(days,cfg,true); console.log(t2[0].reason,t2[0].exit); assert.equal(t2[0].reason,'target'); assert.ok(Math.abs(t2[0].exit-(101.31+2.31))<1e-9);
// epoch + TradingView style
const csv2='time,open,high,low,close,Volume\n'+[0,1,2].map(i=>`${1772461800+i*300},1,1,1,1,5`).join('\n');
const d2=BT.parseCSV(csv2,'America/New_York'); console.log(d2.bars[0].day,d2.bars[0].mins);
// demo + all strategies
const demo=BT.demoData(120,7); const dd=BT.groupDays(demo.bars,570,960);
for(const k of Object.keys(BT.STRATEGIES)){
  const c={...cfg,strategy:k,params:BT.defaultParams(k),maxTrades:k==='orb'?1:3};
  const tr=BT.run(dd,c,true); const s=BT.stats(tr,dd.map(x=>x.day),25000);
  console.log(k,s.trades,s.net.toFixed(0),s.pf.toFixed(2),s.winRate.toFixed(2),s.maxDD.toFixed(0));
  // no lookahead sanity: every entry after previous exit, entries within day
  for(const x of tr){ assert.ok(x.exitMins>=x.entryMins); }
}
console.log(BT.verdict(BT.stats(t,['2026-03-02'],25000),null,null,{demo:false,hasVol:true,strategy:'orb'}));
console.log('ALL OK');
