"""When is the expensive model worth it?
Data: RouteLLM evaluation files (LMSYS, Apache-2.0). Usage: python analysis.py <path-to-RouteLLM>"""
import csv, json, sys, collections, math
from pathlib import Path
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import StratifiedKFold
SRC = Path(sys.argv[1])/"routellm/evals"; OUT = Path(__file__).parent; csv.field_size_limit(10**9)
W, S = "mistralai/Mixtral-8x7B-Instruct-v0.1", "gpt-4-1106-preview"
def load(f, sub): return [(r["prompt"], r[W] == "True", r[S] == "True", sub, r) for r in csv.DictReader(open(f))]
M = [x for f in sorted((SRC/"mmlu/responses").glob("mmlu_*.csv")) for x in load(f, f.stem[5:])]; G = load(SRC/"gsm8k/gsm8k_responses.csv", "gsm8k")
# Data check: four-option questions, so guessing scores about 25%. A model far below that was scored wrongly, not wrong.
z = lambda k, n: (k/n - .25)/math.sqrt(.25*.75/n); cnt = collections.defaultdict(lambda: [0, 0, 0])
for d in M: c = cnt[d[3]]; c[0] += 1; c[1] += d[1]; c[2] += d[2]
broken = {u: {"n": n, "cheap": a/n, "strong": b/n} for u, (n, a, b) in cnt.items() if min(z(a, n), z(b, n)) < -4}
M_all, M = M, [d for d in M if d[3] not in broken]
def study(D, name, by_subject):
    txt = [d[0] for d in D]; w = np.array([d[1] for d in D], int); s = np.array([d[2] for d in D], int); sub = np.array([d[3] for d in D]); n = len(D)
    text = np.zeros(n); look = np.zeros(n)                                                   # score = expected gain from using the strong model, always out of fold
    for a, b in StratifiedKFold(5, shuffle=True, random_state=0).split(txt, w):
        mk = lambda: make_pipeline(TfidfVectorizer(ngram_range=(1, 2), min_df=3, sublinear_tf=True), LogisticRegression(C=1.0, max_iter=2000))
        cw = mk().fit([txt[i] for i in a], w[a]); cs = mk().fit([txt[i] for i in a], s[a]); T = [txt[i] for i in b]
        text[b] = cs.predict_proba(T)[:, 1] - cw.predict_proba(T)[:, 1]
        if by_subject:
            g = {u: ((s[a][sub[a] == u] - w[a][sub[a] == u]).sum())/((sub[a] == u).sum() + 10) for u in set(sub)}; look[b] = [g[u] for u in sub[b]]
    rng = np.random.default_rng(0); acc = lambda score, q: float(np.where(np.argsort(np.argsort(-(score + rng.random(n)*1e-9))) < round(q*n), s, w).mean())
    qs = [i/20 for i in range(21)]; A, B = float(w.mean()), float(s.mean())
    out = {"questions": n, "cheap_accuracy": A, "strong_accuracy": B, "both_right": float((w & s).mean()), "only_strong_right": float(((1-w) & s).mean()), "only_cheap_right": float((w & (1-s)).mean()), "both_wrong": float(((1-w) & (1-s)).mean()),
        "curve": {"share_to_strong": qs, "random": [A + q*(B-A) for q in qs], "text router": [acc(text, q) for q in qs], "perfect router": [acc((s-w).astype(float), q) for q in qs]}}
    if by_subject:
        out["curve"]["subject table"] = [acc(look, q) for q in qs]
        out["subjects"] = {u: {"n": int((sub == u).sum()), "cheap": float(w[sub == u].mean()), "strong": float(s[sub == u].mean())} for u in sorted(set(sub))}
    def share_for(curve, gap):
        t = A + gap*(B-A); c = out["curve"][curve]; return next((q for q, v in zip(qs, c) if v >= t), None)
    out["share_needed"] = {c: {f"{int(g*100)}% of the gap": share_for(c, g) for g in (.5, .8, .9)} for c in out["curve"] if c != "share_to_strong"}
    return out, (w, s, text, look, sub)
res = {"left_out_as_mis_scored": broken, "mmlu_if_left_in": {"questions": len(M_all), "cheap_accuracy": float(np.mean([d[1] for d in M_all])), "strong_accuracy": float(np.mean([d[2] for d in M_all]))}}; res["mmlu"], mm = study(M, "mmlu", True); res["gsm8k"], gg = study(G, "gsm8k", False)
# ---- money. Prices per million tokens are inputs, see README for source and date. ----
PRICE = {"strong": (10.0, 30.0), "cheap": (0.24, 0.24)}
t = lambda x: len(x)/4                                                                       # ~4 characters per token
cs = [t(d[0])*PRICE["strong"][0]/1e6 + t(d[4][S+"_response"])*PRICE["strong"][1]/1e6 for d in G]; cw = [t(d[0])*PRICE["cheap"][0]/1e6 + t(d[4][W+"_response"])*PRICE["cheap"][1]/1e6 for d in G]
cS, cW = float(np.mean(cs)), float(np.mean(cw)); w, s, score = gg[0], gg[1], gg[2]
def total(q, fix, sc=score):
    pick = np.argsort(np.argsort(-sc)) < round(q*len(w)); ok = np.where(pick, s, w); return float((pick*cS + (1-pick)*cW).mean() + fix*(1-ok.mean()))
res["money"] = {"prices_per_million_tokens": PRICE, "cost_per_answer": {"strong": cS, "cheap": cW}, "cost_ratio": cS/cW,
  "break_even_cost_of_a_wrong_answer": (cS-cW)/(s.mean()-w.mean()),
  "per_1000_answers": {f"${f}": {"all cheap": 1000*total(0, f), "half routed": 1000*total(.5, f), "all strong": 1000*total(1, f)} for f in (0, .01, .05, .25, 1, 5)},
  "best_share_to_strong": {f"${f}": min((i/20 for i in range(21)), key=lambda q: total(q, f)) for f in (0, .005, .01, .02, .05, .1, .25, 1, 5)}}
F = (.005, .01, .017, .02, .03, .05, .1, .25, 1)
res["money"]["saving_of_best_mix_against_best_single_model"] = {f"${f}": 1 - min(total(i/20, f) for i in range(21))/min(total(0, f), total(1, f)) for f in F}
rng = np.random.default_rng(1); b = []
for _ in range(4000): i = rng.integers(0, len(w), len(w)); b.append((np.array(cs)[i].mean() - np.array(cw)[i].mean())/(s[i].mean() - w[i].mean()))
res["money"]["break_even_95pct_range"] = [float(x) for x in np.quantile(b, [.025, .975])]
wm, sm, tm, lm, _ = mm; n = len(wm); half = lambda sc: np.where(np.argsort(np.argsort(-(sc + np.random.default_rng(0).random(n)*1e-9))) < round(n/2), sm, wm); d = half(lm) - half(tm)
res["mmlu"]["table_minus_router_at_half_95pct_range"] = [float(x) for x in np.quantile([d[rng.integers(0, n, n)].mean() for _ in range(2000)], [.025, .975])]
json.dump(res, open(OUT/"results.json", "w"), indent=1); r = json.loads(json.dumps(res)); sj = r["mmlu"].pop("subjects"); [r[k].pop("curve") for k in ("mmlu", "gsm8k")]
print(json.dumps(r)); print(sorted([(round(v["strong"]-v["cheap"], 3), k, v["n"]) for k, v in sj.items()])[:6], sorted([(round(v["strong"]-v["cheap"], 3), k, v["n"]) for k, v in sj.items()])[-6:])
