import json,sys,re,collections
from pathlib import Path
import numpy as np
D=Path('data'); R=Path('studies'); out={}
# ShopMind: 115 requests x 8 tries, Claude 3.5 Sonnet
by=collections.defaultdict(list)
for r in json.load(open(D/'tau-bench/historical_trajectories/sonnet-35-new-retail.json')): by[r['task_id']].append((r['trial'],int(r['reward']==1)))
rows=[[v for _,v in sorted(x)] for x in by.values()]; rows.sort(key=lambda r:-sum(r))
out['shop']=[sum(r) for r in rows]; assert len(rows)==115 and sum(out['shop'])==637
# EvalPilot: GPT-4 answers and bad answers by task
g=json.load(open(R/'02-evalpilot-release-gate/results.json'))['grid']['gpt-4-0613']; out['evalp']=[[g[t]['n'],g[t]['k']] for t in('QA','Summary','Data2txt')]
m=json.load(open(R/'03-modelrouter-ai-finops/results.json'))['gsm8k']; n=m['questions']; out['route']=[round(n*m[k]) for k in('both_right','only_cheap_right','only_strong_right','both_wrong')]; assert sum(out['route'])==n
s=json.load(open(R/'04-trustlayer-agent-security/results.json'))['systems']; out['trust']=[[s[k]['attack_success']['k'],s[k]['attack_success']['n']] for k in('gpt-4o-2024-05-13','gpt-4o-2024-05-13-tool_filter')]
# RetailOps: lost units per item, from the same code as the study
src=(R/'05-retailops-reorder/analysis.py').read_text().replace('json.dump(res, open(OUT/"results.json", "w"), indent=1); print(json.dumps(res, indent=1))','').replace('__file__','"'+str(R/'05-retailops-reorder/analysis.py')+'"')
sys.argv=['x',str(D/'m5')]; ns={}; exec(compile(src,'a','exec'),ns)
lo=ns['lo']; ref=json.load(open(R/'05-retailops-reorder/results.json')); print(ns['res']['weekly_queue_5pct'],ref['weekly_queue_5pct'])
print('lost',lo.sum(),(lo>0).sum(),np.percentile(lo,[50,80,90,95,99,100])); out['retail']=[int(round(x)) for x in lo]
json.dump(out,open('src/data.json','w'),separators=(',',':')); print({k:(v if k!='retail' else len(v)) for k,v in out.items()})
