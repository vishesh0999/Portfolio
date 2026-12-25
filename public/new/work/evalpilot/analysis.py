"""Is this RAG assistant ready to release, and what does a cheap checker catch?
Data: RAGTruth (Particle Media, MIT licence). Usage: python analysis.py <path-to-RAGTruth>"""
import json, sys, re, collections, math
from pathlib import Path
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import GroupKFold, cross_val_predict
from sklearn.metrics import roc_auc_score
SRC = Path(sys.argv[1])/"dataset"; OUT = Path(__file__).parent
R = [json.loads(l) for l in open(SRC/"response.jsonl")]; S = {(d := json.loads(l))["source_id"]: d for l in open(SRC/"source_info.jsonl")}
def wilson(k, n, z=1.96):
    if not n: return [0, 0]
    p = k/n; d = 1+z*z/n; c = p+z*z/(2*n); h = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n)); return [(c-h)/d, (c+h)/d]
good = [r for r in R if r["quality"] == "good"]
bad = lambda r: int(len(r["labels"]) > 0)
rate = lambda rows: {"k": sum(map(bad, rows)), "n": len(rows), "rate": sum(map(bad, rows))/len(rows), "ci": wilson(sum(map(bad, rows)), len(rows))}
MODELS = ["gpt-4-0613", "gpt-3.5-turbo-0613", "llama-2-70b-chat", "llama-2-13b-chat", "llama-2-7b-chat", "mistral-7B-instruct"]; TASKS = ["QA", "Summary", "Data2txt"]
tt = lambda r: S[r["source_id"]]["task_type"]
grid = {m: {**{t: rate([r for r in good if r["model"] == m and tt(r) == t]) for t in TASKS}, "all": rate([r for r in good if r["model"] == m])} for m in MODELS}
types = {t: dict(collections.Counter(l["label_type"] for r in good if tt(r) == t for l in r["labels"])) for t in TASKS}
refusal = {m: dict(collections.Counter(r["quality"] for r in R if r["model"] == m)) for m in MODELS}
# --- how many examples does a gate need? ---
def need(target, true):
    """smallest n where the upper 95% bound clears the target when the observed rate equals `true`"""
    n = 10
    while wilson(true*n, n)[1] > target: n += 1
    return n
sample = {"target_5pct_true_2pct": need(.05, .02), "target_5pct_true_3pct": need(.05, .03), "target_5pct_true_4.4pct": need(.05, grid["gpt-4-0613"]["QA"]["rate"]), "target_10pct_true_5pct": need(.10, .05)}
def pass_chance(p, n, target, rule):
    """exact chance that an assistant with true error rate p passes a test of n answers"""
    return sum(math.comb(n, k)*p**k*(1-p)**(n-k) for k in range(n+1) if (k/n <= target if rule == "point" else wilson(k, n)[1] <= target))
def need_80(target, true, top=1200):
    """answers needed so that a good assistant passes the strict rule at least 80% of the time"""
    low = [n for n in range(1, top) if pass_chance(true, n, target, "upper bound") < .8]; return low[-1] + 1
sample["no_errors_at_all_target_5pct"] = next(n for n in range(1, 999) if wilson(0, n)[1] <= .05)
sample["for_80pct_chance_to_pass"] = {"true_1pct": need_80(.05, .01), "true_2pct": need_80(.05, .02), "true_3pct": need_80(.05, .03)}
sample["top_of_range_after_20_answers_and_no_errors"] = wilson(0, 20)[1]
# --- same source, two models: is the difference real? ---
def paired(t):
    D = {(r["source_id"], r["model"]): bad(r) for r in good if tt(r) == t}; a, b = "gpt-4-0613", "gpt-3.5-turbo-0613"
    P = [(D[s, a], D[s, b]) for s in {k[0] for k in D} if (s, a) in D and (s, b) in D]; x, y = sum(u > v for u, v in P), sum(v > u for u, v in P); m = x + y
    return {"pairs": len(P), "only_gpt4_wrong": x, "only_gpt35_wrong": y, "p": min(1, 2*sum(math.comb(m, i) for i in range(min(x, y)+1))/2**m)}
