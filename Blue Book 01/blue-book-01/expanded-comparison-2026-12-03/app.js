(()=>{'use strict';
const panels=[...document.querySelectorAll('.panel')],nav=[...document.querySelectorAll('nav a')];
function show(id,push=false){const target=panels.find(x=>x.id===id);if(!target)return;panels.forEach(p=>p.hidden=p!==target);nav.forEach(a=>a.dataset.panel===id?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));if(push)history.pushState(null,'','#'+id);}
document.addEventListener('click',e=>{const a=e.target.closest('[data-panel]');if(a){e.preventDefault();show(a.dataset.panel,true);document.getElementById(a.dataset.panel).scrollIntoView({block:'start',behavior:'smooth'});}});
window.addEventListener('popstate',()=>show(location.hash.slice(1)||'overview'));
show(location.hash.slice(1)||'overview');
const offerRows=[...document.querySelectorAll('#master tr.offer')],query=document.getElementById('offer-search'),category=document.getElementById('category');
function filter(){const q=query.value.trim().toLocaleLowerCase(),c=category.value;let visible=0;for(const row of offerRows){row.hidden=!(row.textContent.toLocaleLowerCase().includes(q)&&(c==='All categories'||row.dataset.category===c));if(!row.hidden)visible++;}document.getElementById('offer-count').textContent=visible+' of '+offerRows.length+' offers';}
query.addEventListener('input',filter);category.addEventListener('change',filter);
document.getElementById('columns').addEventListener('change',e=>{document.body.classList.remove('view-box','view-finance','view-all');document.body.classList.add('view-'+e.target.value);});
document.getElementById('reset-filters').addEventListener('click',()=>{query.value='';category.value='All categories';document.getElementById('columns').value='box';document.body.classList.remove('view-finance','view-all');document.body.classList.add('view-box');filter();});filter();
const money=x=>x===null?'No finite result':'₹'+x.toLocaleString('en-IN',{minimumFractionDigits:2,maximumFractionDigits:2});
const percent=x=>x.toFixed(1)+'%';
const inputs=[...document.querySelectorAll('.model-input')];
let latest=null;
function setValue(key,text){document.querySelectorAll('[data-model="'+key+'"]').forEach(el=>el.textContent=text);}
function renderModel(){
 const error=document.getElementById('model-error');
 try{
  const a=Object.fromEntries(inputs.map(el=>[el.dataset.key,Number.parseFloat(el.value)]));
  const r=PustakModel.calculate(a);latest=r;error.hidden=true;
  for(const key of ['price','net','cogs','contribution','requiredPrice','selloutSurplus','maxCogsGross','maxCac'])setValue(key,money(r[key]));
  for(const key of ['grossMargin','contributionMargin'])setValue(key,percent(r[key]));
  for(const key of ['profitBreakEven','cashBreakEven','capacity'])setValue(key,r[key]===null?'Not achievable':r[key].toLocaleString('en-IN'));
  document.querySelectorAll('[data-model="contribution"],[data-model="selloutSurplus"]').forEach(el=>{const k=el.dataset.model;el.className=r[k]>=0?'model-good':'model-bad';});
  const beyond=(r.profitBreakEven===null||r.profitBreakEven>r.capacity||r.cashBreakEven===null||r.cashBreakEven>r.capacity);
  const hurdles=r.grossMargin>=r.grossTarget&&r.contributionMargin>=r.contributionTarget;
  document.getElementById('model-note').textContent=(hurdles?'Both proposed margin hurdles are met mathematically. ':'At least one proposed margin hurdle is missed. ')+(beyond?'Break-even or cash recovery cannot be reached within this batch’s paid capacity. ':'Both break-even counts fit inside the batch’s paid capacity. ')+'This is a scenario, not paid demand or a supplier quote. Gross profit '+money(r.gross)+'; gateway '+money(r.fee)+'; output-tax sensitivity '+money(r.taxAmount)+'.';
  const segments=[['Kit COGS',r.cogs,'#2547ce'],['Gateway',r.fee,'#8f9bbb'],['Fulfilment',r.fulfilment,'#7281ad'],['Acquisition',r.cac,'#a7b4d5'],['Contribution',Math.max(0,r.contribution),'#2b8763']];
  const total=Math.max(r.net,segments.reduce((s,x)=>s+x[1],0));
  const bar=document.getElementById('cost-bar'),legend=document.getElementById('cost-legend');bar.replaceChildren();legend.replaceChildren();
  for(const [name,value,color] of segments){const part=document.createElement('span');part.style.width=(value/total*100)+'%';part.style.background=color;part.title=name+': '+money(value);bar.appendChild(part);const item=document.createElement('span'),swatch=document.createElement('i');swatch.style.background=color;item.append(swatch,document.createTextNode(name+' '+money(value)+' '));legend.appendChild(item);}
  if(r.contribution<0)legend.appendChild(document.createTextNode('Costs exceed net revenue by '+money(-r.contribution)+'.'));
  const grid=document.getElementById('price-grid');grid.replaceChildren();const wrap=document.createElement('div');wrap.className='table-wrap';wrap.tabIndex=0;const table=document.createElement('table'),head=table.createTHead().insertRow();
  for(const name of ['Checkout price','Product gross margin','Contribution','Contribution margin','Profit break-even','Cash recovery']){const th=document.createElement('th');th.textContent=name;head.appendChild(th);}
  const body=table.createTBody();const prices=[2499,2799,2999,3199,3399,3499,3999];if(!prices.includes(a.price))prices.push(a.price);prices.sort((x,y)=>x-y);
  for(const price of prices){const v=PustakModel.calculate({...a,price}),row=body.insertRow();for(const text of [money(price),percent(v.grossMargin),money(v.contribution),percent(v.contributionMargin),v.profitBreakEven===null?'Not achievable':v.profitBreakEven+(v.profitBreakEven>v.capacity?' — above capacity':''),v.cashBreakEven===null?'Not achievable':v.cashBreakEven+(v.cashBreakEven>v.capacity?' — above capacity':'')])row.insertCell().textContent=text;}
  wrap.appendChild(table);grid.appendChild(wrap);
 }catch(e){error.hidden=false;error.textContent=e.message;latest=null;for(const el of document.querySelectorAll('[data-model]'))el.textContent='Invalid inputs';document.getElementById('model-note').textContent='Correct the highlighted input values before using any result.';document.getElementById('price-grid').replaceChildren();document.getElementById('cost-bar').replaceChildren();document.getElementById('cost-legend').replaceChildren();}
}
inputs.forEach(el=>el.addEventListener('input',renderModel));
const scenarios={earlier:{},refined:{price:3399,leaf:180,extras:28},retail:{leaf:699}};
document.querySelectorAll('[data-scenario]').forEach(button=>button.addEventListener('click',()=>{const values={...PustakModel.defaults,...scenarios[button.dataset.scenario]};inputs.forEach(el=>el.value=values[el.dataset.key]);renderModel();}));
renderModel();
window.ReportUI={show,filter,renderModel,getModel:()=>latest};
})();
