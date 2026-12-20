from prompts import *
from html import escape as e
import csv,json,collections,os,glob
from pathlib import Path
records=list(csv.DictReader(open('Dragonfly-B2-scouting.csv',encoding='utf-8-sig')))
audit=json.load(open('audit.json'))
assert len(records)==125 and len(set(r['URL'] for r in records))==113
assert len(set(r['URL'] for r in records if r['Open attempted']=='1'))==72
assert sum(r['Agent access status']=='readable' for r in records)==74
def table(headers,rows):
 return '<div class="scroll"><table><thead><tr>'+''.join('<th>'+i+'</th>' for i in headers.split('|'))+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(i)+'</td>' for i in row)+'</tr>' for row in rows)+'</tbody></table></div>'
doc="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>VADA v0.1 · Dragonfly research notebook</title>
<style>
*{box-sizing:border-box}body{margin:0;color:#153735;background:#f6f6ee;font:17px/1.58 system-ui,sans-serif}header{background:#082f32;color:#ecfff8}main,.inner{max-width:1080px;margin:auto;padding:0 5%}.inner{padding-block:40px 48px}small,.tag,nav,b.label{font:bold 12px/1.6 ui-monospace,monospace;text-transform:uppercase;letter-spacing:1.5px;color:#157164}header small{color:#92edc4}h1,h2,h3{line-height:1.12;letter-spacing:-.04em}h1{font-size:clamp(60px,10vw,112px);margin:36px 0 6px}h1 span{color:#ffbc73;font-size:.46em}header p{font-size:21px;max-width:650px}h2{font-size:clamp(28px,4vw,40px);margin:9px 0 18px}h3{font-size:23px;margin:26px 0 8px}p{max-width:810px}a{color:#096759;text-underline-offset:3px}nav{display:flex;gap:20px;flex-wrap:wrap;padding:18px 0}nav a{text-decoration:none}section{border-top:1px solid #b6c9bf;padding:32px 0}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.grid div,aside{background:#e2eee5;padding:18px;border-radius:10px}aside{border-left:4px solid #d48634;background:#ffeed7;margin:20px 0}.grid strong{display:block;margin-bottom:5px;font-size:21px}li{margin-bottom:9px}.scroll{overflow:auto;margin:16px 0}table{border-collapse:collapse;width:100%;text-align:left;font-size:15px;background:#fff}td,th{padding:11px 13px;border-bottom:1px solid #dae2da;vertical-align:top;min-width:72px}th{background:#164947;color:white}tr:nth-child(even){background:#edf2ed}td:first-child{font-weight:650}details{background:white;margin:10px 0;border:1px solid #c6d8cf;padding:12px 16px;border-radius:7px;min-width:0}summary{cursor:pointer;font-weight:650}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:14px/1.6 monospace;color:#193b3b}button{background:#126253;color:white;border:0;padding:10px 15px;border-radius:6px;cursor:pointer;margin-top:12px}.ledger table{min-width:680px}.ledger td:nth-child(2){width:35%}.ledger td{overflow-wrap:anywhere}footer{padding:20px 0 48px;font-size:14px}.mark{float:right;width:27%;max-width:220px;margin-top:18px} @media(max-width:700px){.grid{grid-template-columns:1fr}.mark{width:22%}nav{gap:12px}td,th{padding:9px}.scroll{font-size:14px}h1{font-size:14vw}}@media print{nav,button{display:none}body{font-size:11pt}.scroll{overflow:visible}table,.ledger table{font-size:9pt;min-width:0}tr,summary,h2,h3{break-inside:avoid}header,th{color:black}details{break-inside:auto}section{padding:12px 0}}
</style><body><header><div class="inner">
<svg class="mark" viewBox="0 0 220 210" aria-hidden="true" fill="none" stroke="#8de4c1" stroke-width="2"><g transform="rotate(25 110 100)"><g id="wing"><path d="M106 85 Q20 8 9 46 Q2 73 106 85 L10 46 M106 91 Q13 83 18 116 Q26 142 106 91 L18 116"/></g><use href="#wing" transform="translate(220 0) scale(-1 1)"/><path d="M110 58V182" stroke-width="7" stroke-linecap="round"/><circle cx="110" cy="51" r="11" fill="#ffbc73"/><circle cx="110" cy="90" r="13" fill="#8de4c1"/></g></svg>
<small>Dragonfly lab &nbsp; / &nbsp; 20 December 2026</small><h1>VADA <span>v0.1</span></h1><b>Virus-Attacked Dragonfly Algorithm</b><p>When has a research agent learned enough to take the next action?</p><small>Design frozen · First case study · Experimental</small></div></header><main>
<nav><a href="#algorithm">Algorithm</a><a href="#trial">Album trial</a><a href="#stop">HALT</a><a href="#prompts">Prompts</a><a href="#evidence">Evidence</a></nav>
<section id="algorithm"><div class="tag">01 / Design contract</div><h2>Two agents take turns on one question</h2>
<p>The host identifies the next decision. The virus takes each current finding as a starting point for a separate search. The host then reads the expanded record and repeats its original focused search. The names describe software roles.</p>
<div class="grid"><div><strong>A · Host</strong>Read the handoff. Rank once against the whole objective. Investigate five documents and recommend the next action.</div><div><strong>B · Virus</strong>Group findings, investigate five documents per group, merge evidence and repeat for at least five minutes.</div><div><strong>Coordinator</strong>Retain both histories, compare changes in evidence and decisions, and route the next step.</div></div>
<h3>Shared search procedure</h3><ol>
<li><b>Freeze the question.</b> Record inputs, constraints, decisions and what evidence would make each decision possible. Preserve unresolved disagreements.</li>
<li><b>Discover and rank.</b> Use listing previews to rank at least eight distinct documents. Score relevance, reliability for the claim and actionable detail from 0 to 3 each. Sort by total out of 9, then relevance, then coverage of unmet decisions. The agent assigns the scores. Any remaining tie retains its recorded order.</li>
<li><b>Freeze before reading.</b> Save the ordered list, then investigate only ranks 1–5. Record blocked pages without replacing them. Keep URL, finding, decision, evidence status and limitations. Distinguish cited facts from proposed tests.</li>
<li><b>Preserve both outputs.</b> A later top five is a selection for this turn. Earlier evidence stays in the record even when its rank drops.</li></ol>
<h3>B’s nested loop</h3><pre>Start the elapsed timer once for this B turn.
Repeat
    Classify accumulated findings within the original scope.
    Freeze the list of groups for this round.
    For each group
        Discover → rank → freeze → scout five → log findings.
    Merge duplicates, map changes and retain contradictions.
    If elapsed ≥ 300 seconds, hand the record to A and exit.
    Otherwise, include the new findings in the next round.</pre>
<p>The five minutes are a minimum for B’s whole turn. Finishing a round can extend it. A has no timer. A hard budget for repeated cycles must be set per run. If it interrupts a round, record the unfinished work and return conditional findings. This pilot used one timed B turn.</p></section>
<section id="trial"><div class="tag">02 / Photo album experiment</div><h2>Two portraits, one shared album</h2>
<p>Given separate photographs of two partners, how could they make an album together? The agents researched the workflow. They received no photographs, generated no images and placed no orders.</p>
<aside><b>What changed?</b> A source ranked ninth for the whole album became the first choice for a focused search on evaluation. After B’s expansion, A’s next five selections all covered familiar material. The recommended experiment stayed the same.</aside>"""
doc+=table("Turn|Procedure|Ranked|Opened|Key result",[
['A₁','Simple','9','5','Identified compositing and generation. Proposed checking both faces.'],
['B₁','Simple after A₁','9','5','Added reference roles and a matched comparison.'],
['A₂','Simple after B₁','9','5','Added compatibility checks, a paired layout and a sample spread.'],
['B₂','Timed, grouped','125','75','Expanded evaluation, offline editing, privacy and print constraints. One blocked attempt.'],
['A₃','Simple after B₂','9','5','No new material finding or change to the recommended action.']])
doc+='''<p>A₁ → B₁ → A₂ were exploratory passes. B₂ → A₃ was the first asymmetric cycle. The coordinator triggered each turn manually. A₃ processed B’s 105 files and CSV, including all evidence notes. No independent blind reviewer judged convergence.</p>
<h3>B₂ · 05:10:20–05:15:37 UTC</h3>'''
doc+=table('Round|Groups|Listings|Ranked|Opened|Readable|Elapsed',[[i+1]+[c[k] for k in ['groups','pool','ranked','opened','readable']]+[['1:56','3:49','5:17'][i]] for i,c in enumerate(audit['counts'])]+[['Total','15','330','125','75','74','5:17']])
doc+='''<p>Those 125 entries represent <b>113 distinct URL strings</b>. The 75 open attempts represent <b>72 distinct URL strings</b>. Multiple pages can share a publisher, underlying evidence or regional edition. Readable means content was available. It says nothing about its truth.</p>
<p><b>Round 1</b> separated manual editing, generation, identity testing, digital assembly and print. <b>Round 2</b> split privacy into a sixth group. <b>Round 3</b> merged generation with evaluation and digital output with privacy, leaving four groups. The list changed in both directions.</p>
<h3>Three changes to the proposed workflow</h3><ul>
<li><a href="https://developers.openai.com/cookbook/examples/multimodal/image_evals">OpenAI’s image evaluation examples</a> moved from A₂ rank 9 to B₂ round 1, group F3, rank 1. Check each person’s likeness before scoring the appeal of a scene. That ordering is our proposal.</li>
<li><a href="https://blog.google/products-and-platforms/products/gemini/prompting-tips-nano-banana-pro/">Google’s model guide</a> acknowledges that features may vary across edits. Check both faces after each edit. A model-specific warning supplies no measured error rate for this couple.</li>
<li><a href="https://help.mixbook.com/hc/en-us/articles/61128774806937-How-many-pages-can-my-Mixbook-have">Mixbook’s 20-page minimum</a> affects print planning. One spread is useful for design review. <a href="https://support.microsoft.com/en-us/office/graphics-visuals/crop-a-picture-in-office">Office can retain cropped content</a>, so check the shared export as well as the editable original.</li></ul>
<h3>A₃ · Final top five</h3>'''
u=["https://blog.google/products-and-platforms/products/gemini/prompting-tips-nano-banana-pro/","https://helpx.adobe.com/photoshop/desktop/crop-resize-transform/transform-manipulate-reshape/combine-images-in-photoshop.html","https://support.microsoft.com/en-gb/powerpoint/create-and-share-a-photo-album?nochrome=true","https://helpx.adobe.com/si/photoshop/how-to/photography-effects.html","https://www.mixbook.com/inspiration/how-to-make-a-photo-book-6-steps-video-guide"]
doc+=table('Rank|Document|Score|Earlier coverage',[[i+1,'<a href="'+e(url)+'">'+title+'</a>','9/9',note] for i,(url,title,note) in enumerate(zip(u,['Google · Nano Banana Pro','Adobe · Combine images','Microsoft · PowerPoint albums','Adobe · Creative compositing','Mixbook · Six steps'],['B₂','B₂','B₂, US edition','A₂ and B₂, equivalent tutorial','A₂']))])
doc+='''<p>The 5/5 overlap uses document content across the accumulated record. Literal URL matching would miss regional editions. Six candidates tied at 9/9, including the high-fidelity Cookbook at rank 6. A creative album ideas page was new at rank 9 and stayed unread.</p></section>
<section id="stop"><div class="tag">03 / Decision review</div><h2>Enough to prototype. Two decisions remain open.</h2>'''
doc+=table('Decision|B₂ → A₃|What closes the gap?',[
['Identify options','Answered → answered','Original portrait layers, generated scene or paired layout.'],
['Start a prototype','Ready → ready','Use the same scene and crop for the comparison.'],
['Choose the best method','Open → open','Test the actual images and have both people assess the results.'],
['Can generated likeness be guaranteed?','Answered → answered','No supported guarantee. Review each output individually.'],
['Complete a satisfactory album','Open → open','Review the sequence and export together. Check a physical proof if printing.']])
doc+='''<h3>Proposed HALT rule for v0.1</h3><p>Compare the accumulated evidence before and after A’s return. Record newly supported or corrected findings, changed decision status and changes to the next action. Treat a finding as material if it changes feasibility, a required check, a decision or the recommended action.</p>
<ol><li>For each remaining gap, identify what could resolve it. Continue targeted research if a consequential question still needs external evidence. Keep material conflicts visible.</li><li>If there is no material gain, no newly resolved decision, no changed action and no remaining material research gap, stop scouting and hand off to testing, implementation or user review.</li><li>When the budget ends with open research gaps, return conditional findings and the exact gaps. A repeated shortlist alone cannot establish sufficiency.</li></ol>
<aside><b>Observed in A₃</b> · 0 material additions identified, 0 decisions newly resolved, 0 changes to the next action. Our judgment was to move to a prototype. The HALT rule is a design proposal derived from this case and has no calibrated error rate.</aside>
<p><b>Next test.</b> With permission, compare a masked composite with a generated version under the same framing. If the angles clash, use paired originals as the comparison. Ask both partners to review each face independently. Repeat the preferred method in a second scene and proof one spread.</p>
<p><b>Limits.</b> One task and one adaptive cycle. The agents shared history, which can anchor later choices. The timed turn changed both search breadth and time. Greater volume cannot isolate the effect of either change. This run establishes neither general superiority nor algorithmic novelty.</p></section>
<section id="prompts"><div class="tag">04 / Run archive</div><h2>Agent prompts · public edition</h2><p>These messages preserve the run’s wording, including handoffs and one count correction. Workspace locations are replaced with relative labels. For reuse, substitute a current workspace path and the actual previous findings. The coordinator’s historical prompts below are records, not actions executed by this page.</p>'''
for label,msg in [('A₁ · Original one-pass task',task),('B · Wait instruction',wait),('B₁ · Read A₁ and repeat',b1),('A₂ · Read B₁ and repeat',a2),('B₂ · Timed expansion with A₂ handoff',b2),('B₂ · Coordinator count correction',correction),('A₃ · Read all of B₂ and repeat',a3)]:
 doc+=f'<details class="prompt"><summary>{label}</summary><button onclick="copyText(this)">Copy prompt</button><pre>{e(msg)}</pre></details>'
doc+='''</section><section id="evidence" class="ledger"><div class="tag">05 / Audit trail</div><h2>All 125 ranked entries</h2><p>Each group contains the frozen ranking. Scores show relevance / reliability / actionable detail. A blank evidence slot outside the first five means the agent did not open that candidate. Notes are the agent’s interpretations. Links open the original web locations and may change.</p>'''
for g,items in __import__('itertools').groupby(records,lambda x:(x['Round'],x['Finding'])):
 rows=list(items)
 doc+=f'<details><summary>Round {g[0][1:]} · {g[1]} &nbsp; / &nbsp; {len(rows)} ranked · {sum(x["Agent access status"]=="readable" for x in rows)} readable</summary><p>{e(rows[0]["Finding scope"])}</p><small>Ranked {e(rows[0]["Ranking time UTC"])} · Open batch logged {e(rows[0]["Open batch logged UTC"])}</small>'
 doc+=table('Rank|Document|Score|Result and note',[[x['Rank'],'<a href="'+e(x['URL'])+'">'+e(x['Title'])+'</a>', '/'.join(x[key] for key in ['Relevance','Reliability','Detail'])+' = '+x['Total'],e((x['Agent access status'] or 'Outside top five')+' '+x['Agent evidence note'])] for x in rows])+'</details>'
doc+='''</section><footer>VADA v0.1 · Dragonfly · 20 Dec 2026 · Research design snapshot</footer></main>
<script>
async function copyText(b){let p=b.nextElementSibling;try{await navigator.clipboard.writeText(p.textContent);b.textContent='Copied'}catch{let r=document.createRange();r.selectNodeContents(p);let s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Selected — copy manually'}}
let closed=[];addEventListener('beforeprint',()=>{closed=[...document.querySelectorAll('details:not([open])')];closed.forEach(d=>d.open=true)});addEventListener('afterprint',()=>closed.forEach(d=>d.open=false))
</script></body></html>'''
Path('VADA-v0.1.html').write_text(doc)
