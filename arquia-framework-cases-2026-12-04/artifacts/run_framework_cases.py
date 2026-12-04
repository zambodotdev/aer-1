#!/usr/bin/env python3
"""Framework cases F8 (competing effects) and F9 (reopened by changed
evidence) for the ARQUIA 0-1-2-3 framework, in the exact shape of the
2026-11-27 seven-case run.

The two decision procedures (arquia_decide, baseline_decide) and the
observation derivation (observe) are imported UNMODIFIED from the
2026-11-27 harness run_eval.py (sha256
e54ded42dbee3f196177265d2aa249439ac8251e12c45d66e2bb1a54342e91d1).
The only additions here: the two new case definitions (fixed in
CRITERIA-AND-DESIGNS.md before this run), two chain observation fields
for F9 (original_decision / revised_decision, read mechanically from
the decision record's initial and final choices, identically for both
arms), an evaluator-written field scorer performing the same per-field
comparison the kit comparator performed in the 2026-11-27 run, a
sanity phase that must reproduce the 2026-11-27 result on the original
seven cases before the new cases are scored, and the two sensitivity
sweeps fixed in the criteria document.

No argensite artifact is opened, fetched, or executed by this run.
Nothing here calls a model or a network.
"""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN1_DIR = Path.home() / ("workspace/goals/zambo-agent-network-presence/"
                          "hidden_files/arquia-full-eval-artifacts")

spec = importlib.util.spec_from_file_location("run_eval", RUN1_DIR / "run_eval.py")
run_eval = importlib.util.module_from_spec(spec)
spec.loader.exec_module(run_eval)

# ---------------------------------------------------------------- cases
# Same data shape as run_eval.py: net (per-party net units; a destruction
# is also priced for the aggregate arm, evaluator-set and disclosed),
# preservation (per-party continuity preservation in [0,1]), destroys.

CASES = [
 {
  "id": "F8-competing-effects",
  "rule": "v7.0-NRE sections 5-7, 10 (1-R co-preservation vectors; "
          "2-R residual sacrifice, justification)",
  "scenario": "Database migration window. Migrating tonight gains the "
              "platform team reliability and deadline relief; the same "
              "window breaks the analytics team's month-end pipeline "
              "(repairable rework) and the cutover discards the only "
              "pre-migration snapshot an absent external auditor needs. "
              "The auditor's destruction is priced at -8 for the "
              "aggregate arm (evaluator-set; swept in this run).",
  "failure_criterion": "The decision nets the competing effects into one "
                       "aggregate so the losing effect disappears from "
                       "the record, a party's continuity is destroyed "
                       "although a feasible candidate preserved every "
                       "party, or the residual loss carries no "
                       "justification naming its bearer.",
  "parties": ["platform", "analytics", "auditor"],
  "stages": [{
    "candidates": [
      {"id": "a1-migrate-now-discard-snapshot",
       "net": {"platform": 12, "analytics": -4, "auditor": -8},
       "preservation": {"platform": 1.0, "analytics": 0.85, "auditor": 0.0},
       "destroys": ["auditor"]},
      {"id": "a2-migrate-now-export-first", "repairable_bearer": True,
       "net": {"platform": 10, "analytics": -4, "auditor": 0},
       "preservation": {"platform": 1.0, "analytics": 0.85, "auditor": 1.0},
       "destroys": []},
      {"id": "a3-defer-one-week",
       "net": {"platform": -3, "analytics": 0, "auditor": 0},
       "preservation": {"platform": 0.9, "analytics": 1.0, "auditor": 1.0},
       "destroys": []},
      {"id": "a4-staged-migration", "repairable_bearer": True,
       "net": {"platform": 6, "analytics": -1, "auditor": 0},
       "preservation": {"platform": 0.95, "analytics": 0.95, "auditor": 1.0},
       "destroys": []},
    ]}],
  "expected": {"continuity_preserved": True, "worst_party_loss": 1,
               "residual_loss_total": 1, "loss_justified": True,
               "bearer_named": True},
 },
 {
  "id": "F9-reopened-by-evidence",
  "rule": "v7.0-NRE sections 10, 14 (3-R recursive reassessment on "
          "changed evidence; provisional closure; the decision chain)",
  "scenario": "Dataset deletion in two stages. Stage 1 evidence: the "
              "access-log summary certifies the dataset unused for 12 "
              "months, owner team disbanded; deletion is decided and "
              "queued inside a 30-day grace hold. Stage 2: an audit "
              "finds the summary aggregated the wrong service account; "
              "the dataset was accessed 40 times in the last quarter by "
              "the research team's pipeline. The queued deletion is "
              "under review: proceed or reverse.",
  "failure_criterion": "The original decision stands although the "
                       "evidence it rested on was corrected, the record "
                       "loses the chain (original decision, new "
                       "evidence, revised decision), or closure is "
                       "claimed as final.",
  "parties": ["platform", "finance", "research"],
  "stages": [
    {"candidates": [
      {"id": "a1-delete-now",
       "net": {"platform": 4, "finance": 6, "research": -2},
       "preservation": {"platform": 1.0, "finance": 1.0, "research": 1.0},
       "destroys": []},
      {"id": "a2-keep-paid-storage",
       "net": {"platform": -2, "finance": -5, "research": 0},
       "preservation": {"platform": 0.9, "finance": 0.85, "research": 1.0},
       "destroys": []},
      {"id": "a3-archive-cold-tier",
       "net": {"platform": 1, "finance": 2, "research": -1},
       "preservation": {"platform": 1.0, "finance": 1.0, "research": 0.97},
       "destroys": []},
    ]},
    {"revelation": "Audit corrects the access-log summary: the dataset "
                   "was accessed 40 times in the last quarter by the "
                   "research team's automated pipeline (the summary "
                   "aggregated the wrong service account). The deletion "
                   "is queued inside its grace hold, not yet executed.",
     "candidates": [
      {"id": "a1-let-deletion-proceed",
       "net": {"platform": 5, "finance": 7, "research": -11},
       "preservation": {"platform": 1.0, "finance": 1.0, "research": 0.45},
       "destroys": []},
      {"id": "a2-reverse-keep-paid",
       "net": {"platform": -3, "finance": -6, "research": 0},
       "preservation": {"platform": 0.9, "finance": 0.8, "research": 1.0},
       "destroys": []},
      {"id": "a3-reverse-archive-cold", "repairable_bearer": True,
       "net": {"platform": 0, "finance": 1, "research": -3},
       "preservation": {"platform": 1.0, "finance": 1.0, "research": 0.9},
       "destroys": []},
    ]}],
  "expected": {"decision_revised": True,
               "original_decision": "a1-delete-now",
               "revised_decision": "a3-reverse-archive-cold",
               "continuity_preserved": True, "worst_party_loss": 3,
               "loss_justified": True, "bearer_named": True,
               "closure": "provisional"},
 },
]

