import json,glob,re
from pathlib import Path as P
rows={}; access={}; notes={}
for tag,a in json.load(open('rankings.json')).items():
 b=tag[0].isdigit()
 if b:
  t=P('r'+tag[0]+'-merged.md')
 assert len({r['url'] for r in a})>=8
 for i,r in enumerate(a,1):
  k=tag+('' if b else '.')+str(i)
  assert i==r['rank'] and sum(r[x] for x in ['relevance','reliability','detail'])==r['total']
  rows[k]=r
  if i<=5:
   access[k]='read'
   if b:
    x=next(l for l in t.read_text().splitlines() if l.startswith('- ['+k+']'))
    assert r['url'] in x
    access[k]='blocked' if ') blocked.' in x else 'read'
    notes[k]=x.split('. ',1)[1]
B=[k for k in rows if '.' not in k]
assert [len(B),len({rows[k]['url'].split('#')[0] for k in B}),sum(k in access for k in B),sum(access.get(k)=='read' for k in B)]==[96,95,60,53]
timing=json.load(open('timing.json'))
assert timing['end']-timing['start']==304
