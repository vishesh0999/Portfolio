"""Does a better forecast put more product on the shelf, and where should a planner look first?
Data: M5 / Walmart unit sales, 2011-2016. Usage: python analysis.py <folder with sales_train_evaluation.csv, calendar.csv, sell_prices.csv> [seed]
A seed draws a different 5,000 items and prints the result without saving it, to check that the findings hold.
The simulation is ours: weekly review, 3-day delivery, so each order must cover 10 days. Recorded sales stand in for demand."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor as HGB
SRC = Path(sys.argv[1]); OUT = Path(__file__).parent
N, REVIEW, LEAD, WEEKS = 5000, 7, 3, 26; H = REVIEW + LEAD; SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 42; rng = np.random.default_rng(SEED)
s = pd.read_csv(SRC/"sales_train_evaluation.csv"); d = [c for c in s if c.startswith("d_")]; Y = s[d].to_numpy(np.float32); T = Y.shape[1]
first = (Y > 0).argmax(1); test0 = T - WEEKS*REVIEW - LEAD
ok = np.where((first < test0 - 7*110) & (Y[:, test0-364:test0].sum(1) >= 26))[0]           # launched >2 years before test, sells at least ~once a fortnight
pick = np.sort(rng.choice(ok, N, replace=False)); s = s.iloc[pick].reset_index(drop=True); Y = Y[pick]
cal = pd.read_csv(SRC/"calendar.csv").iloc[:T]; pr = pd.read_csv(SRC/"sell_prices.csv")
wk = cal.wm_yr_wk.to_numpy(); uw = {w: i for i, w in enumerate(sorted(cal.wm_yr_wk.unique()))}
key = {k: i for i, k in enumerate(zip(s.store_id, s.item_id))}; P = np.full((N, len(uw)), np.nan, np.float32)
pr = pr[pr.item_id.isin(set(s.item_id))]
for st, it, w, p in pr.itertuples(index=False):
    i = key.get((st, it))
    if i is not None and w in uw: P[i, uw[w]] = p
snap = {x: cal["snap_"+x].to_numpy() for x in ("CA", "TX", "WI")}; ev = cal.event_name_1.notna().to_numpy().astype(int)
state = s.state_id.to_numpy(); cats = [s[c].astype("category").cat.codes.to_numpy() for c in ("store_id", "dept_id")]
C = np.concatenate([np.zeros((N, 1), np.float32), Y.cumsum(1, dtype=np.float64)], 1)
win = lambda a, b: (C[:, b] - C[:, a])                                                      # units sold on days a..b-1
SN = {x: np.r_[0, snap[x].cumsum()] for x in snap}; EV = np.r_[0, ev.cumsum()]
def X(t):
    p = P[:, uw[wk[t]]]; p0 = np.nanmean(P[:, max(0, uw[wk[t]]-13):uw[wk[t]]], 1)
    return np.column_stack([win(t-7, t)/7, win(t-14, t-7)/7, win(t-28, t)/28, win(t-56, t)/56, win(t-182, t)/182, win(t-364, t-364+H)/H, Y[:, t-28:t].std(1), (Y[:, t-28:t] == 0).mean(1),
        p, p/p0, np.array([SN[x][t+H]-SN[x][t] for x in state]), np.full(N, EV[t+H]-EV[t]), np.full(N, cal.month.iloc[t]), *cats])
tests = [test0 + REVIEW*w for w in range(WEEKS)]; trains = [test0 - H - REVIEW*w for w in range(80)][::-1]
hold = trains[-13:]; fit = [t for t in trains if t + H <= hold[0]]
import warnings; warnings.simplefilter("ignore")
scale = lambda t: win(t-56, t)/56*H + 1
def model_rel(ts):
    """same model, but it predicts growth against each line's own recent level"""
    A = np.vstack([X(t) for t in ts]); z = np.concatenate([scale(t) for t in ts]); b = np.concatenate([win(t, t+H) for t in ts])/z
    return HGB(loss="poisson", max_iter=250, learning_rate=.06, max_leaf_nodes=63, min_samples_leaf=100, l2_regularization=1, categorical_features=[13, 14], random_state=0).fit(A, b, sample_weight=z)
def model(ts):
    A = np.vstack([X(t) for t in ts]); b = np.concatenate([win(t, t+H) for t in ts])
    return HGB(loss="poisson", max_iter=250, learning_rate=.06, max_leaf_nodes=63, min_samples_leaf=100, l2_regularization=1, categorical_features=[13, 14], random_state=0).fit(A, b)