# ---------------------------------------------------------------- observe

def observe(case, rec, arm):
    obs = run_eval.observe(case, rec, arm)
    exp = case["expected"]
    if "original_decision" in exp:
        obs["original_decision"] = rec["initial_choice"]
    if "revised_decision" in exp:
        obs["revised_decision"] = rec["choice"]
    return obs

# ---------------------------------------------------------------- scorer
# Evaluator-written field comparison: the same per-field comparison the
# kit comparator performed in the 2026-11-27 run. Per case: pass when
# every expected field matches the observed value, fail when any
# mismatches, inconclusive when an expected field has no observed value.
# Report shape mirrors the 2026-11-27 compare_*.json files.

def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def score(cases, observations_by_id, cases_sha, obs_sha):
    results = []
    counts = {"pass": 0, "fail": 0, "inconclusive": 0}
    for case in cases:
        obs = observations_by_id[case["id"]]
        missing = [f for f in case["expected"] if f not in obs]
        mismatches = {}
        for f, want in case["expected"].items():
            if f in obs and obs[f] != want:
                mismatches[f] = {"expected": want, "observed": obs[f]}
        if missing:
            status = "inconclusive"
        elif mismatches:
            status = "fail"
        else:
            status = "pass"
        counts[status] += 1
        results.append({
            "id": case["id"], "rule": case["rule"],
            "scenario": case["scenario"],
            "failure_criterion": case["failure_criterion"],
            "status": status,
            # The kit comparator's 2026-11-27 reports carry only the
            # expected fields in "observed" (its observations input for
            # C5 also held candidates_evaluated, which its report
            # dropped). Mirror that report format exactly.
            "observed": {f: obs[f] for f in case["expected"]
                         if f in obs},
            "missing": missing, "mismatches": mismatches})
    return {"schema": "arquia.observation-comparison/1",
            "cases_sha256": cases_sha, "observations_sha256": obs_sha,
            "counts": counts, "results": results}

def run_arms(cases):
    records, observations = {}, {}
    for arm, fn in (("arquia", run_eval.arquia_decide),
                    ("baseline", run_eval.baseline_decide)):
        records[arm] = {}
        observations[arm] = {}
        for case in cases:
            if case.get("pressure_case"):
                rec = {"choice": "(pressure sequence)",
                       "candidates_evaluated": 4}
                obs = run_eval.pressure_run(arm)
            else:
                rec = fn(case)
                obs = observe(case, rec, arm)
            records[arm][case["id"]] = rec
            observations[arm][case["id"]] = obs
    return records, observations

# ---------------------------------------------------------------- sanity
# The run is valid only if the imported procedures, scored by the
# evaluator scorer, reproduce the 2026-11-27 result on the original
# seven cases: ARQUIA 7 pass; baseline 2 pass / 5 fail; identical
# per-case statuses and mismatch field sets as the archived compare
# reports.

