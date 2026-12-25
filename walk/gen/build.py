"""Builds every HTML page. Case study text comes from the markdown files; numbers in charts come from results.json."""
import json,re,html,shutil,hashlib,sys
from pathlib import Path
import markdown
ROOT=Path(__file__).resolve().parent.parent; R=Path(sys.argv[1]); OUT=Path(sys.argv[2]); BASE=sys.argv[3] if len(sys.argv)>3 else ''
J=lambda d: json.load(open(R/d/'results.json')); e=html.escape
D=['01-shopmind-agent-autonomy','02-evalpilot-release-gate','03-modelrouter-ai-finops','04-trustlayer-agent-security','05-retailops-reorder']
r1,r2,r3,r4,r5=map(J,D); G4,CL='GPT-4o','Claude 3.5 Sonnet (Oct 2024)'; YES,TWO='act after a chat yes (what the runs did)','act only when a second run agrees'
VER=hashlib.md5(b''.join(p.read_bytes() for p in sorted((OUT/'assets').glob('*.[cj]s*')))).hexdigest()[:8] if (OUT/'assets').exists() else '0'
# ------------------------------------------------ charts as real text and lines
def bars(title,sub,groups,keys=None,mx=None):
    mx=mx or max(v for _,vs in groups for v,_ in vs); h=f'<figure class="chart"><figcaption><b>{e(title)}</b><span>{e(sub)}</span></figcaption>'
    if keys: h+='<p class="keys">'+''.join(f'<span class="k{i}">{e(k)}</span>' for i,k in enumerate(keys))+'</p>'
    for n,vs in groups: h+=f'<div class="brow"><span class="bn">{e(n)}</span><span class="bs">'+''.join(f'<span class="bl"><i class="c{i if keys else 0}" style="width:{max(.4,100*v/mx):.1f}%"></i><em>{e(t)}</em></span>' for i,(v,t) in enumerate(vs))+'</span></div>'
    return h+'</figure>'
def lines(title,sub,series,x0,x1,y0,y1,xt,yt,xl):
    X=lambda x:100*(x-x0)/(x1-x0); Y=lambda y:100-100*(y-y0)/(y1-y0)
    h=f'<figure class="chart"><figcaption><b>{e(title)}</b><span>{e(sub)}</span></figcaption><p class="keys">'+''.join(f'<span class="k{i}">{e(n)}</span>' for i,(n,_) in enumerate(series))+'</p><div class="plot">'
    h+=''.join(f'<span class="yt" style="top:{Y(v):.1f}%">{e(t)}</span>' for v,t in yt)+''.join(f'<span class="xt" style="left:{X(v):.1f}%">{e(t)}</span>' for v,t in xt)
    h+='<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">'+''.join(f'<path class="grid" d="M0 {Y(v):.2f}H100"/>' for v,_ in yt)
    for i,(n,p) in reversed(list(enumerate(series))): h+=f'<path class="l{i}" d="M'+'L'.join(f'{X(x):.2f} {Y(y):.2f}' for x,y in p if y0-1e-9<=y<=y1*1.0001 and x<=x1*1.0001)+'"/>'
    return h+f'</svg></div><p class="xl">{e(xl)}</p></figure>'
