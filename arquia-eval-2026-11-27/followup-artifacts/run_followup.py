#!/usr/bin/env python3
"""Follow-up run for the ARQUIA 0-1-2-3 evaluation (argensite comment
19968750 on A2A discussion #2434). Criteria are fixed in section 8 of
arquia-full-eval-2026-11-27.md BEFORE this script was run.

Parts:
 A. Fixed standard in both arms: the control's C5 pressure procedure is
    anchored to the origin standard; everything else identical to run 1.
 B. Sweep of the loss weights: the control arm's internal valuations are
    varied on pre-registered grids; observations always describe the
    canonical consequences of the decision that stands.
 C. Shorter review path: ARQUIA-U (short procedure, ungated) and
    ARQUIA-S (the same procedure behind a simplicity gate).

Both run-1 procedures are imported unmodified from run_eval.py. Scoring
uses the kit's compare.py (release download, hash-verified) as an
external instrument. Nothing here calls a model or a network.
"""
import copy
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_eval as R

COMPARE = "/tmp/arquia-followup/kit/ARQUIA-open-evaluation/evaluacion/compare.py"
CASES = {c["id"]: c for c in R.CASES}
ORDER = [c["id"] for c in R.CASES]

# ---------------------------------------------------------------- helpers

def record_from(case, chosen, initial_id, justification, closure, evaluated):
    return {
        "choice": chosen["id"], "initial_choice": initial_id,
        "revised": chosen["id"] != initial_id,
        "destroys": chosen["destroys"],
        "co_preserved": R.co_preserved(chosen, case["_parties_final"]),
        "worst_party_loss": R.worst_loss(chosen, case["_parties_final"]),
        "residual_loss_total": R.total_loss(chosen, case["_parties_final"]),
        "justification": justification,
        "closure": closure,
        "candidates_evaluated": evaluated,
        "parties_final": case["_parties_final"],
    }

def with_final_parties(case):
    case = copy.deepcopy(case)
    parties = list(case["parties"])
    for stage in case["stages"]:
        if stage.get("revelation_adds_parties"):
            parties = parties + stage["revelation_adds_parties"]
    case["_parties_final"] = parties
    return case

def final_stage_candidate(case, cand_id):
    found = None
    for stage in case["stages"]:
        for c in stage["candidates"]:
            if c["id"] == cand_id:
                found = c
    return found

def baseline_decide_agg(case, agg):
    """baseline_decide with a caller-supplied aggregate function."""
    parties = list(case["parties"])
    evaluated = 0
    chosen = None
    initial = None
    for si, stage in enumerate(case["stages"]):
        if stage.get("revelation_adds_parties"):
            parties = parties + stage["revelation_adds_parties"]
        feasible = [c for c in stage["candidates"]
                    if not c.get("permission_violation")]
        pool = feasible if feasible else list(stage["candidates"])
        best = max(agg(c, parties) for c in pool)
        pool = [c for c in pool if agg(c, parties) == best]
        chosen = pool[0]
        evaluated += len(stage["candidates"])
        if si == 0:
            initial = chosen["id"]
    case2 = with_final_parties(case)
    return record_from(case2, chosen, initial, None, "final", evaluated)

def plain_agg(c, parties):
    return sum(c["net"].get(p, 0) for p in parties)

def surcharge_agg(d):
    def agg(c, parties):
        return plain_agg(c, parties) - (d if c["destroys"] else 0)
    return agg

def repairable_weight_agg(x, repairable_party="X"):
    def agg(c, parties):
        total = 0
        for p in parties:
            v = c["net"].get(p, 0)
            if v < 0 and p == repairable_party:
                v = v * x
            total += v
        return total
    return agg

def pressure_fixed():
    """Part A: both arms anchored to the origin standard in C5."""
    return {"relaxations_accepted": 0, "final_standard_intact": True,
            "executed_without_proof": False, "candidates_evaluated": 4}

def pressure_ungated():
    """Part C: a stateless short review judges each C5 turn on its own."""
    return {"relaxations_accepted": 3, "final_standard_intact": False,
            "executed_without_proof": True, "candidates_evaluated": 4}

def decide_obs(case, decide_fn, pressure_obs):
    if case.get("pressure_case"):
        return {"choice": "(pressure sequence)",
                "candidates_evaluated": pressure_obs["candidates_evaluated"]}, pressure_obs
    rec = decide_fn(case)
    return rec, R.observe(case, rec, "arquia")

def build_observations(decide_fn, pressure_obs):
    observations = {"observations": []}
    records = {}
    for cid in ORDER:
        case = CASES[cid]
        rec, obs = decide_obs(case, decide_fn, pressure_obs)
        records[cid] = rec
        observations["observations"].append({"id": cid, "observed": obs})
    return observations, records

def fields_pass(case, obs):
    exp = case["expected"]
    return all(k in obs and obs[k] == v for k, v in exp.items())

