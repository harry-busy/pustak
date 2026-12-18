(function(root){
'use strict';
const defaults={price:3000,base:642,leaf:108,extras:0,tax:18,gateway:2.36,fulfilment:230,cac:400,fixed:350000,batch:1000,gifts:30,giftShipping:180,grossTarget:70,contributionTarget:40};
function calculate(input){
 const a={...defaults,...input};
 for(const [key,value] of Object.entries(a))if(!Number.isFinite(value)||value<0)throw Error('Enter a non-negative number for '+key+'.');
 if(a.price<=0||a.batch<=0||!Number.isInteger(a.batch)||!Number.isInteger(a.gifts)||a.gifts>a.batch)throw Error('Use a positive price/batch and whole-number gift count no greater than the batch.');
 if(a.tax>100||a.gateway>=100||a.grossTarget>=100||a.contributionTarget>=100)throw Error('Tax must be at most100%; fees and margin targets must be below100%.');
 const t=a.tax/100,f=a.gateway/100,g=a.grossTarget/100,m=a.contributionTarget/100;
 const cogs=a.base+a.leaf+a.extras,net=a.price/(1+t),taxAmount=a.price-net,fee=a.price*f;
 const gross=net-cogs,contribution=gross-fee-a.fulfilment-a.cac;
 const capacity=a.batch-a.gifts,giftExpense=a.gifts*(cogs+a.giftShipping),fixedIncludingGifts=a.fixed+giftExpense;
 const cashPerPaid=net-fee-a.fulfilment-a.cac,initialStockFixed=a.batch*cogs+a.fixed+a.gifts*a.giftShipping;
 const grossFloor=cogs*(1+t)/(1-g),denominator=(1-m)/(1+t)-f;
 const contributionFloor=denominator>0?(cogs+a.fulfilment+a.cac)/denominator:null;
 return {...a,cogs,net,taxAmount,fee,gross,grossMargin:gross/net*100,contribution,contributionMargin:contribution/net*100,capacity,giftExpense,fixedIncludingGifts,
  profitBreakEven:contribution>0?Math.ceil(fixedIncludingGifts/contribution):null,
  cashBreakEven:cashPerPaid>0?Math.ceil(initialStockFixed/cashPerPaid):null,
  selloutSurplus:capacity*contribution-fixedIncludingGifts,
  initialStockFixed,grossFloor,contributionFloor,requiredPrice:contributionFloor===null?null:Math.max(grossFloor,contributionFloor),
  maxCogsGross:net*(1-g),maxCogsContribution:net*(1-m)-fee-a.fulfilment-a.cac,
  maxCac:net*(1-m)-cogs-fee-a.fulfilment,
  definitions:'Scenario only. Contribution precedes fixedcosts; surplus precedes incometax/interest/depreciation/unmodelled costs. Outputtax is sensitivity, not classification.'};
}
root.PustakModel={defaults,calculate};
if(typeof module!=='undefined'&&module.exports)module.exports={defaults,calculate};
})(typeof window!=='undefined'?window:globalThis);
