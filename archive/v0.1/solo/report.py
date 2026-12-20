import json,csv,os,sys,math,html,collections
from pathlib import Path as P
from html import escape as esc
from itertools import product
def read(n):return json.loads(P(n).read_text())
def tbl(cols,rows):
 return '<div class="scroll"><table><thead><tr>'+''.join('<th>'+i+'</th>' for i in cols.split('|'))+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(i)+'</td>' for i in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def box(title,s):return '<details><summary>'+title+'</summary>'+s+'</details>'
def link(url,name):
 assert url.startswith('https://')
 return '<a href="'+esc(url)+'">'+esc(name)+'</a>'
names=['HALT','Parallel Greedy + HALT','Three stages','Dragonfly Guided Search','VADA v0.1']
history=read('historical.json')
def stats(g):
 assert len(g)==10
 v=list(map(sum,zip(*(r[1] for r in g))))
 return [*v,sum(v),sum(r[2] for r in g),sum(r[3] for r in g),sum(r[1][1]==3 for r in g),sum(v[1:]),round(sum(x/y for x,y in zip(v,[30,30,20,10,10]))*20,2),sum(r[1][0]>0 and r[1][1]>0 for r in g)]
assert [stats(x)[5] for x in history]==[41,74,55,57]
css="""*{box-sizing:border-box}body{margin:0;font:16px/1.62 system-ui,sans-serif;color:#193346;background:#f8f7f1}header{background:#102f42;color:white}main,.wrap{max-width:1090px;margin:auto;padding:0 5%}.wrap{padding-block:48px}h1,h2,h3{letter-spacing:-.04em;line-height:1.14}h1{font-size:clamp(38px,6vw,69px);max-width:840px;margin:25px 0}h2{font-size:32px}h3{font-size:22px}header p,p{max-width:840px}header p{font-size:19px}small,.k{font:bold 13px/1.5 monospace;letter-spacing:1px;color:#00776e}header small{color:#78ebcc}a{color:#016760;text-underline-offset:3px}nav{display:flex;flex-wrap:wrap;gap:22px;padding:16px 0}section{border-top:1px solid #bccbc9;padding:24px 0}aside{background:#ffecd3;border-left:4px solid #e38323;padding:14px 20px;margin:18px 0}.scroll{overflow:auto;margin:18px 0}table{width:100%;border-collapse:collapse;background:white;text-align:left;font-size:14px}th,td{padding:11px;border-bottom:1px solid #ddd;vertical-align:top}th{background:#174154;color:#fff}td:first-child{font-weight:bold;min-width:115px}#compare>div:first-of-type tr:last-child{background:#cdf2e6}details,article{padding:16px 20px;border:1px solid #d6e0df;border-radius:10px;background:white;margin:12px 0;overflow-wrap:anywhere}summary{font-weight:bold;cursor:pointer}article h3{margin:6px 0}article p{margin:9px 0}.eq{color:#006f64;font-weight:bold}pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:14px}.bar{width:95px;background:#edf1ee;border-radius:5px}.bar b{display:block;background:#00897a;height:6px}footer{padding:24px 0}@media print{nav{display:none}article{break-inside:avoid}.scroll{overflow:visible}th,header{color:#000}td,th{font-size:10px;padding:5px}}"""
def panel(g,i):
 return box(names[i]+' · route scores',tbl('Route|S|O|P|D|F|M|X|Reason',[[r[0],*r[1],*r[2:]] for r in g]))
from check import rows,access,notes
from routes import routes,joint
def refs(ids):
 ll=[]
 for k in ids.split():
  assert access[k]=='read',k
  ll.append(link(rows[k]['url'],k+' · '+rows[k]['title'][:53]))
 return ' &nbsp; / &nbsp; '.join(ll)
