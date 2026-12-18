export const defaults = {
  price:3000, tax:18, fee:2.36, sellthrough:100, seeds:3, pen:75,
  drops:[
    {name:'Drop 1',quantity:1000,other:675,cac:400,ops:230,fixed:350000,seedDispatch:180},
    {name:'Drop 2',quantity:3000,other:615,cac:500,ops:215,fixed:700000,seedDispatch:165},
    {name:'Drop 3',quantity:9000,other:560,cac:650,ops:200,fixed:1400000,seedDispatch:150}
  ]
};

// All quantities are accepted finished sets, one set per retained new customer.
// Costs include nonrecoverable input taxes. No recoverable credit is assumed.
export function calculate(d, p=defaults) {
  const vals=[p.price,p.tax,p.fee,p.sellthrough,p.seeds,p.pen,d.quantity,d.other,d.cac,d.ops,d.fixed,d.seedDispatch];
  if(vals.some(x=>typeof x!=='number'||!Number.isFinite(x)||x<0)||p.price<=0||d.quantity<1||p.sellthrough>100||p.seeds>100||p.fee>100||p.tax>100) return {error:'Enter valid nonnegative inputs; price and quantity must be positive, percentages at most 100.'};
  const quantity=Math.floor(d.quantity),seeds=Math.ceil(quantity*p.seeds/100),capacity=quantity-seeds;
  const sold=Math.floor(capacity*p.sellthrough/100+1e-9),cost=d.other+p.pen;
  const net=p.price/(1+p.tax/100),gateway=p.price*p.fee/100;
  const beforeInventory=net-gateway-d.ops-d.cac,contribution=beforeInventory-cost;
  const seedExpense=seeds*(cost+d.seedDispatch),fixedAndSeeds=d.fixed+seedExpense;
  const profit=sold*contribution-fixedAndSeeds;
  const inventoryPurchase=quantity*cost;
  const cash=sold*beforeInventory-inventoryPurchase-d.fixed-seeds*d.seedDispatch;
  const stock=(capacity-sold)*cost;
  const profitBE=contribution>0?Math.ceil(fixedAndSeeds/contribution):null;
  const cashBE=beforeInventory>0?Math.ceil((inventoryPurchase+d.fixed+seeds*d.seedDispatch)/beforeInventory):null;
  const initialOrderFloat=Math.ceil(quantity*.2)*(gateway+d.ops+d.cac);
  const liquidity=quantity*50;
  const envelope=inventoryPurchase+d.fixed+seeds*d.seedDispatch+initialOrderFloat+liquidity;
  return {quantity,seeds,capacity,sold,cost,net,gateway,contribution,beforeInventory,seedExpense,fixedAndSeeds,profit,
    inventoryPurchase,cash,stock,profitBE,cashBE,envelope,initialOrderFloat,liquidity,
    receipts:sold*p.price,revenue:sold*net,grossMargin:(net-cost)/net,contributionMargin:contribution/net,
    cac40:net*.6-cost-d.ops-gateway,cogs70:net*.3,cogs75:net*.25};
}
