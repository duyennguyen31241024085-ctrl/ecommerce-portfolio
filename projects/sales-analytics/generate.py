import json, random, calendar
from pathlib import Path
r=random.Random(20261220)
rows=[]
products={'Skincare':['Cleanser','Serum','Sunscreen'],'Makeup':['Lip tint','Cushion','Mascara'],'Haircare':['Shampoo','Conditioner','Hair mask']}
for m in range(1,7):
 for i in range(120):
  channel=r.choices(['Marketplace','Social commerce','Website'],[.55,.3,.15])[0]
  cat=r.choice(list(products)); product=r.choice(products[cat])
  q=r.randint(1,3); price=r.choice([129000,189000,249000,329000])
  discount=r.choice([0,.05,.1,.15,.2]); gross=q*price; net=round(gross*(1-discount))
  status=r.choices(['Completed','Returned','Cancelled'],[.86,.09,.05] if channel=='Social commerce' else [.91,.05,.04])[0]
  rows.append({'order_id':f'DEMO-{m:02}{i+1:03}','date':f'2026-{m:02}-{r.randint(1,calendar.monthrange(2026,m)[1]):02}','channel':channel,'category':cat,'product':product,'qty':q,'unit_price':price,'discount_pct':discount,'status':status,'gross_vnd':gross,'net_vnd':net if status=='Completed' else 0,'cogs_vnd':round(gross*.46) if status=='Completed' else 0,'fee_vnd':round(net*.12) if status=='Completed' else 0,'fulfillment_vnd':22000 if status=='Completed' else (35000 if status=='Returned' else 0)})
Path(__file__).with_name('orders.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
