const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const src=fs.readFileSync('dist/index.html','utf8').split('<script>')[1].split('// Browser interface')[0];
const {nextBag,record,player,rivalPlan,metrics}=vm.runInNewContext(src+';({nextBag,record,player,rivalPlan,metrics})');
for(let game=0;game<100;game++){
 const a=player('ACE','ASDF'),b=player('ECO','JKL;');
 for(let block=0;block<8;block++){
  let bag=nextBag(block>0);
  assert.equal(bag.length,block?12:8);
  for(let i=0;i<4;i++){assert.equal(bag.filter(t=>t===i).length,2);assert.equal(bag.filter(t=>t===i+4).length,block?1:0)}
  for(const tile of bag){
   let m=tile>=4,expected=m?7-tile:tile;a.locked=b.locked=false;
   const bot=rivalPlan(a,m);assert(bot.lag>=215&&bot.lag<=1300);
   record(a,expected,expected,m?520:310,m,0);
   let prev=a.score;record(a,expected,expected,400,m,0);assert.equal(a.score,prev);
   record(b,bot.mistake?-1:expected,expected,bot.lag,m,0)
  }
 }
 assert.equal(metrics(a).accuracy,100);assert.equal(metrics(a).mirror,520);assert.equal(metrics(a).direct,310);
 assert.equal(a.hits,92);assert.equal(b.hits+b.miss,92);assert(a.score>0);
 a.locked=false;record(a,0,0,42,false,0);assert.equal(a.chain,0);assert.equal(a.miss,1);
}
console.log('Passed 100 simulated matches, 9200 paired cues, response lock, timing, accuracy and streak checks.')
const html=fs.readFileSync('dist/index.html','utf8');
new vm.Script(html.split('<script>')[1].split('</script>')[0]);
assert.match(html,/--signal:var\(--ice\)/);
const {levels,pace,compareTimes}=vm.runInNewContext(src+';({levels,pace,compareTimes})');
for(const [level,cfg] of Object.entries(levels)){
 let time=cfg.open;
 for(let i=0;i<200;i++)time=pace(level,time,true);
 assert.equal(time,cfg.min);
 for(let i=0;i<200;i++)time=pace(level,time,false);
 assert.equal(time,cfg.max)
}
let q=player('ACE','ASJK');
q.direct=[250,300,360];q.mirror=[300,400];
assert.match(compareTimes(q),/3 times/);
q.mirror.push(500);assert.equal(compareTimes(q),'Mirror 100 ms slower');
q.mirror=[130,150,160];assert.equal(compareTimes(q),'Mirror 150 ms faster');
q.mirror=[100,300,600];assert.equal(compareTimes(q),'Equal median times');
const storage=new Map(),sandbox={localStorage:{getItem:k=>storage.get(k),setItem:(k,v)=>storage.set(k,v)}};
const storageCode=html.slice(html.indexOf('const key=()=>'),html.indexOf('function setLevel('));
const best=vm.runInNewContext("let mode,level,day='today';"+storageCode+";(m,l,s)=>{mode=m;level=l;return [key(),personal({name:'ACE',score:s})]}",sandbox);
assert.equal(best('solo','rookie',500)[1],'New best  500');
assert.equal(best('solo','elite',800)[1],'New best  800');
assert.equal(best('duel','rookie',250)[1],'New best  250');
assert.equal(best('solo','rookie',100)[1],'Best  500');
assert.equal(new Set(['solo','duel','bot'].flatMap(m=>Object.keys(levels).map(l=>best(m,l,0)[0]))).size,9);
console.log('V5 passed: 3 difficulty curves, 9 boards, personal bests, mirror timing and CSS default.');

// Run the production frame handler with a controlled clock and no renderer.
function atBuzzer(lag,windowMs=900){
 const frameCode=html.slice(html.indexOf('function advance(now)'),html.indexOf('function finish()'));
 const events=[];
 const context={state:'play',mode:'bot',startTime:0,shown:59500,deadline:59500+windowMs,
   after:0,expected:2,bot:{lag,mistake:false},players:[{}, {locked:false}],
   answer:(n,i,t)=>events.push([n,i,t]),finish:()=>events.push('finish')};
 vm.runInNewContext(frameCode+';advance(60010)',context);
 return events;
}
assert.deepEqual(atBuzzer(499),[[1,2,59999],'finish']);
assert.deepEqual(atBuzzer(500),['finish']);
assert.deepEqual(atBuzzer(501),['finish']);
assert.deepEqual(atBuzzer(499,499),['finish']);
console.log('V6 passed: last valid response, buzzer, late response and cue expiry.');

// Debug the exact cue where a streak bonus changes who leads.
const pickMoment=vm.runInNewContext(html.slice(html.indexOf('function highlight('),html.indexOf('function showReview('))+';highlight');
const rivals=[player('ACE','ASDF'),player('NOVA','JKL;')],history=[];
for(let cueNumber=1;cueNumber<=18;cueNumber++){
 rivals.forEach((p,n)=>{
  p.locked=false;
  const miss=cueNumber===(n?6:10);
  record(p,miss?1:0,0,n?280:320,false,cueNumber*1200);
 });
 const scores=rivals.map(p=>p.score);
 const margin=scores[0]-scores[1];
 history.push({scores,margin});
}
const [idx,reason]=pickMoment(history);
assert.equal(idx+1,13);
assert.equal(reason,'Last lead change');
assert.equal(history[11].margin,6);
assert.equal(history[12].margin,-23);
assert.equal(pickMoment([{scores:[10,10]},{scores:[50,10]}])[1],'Biggest swing');
assert.equal(pickMoment([{scores:[10]},{scores:[50]}])[0],1);
console.log('V7 replay passed. Cue 13 changed ACE +6 to NOVA +23.');
