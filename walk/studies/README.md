# AI product case studies

Five product decisions about AI. Each one is worked through with public data, code and a full set of product documents.

*Independent case studies on public data. Not work for any employer, and not launched products.*

| Study | The question | What I found |
|---|---|---|
| [ShopMind](01-shopmind-agent-autonomy/) | How much should a shopping agent do alone? | A customer's "yes" doesn't separate right changes from wrong ones. A second matching run cut wrong changes by 63% to 75%, but 1 in 10 of what was left was still wrong |
| [EvalPilot](02-evalpilot-release-gate/) | Is this AI assistant ready to release? | A 20-question test passes a bad release 51% of the time |
| [ModelRouter](03-modelrouter-ai-finops/) | When is the expensive model worth it? | Once a wrong answer costs more than about 1.7 cents. Mixing two models saves about 10% at best |
| [TrustLayer](04-trustlayer-agent-security/) | How do you protect an agent and keep it useful? | Limiting tools cut successful attacks from 48% to 7%, and normal work stayed about the same |
| [RetailOps](05-retailops-reorder/) | A better forecast, or a better to-do list? | The list, if stores can get stock the next day. It cut lost sales by 49% in a simulation |

Each folder has the case study (`README.md`), product requirements (`PRD.md`), decisions (`DECISIONS.md`), the code (`analysis.py`) and every number it produced (`results.json`).

Two more files help if you want to check things quickly. [FACTS.md](FACTS.md) lists the main numbers with where each one comes from. [ALL-IN-ONE.md](ALL-IN-ONE.md) has everything on a single page.

## Run it yourself

```bash
pip install -r requirements.txt
mkdir data && cd data
git clone --depth 1 https://github.com/sierra-research/tau-bench
git clone --depth 1 https://github.com/ParticleMedia/RAGTruth
git clone --depth 1 https://github.com/lm-sys/RouteLLM
git clone --depth 1 https://github.com/ethz-spylab/agentdojo
cd ..
python 01-shopmind-agent-autonomy/analysis.py data/tau-bench
python 02-evalpilot-release-gate/analysis.py data/RAGTruth
python 03-modelrouter-ai-finops/analysis.py data/RouteLLM
python 04-trustlayer-agent-security/analysis.py data/agentdojo
python 05-retailops-reorder/analysis.py data/m5   # download M5 from Kaggle first
python make_facts.py                              # checks the main numbers against the text
```

Each script takes a minute or two on a laptop.

## Data and credit

| Data | Made by | Licence |
|---|---|---|
| tau-bench | Sierra | MIT |
| RAGTruth | Particle Media | MIT |
| RouteLLM | LMSYS | Apache 2.0 |
| AgentDojo | ETH Zurich and co-authors | MIT |
| M5 sales history | Walmart and the M5 organisers | Competition terms, so it isn't included here |

There is no raw data in this repository. The analysis code and first drafts were written with AI assistance.