avg4 = lambda t: win(t-28, t)/28*H; last = lambda t: win(t-7, t)/7*H
m0 = model(fit); m1 = model(trains)                                                         # m0 only sizes the safety stock; m1 forecasts the test weeks
r0 = model_rel(fit)
wape = lambda f: float(sum(np.abs(f(t)-win(t, t+H)).sum() for t in hold)/sum(win(t, t+H).sum() for t in hold)); bias0 = lambda f: float(sum((f(t)-win(t, t+H)).sum() for t in hold)/sum(win(t, t+H).sum() for t in hold))
cand = {"units": lambda t: m0.predict(X(t)), "growth vs recent level": lambda t: r0.predict(X(t))*scale(t)}
holdout = {n: {"abs_error_share_of_sales": wape(f), "bias_share_of_sales": bias0(f)} for n, f in {**cand, "4-week average": avg4}.items()}; print(holdout)
best = min(cand, key=lambda n: holdout[n]["abs_error_share_of_sales"])                      # chosen on the 13 weeks BEFORE the test period
if best != "units": r1 = model_rel(trains); final = lambda t: r1.predict(X(t))*scale(t)
else: final = lambda t: m1.predict(X(t))
F = {"Last week repeated": (last, last), "4-week average": (avg4, avg4), "Machine learning": (cand[best], final)}
act = np.column_stack([win(t, t+H) for t in tests]); res = {"series": N, "stores": int(s.store_id.nunique()), "items": int(s.item_id.nunique()), "test_days": [str(cal.date.iloc[tests[0]]), str(cal.date.iloc[T-1])], "holdout": holdout, "model_chosen_on_holdout": best, "forecast": {}, "frontier": {}}
def simulate(S):
    """order-up-to S[:,w] each week; order lands after LEAD days; unmet demand is lost"""
    inv = S[:, 0].copy(); pipe = np.zeros(N); lost = np.zeros(N); held = np.zeros(N); sold = np.zeros(N); days = 0; LW = np.zeros((N, WEEKS))
    for w, t in enumerate(tests):
        q = np.maximum(0, S[:, w] - inv); 
        for k in range(REVIEW):
            if k == LEAD: inv += q
            y = Y[:, t+k]; m = np.minimum(inv, y); inv -= m; LW[:, w] += y - m
            if w >= 2: sold += m; lost += y - m; held += inv; days += 1                     # first two weeks are warm-up
    return lost, held/days, sold, LW
keep_sig = {}; ks = np.round(np.arange(0, 3.01, .25), 2); keep = {}
for name, (h, f) in F.items():
    hf = np.column_stack([h(t) for t in hold]); ha = np.column_stack([win(t, t+H) for t in hold]); sig = keep_sig[name] = np.sqrt(((ha-hf)**2).mean(1))
    fc = np.column_stack([f(t) for t in tests]); e = fc - act
    res["forecast"][name] = {"abs_error_share_of_sales": float(np.abs(e).sum()/act.sum()), "bias_share_of_sales": float(e.sum()/act.sum())}
    fr = []
    for k in ks:
        lo, he, so, LW = simulate(np.ceil(fc + k*sig[:, None])); fr.append({"k": float(k), "lost_share": float(lo.sum()/(lo.sum()+so.sum())), "avg_units_held": float(he.sum())}); keep[name, float(k)] = (lo, he, so, LW)
    res["frontier"][name] = fr
def stock_at(name, target):
    f = res["frontier"][name]; x = [r["lost_share"] for r in f][::-1]; y = [r["avg_units_held"] for r in f][::-1]; return float(np.interp(target, x, y)) if x[0] <= target <= x[-1] else None
res["stock_needed_at_lost_share"] = {str(t): {n: stock_at(n, t) for n in F} for t in (.02, .03, .05)}
k = min(res["frontier"]["Machine learning"], key=lambda r: abs(r["lost_share"]-.03))["k"]; lo, he, so, LW = keep["Machine learning", k]
o = np.argsort(-lo); cum = lo[o].cumsum()/lo.sum(); res["chosen_k"] = k
res["concentration"] = {f"top_{q}pct_of_lines": float(cum[int(N*q/100)-1]) for q in (1, 5, 10, 20)}
# How many of next week's lost units sit on a weekly list of 250 of 5,000 lines (5%)? Each rule may use only what is known on the review day.
# This counts a unit even if it is lost before a new order could arrive, so read it with the timing below.
fcm = np.column_stack([final(t) for t in tests]); Q = N//20; got = {}; tot = 0
for w in range(2, WEEKS):
    t = tests[w]; nxt = LW[:, w]; tot += nxt.sum(); recent = win(t-7, t); lvl = win(t-56, t-7)/7
    rules = {"perfect foresight": nxt, "biggest sellers": fcm[:, w], "ran short last week": LW[:, w-1]*1e6 + fcm[:, w], "sales jumped versus usual": (recent - lvl)/np.sqrt(lvl + 1), "random": rng.random(N)}
    for n, v in rules.items(): got[n] = got.get(n, 0) + nxt[np.argsort(-v)[:Q]].sum()
