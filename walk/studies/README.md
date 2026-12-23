# AI product case studies

Five product decisions about AI, each worked through with public data, code and a full set of product documents.

*Independent case study on public data. Not work for any employer, and not a launched product.*

| Study | The question | What the data said |
|---|---|---|
| [ShopMind](01-shopmind-agent-autonomy/) | How much should a shopping agent do alone? | A chat "yes" came before 90% of one agent's wrong changes. Acting only when a second run agrees cut wrong changes by 63% to 75% |
| [EvalPilot](02-evalpilot-release-gate/) | Is this AI assistant ready to release? | A 20-question test passes a bad release 51% of the time |
| [ModelRouter](03-modelrouter-ai-finops/) | When is the expensive model worth it? | Once a wrong answer costs more than about 1.7 cents |
| [TrustLayer](04-trustlayer-agent-security/) | How do you protect an agent and keep it useful? | Limiting tools cut successful attacks from 48% to 7% with normal work unharmed |
| [RetailOps](05-retailops-reorder/) | A better forecast, or a better to-do list? | A weekly list of 5% of items reaches 58% of lost units |

Each folder has the case study (`README.md`), product requirements (`PRD.md`), decisions (`DECISIONS.md`), the code (`analysis.py`) and every number it produced (`results.json`).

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
```

Each script runs in about a minute or less on a laptop.

## Data and credit

| Data | Made by | Licence |
|---|---|---|
| tau-bench | Sierra | MIT |
| RAGTruth | Particle Media | MIT |
| RouteLLM | LMSYS | Apache 2.0 |
| AgentDojo | ETH Zurich and co-authors | MIT |
| M5 sales history | Walmart and the M5 organisers | Competition terms; not included here |

No raw data is stored in this repository. The analysis code and first drafts were written with AI assistance.
