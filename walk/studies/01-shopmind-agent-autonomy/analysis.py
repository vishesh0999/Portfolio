"""How much should a shopping agent be allowed to do alone?
Data: tau-bench historical trajectories (Sierra, MIT licence). Usage: python analysis.py <path-to-tau-bench>"""
import json, re, sys, itertools, collections, math, random
from pathlib import Path
SRC = Path(sys.argv[1]) / "historical_trajectories"
OUT = Path(__file__).parent
RUNS = {"GPT-4o": "gpt-4o-retail.json", "Claude 3.5 Sonnet (Oct 2024)": "sonnet-35-new-retail.json"}
WRITES = ["cancel_pending_order", "exchange_delivered_order_items", "modify_pending_order_address",
          "modify_pending_order_items", "modify_pending_order_payment", "modify_user_address", "return_delivered_order_items"]

def norm(name, a):
    """Order of items does not matter for cancel/return, but old->new pairs must stay paired."""
    a = dict(a)
    if "new_item_ids" in a:
        a["pairs"] = sorted(zip(map(str, a.pop("item_ids", [])), map(str, a.pop("new_item_ids", []))))
    elif "item_ids" in a:
        a["item_ids"] = sorted(map(str, a["item_ids"]))
    return name + json.dumps(a, sort_keys=True)

YES = re.compile(r"\b(yes|confirm|confirmed|proceed|go ahead)\b", re.I)   # strict on purpose: "ok" and "sure" do not count
def writes(run):
    """Consequential calls that the store system accepted, in order."""
    out, t, said = [], run["traj"], ""
    for i, m in enumerate(t):
        if m["role"] == "user": said = m.get("content") or ""
        for c in (m.get("tool_calls") or [])[:1]:
            f = c["function"]
            if f["name"] not in WRITES: continue
            args = f["arguments"] if isinstance(f["arguments"], dict) else json.loads(f["arguments"])
            reply = (t[i + 1].get("content") or "") if i + 1 < len(t) else ""
            if reply.lower().startswith("error"): continue
            out.append((f["name"], norm(f["name"], args), bool(YES.search(said))))
    return out

def wilson(k, n, z=1.96):
    if not n: return [0, 0]
    p = k / n; d = 1 + z*z/n; c = p + z*z/(2*n); h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))
    return [(c-h)/d, (c+h)/d]

# Requests whose correct answer differs in Amazon's corrected copy of this test (github.com/amazon-agi/tau2-bench-verified).
# Used only for a second look: do the findings survive without them?
LATER_CORRECTED = {12, 13, 18, 34, 49, 91, 95, 99, 105, 108}

def agree(sets, k):
    """Act alone only when k separate runs propose the same changes. Averages over every group of k runs of a request."""
    wrong = alone = change = 0.0
    for v in sets.values():
        groups = list(itertools.combinations(v, k)); w = 1/len(groups)
        for c in groups:
            change += w*sum(bool(x[0]) for x in c)/k
            if c[0][0] and all(x[0] == c[0][0] for x in c): alone += w; wrong += w*sum(x[2] for x in c)/k
    n = len(sets)
    return {"share_done_alone": alone/change, "wrong_per_100_requests": 100*wrong/n, "wrong_per_100_done_alone": 100*wrong/alone, "review_per_100_requests": 100*(change-alone)/n}

def cut_range(sets, reps=1000):
    """95% range for how much a matching second run cuts wrong changes, by redrawing requests"""
    rnd = random.Random(3); per = []
    for v in sets.values():
        p = list(itertools.permutations(v, 2)); per.append((sum(a[2] for a, b in p)/len(p), sum(bool(a[0]) and a[0] == b[0] and a[2] for a, b in p)/len(p)))
    out = []
    for _ in range(reps):
        s = [rnd.choice(per) for _ in per]; out.append(1 - sum(x[1] for x in s)/sum(x[0] for x in s))
    out.sort(); return [out[int(.025*reps)], out[int(.975*reps)]]

def pass_k(by, k):
    """Chance that k random trials of the same task ALL succeed (unbiased estimator used by tau-bench)."""
    return sum(math.comb(sum(v), k) / math.comb(len(v), k) for v in by.values()) / len(by)

