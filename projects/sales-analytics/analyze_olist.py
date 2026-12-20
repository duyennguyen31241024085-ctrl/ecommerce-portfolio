"""Aggregate real Olist data (Kaggle). Python 3 standard library.
Usage: python analyze_olist.py /path/to/kaggle-csvs [output_directory]
Supports .csv or .csv.gz; publishes only aggregates, not customer/order identifiers.
"""
import csv, gzip, json, sys, hashlib
from collections import defaultdict, Counter
from datetime import date
from decimal import Decimal
from pathlib import Path

ROOT=Path(sys.argv[1]); OUT=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent
OUT.mkdir(parents=True,exist_ok=True)
def read(name):
    p=ROOT/(name+'.csv')
    if not p.exists(): p=ROOT/(name+'.csv.gz')
    f=gzip.open(p,'rt',encoding='utf-8-sig',newline='') if p.suffix=='.gz' else p.open(encoding='utf-8-sig',newline='')
    with f: return list(csv.DictReader(f))
def cents(s): return int(Decimal(s)*100)
orders=read('olist_orders_dataset')
customers=read('olist_customers_dataset')
items=read('olist_order_items_dataset')
cust={r['customer_id']:(r['customer_unique_id'],r['customer_state']) for r in customers}
assert len(cust)==len(customers) and len({r['order_id'] for r in orders})==len(orders)
order_items=defaultdict(lambda:[0,0,0])
for r in items:
    a=order_items[r['order_id']];a[0]+=cents(r['price']);a[1]+=cents(r['freight_value']);a[2]+=1
groups=defaultdict(lambda:dict(orders=0,delivered=0,priced_orders=0,gmv_cents=0,freight_cents=0,cancelled=0,delivery_eligible=0,late=0,delivery_days=0,delivery_day_count=0))
people=defaultdict(lambda:dict(frequency=0,monetary_cents=0,last=''))
period_orders=0
reference=date(2018,9,1)
for r in orders:
    dt=r['order_purchase_timestamp'][:10]
    if not '2017-01-01'<=dt<'2018-09-01': continue
    period_orders+=1
    unique,state=cust.get(r['customer_id'],('','Unknown'))
    g=groups[(dt[:7],state)];g['orders']+=1
    status=r['order_status']
    if status=='canceled':g['cancelled']+=1
    if status!='delivered':continue
    g['delivered']+=1
    price,freight,n=order_items[r['order_id']]
    if n:
        g['priced_orders']+=1;g['gmv_cents']+=price;g['freight_cents']+=freight
    actual=r['order_delivered_customer_date'][:10];estimated=r['order_estimated_delivery_date'][:10]
    if actual and actual>=dt:
        g['delivery_days']+=(date.fromisoformat(actual)-date.fromisoformat(dt)).days;g['delivery_day_count']+=1
        if estimated:
            g['delivery_eligible']+=1;g['late']+=actual>estimated
    if unique and n:
        p=people[unique];p['frequency']+=1;p['monetary_cents']+=price;p['last']=max(dt,p['last'])
rows=[dict(month=m,state=s,**g) for (m,s),g in sorted(groups.items())]
totals={k:sum(r[k] for r in rows) for k in rows[0] if k not in ('month','state')}
assert totals['orders']==period_orders
segments=defaultdict(lambda:dict(customers=0,orders=0,gmv_cents=0,recency_days=0))
for p in people.values():
    recency=(reference-date.fromisoformat(p['last'])).days
    label=('repeat_' if p['frequency']>=2 else 'single_')+('recent' if recency<=90 else 'older')
    s=segments[label];s['customers']+=1;s['orders']+=p['frequency'];s['gmv_cents']+=p['monetary_cents'];s['recency_days']+=recency
assert sum(x['customers'] for x in segments.values())==len(people)
meta=dict(source='Brazilian E-Commerce Public Dataset by Olist',source_url='https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce',mirror='https://github.com/infobarbosa/dataset-olist',license='CC BY-NC-SA 4.0',period_start='2017-01-01',period_end='2018-08-31',raw_row_counts={'orders':len(orders),'customers':len(customers),'items':len(items)})
fields=list(rows[0]); (OUT/'monthly_state.json').write_text(json.dumps(dict(meta=meta,totals=totals,fields=fields,rows=[[r[k] for k in fields] for r in rows]),separators=(',',':')),encoding='utf-8')
crm=dict(meta=meta,reference_date=str(reference),recent_days=90,total_customers=len(people),segments=[dict(segment=k,**v) for k,v in sorted(segments.items())])
(OUT/'segments.json').write_text(json.dumps(crm,indent=2),encoding='utf-8')
for filename, data in [('monthly_state.csv',rows),('segments.csv',crm['segments'])]:
    with (OUT/filename).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
print(json.dumps(dict(meta=meta,totals=totals,crm=crm),indent=2))