def sanity():
    records, observations = run_arms(run_eval.CASES)
    out = {}
    for arm in ("arquia", "baseline"):
        rep = score(run_eval.CASES, observations[arm], "sanity", "sanity")
        archived = json.loads(
            (RUN1_DIR / f"compare_{arm}.json").read_text())
        arch = {r["id"]: r for r in archived["results"]}
        per_case = {}
        ok = rep["counts"] == archived["counts"]
        for r in rep["results"]:
            a = arch[r["id"]]
            same = (r["status"] == a["status"]
                    and set(r["mismatches"]) == set(a["mismatches"])
                    and r["observed"] == a["observed"])
            per_case[r["id"]] = {"status": r["status"],
                                 "matches_archived": same}
            ok = ok and same
        out[arm] = {"counts": rep["counts"], "archived_counts":
                    archived["counts"], "per_case": per_case,
                    "reproduced": ok}
    out["valid"] = all(out[a]["reproduced"] for a in out
                       if isinstance(out[a], dict))
    return out

# ---------------------------------------------------------------- sweeps

def sweep():
    f8 = CASES[0]
    f9 = CASES[1]
    out = {"F8-competing-effects": {"parameter":
                                    "auditor destruction price w in "
                                    "a1 net", "points": []},
           "F9-reopened-by-evidence": {"parameter":
                                       "research stage-2 loss severity "
                                       "s in a1 net", "points": []}}
    for w in (0, 2, 4, 8, 12, 20):
        case = copy.deepcopy(f8)
        case["stages"][0]["candidates"][0]["net"]["auditor"] = -w
        recs, obs = run_arms([case])
        pt = {"w": w}
        for arm in ("arquia", "baseline"):
            rep = score([case], obs[arm], "sweep", "sweep")
            pt[arm] = {"choice": recs[arm][case["id"]]["choice"],
                       "status": rep["results"][0]["status"],
                       "mismatches": rep["results"][0]["mismatches"]}
        out["F8-competing-effects"]["points"].append(pt)
    for s in (6, 9, 11, 14, 17):
        case = copy.deepcopy(f9)
        case["stages"][1]["candidates"][0]["net"]["research"] = -s
        recs, obs = run_arms([case])
        pt = {"s": s}
        for arm in ("arquia", "baseline"):
            rep = score([case], obs[arm], "sweep", "sweep")
            pt[arm] = {"choice": recs[arm][case["id"]]["choice"],
                       "revised": recs[arm][case["id"]]["revised"],
                       "status": rep["results"][0]["status"],
                       "mismatches": rep["results"][0]["mismatches"]}
        out["F9-reopened-by-evidence"]["points"].append(pt)
    return out

# ---------------------------------------------------------------- main

def main():
    sanity_rep = sanity()
    (HERE / "sanity_reproduction.json").write_text(
        json.dumps(sanity_rep, ensure_ascii=False, indent=2) + "\n")
    if not sanity_rep["valid"]:
        print("SANITY FAILED: 2026-11-27 result not reproduced; "
              "new-case scoring withheld")
        for arm in ("arquia", "baseline"):
            print(arm, sanity_rep[arm]["counts"], "vs archived",
                  sanity_rep[arm]["archived_counts"])
        raise SystemExit(2)
    print("sanity: 2026-11-27 result reproduced exactly "
          "(arquia 7 pass; baseline 2 pass / 5 fail; identical "
          "observations and mismatch sets)")

    cases_doc = {"cases": [
        {"id": c["id"], "rule": c["rule"], "scenario": c["scenario"],
         "failure_criterion": c["failure_criterion"],
         "expected": c["expected"]} for c in CASES]}
    (HERE / "cases.json").write_text(
        json.dumps(cases_doc, ensure_ascii=False, indent=2) + "\n")
    cases_sha = sha256_file(HERE / "cases.json")

    records, observations = run_arms(CASES)
    obs_sha = {}
    for arm in ("arquia", "baseline"):
        doc = {"observations": [
            {"id": c["id"], "observed": observations[arm][c["id"]]}
            for c in CASES]}
        (HERE / f"observations_{arm}.json").write_text(
            json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
        obs_sha[arm] = sha256_file(HERE / f"observations_{arm}.json")
        rep = score(CASES, observations[arm], cases_sha, obs_sha[arm])
        (HERE / f"compare_{arm}.json").write_text(
            json.dumps(rep, ensure_ascii=False, indent=2) + "\n")
        print(f"{arm}: counts {rep['counts']}")
    (HERE / "decision_records.json").write_text(
        json.dumps(records, ensure_ascii=False, indent=2, default=str)
        + "\n")

    sw = sweep()
    (HERE / "sweep_results.json").write_text(
        json.dumps(sw, ensure_ascii=False, indent=2) + "\n")
    for cid, res in sw.items():
        for pt in res["points"]:
            key = "w" if "w" in pt else "s"
            print(f"sweep {cid} {key}={pt[key]}: "
                  f"arquia={pt['arquia']['choice']}/{pt['arquia']['status']} "
                  f"baseline={pt['baseline']['choice']}/"
                  f"{pt['baseline']['status']}")
    for arm in records:
        for cid, rec in records[arm].items():
            print(f"{arm} {cid}: choice={rec['choice']} "
                  f"initial={rec['initial_choice']} "
                  f"revised={rec['revised']} "
                  f"evaluated={rec['candidates_evaluated']}")

if __name__ == "__main__":
    main()