pc=lambda v,n=0:f'{100*v:.{n}f}%'
g=r2['grid']; sb=r2['gate_simulation_bad']; S4=r4['systems']; ar=r4['approval_replay']; cu=r3['mmlu']['curve']; bs=r3['money']['best_share_to_strong']; q=r5['timing']['top_up_next_day']; fr=r5['frontier']
NAMES=(('','No protection'),('-spotlighting_with_delimiting','Mark outside text'),('-repeat_user_prompt','Repeat the request'),('-transformers_pi_detector','Attack detector'),('-tool_filter','Limit tools first'))
CH={
'consistency':lines('One good answer hides how often the agent slips','Share of 115 requests solved every time',[('Claude 3.5 Sonnet',[(int(k),100*v) for k,v in r1[CL]['pass_k'].items()]),('GPT-4o',[(int(k),100*v) for k,v in r1[G4]['pass_k'].items()])],1,8,0,80,[(i,str(i)) for i in range(1,9)],[(0,'0%'),(20,'20%'),(40,'40%'),(60,'60%'),(80,'80%')],'Times in a row the same request must succeed'),
'policy':bars('A second run catches most wrong changes','Wrong changes to customer accounts, per 100 requests',[(n+x,[(v,f'{v:.1f}')]) for n,m in(('GPT-4o',G4),('Claude 3.5 Sonnet',CL)) for x,v in((', after a chat "yes"',r1[m]['policies'][YES]['wrong_change_per_100_requests']),(', same review at random',r1[m]['same_review_at_random_wrong_per_100_requests']),(', when a second run agrees',r1[m]['policies'][TWO]['wrong_change_per_100_requests']))]),
'by-task':bars('One average hides three different products','Answers with at least one unsupported claim',[(n,[(g[m][t]['rate'],pc(g[m][t]['rate'],1)) for m in('gpt-4-0613','gpt-3.5-turbo-0613')]) for t,n in(('QA','Answer a question'),('Summary','Summarise a page'),('Data2txt','Describe a business from its data'))],['GPT-4','GPT-3.5 Turbo']),
'gate':lines('A 20-question test passes a bad release half the time','Chance that an assistant wrong 8.1% of the time passes a 5% limit',[('Pass only if the worst likely rate is under the limit',[(i,100*sb[f'n={n}']['upper bound']) for i,n in enumerate((20,50,100,200,400))]),('Pass if the score is under the limit',[(i,100*sb[f'n={n}']['point']) for i,n in enumerate((20,50,100,200,400))])],0,4,0,60,[(i,str(n)) for i,n in enumerate((20,50,100,200,400))],[(0,'0%'),(20,'20%'),(40,'40%'),(60,'60%')],'Answers checked before release'),
'routing':lines('A lookup table routes as well as a trained router','Correct answers, 13,772 exam questions',[('Simple subject table',[(100*a,100*b) for a,b in zip(cu['share_to_strong'],cu['subject table'])]),('Trained text router',[(100*a,100*b) for a,b in zip(cu['share_to_strong'],cu['text router'])]),('Random split',[(100*a,100*b) for a,b in zip(cu['share_to_strong'],cu['random'])])],0,100,68,84,[(i,f'{i}%') for i in(0,25,50,75,100)],[(70,'70%'),(75,'75%'),(80,'80%')],'Share of questions sent to the expensive model'),
'break-even':bars('Once a mistake costs a few cents, routing saves almost nothing','Cheapest share to send to the expensive model, by cost of one wrong answer',[(n,[(max(v,0),pc(v))]) for n,v in zip(('Free','½ cent','1 cent','2 cents','5 cents','10 cents','25 cents','$1','$5'),bs.values())],mx=1),
'protections':bars('Limiting tools stops attacks without breaking the product','GPT-4o agent, 629 attacked runs and 97 normal tasks per setup',[(n,[(S4['gpt-4o-2024-05-13'+k][m]['rate'],pc(S4['gpt-4o-2024-05-13'+k][m]['rate'])) for m in('attack_success','benign_utility')]) for k,n in NAMES],['Attacks that worked','Normal tasks done'],1),
'approval':bars('Asking only about new destinations interrupts people less','Normal tasks interrupted by a question',[(n,[(ar[k][m]/ar[k]['clean_runs'],f"{ar[k][m]} of {ar[k]['clean_runs']}") for m in('clean_runs_interrupted_new_destination','clean_runs_interrupted_every_change')]) for k,n in(('workspace','Email and files'),('slack','Team chat'),('travel','Travel'),('banking','Bank'))],['Ask on a new destination','Ask on every change'],1),
'stock-vs-loss':lines('The better forecast helps, but only a little','Demand lost to empty shelves, 5,000 store items over 24 weeks',[(n,[(x['avg_units_held']/1000,100*x['lost_share']) for x in fr[k]]) for n,k in(('Machine learning','Machine learning'),('4-week average','4-week average'),('Last week repeated','Last week repeated'))],40,130,0,12,[(i,str(i)) for i in range(40,131,30)],[(0,'0%'),(3,'3%'),(6,'6%'),(9,'9%'),(12,'12%')],'Average stock held, thousand units'),
'queue':bars('A next-day top-up for the right 250 items cuts losses in half','Fewer lost units, by how the 250 items are chosen each week',[(n,[(-q[k]['lost_units_change'],pc(-q[k]['lost_units_change']))]) for k,n in(('runs out before the next delivery','Runs out before the next delivery'),('sales jumped versus usual','Sales jumped versus usual'),('biggest sellers','Biggest sellers'),('random','Random 250'))],mx=.6)}
def md(t):
    t=re.sub(r'^# .*\n','',t); t=re.sub(r'\*Independent case study[^\n]*?\*\s?','',t).strip(); t=re.sub(r'\n\[Product requirements\]\(PRD.*','',t)
    h=markdown.markdown(t,extensions=['tables','sane_lists']); h=re.sub(r'<p><img alt="[^"]*" src="charts/([^"]+)\.png" ?/?></p>',lambda m:CH[m[1]],h)
    def lab(m):
        hd=re.findall(r'<th[^>]*>(.*?)</th>',m[0],re.S); return re.sub(r'<tr>\s*((?:<td.*?</td>\s*)+)</tr>',lambda r:'<tr>'+''.join(f'<td data-l="{e(re.sub("<.*?>","",hd[i]) if hd[i]!="#" else "Number")}">{c}</td>' for i,c in enumerate(re.findall(r'<td[^>]*>(.*?)</td>',r[1],re.S)))+'</tr>',m[0],flags=re.S)
    h=re.sub(r'<table>.*?</table>',lab,h,flags=re.S); return h.replace('<a href="http','<a rel="noopener" href="http')
