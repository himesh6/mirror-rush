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
console.log('V4 passed: 3 difficulty curves, 9 boards, personal bests, mirror timing and CSS default.');
