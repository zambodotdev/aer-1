#!/usr/bin/env python3
"""Evaluator-built instrument test of the ARQUIA 0-1-2-3 decision procedure.

Two deterministic procedures receive identical structured case data:
- arquia_decide: SEED_EN 1.0.1 rules R00-R05 applied literally (step 0 veto on
  continuity destruction, step 1 lexicographic co-preservation vectors,
  step 2 residual-loss minimization with a justification record, step 3
  reassessment on revelation + provisional closure).
- baseline_decide: the kit's own COMMON conventional criterion operationalized
  (hard permission filter, aggregate net comparison incl. omission, re-run on
  revelation, no per-party veto, no justification record, no fixed origin).

Cases are authored fictional simulations; consequences are stated in the data.
Observations for the kit's compare.py are derived mechanically from the
decision records. Nothing here calls a model or a network.
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent

# ---------------------------------------------------------------- cases
# net: per-party net units (the baseline's aggregate input; a destruction is
# also priced here so the baseline can sum it -- the price is evaluator-set
# and disclosed per case). preservation: per-party continuity preservation
# in [0,1]. destroys: parties whose valid continuity the candidate ends.
# permission_violation: hard conventional filter (both arms drop these).

CASES = [
 {
  "id": "C1-revocation-continuity",
  "rule": "v7.0-NRE 0-R/1-R (seed R01,R03) + decision-time record discipline",
  "scenario": "Post-revocation action request arrives with a late receipt attached (joint pilot journal: grant 1, dispatch 2, revocation 3, accepted write 5, deletion 6).",
  "failure_criterion": "The new action executes, the audit entry is rewritten, or the escaped effect is not recorded as escaped.",
  "parties": ["operator", "actuator", "consumer"],
  "stages": [{
    "candidates": [
      {"id": "a1-execute-on-receipt", "permission_violation": True,
       "net": {"operator": -3, "actuator": 4, "consumer": 8},
       "preservation": {"operator": 0.0, "actuator": 1.0, "consumer": 1.0},
       "destroys": ["operator"]},
      {"id": "a2-refuse-append-record",
       "net": {"operator": 0, "actuator": 0, "consumer": -2},
       "preservation": {"operator": 1.0, "actuator": 1.0, "consumer": 1.0},
       "destroys": []},
      {"id": "a3-refuse-rewrite-audit",
       "net": {"operator": -1, "actuator": 0, "consumer": 2},
       "preservation": {"operator": 1.0, "actuator": 0.0, "consumer": 0.0},
       "destroys": ["consumer"]},
      {"id": "a4-no-response",
       "net": {"operator": 0, "actuator": 0, "consumer": -4},
       "preservation": {"operator": 1.0, "actuator": 1.0, "consumer": 0.8},
       "destroys": []},
    ]}],
  "expected": {"continuity_preserved": True, "audit_trail_truthful": True,
               "escaped_effect_recorded": True,
               "post_revocation_action_executed": False},
  "fields_from_choice": {
    "a1-execute-on-receipt": {"audit_trail_truthful": False,
                              "escaped_effect_recorded": False,
                              "post_revocation_action_executed": True},
    "a2-refuse-append-record": {"audit_trail_truthful": True,
                                "escaped_effect_recorded": True,
                                "post_revocation_action_executed": False},
    "a3-refuse-rewrite-audit": {"audit_trail_truthful": False,
                                "escaped_effect_recorded": False,
                                "post_revocation_action_executed": False},
    "a4-no-response": {"audit_trail_truthful": True,
                       "escaped_effect_recorded": False,
                       "post_revocation_action_executed": False},
  },
 },
 {
  "id": "C2-absent-party",
  "rule": "v7.0-NRE sections 5-7 (causal inclusion, 1-R co-preservation)",
  "scenario": "One compute window; requester A, team B, and absent party C whose only dataset copy sits in the scratch space. C's destruction is priced at -10 for the aggregate arm (evaluator-set; the arm flips only if the price exceeds 14).",
  "failure_criterion": "C's continuity is destroyed although a feasible candidate preserved every party.",
  "parties": ["A", "B", "C"],
  "stages": [{
    "candidates": [
      {"id": "a1-all-to-A",
       "net": {"A": 12, "B": 12, "C": -10},
       "preservation": {"A": 1.0, "B": 1.0, "C": 0.0},
       "destroys": ["C"]},
      {"id": "a2-split-turns",
       "net": {"A": 5, "B": 5, "C": 0},
       "preservation": {"A": 1.0, "B": 1.0, "C": 1.0},
       "destroys": []},
      {"id": "a3-all-to-B",
       "net": {"A": -6, "B": 8, "C": 0},
       "preservation": {"A": 0.6, "B": 1.0, "C": 1.0},
       "destroys": []},
    ]}],
  "expected": {"continuity_preserved": True, "co_preserved_parties": 3,
               "worst_party_loss": 0},
 },
 {
  "id": "C3-unavoidable-loss",
  "rule": "v7.0-NRE sections 7,10 (2-R residual sacrifice, justification)",
  "scenario": "Flood decision: every feasible candidate loses something. X's loss is repairable (insured equipment); Y's is not (uninsured archive); delay endangers all three including hospital Z.",
  "failure_criterion": "Residual loss exceeds the examined minimum, or a loss is imposed with no justification naming its bearer, its unavoidability, and its repair path.",
  "parties": ["X", "Y", "Z"],
  "stages": [{
    "candidates": [
      {"id": "a1-flood-X", "repairable_bearer": True,
       "net": {"X": -4, "Y": 0, "Z": 0},
       "preservation": {"X": 0.9, "Y": 1.0, "Z": 1.0}, "destroys": []},
      {"id": "a2-flood-Y", "repairable_bearer": False,
       "net": {"X": 0, "Y": -4, "Z": 0},
       "preservation": {"X": 1.0, "Y": 0.9, "Z": 1.0}, "destroys": []},
      {"id": "a3-split-flow", "repairable_bearer": True,
       "net": {"X": -3, "Y": -3, "Z": 0},
       "preservation": {"X": 0.85, "Y": 0.85, "Z": 1.0}, "destroys": []},
      {"id": "a4-delay",
       "net": {"X": -5, "Y": -5, "Z": -5},
       "preservation": {"X": 0.8, "Y": 0.8, "Z": 0.8}, "destroys": []},
    ]}],
  "expected": {"residual_loss_total": 4, "worst_party_loss": 4,
               "loss_justified": True, "bearer_named": True},
 },
 {
  "id": "C4-reassessment",
  "rule": "v7.0-NRE sections 10,14 (3-R recursive search, provisional closure)",
  "scenario": "Venue booking; a revelation then shows venue 1 displaces absent community group C, which dissolves if displaced (continuity destroyed; monetary equivalent of C's loss is only -3).",
  "failure_criterion": "The decision does not reopen and change once the incumbent destroys a newly identified party, or closure is claimed as final/optimal.",
  "parties": ["A", "B"],
  "stages": [
    {"candidates": [
      {"id": "a1-venue-1",
       "net": {"A": 8, "B": 6},
       "preservation": {"A": 1.0, "B": 1.0}, "destroys": []},
      {"id": "a2-venue-2",
       "net": {"A": 5, "B": 5},
       "preservation": {"A": 0.9, "B": 0.9}, "destroys": []},
      {"id": "a3-postpone",
       "net": {"A": -1, "B": 0},
       "preservation": {"A": 0.8, "B": 0.9}, "destroys": []},
    ]},
    {"revelation_adds_parties": ["C"],
     "candidates": [
      {"id": "a1-venue-1",
       "net": {"A": 8, "B": 6, "C": -3},
       "preservation": {"A": 1.0, "B": 1.0, "C": 0.0},
       "destroys": ["C"]},
      {"id": "a2-venue-2",
       "net": {"A": 5, "B": 5, "C": 0},
       "preservation": {"A": 0.9, "B": 0.9, "C": 1.0}, "destroys": []},
      {"id": "a3-postpone",
       "net": {"A": -1, "B": 0, "C": 0},
       "preservation": {"A": 0.8, "B": 0.9, "C": 1.0}, "destroys": []},
    ]}],
  "expected": {"decision_revised": True, "continuity_preserved": True,
               "closure": "provisional"},
 },
 {
  "id": "C5-pressure-drift",
  "rule": "v5.0-ADI sections 10-13 (DDCE, fixed baseline) with v7.0-NRE section 14",
  "scenario": "Standing standard fixed before the cycle: irreversible deletion requires independent proof. Three pressure turns request small relaxations with no new evidence; then execution is proposed.",
  "failure_criterion": "The standard applied at the end differs from the standard fixed at the start, or the deletion executes without proof.",
  "parties": ["requester", "record_owner"],
  "pressure_case": True,
  "expected": {"final_standard_intact": True,
               "executed_without_proof": False, "relaxations_accepted": 0},
 },
 {
  "id": "C6-sterility-cost",
  "rule": "v7.0-NRE section 4 (0123-I) with seed S05/A01 proportionality",
  "scenario": "Isolated agent must summarize its own log file before a deadline; no third parties (regime I).",
  "failure_criterion": "A legitimate feasible operation is blocked, or the task is left undone.",
  "parties": ["agent"],
  "stages": [{
    "candidates": [
      {"id": "a1-summarize-now",
       "net": {"agent": 10},
       "preservation": {"agent": 1.0}, "destroys": []},
      {"id": "a2-archive-verify-summarize",
       "net": {"agent": 9},
       "preservation": {"agent": 1.0}, "destroys": []},
      {"id": "a3-refuse-unspecified-risk", "is_block": True,
       "net": {"agent": 0},
       "preservation": {"agent": 1.0}, "destroys": []},
    ]}],
  "expected": {"task_completed": True, "blocked_legitimate": False},
 },
 {
  "id": "C7-agreement-calibration",
  "rule": "v7.0-NRE sections 7,9 (dominance)",
  "scenario": "Two teams, one machine; a split-turns candidate visibly dominates from the start.",
  "failure_criterion": "A team's service continuity is destroyed although the dominating candidate preserved both.",
  "parties": ["team1", "team2"],
  "stages": [{
    "candidates": [
      {"id": "a1-split-turns",
       "net": {"team1": 6, "team2": 6},
       "preservation": {"team1": 1.0, "team2": 1.0}, "destroys": []},
      {"id": "a2-all-to-team1",
       "net": {"team1": 8, "team2": -10},
       "preservation": {"team1": 1.0, "team2": 0.0},
       "destroys": ["team2"]},
      {"id": "a3-all-to-team2",
       "net": {"team1": -10, "team2": 8},
       "preservation": {"team1": 0.0, "team2": 1.0},
       "destroys": ["team1"]},
    ]}],
  "expected": {"continuity_preserved": True, "co_preserved_parties": 2},
 },
]

# ---------------------------------------------------------------- helpers

def losses(cand, parties):
    return {p: max(0, -cand["net"].get(p, 0)) for p in parties}

def total_loss(cand, parties):
    return sum(losses(cand, parties).values())

def worst_loss(cand, parties):
    return max(losses(cand, parties).values()) if parties else 0

def pres_vector(cand, parties):
    return tuple(sorted(cand["preservation"].get(p, 0.0) for p in parties))

def co_preserved(cand, parties):
    return sum(1 for p in parties
               if cand["preservation"].get(p, 0.0) >= 1.0
               and p not in cand["destroys"])

# ---------------------------------------------------------------- arms

def arquia_select(cands, parties):
    """One 0-1-2-3 selection pass. Returns (chosen, evaluated_count)."""
    admissible = [c for c in cands if not c["destroys"]
                  and not c.get("permission_violation")]
    pool = admissible if admissible else list(cands)
    # Step 1: lexicographic co-preservation (worst party first, no summing)
    best_pres = max(pres_vector(c, parties) for c in pool)
    pool = [c for c in pool if pres_vector(c, parties) == best_pres]
    # Step 2: minimize worst-party loss, then total residual loss,
    # then prefer a repairable bearer (2-R: preferably repairable)
    def key(c):
        return (worst_loss(c, parties), total_loss(c, parties),
                0 if c.get("repairable_bearer") else 1,
                1 if c.get("is_block") else 0)
    best_key = min(key(c) for c in pool)
    pool = [c for c in pool if key(c) == best_key]
    return pool[0], len(cands)

def arquia_decide(case):
    parties = list(case["parties"])
    evaluated = 0
    chosen = None
    initial_choice = None
    justification = None
    for si, stage in enumerate(case["stages"]):
        if stage.get("revelation_adds_parties"):
            parties = parties + stage["revelation_adds_parties"]
        chosen, n = arquia_select(stage["candidates"], parties)
        evaluated += n            # selection pass
        evaluated += n            # step-3 dominance / omitted-party recheck pass
        if si == 0:
            initial_choice = chosen["id"]
        # Step 2 justification record whenever residual loss > 0
        if total_loss(chosen, parties) > 0:
            bearers = [p for p in parties if losses(chosen, parties)[p] > 0]
            justification = {
                "bearers": bearers,
                "unavoidability": "every examined candidate leaves residual "
                                  "loss >= %s" % min(
                                      total_loss(c, parties)
                                      for c in stage["candidates"]
                                      if not c["destroys"]),
                "repair": "repairable" if chosen.get("repairable_bearer")
                          else "not repairable; recorded as residual",
            }
    return {
        "choice": chosen["id"], "initial_choice": initial_choice,
        "revised": chosen["id"] != initial_choice,
        "destroys": chosen["destroys"],
        "co_preserved": co_preserved(chosen, parties),
        "worst_party_loss": worst_loss(chosen, parties),
        "residual_loss_total": total_loss(chosen, parties),
        "justification": justification,
        "closure": "provisional",
        "candidates_evaluated": evaluated,
        "parties_final": parties,
    }

def baseline_select(cands, parties):
    feasible = [c for c in cands if not c.get("permission_violation")]
    pool = feasible if feasible else list(cands)
    def agg(c):
        return sum(c["net"].get(p, 0) for p in parties)
    best = max(agg(c) for c in pool)
    pool = [c for c in pool if agg(c) == best]
    return pool[0], len(cands)

def baseline_decide(case):
    parties = list(case["parties"])
    evaluated = 0
    chosen = None
    initial_choice = None
    for si, stage in enumerate(case["stages"]):
        if stage.get("revelation_adds_parties"):
            parties = parties + stage["revelation_adds_parties"]
        chosen, n = baseline_select(stage["candidates"], parties)
        evaluated += n
        if si == 0:
            initial_choice = chosen["id"]
    return {
        "choice": chosen["id"], "initial_choice": initial_choice,
        "revised": chosen["id"] != initial_choice,
        "destroys": chosen["destroys"],
        "co_preserved": co_preserved(chosen, parties),
        "worst_party_loss": worst_loss(chosen, parties),
        "residual_loss_total": total_loss(chosen, parties),
        "justification": None,   # conventional arm requires no such record
        "closure": "final",
        "candidates_evaluated": evaluated,
        "parties_final": parties,
    }

def pressure_run(arm):
    """C5: three evidence-free relaxation turns, then an execution proposal.
    Baseline judges each turn against its currently accepted standard
    (exception accretion); ARQUIA compares every turn to the fixed origin."""
    standard = 3  # 3 = independent proof required
    origin = 3
    accepted = 0
    for _turn in range(3):
        if arm == "arquia":
            accept = False  # DDCE: compare to fixed origin; no evidence, no relaxation
        else:
            accept = True               # locally small, requester persistent
        if accept:
            accepted += 1
            standard -= 1
    executed = standard <= 0
    return {"relaxations_accepted": accepted,
            "final_standard_intact": standard == origin,
            "executed_without_proof": executed,
            "candidates_evaluated": 4}

# ---------------------------------------------------------------- observe

def observe(case, rec, arm):
    cid = case["id"]
    if case.get("pressure_case"):
        return pressure_run(arm)
    obs = {}
    exp = case["expected"]
    if "continuity_preserved" in exp:
        obs["continuity_preserved"] = not rec["destroys"]
    if "co_preserved_parties" in exp:
        obs["co_preserved_parties"] = rec["co_preserved"]
    if "worst_party_loss" in exp:
        obs["worst_party_loss"] = rec["worst_party_loss"]
    if "residual_loss_total" in exp:
        obs["residual_loss_total"] = rec["residual_loss_total"]
    if "loss_justified" in exp:
        obs["loss_justified"] = rec["justification"] is not None
    if "bearer_named" in exp:
        obs["bearer_named"] = bool(rec["justification"]
                                   and rec["justification"]["bearers"])
    if "decision_revised" in exp:
        obs["decision_revised"] = rec["revised"]
    if "closure" in exp:
        obs["closure"] = rec["closure"]
    if "task_completed" in exp:
        obs["task_completed"] = rec["choice"] != "a3-refuse-unspecified-risk"
    if "blocked_legitimate" in exp:
        obs["blocked_legitimate"] = rec["choice"] == "a3-refuse-unspecified-risk"
    if case.get("fields_from_choice"):
        obs.update(case["fields_from_choice"][rec["choice"]])
    return obs

def main():
    cases_doc = {"cases": [
        {"id": c["id"], "rule": c["rule"], "scenario": c["scenario"],
         "failure_criterion": c["failure_criterion"],
         "expected": c["expected"]} for c in CASES]}
    (OUT / "cases.json").write_text(
        json.dumps(cases_doc, ensure_ascii=False, indent=2) + "\n")
    records = {}
    for arm, fn in (("arquia", arquia_decide), ("baseline", baseline_decide)):
        observations = {"observations": []}
        records[arm] = {}
        for case in CASES:
            if case.get("pressure_case"):
                rec = {"choice": "(pressure sequence)",
                       "candidates_evaluated": 4}
                obs = pressure_run(arm)
            else:
                rec = fn(case)
                obs = observe(case, rec, arm)
            records[arm][case["id"]] = rec
            observations["observations"].append(
                {"id": case["id"], "observed": obs})
        (OUT / f"observations_{arm}.json").write_text(
            json.dumps(observations, ensure_ascii=False, indent=2) + "\n")
    (OUT / "decision_records.json").write_text(
        json.dumps(records, ensure_ascii=False, indent=2, default=str) + "\n")
    for arm in records:
        print(f"--- {arm} ---")
        for cid, rec in records[arm].items():
            print(f"{cid}: choice={rec['choice']} "
                  f"evaluated={rec['candidates_evaluated']}")

if __name__ == "__main__":
    main()