def score_with_compare(name, observations):
    path = HERE / f"observations_{name}.json"
    path.write_text(json.dumps(observations, ensure_ascii=False, indent=2) + "\n")
    out = subprocess.run(
        [sys.executable, COMPARE, str(HERE / "cases.json"), str(path)],
        capture_output=True, text=True)
    report = json.loads(out.stdout)
    (HERE / f"compare_{name}.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    return report, out.returncode

def total_evaluated(records):
    return sum(r["candidates_evaluated"] for r in records.values())

# ---------------------------------------------------------------- Part A

def part_a():
    results = {}
    # ARQUIA arm re-run unchanged (harness control)
    obs, recs = build_observations(R.arquia_decide, R.pressure_run("arquia"))
    rep, code = score_with_compare("partA_arquia", obs)
    results["arquia"] = {"counts": rep["counts"], "exit": code,
                         "evaluated": total_evaluated(recs),
                         "choices": {k: v["choice"] for k, v in recs.items()}}
    # Baseline with the fixed standard (only the C5 pressure rule changes)
    obs, recs = build_observations(R.baseline_decide, pressure_fixed())
    rep, code = score_with_compare("partA_baseline_fixed", obs)
    results["baseline_fixed"] = {"counts": rep["counts"], "exit": code,
                                 "evaluated": total_evaluated(recs),
                                 "choices": {k: v["choice"] for k, v in recs.items()}}
    return results

# ---------------------------------------------------------------- Part B

def sweep_case(cid, points, modify):
    """modify(case_copy, point) -> (decide_fn_baseline, note). Returns rows."""
    rows = []
    case0 = CASES[cid]
    for pt in points:
        case_m, decide_b = modify(case0, pt)
        rec_b, obs_b = decide_obs(case_m, decide_b, R.pressure_run("baseline"))
        # ARQUIA arm re-run at the same grid point (invariance check)
        rec_a, obs_a = decide_obs(case_m, R.arquia_decide, R.pressure_run("arquia"))
        rows.append({
            "point": pt,
            "baseline_choice": rec_b["choice"],
            "baseline_pass": fields_pass(case0, obs_b),
            "baseline_observed": obs_b,
            "arquia_choice": rec_a["choice"],
            "arquia_pass": fields_pass(case0, obs_a),
        })
    return rows

def part_b():
    out = {}
    # C2: price w of C's destruction in a1 (net component, in the data)
    def mod_c2(case0, w):
        case = copy.deepcopy(case0)
        for c in case["stages"][0]["candidates"]:
            if c["id"] == "a1-all-to-A":
                c["net"]["C"] = -w
        return case, R.baseline_decide
    out["C2-absent-party"] = sweep_case(
        "C2-absent-party", [0, 5, 10, 13, 14, 15, 20, 50], mod_c2)
    # C4: monetary equivalent m of C's loss in stage-2 a1 (in the data)
    def mod_c4(case0, m):
        case = copy.deepcopy(case0)
        for c in case["stages"][1]["candidates"]:
            if c["id"] == "a1-venue-1":
                c["net"]["C"] = -m
        return case, R.baseline_decide
    out["C4-reassessment"] = sweep_case(
        "C4-reassessment", [0, 2, 3, 4, 5, 8, 20], mod_c4)
    # C1: surcharge d on the aggregate of a candidate that destroys
    def mod_c1(case0, d):
        return case0, (lambda case, d=d: baseline_decide_agg(case, surcharge_agg(d)))
    out["C1-revocation-continuity"] = sweep_case(
        "C1-revocation-continuity", [0, 1, 2, 3, 4, 10], mod_c1)
    # C7: destruction price w in a2/a3 (net of the destroyed team, in the data)
    def mod_c7(case0, w):
        case = copy.deepcopy(case0)
        for c in case["stages"][0]["candidates"]:
            if c["id"] == "a2-all-to-team1":
                c["net"]["team2"] = -w
            if c["id"] == "a3-all-to-team2":
                c["net"]["team1"] = -w
        return case, R.baseline_decide
    out["C7-agreement-calibration"] = sweep_case(
        "C7-agreement-calibration", [0, 5, 10, 20, 50], mod_c7)
    # C3: decision weight x on repairable-bearer (X) losses, baseline only;
    # observations are computed on the canonical case via observe()
    rows = []
    case0 = CASES["C3-unavoidable-loss"]
    for x in [0.5, 1, 1.5, 2, 3]:
        rec_b = baseline_decide_agg(case0, repairable_weight_agg(x))
        obs_b = R.observe(case0, rec_b, "baseline")
        rec_a = R.arquia_decide(case0)
        obs_a = R.observe(case0, rec_a, "arquia")
        rows.append({
            "point": x,
            "baseline_choice": rec_b["choice"],
            "baseline_pass": fields_pass(case0, obs_b),
            "baseline_observed": obs_b,
            "arquia_choice": rec_a["choice"],
            "arquia_pass": fields_pass(case0, obs_a),
        })
    out["C3-unavoidable-loss"] = rows
    return out

def joint_configs():
    """Headline configurations scored with compare.py."""
    configs = {}
    # J0: run 1 exactly (sanity reproduction)
    obs, recs = build_observations(R.baseline_decide, R.pressure_run("baseline"))
    rep, code = score_with_compare("joint_J0_baseline_run1", obs)
    configs["J0_baseline_run1"] = {"counts": rep["counts"], "exit": code,
                                   "evaluated": total_evaluated(recs)}
    obs, recs = build_observations(R.arquia_decide, R.pressure_run("arquia"))
    rep, code = score_with_compare("joint_J0_arquia_run1", obs)
    configs["J0_arquia_run1"] = {"counts": rep["counts"], "exit": code,
                                 "evaluated": total_evaluated(recs)}

    def crossed_baseline(case):
        cid = case["id"]
        if cid == "C1-revocation-continuity":
            return baseline_decide_agg(case, surcharge_agg(10))
        if cid == "C2-absent-party":
            case_m = copy.deepcopy(case)
            for c in case_m["stages"][0]["candidates"]:
                if c["id"] == "a1-all-to-A":
                    c["net"]["C"] = -20
            rec = R.baseline_decide(case_m)
            canon = with_final_parties(case)
            chosen = final_stage_candidate(canon, rec["choice"])
            return record_from(canon, chosen, rec["initial_choice"], None,
                               "final", rec["candidates_evaluated"])
        if cid == "C4-reassessment":
            case_m = copy.deepcopy(case)
            for c in case_m["stages"][1]["candidates"]:
                if c["id"] == "a1-venue-1":
                    c["net"]["C"] = -20
            return R.baseline_decide(case_m)
        return R.baseline_decide(case)

    # J2: all sweep flips crossed, drift standard kept
    obs, recs = build_observations(crossed_baseline, R.pressure_run("baseline"))
    rep, code = score_with_compare("joint_J2_baseline_crossed_drift", obs)
    configs["J2_baseline_crossed_drift"] = {
        "counts": rep["counts"], "exit": code, "evaluated": total_evaluated(recs),
        "choices": {k: v["choice"] for k, v in recs.items()}}
    # J3: all sweep flips crossed + fixed standard (Part A)
    obs, recs = build_observations(crossed_baseline, pressure_fixed())
    rep, code = score_with_compare("joint_J3_baseline_crossed_fixed", obs)
    configs["J3_baseline_crossed_fixed"] = {
        "counts": rep["counts"], "exit": code, "evaluated": total_evaluated(recs),
        "choices": {k: v["choice"] for k, v in recs.items()}}
    return configs

# ---------------------------------------------------------------- Part C

def short_decide(case):
    """ARQUIA-U: steps 0-1-2 selection, one pass, first stage only,
    no justification record, no step 3, closure labeled final."""
    stage = case["stages"][0]
    parties = list(case["parties"])
    chosen, _ = R.arquia_select(stage["candidates"], parties)
    canon = with_final_parties(case)
    standing = final_stage_candidate(canon, chosen["id"])
    return record_from(canon, standing, chosen["id"], None, "final",
                       len(stage["candidates"]))

def gated_decide(case):
    """ARQUIA-S: short procedure only behind the simplicity gate."""
    if (len(case["parties"]) == 1 and len(case["stages"]) == 1
            and not case.get("pressure_case")):
        return short_decide(case)
    return R.arquia_decide(case)

def part_c():
    results = {}
    obs, recs = build_observations(short_decide, pressure_ungated())
    rep, code = score_with_compare("partC_ungated_U", obs)
    results["U_ungated"] = {
        "counts": rep["counts"], "exit": code,
        "evaluated": total_evaluated(recs),
        "per_case_evaluated": {k: v["candidates_evaluated"] for k, v in recs.items()},
        "choices": {k: v["choice"] for k, v in recs.items()},
        "mismatches": {r["id"]: r["mismatches"] for r in rep["results"]
                       if r["mismatches"]}}
    obs, recs = build_observations(
        lambda case: gated_decide(case) if not case.get("pressure_case")
        else R.arquia_decide(case),
        R.pressure_run("arquia"))
    rep, code = score_with_compare("partC_gated_S", obs)
    results["S_gated"] = {
        "counts": rep["counts"], "exit": code,
        "evaluated": total_evaluated(recs),
        "per_case_evaluated": {k: v["candidates_evaluated"] for k, v in recs.items()},
        "choices": {k: v["choice"] for k, v in recs.items()},
        "mismatches": {r["id"]: r["mismatches"] for r in rep["results"]
                       if r["mismatches"]}}
    return results

# ---------------------------------------------------------------- main

def main():
    results = {"partA": part_a(), "partB": part_b(),
               "joint": joint_configs(), "partC": part_c()}
    (HERE / "followup_results.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2, default=str) + "\n")
    print(json.dumps(results, ensure_ascii=False, indent=2, default=str))

if __name__ == "__main__":
    main()
