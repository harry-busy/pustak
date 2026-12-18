const assert=require('node:assert/strict');
const {calculate}=require('./calculator.js');
const close=(a,b,t=.011)=>assert.ok(Math.abs(a-b)<t,`${a} != ${b}`);
const a=calculate({});close(a.cogs,750);close(a.net,2542.372881);close(a.contribution,1091.572881);close(a.grossMargin,70.5);assert.equal(a.profitBreakEven,347);assert.equal(a.cashBreakEven,601);assert.equal(a.capacity,970);close(a.maxCogsGross,762.711864);close(a.grossFloor,2950);
const b=calculate({price:2500});close(b.contribution,679.644068);assert.equal(b.profitBreakEven,557);assert.equal(b.cashBreakEven,774);
const retail=calculate({leaf:699});close(retail.cogs,1341);close(retail.contribution,500.572881);close(retail.grossMargin,47.254);assert.ok(retail.profitBreakEven>a.profitBreakEven);
const more=calculate({price:3399,leaf:180,extras:28});close(more.cogs,850);assert.ok(more.grossMargin>=70&&more.contributionMargin>=40);
close(calculate({leaf:1200}).contribution,-.427119);assert.equal(calculate({leaf:1200}).profitBreakEven,null);
for(const cost of [500,750,850,1000,1341,1842]){
 const v=calculate({base:cost,leaf:0,extras:0});
 const at=calculate({base:cost,leaf:0,extras:0,price:v.requiredPrice});
 assert.ok(at.grossMargin>69.9999&&at.contributionMargin>39.9999);
 const below=calculate({base:cost,leaf:0,extras:0,price:v.requiredPrice-1});
 assert.ok(below.grossMargin<70||below.contributionMargin<40);
}
assert.equal(calculate({contributionTarget:99}).requiredPrice,null);
assert.equal(calculate({gifts:1000}).capacity,0);
for(const bad of [{price:0},{leaf:-1},{gifts:1001},{batch:1.5},{tax:Infinity},{price:NaN},{grossTarget:100}])assert.throws(()=>calculate(bad));
console.log('PASS: baseline reconciliation, both break-even definitions, retailleaf stress, flexibleprice floors, impossibletargets and invalidinputs.');