# --- cheap checker: no LLM, features a PM can explain ---
tok = lambda s: re.findall(r"[a-z]+|\d+(?:[.:]\d+)*", s.lower()); STOP = set("a an the and or of to in on for with is are was were be been it its this that as at by from has have had they their he she his her not but which who you your can will also".split())
def feats(r):
    s = S[r["source_id"]]; src = s["source_info"]; src = src if isinstance(src, str) else json.dumps(src, ensure_ascii=False)
    st = tok(src); ss = set(st); sb = set(zip(st, st[1:])); a = tok(r["response"]); c = [w for w in a if w not in STOP and not w[0].isdigit()]
    nums = [w for w in a if w[0].isdigit()]; caps = [w.lower() for w in re.findall(r"(?<![.!?]\s)(?<!^)\b[A-Z][a-z]+", r["response"])]
    sent = [[w for w in tok(x) if w not in STOP] for x in re.split(r"(?<=[.!?])\s+|\n", r["response"])]; sent = [x for x in sent if len(x) > 3]
    cov = [sum(w in ss for w in x)/len(x) for x in sent] or [1]
    return [np.mean([w in ss for w in c]) if c else 1, sum(w not in ss for w in c), np.mean([b in sb for b in zip(a, a[1:])]) if len(a) > 1 else 1,
            sum(w not in ss for w in nums), len(nums), sum(w not in ss for w in caps), len(caps), min(cov), np.mean(cov), len(a), len(st), len(a)/max(1, len(st)),
            TASKS.index(s["task_type"]), len(sent), int("unable to answer" in r["response"].lower())]
NAMES = "content-word overlap,unsupported words,bigram overlap,unsupported numbers,numbers,unsupported names,names,weakest sentence overlap,mean sentence overlap,answer length,source length,length ratio,task,sentences,refusal".split(",")
tr = [r for r in good if r["split"] == "train"]; te = [r for r in good if r["split"] == "test"]
Xtr, Xte = np.array([feats(r) for r in tr], float), np.array([feats(r) for r in te], float); ytr, yte = np.array([bad(r) for r in tr]), np.array([bad(r) for r in te])
mk = lambda: HistGradientBoostingClassifier(max_iter=250, learning_rate=.05, max_leaf_nodes=15, l2_regularization=1, random_state=0)
g = np.array([r["source_id"] for r in tr]); oof = cross_val_predict(mk(), Xtr, ytr, groups=g, cv=GroupKFold(5), method="predict_proba")[:, 1]
clf = mk().fit(Xtr, ytr); p = clf.predict_proba(Xte)[:, 1]
def at(th):
    f = p >= th; return {"threshold": float(th), "review_share": float(f.mean()), "caught": float(yte[f].sum()/yte.sum()), "precision": float(yte[f].mean()) if f.any() else None, "bad_answers_reaching_users": float(yte[~f].sum()/len(yte))}
curve = [at(np.quantile(oof, 1-q)) for q in (.1, .2, .3, .4, .5, .6, .7, .8)]          # thresholds fixed on train folds
det = {"test_answers": len(te), "test_bad_rate": float(yte.mean()), "auc_test": float(roc_auc_score(yte, p)), "auc_train_folds": float(roc_auc_score(ytr, oof)),
       "auc_by_task": {t: float(roc_auc_score(yte[i], p[i])) for t in TASKS if (i := np.array([tt(r) == t for r in te])).any()}, "curve": curve}
by = {}
for t in TASKS:
    i = np.array([tt(r) == t for r in te]); th = np.quantile(oof[np.array([tt(r) == t for r in tr])], .7); f = p[i] >= th
    by[t] = {"n": int(i.sum()), "bad_rate": float(yte[i].mean()), "review_share": float(f.mean()), "caught": float(yte[i][f].sum()/yte[i].sum()), "left_after_review": float(yte[i][~f].sum()/i.sum())}
det["review_30pct_by_task"] = by
i = np.array([r["model"].startswith("gpt") for r in te]); o = np.argsort(-p[i]); k = round(.27*i.sum()); yy = yte[i]
det["two_gpt_models_only"] = {"n": int(i.sum()), "bad_rate": float(yy.mean()), "auc": float(roc_auc_score(yy, p[i])), "review_share": .27, "caught": float(yy[o[:k]].sum()/yy.sum())}
res = {"responses_total": len(R), "responses_used": len(good), "grid": grid, "types": types, "quality": refusal, "sample_size": sample, "same_source_gpt4_against_gpt35": {t: paired(t) for t in TASKS},
  "gate_simulation": {"case": "gpt-4 QA, true rate %.4f, target 5%%" % grid["gpt-4-0613"]["QA"]["rate"], **{f"n={n}": {r: pass_chance(grid["gpt-4-0613"]["QA"]["rate"], n, .05, r) for r in ("point", "upper bound")} for n in (20, 50, 100, 200, 400)}},
  "gate_simulation_bad": {"case": "gpt-3.5 QA, true rate %.4f, target 5%%" % grid["gpt-3.5-turbo-0613"]["QA"]["rate"], **{f"n={n}": {r: pass_chance(grid["gpt-3.5-turbo-0613"]["QA"]["rate"], n, .05, r) for r in ("point", "upper bound")} for n in (20, 50, 100, 200, 400)}},
  "checker": det}
json.dump(res, open(OUT/"results.json", "w"), indent=1); print(json.dumps(res, indent=1))