res["weekly_queue_5pct"] = {n: float(v/tot) for n, v in got.items()}
wl = np.sort(LW[:, 2:].ravel())[::-1]; res["line_weeks_with_any_loss"] = float((LW[:, 2:] > 0).mean()); res["top_1pct_line_weeks_share"] = float(wl[:len(wl)//100].sum()/wl.sum())
g = pd.DataFrame({"dept": s.dept_id, "lost": lo, "sold": so}).groupby("dept").sum(); res["by_dept"] = {i: float(r.lost/(r.lost+r.sold)) for i, r in g.iterrows()}
# ---- Timing. An order placed on review day lands LEAD days later, so units lost before that cannot be saved by it. ----
sg = keep_sig["Machine learning"]; base_S = np.ceil(np.column_stack([final(t) for t in tests]) + k*sg[:, None])
def run(S, rule=None, arrive=1, order_more=False):
    """weekly orders as above. rule: which 250 lines the planner acts on. Either a separate top-up that arrives `arrive` days after the review,
    or (order_more) only a larger normal order. A top-up covers the days until the normal delivery at the current pace, plus a small buffer."""
    inv = S[:, 0].copy(); day = np.zeros(REVIEW); held = moved = lines = 0.; lost_by = np.zeros((N, WEEKS*REVIEW)); r = np.random.default_rng(0)
    for w, t in enumerate(tests):
        rec, lvl = win(t-7, t), win(t-56, t-7)/7; pace = np.maximum(rec/7, fcm[:, w]/H); top = np.zeros(N); target = S[:, w].copy()
        if rule:
            v = {"runs out before the next delivery": pace*LEAD - inv, "sales jumped versus usual": (rec-lvl)/np.sqrt(lvl+1), "biggest sellers": fcm[:, w], "random": r.random(N)}[rule]; i = np.argsort(-v)[:Q]
            if order_more: target[i] = np.maximum(target[i], np.ceil(rec[i]/7*H + k*sg[i]))
            else: top[i] = np.maximum(0, np.ceil(pace[i]*LEAD + k*sg[i]*np.sqrt(LEAD/H)/2) - inv[i])
        q = np.maximum(0, target - inv - top)
        if w >= 2: moved += top.sum(); lines += (top > 0).sum()
        for j in range(REVIEW):
            if j == arrive: inv += top
            if j == LEAD: inv += q
            y = Y[:, t+j]; m = np.minimum(inv, y); inv -= m; lost_by[:, w*REVIEW+j] = y - m
            if w >= 2: held += inv.sum(); day[j] += (y - m).sum()
    W = WEEKS - 2; return {"lost": day.sum(), "held": held/(W*REVIEW), "day": day, "moved": moved/W, "lines": lines/W, "map": lost_by}
b0 = run(base_S); change = lambda x: {"lost_units_change": float(x["lost"]/b0["lost"] - 1), "stock_change": float(x["held"]/b0["held"] - 1)}
seen = {}; allu = 0
for w in range(2, WEEKS-1):
    t = tests[w]; nx = b0["map"][:, w*REVIEW+LEAD:(w+1)*REVIEW+LEAD].sum(1); allu += nx.sum(); rec, lvl = win(t-7, t), win(t-56, t-7)/7
    for n, v in {"sales jumped versus usual": (rec-lvl)/np.sqrt(lvl+1), "biggest sellers": fcm[:, w], "random": rng.random(N)}.items(): seen[n] = seen.get(n, 0) + nx[np.argsort(-v)[:Q]].sum()
RULES = ("runs out before the next delivery", "sales jumped versus usual", "biggest sellers", "random"); W = WEEKS - 2; top = {}
for n in RULES:
    x = run(base_S, n); top[n] = {**change(x), "units_moved_a_week": x["moved"], "lines_topped_up_a_week": x["lines"], "units_saved_per_line_topped_up": float((b0["lost"]-x["lost"])/W/x["lines"])}
res["timing"] = {"units_lost_a_week": float(b0["lost"]/W), "units_sold_a_week": float(sum(Y[:, t:t+REVIEW].sum() for t in tests[2:])/W - b0["lost"]/W), "share_lost_before_a_new_order_can_land": float(b0["day"][:LEAD].sum()/b0["lost"]),
  "list_reach_among_units_an_order_can_still_save": {n: float(v/allu) for n, v in seen.items()},
  "list_used_only_to_order_more": change(run(base_S, "sales jumped versus usual", order_more=True)),
  "more_safety_stock_for_everything": {f"k={kk}": change(run(np.ceil(fcm + kk*sg[:, None]))) for kk in (2.25, 3.0)},
  "top_up_next_day": top, "top_up_after_two_days": {n: change(run(base_S, n, arrive=2)) for n in RULES[:1]}}
if SEED == 42: json.dump(res, open(OUT/"results.json", "w"), indent=1)
print(json.dumps(res if SEED == 42 else {"seed": SEED, "forecast": res["forecast"], "stock": res["stock_needed_at_lost_share"], "timing": res["timing"]}, indent=1))