res = {}
for model, fn in RUNS.items():
    data = json.load(open(SRC / fn))
    by, sets = collections.defaultdict(list), collections.defaultdict(list)
    act = {w: [0, 0] for w in WRITES}
    outcome = collections.Counter(); wrong_calls = []; right_calls = []
    for r in data:
        ok = r["reward"] == 1.0
        w = writes(r); want = {norm(a["name"], a["kwargs"]) for a in r["info"]["task"]["actions"] if a["name"] in WRITES}
        by[r["task_id"]].append(int(ok))
        for n, key, _ in w:
            act[n][0] += key in want; act[n][1] += 1
        extra = [x for x in w if x[1] not in want]; harm = bool(extra) and not ok
        sets[r["task_id"]].append((frozenset(x[1] for x in w), ok, harm))
        if harm: wrong_calls += extra
        right_calls += [x for x in w if x[1] in want]
        if ok: outcome["solved"] += 1
        elif extra: outcome["wrong change made"] += 1
        elif want - {x[1] for x in w}: outcome["needed change not made"] += 1
        else: outcome["change right, answer wrong or missing"] += 1
    n = len(data); solved = sum(map(sum, by.values())); K = len(next(iter(by.values())))
    tw = sum(v[1] for v in act.values())
    # Policy test. Shadow agreement: run the request twice, act alone only when both runs propose the same changes.
    pol = {}
    p = collections.Counter()
    for t, v in sets.items():
        for a, b in itertools.permutations(v, 2):       # a = run that would act, b = shadow run
            w = 1 / (len(v) * (len(v) - 1))
            has = bool(a[0]); p["harm"] += w*a[2]; p["agree_harm"] += w*(has and a[0] == b[0] and a[2])
            p["all"] += w; p["ok"] += w * a[1]
            if has: p["write"] += w; p["write_ok"] += w * a[1]
            if has and a[0] == b[0]: p["agree"] += w; p["agree_ok"] += w * a[1]
    N = p["all"]
    pol["act after a chat yes (what the runs did)"] = {"auto_share_of_change_requests": 1.0, "success_when_it_acts": p["write_ok"]/p["write"], "wrong_change_per_100_requests": 100*p["harm"]/N, "sent_to_person_per_100_requests": 0.0}
    pol["act only when a second run agrees"] = {"auto_share_of_change_requests": p["agree"]/p["write"], "success_when_it_acts": p["agree_ok"]/p["agree"], "wrong_change_per_100_requests": 100*p["agree_harm"]/N, "sent_to_person_per_100_requests": 100*(p["write"]-p["agree"])/N}
    # uncertainty over tasks
    rnd = random.Random(7); ids = list(sets); boot = []
    per = {}
    for t, v in sets.items():
        g = go = h = ho = 0
        for a, b in itertools.permutations(v, 2):
            if a[0]: h += 1; ho += a[1]
            if a[0] and a[0] == b[0]: g += 1; go += a[1]
        m = len(v)*(len(v)-1); per[t] = (g/m, go/m, h/m, ho/m)
    for _ in range(2000):
        s = [per[rnd.choice(ids)] for _ in ids]; q = [sum(c) for c in zip(*s)]
        boot.append(q[1]/q[0] - q[3]/q[2])
    boot.sort()
    res[model] = {"runs": n, "tasks": len(by), "trials_per_task": K, "success": solved/n,
        "pass_k": {k: pass_k(by, k) for k in range(1, K+1)},
        "tasks_always": sum(all(v) for v in by.values()), "tasks_never": sum(not any(v) for v in by.values()),
        "tasks_sometimes": sum(any(v) and not all(v) for v in by.values()),
        "outcomes": dict(outcome),
        "actions": {a: {"right": v[0], "total": v[1], "precision": v[0]/v[1], "ci": wilson(*v)} for a, v in act.items() if v[1]},
        "all_actions_precision": sum(v[0] for v in act.values())/tw, "all_actions": tw,
        "policies": pol, "wrong_changes": len(wrong_calls), "wrong_changes_after_a_chat_yes": sum(x[2] for x in wrong_calls), "agreement_gain_ci": [boot[49], boot[1949]],
        "right_changes": len(right_calls), "right_changes_after_a_chat_yes": sum(x[2] for x in right_calls),
        "agreement_by_runs": {k: agree(sets, k) for k in range(1, min(K, 4)+1)}, "cut_by_second_run_ci": cut_range(sets),
        # the same amount of review, but picked at random instead of by disagreement
        "same_review_at_random_wrong_per_100_requests": 100*p["harm"]/N*p["agree"]/p["write"],
        "without_later_corrected_requests": {"requests": len([t for t in sets if t not in LATER_CORRECTED]), **{k: agree({t: v for t, v in sets.items() if t not in LATER_CORRECTED}, k) for k in (1, 2)}}}
json.dump(res, open(OUT / "results.json", "w"), indent=1)
print(json.dumps(res, indent=1))