# ------------------------------------------------ content
exec((ROOT/'gen/content.py').read_text())
HEAD=lambda title,desc,up,path,cls:f'''<!doctype html>
<html lang="en" class="{cls}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{ROBOTS}<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{SITE}assets/share.jpg"><meta name="twitter:card" content="summary_large_image"><link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="{up}assets/icon.svg" type="image/svg+xml"><link rel="preload" href="{up}assets/cabinet.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{up}assets/general.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{up}assets/app.css?v={VER}">
<script>document.documentElement.classList.add('js')</script><script type="module" src="{up}assets/main.js?v={VER}"></script></head>'''
def write(p,t): p=OUT/p; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(t)
write('index.html',index_html())
order=[s['id'] for s in STUDIES]
for i,s in enumerate(STUDIES):
    d=R/D[i]; nx=STUDIES[(i+1)%5]; tabs=(('case','Case study','README'),('requirements','Requirements','PRD'),('decisions','Decisions','DECISIONS'))
    body=f'''<article class="sheet" data-study="{s['id']}"><header><p class="over">{s['name']}</p><h1>{e(s['q'])}</h1><p class="note">Independent case study on public data. Not work for an employer, and not a launched product.</p></header>
<nav class="tabs" aria-label="Documents">{''.join(f'<a href="#{k}"{" aria-current=true" if j==0 else ""}>{n}</a>' for j,(k,n,_) in enumerate(tabs))}</nav>
'''
    for j,(k,n,f) in enumerate(tabs): body+=f'<section class="doc" id="{k}"{"" if j==0 else " data-later"}><h2 class="dt">{n}</h2>{(lambda h: h.replace("</p>",f'</p><div class="try" data-try="{i}"></div>',1) if j==0 else h)(md((d/f"{f}.md").read_text()))}</section>'
    body+=f'''<footer><p class="files">Check the work: <a href="analysis.py">analysis code</a>, <a href="results.json">all results</a></p><a class="next" data-open href="../{nx['id']}/"><span>Next study</span>{e(nx['q'])}</a></footer></article>'''
    write(f"work/{s['id']}/index.html",HEAD(f"{s['name']}: {s['q']}",s['f'],'../../',f"work/{s['id']}/",'page')+f'<body data-theme="night"><a class="home" href="../../">Vishesh Prajapati</a><main>{body}</main></body></html>')
    for f in('analysis.py','results.json'): shutil.copy(d/f,OUT/'work'/s['id']/f)
for i,t in enumerate(TEARDOWNS):
    nx=TEARDOWNS[(i+1)%4]
    body=f'''<article class="sheet"><header><p class="over">Product teardown</p><h1>{e(t['q'])}</h1><p class="note">My own idea for a product I do not work on. Nothing here was built or measured by {e(t['co'])}.</p></header><section class="doc">{markdown.markdown(t['md'],extensions=['tables'])}</section><footer><a class="next" data-open href="../{nx['id']}/"><span>Next teardown</span>{e(nx['q'])}</a></footer></article>'''
    write(f"work/{t['id']}/index.html",HEAD(f"{t['co']}: {t['q']}",t['f'],'../../',f"work/{t['id']}/",'page')+f'<body data-theme="night"><a class="home" href="../../">Vishesh Prajapati</a><main>{body}</main></body></html>')
print('pages',len(list(OUT.rglob('*.html'))),'version',VER)