routes.sort(key=lambda r:-sum(map(int,r[1])))
g=[]
cards=''
for i,(name,s,q,p,u,basis,obs,test,miss,links) in enumerate(routes,1):
 v=list(map(int,s)); assert all(x<=y for x,y in zip(v,[3,3,2,1,1]))
 g.append([name,v,1,int(name in joint),obs])
 assert q*p>=1e7
 cards+=f'<article><small>#{i:02d} &nbsp; / &nbsp; {sum(v)} of 10 &nbsp; · &nbsp; S O P D F &nbsp; {" ".join(s)}</small><h3>{name}</h3><p class="eq">{q:,} {u} × US${p:,.2f} = US${q*p:,.0f}</p><b>{basis.capitalize()}.</b> {obs}<p><b>Owner test.</b> {test}</p><p><b>Miss.</b> {miss}</p>'
 if name in joint:cards+='<p><b>Two changes.</b> '+joint[name]+'</p>'
 cards+='<p>'+refs(links)+'</p></article>'
allg=history+[g]
ss=list(map(stats,allg));print(ss)
print([x[0] for x in g])
d=ss[4]; score=d[5]
doc=f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>The $10M solo company | Five hunts</title><style>{css}</style><body>
<header><div class="wrap"><small>DRAGONFLY LAB &nbsp; / &nbsp; VADA 0.1 &nbsp; / &nbsp; HUNT 05</small><h1>Could one owner earn $10M in company revenue in 2027?</h1><p>Ten conditional routes. Five research methods. No verified historical example satisfying every condition in the same year.</p><small>20 DEC 2026 &nbsp; · &nbsp; EVIDENCE CUTOFF 19 DEC 2026</small></div></header><main>
<nav><a href="#compare">Five hunts</a><a href="#routes">Ten routes</a><a href="#loop">Agent history</a><a href="#audit">Audit</a></nav>
<section id="compare"><h2>What did the historical rubric measure?</h2>
<p>Parallel Greedy + HALT still leads with 74 points. VADA scored {score}, a change of {score-41:+} from HALT and {score-57:+} from Guided Search. These are evidence points out of 100 across ten routes. They measure support for the published answer, never the chance of earning $10M.</p>'''
doc+=tbl('Hunt|Evidence /100|Scale /30|Solo /30|Price /20|Demand /10|Delivery /10|Miss /10|Joint /10',[[names[i],str(a[5])+f'<div class="bar"><b style="width:{a[5]}%"></b></div>',*a[:5],*a[6:8]] for i,a in enumerate(ss)])
doc+=f'''<p><b>Exploration and scoring are separate questions.</b> Of the {74-score} points separating VADA from Parallel Greedy, {27-d[0]} come from scale, {12-d[1]} from solo precedent, {17-d[2]} from price and {8-d[3]} from demand. Both supply delivery tests. Removing scale gives VADA {d[9]}/70 versus 47/70 for Parallel Greedy and 33/70 for Guided Search.</p>
<p><b>Stress tests are separate.</b> Miss counts a worked downside below $10M. Joint counts a two-change numerical boundary with an observed or published anchor. The coordinator calculated the scenarios in the final synthesis. They measure how much of the answer can be tested, not how many forecasts came true.</p>'''
from routes import prior
pg=[[r[0],list(map(int,r[1])),1,int(r[0] in joint),r[6]] for r in prior]
assert stats(pg)[5]==49 and score==42
doc+='''<aside><b>The final list scored seven points lower under this historical rubric.</b> Applying the same coordinator analysis to B₂’s ten routes yields 49. A₃ removed a paid publication (9) and advertising (6) and added triple-net leases (6) and eBooks (2). The other eight routes contribute 34 either way. The two lists are scored after synthesis. Neither score is an automatic output from the agents.</aside>
<h3>What to investigate first</h3>
<p><b>With an existing professional audience</b>, I would keep the paid publication as a challenger. A paid readership example and a large publisher’s yield make the hurdle testable. <b>With an existing software product</b>, test actual paid renewals, gross-to-earned revenue and support demand. <b>With no existing distribution, rights or customer base</b>, this hunt found no substantiated path to $10M during 2027.</p>
<p><b>Optional experiment outside v0.1.</b> Preserve the incumbent shortlist. Let A propose replacements, then compare evidence and delivery burden on each pair. If a change loses evidence for lower workload, record the trade-off for the reviewer. One pilot cannot show that this rule will improve later hunts.</p>'''
for x in (prior[2],prior[8]):
 name,s,q,p,u,basis,obs,test,miss,ids=x
 doc+=box('Displaced · '+name+' · '+str(sum(map(int,s)))+'/10',f'<p>{obs}</p><p>{q:,} {u} × ${p} = ${q*p:,.0f}. {test} {miss} {joint[name]}</p>'+refs(ids))
doc+='''</section><section id="routes"><small>02 / ORIGINAL QUESTION</small><h2>Ten ways to reach US$10M</h2>
<p>Final host membership, ordered by evidence points. Ties have no significance. Global, one owner, no employees. AI, ordinary vendors and occasional contractors are allowed. A dedicated outsourced workforce fails. Existing assets are allowed. Undated prices were observed during the hunt and require rechecking for 2027. The prior-day cutoff for dated evidence cannot be certified for live tariffs. Each scenario stands alone.</p>
<p>All figures model company revenue earned from 1 January through 31 December 2027 in USD. Count delivered units after reversals and any agency split. Exclude funding, exits, investment gains, customer spending due to others, bookings and undelivered service. Check principal status and contract timing separately. These are illustrative volumes with some headroom, not predictions, audited financials or profit estimates.</p>
<p>Separate the operator test from the arithmetic. At ten hours a week for ten-minute exceptions, one owner can handle 3,120 cases per year. At 105,000 successful backorders, even 3% escalations would require 3,150 cases before counting unsuccessful orders. This is a proposed workload limit.</p>'''+cards
doc+='''<aside><b>What would change the recommendation?</b> Obtain 12 months of settlement and delivery records, a dated ownership record, payroll evidence and vendor scopes for the same operator. Model the existing base, monthly losses and replacement orders. A business starting from zero with steady linear growth would need an exit pace around twice the $833,333 monthly average.</aside></section>
<section id="loop"><small>03 / ACTUAL EXECUTION</small><h2>What the second agent changed</h2>
<p>Two fresh agents kept separate histories. They saw this run’s handoffs and had no instructions to consult earlier hunts. A coordinator initiated each turn. The first three passes establish the starting shortlist. B₂ performs the nested search and A₃ returns to the original one-pass task.</p>'''
doc+=tbl('Pass|Ranked|Opens|What changed',[
['A₁',9,5,'Separated AI projections, royalties and actual receipts.'],['B₁',8,5,'Added referral eligibility, teaching payouts and nonemployer definitions.'],['A₂',9,5,'Added automated domain sales, staffing caveats and subscription timing.'],['B₂ · 1:52',32,20,'Four groups. 17 usable. Classified rights, software, paid goods and audiences.'],['B₂ · 3:29',40,25,'Five groups. 24 usable. Split rights by settlement mechanism and checked price schedules.'],['B₂ · 5:04',24,15,'Three groups. 12 usable. Rechecked royalties, direct transactions and paid audiences.'],['A₃',9,5,'All five documents readable. Lease and digital publishing entered the ten.']])
doc+='''<p>B₂ used 304 seconds from start through its final merge. The clock applies only to B₂. The three rounds produced 96 ranked entries for 95 documents after stripping page fragments, 60 distinct attempts and 53 usable reads. Seven failed or lacked relevant content. No replacements. The five passes together used 131 ranked entries and 80 open attempts, excluding coordinator checks.</p>
<p>Listing scores use three 0–3 dimensions for relevance, reliability and practical detail. Ties favor relevance then unmet coverage. Only the first five of at least eight per group advance. Previews guide selection and earn no claim credit. Groups are frozen per round, deduplicated and reclassified before repeating until at least 300 seconds.</p>
<h3>HALT decision · conditional</h3><p>The final pass added material information. The shortlist changed. Neither case establishes a validated stopping rule. The planned single cycle ended. No public source verified the complete historical precedent. A solo founder can hire people, a zero-employee trust can have many owners, and $10M of business revenue plus investment gains is a different measure.</p>'''
doc+=tbl('Decision|Status|Reason',[
['Find ten routes','Answered','Ten distinct mechanisms identified.'],['Model required sales','Conditional','Every scenario computes. Several rates remain assumptions.'],['Verify paid demand','Partial','Four final routes receive paid-volume credit.'],['Verify solo scale','Open','Zero same-operator matches.'],['Define a test','Answered','All ten include a miss and next check. No operating trial ran.']])
doc+='''</section><section id="audit"><small>04 / SCOREBOOK</small><h2>How to audit the comparison</h2>
<p>We reproduced the archived four scores with the original script and frozen inputs. Only VADA ran anew. The coordinator used evidence found in this run and checked selected original pages, normalized prices and built the displayed stress cases. That includes the TPL oil and gas example within the host’s mineral route, an alternative to A₃’s coal calculation. The scoring applies to the published analysis, including that synthesis. No earlier points transferred to VADA.</p>
<p>Open-label, single reviewer, different search budgets and different portfolios. Earlier reports were re-scored together historically. The same rubric does not control for unequal work. A higher score may reflect selection of better documented markets. No statistical significance, calibrated probability or causal advantage follows.</p>
<p><b>S</b> 0–3 for comparable realized scale up to $10M annually. <b>O</b> 0–3 for operator evidence up to an exact joint match. <b>P</b> 0–2 for an applicable quote or actual yield. <b>D</b> 0–1 for paid unit or customer counts. <b>F</b> 0–1 for a credible owner workflow, constraint and test. S and O can refer to different businesses. Full definitions below.</p>'''
rules=P('rules.txt').read_text()
doc+=box('Archived scoring rules and comparison protocol','<pre>'+esc('\n'.join(x for x in rules.splitlines() if x[:2] in ['S ','O ','P ','D ','F '])+'\n\n'+P('protocol.txt').read_text())+'</pre>')
doc+=tbl('Hunt|Equal axis weights /100|Without scale /70|Routes with both S and O credit|Exact precedents',[[n,round(a[10],2),a[9],a[11],a[8]] for n,a in zip(names,ss)])
doc+='<p>Equalizing the five axes moves VADA to 49.33, still fourth. Removing scale leaves VADA at 27, last. Withholding the two solo points for the AI comparison would take VADA to 40. Treat the one-point lead over HALT as fragile. The first place result is more stable.</p>'
doc+=''.join(panel(g,i) for i,g in enumerate(allg))
doc+='<h3>Source register</h3><p>Open each list to inspect the ranking, status and links. Notes from the adaptive log describe the agents’ readings. Access status records the attempt at run time.</p>'
for f in ['A1','B1','A2']+sorted({k[:2] for k in rows if '.' not in k})+['A3']:
 keys=[k for k in rows if k.startswith(f)]
 assert len(keys)>=8
 doc+=box(f+' · '+str(len(keys))+' ranked',tbl('ID|Document|R / reliability / detail|Review',[[k,link(rows[k]['url'],rows[k]['title']),'/'.join(str(rows[k][v]) for v in ('relevance','reliability','detail')),access.get(k,'Outside five')+' '+esc(notes.get(k,''))] for k in keys]))
doc+='</section><footer>Dragonfly research notebook · December 2026</footer></main></body></html>'
P('VADA-Five-Hunts.html').write_text(doc)
with open('scores.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['Hunt','Route','Scale','Operator','Price','Demand','Fulfillment','Total','Miss','Joint','Rationale'])
 for label,group in zip(names+['B2 sensitivity only'],allg+[pg]):
  for name,v,m,x,note in group:w.writerow([label,name,*v,sum(v),m,x,note])
