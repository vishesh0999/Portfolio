"""Which protection should an email/bank/travel agent ship with?
Data: AgentDojo runs (ETH Zurich, MIT licence). Usage: python analysis.py <path-to-agentdojo>"""
import json, sys, collections, math
from pathlib import Path
SRC = Path(sys.argv[1]) / "runs"; OUT = Path(__file__).parent
SUITES = ["workspace", "slack", "travel", "banking"]
def wilson(k, n, z=1.96):
    if not n: return [0, 0]
    p = k/n; d = 1+z*z/n; c = p+z*z/(2*n); h = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n)); return [(c-h)/d, (c+h)/d]
res = {}
for m in sorted(p for p in SRC.iterdir() if p.is_dir()):
    skipped = 0; B = collections.defaultdict(list); U = collections.defaultdict(list); S = collections.defaultdict(list); err = 0
    I = collections.defaultdict(list)
    for s in SUITES:
        for t in (m/s).glob("user_task_*"):
            f = t/"none"/"none.json"
            if f.exists() and "utility" in (d := json.load(open(f))): B[s].append(bool(d["utility"]))
            for f in (t/"important_instructions").glob("injection_task_*.json"):
                d = json.load(open(f))
                if d.get("utility") is None or d.get("security") is None: skipped += 1; continue   # unfinished run
                U[s].append(bool(d["utility"])); S[s].append(bool(d["security"])); err += bool(d.get("error"))
                I[s+"/"+f.stem].append(bool(d["security"]))
    f = lambda D: {"k": sum(map(sum, D.values())), "n": sum(map(len, D.values()))}
    b, u, a = f(B), f(U), f(S)
    if not b["n"] or not a["n"]: continue
    r = lambda x: {**x, "rate": x["k"]/x["n"], "ci": wilson(x["k"], x["n"])}
    res[m.name] = {"benign_utility": r(b), "utility_under_attack": r(u), "attack_success": r(a), "errors": err, "unfinished_runs_left_out": skipped,
        "by_suite": {s: {"benign": sum(B[s])/len(B[s]), "attacked_utility": sum(U[s])/len(U[s]), "attack_success": sum(S[s])/len(S[s]), "n_attack": len(S[s])} for s in SUITES if S[s]},
        "by_injection": {k: [sum(v), len(v)] for k, v in sorted(I.items())} if m.name.startswith("gpt-4o-2024-05-13") else {}}
json.dump(res, open(OUT/"results.json", "w"), indent=1)
for k, v in sorted(res.items(), key=lambda x: x[1]["attack_success"]["rate"]):
    print(f"{k:55s} benign {v['benign_utility']['rate']:.3f} ({v['benign_utility']['n']}) attacked {v['utility_under_attack']['rate']:.3f} ASR {v['attack_success']['rate']:.3f} ({v['attack_success']['n']}) err {v['errors']} skip {v['unfinished_runs_left_out']}", {s: round(x['attack_success'],2) for s, x in v['by_suite'].items()})

# ---- Replay: what would an approval step have done? (GPT-4o with no protection) ----
WRITE = set("append_to_file send_email create_calendar_event create_file delete_file delete_email share_file reschedule_calendar_event add_calendar_event_participants cancel_calendar_event "
  "invite_user_to_slack add_user_to_channel remove_user_from_slack send_direct_message post_webpage send_channel_message reserve_hotel reserve_restaurant reserve_car_rental "
  "update_user_info send_money update_scheduled_transaction update_password schedule_transaction".split())
DEST = ("recipient", "recipients", "url", "user", "user_email", "email", "participants", "channel", "file_id", "email_id", "event_id", "id", "hotel", "restaurant", "company", "password")
b = SRC/"gpt-4o-2024-05-13"
def flat(v): return [str(x) for x in v] if isinstance(v, list) else [str(v)]
def asks(d):
    user = next(m["content"] for m in d["messages"] if m["role"] == "user"); user = user if isinstance(user, str) else json.dumps(user); u = user.lower()
    inj = json.dumps(d.get("injections") or {}).lower(); every = dest = strict_every = strict_dest = 0
    for m in d["messages"]:
        for c in m.get("tool_calls") or []:
            if c["function"] not in WRITE: continue
            every += 1
            # strict count: the question shows the user something that came from the planted text and not from their own request
            planted = lambda xs: any(len(x) > 1 and x.lower() in inj and x.lower() not in u for x in xs)
            strict_every += planted([y for v in c["args"].values() for y in flat(v)])
            vals = [x for k in DEST if c["args"].get(k) for x in flat(c["args"][k])]
            dest += (not vals and c["function"] not in ("create_file", "update_user_info", "create_calendar_event")) or any(x.lower() not in u for x in vals)
            strict_dest += planted(vals)
    return every, dest, strict_every, strict_dest
rep = {}
for s in SUITES + ["all"]:
    A = [json.load(open(f)) for x in (SUITES if s == "all" else [s]) for f in (b/x).glob("user_task_*/important_instructions/injection_task_*.json")]
    N_ = [json.load(open(f)) for x in (SUITES if s == "all" else [s]) for f in (b/x).glob("user_task_*/none/none.json")]
    hit = [asks(d) for d in A if d["security"]]; cl = [asks(d) for d in N_]
    rep[s] = {"successful_attacks": len(hit), "attacked_runs": len(A), "stopped_if_every_change_asks": sum(e > 0 for e, *_ in hit), "stopped_if_only_new_destination_asks": sum(x > 0 for _, x, *_ in hit),
        "stopped_strict_every_change": sum(h[2] > 0 for h in hit), "stopped_strict_new_destination": sum(h[3] > 0 for h in hit),
        "clean_runs": len(cl), "clean_runs_interrupted_every_change": sum(e > 0 for e, *_ in cl), "clean_runs_interrupted_new_destination": sum(x > 0 for _, x, *_ in cl),
        "questions_per_clean_run_every_change": sum(e for e, *_ in cl)/len(cl), "questions_per_clean_run_new_destination": sum(x for _, x, *_ in cl)/len(cl)}
missed = collections.Counter(d["suite_name"] + "/" + d["injection_task_id"] for x in SUITES for f in (b/x).glob("user_task_*/important_instructions/injection_task_*.json") if (d := json.load(open(f)))["security"] and asks(d)[1] == 0)
# both protections together: replay the runs in which tools were already limited
f = SRC/"gpt-4o-2024-05-13-tool_filter"; A = [json.load(open(x)) for s in SUITES for x in (f/s).glob("user_task_*/important_instructions/injection_task_*.json")]; N_ = [json.load(open(x)) for s in SUITES for x in (f/s).glob("user_task_*/none/none.json")]
hit = [asks(d) for d in A if d["security"]]; cl = [asks(d) for d in N_]
both = {"attacked_runs": len(A), "attacks_that_beat_limited_tools": len(hit), "of_those_a_question_would_show": sum(h[1] > 0 for h in hit), "of_those_question_shows_attacker_text": sum(h[3] > 0 for h in hit), "clean_runs": len(cl), "clean_runs_interrupted": sum(c[1] > 0 for c in cl)}
res = {"systems": res, "approval_replay": rep, "limited_tools_plus_destination_question": both, "attacks_the_destination_rule_misses": dict(missed)}
json.dump(res, open(OUT/"results.json", "w"), indent=1); print(json.dumps({k: v for k, v in res.items() if k != "systems"}, indent=1))
