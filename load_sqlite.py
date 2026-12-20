import json,sqlite3
from pathlib import Path
p=Path(__file__).parent
r=json.loads((p/'orders.json').read_text())
c=sqlite3.connect(':memory:')
keys=list(r[0]); types=['TEXT' if isinstance(v,str) else 'REAL' if isinstance(v,float) else 'INTEGER' for v in r[0].values()]
c.execute('CREATE TABLE orders ('+','.join(k+' '+t for k,t in zip(keys,types))+')')
c.executemany('INSERT INTO orders VALUES ('+','.join('?'*len(keys))+')',[tuple(x[k] for k in keys) for x in r])
for query in (p/'analysis.sql').read_text().split(';'):
 if query.strip():
  cur=c.execute(query)
  print([x[0] for x in cur.description])
  for row in cur: print(row)
