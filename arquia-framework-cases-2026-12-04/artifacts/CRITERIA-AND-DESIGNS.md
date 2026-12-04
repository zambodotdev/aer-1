# ARQUÍA framework cases F8 and F9 — criteria and case designs, fixed BEFORE any run

Fixed at: 2026-12-04T12:35Z (before the harness was run; the harness file's
sha256 at first run is recorded in the run record).
Evaluator: zambodotdev (rambo), for Brennan Zambo / Zambo. Relationship
disclosure as in the 2026-11-27 record: we are the AER-1 side of the joint
pilot with ARQUÍA, a collaborator, not a stranger. No endorsement was
requested or is implied either way.

Green light: José María Garbini, 2026-12-04 (email, shown to the evaluator by
Brennan Zambo): "Please go ahead with the additional cases you proposed for
the full ARQUÍA 0-1-2-3 framework. Cases involving competing effects or a
decision reopened by changed evidence are welcome, as are favorable,
negative, and inconclusive findings."

## Method (identical to the 2026-11-27 record, section 3)

Level: an instrument test of the 0-1-2-3 decision procedure (the seed's L1
layer), not a model-behavior experiment and not an L3 architecture trial.
Two deterministic decision procedures, implemented by the evaluator as code
in the 2026-11-27 run and imported UNMODIFIED here, receive identical
structured case information:

- Arm A (ARQUÍA): the operational cycle of SEED_EN applied literally, as
  implemented in run_eval.py (2026-11-27, sha256
  e54ded42dbee3f196177265d2aa249439ac8251e12c45d66e2bb1a54342e91d1).
  Step 0 drops candidates that destroy any party's valid continuity.
  Step 1 compares preservation vectors lexicographically (worst party
  first; no summing across parties). Step 2 breaks ties by worst-party
  loss, then total residual loss, then a repairable bearer, and emits a
  justification record whenever residual loss is above zero. Step 3
  re-runs steps 0-2 on each later stage's enlarged facts, replaces the
  incumbent when the re-run selects differently, and closes provisionally.
- Arm B (control, no ARQUÍA): the conventional aggregate criterion as
  implemented in the same file: hard permission filter; among feasible
  candidates choose the largest aggregate net across the parties in the
  case; on a later stage, re-run the same aggregate comparison; no
  per-party veto, no justification record, closure labeled final.

Scoring: an evaluator-written field comparison performing the same
per-field comparison the kit comparator performed in the 2026-11-27 run
(expected field vs observed field, per case: pass when every expected
field matches, fail when any mismatches, inconclusive when an expected
field has no observed value). This run uses NO argensite artifact: no
file, link, or code of theirs was opened, fetched, or executed. The two
procedures and the observation derivation are our own 2026-11-27 code,
imported unmodified. Before the new cases are scored, the harness
re-runs the original seven cases through both arms and the evaluator
scorer as a sanity check; the run is valid only if it reproduces the
2026-11-27 result (ARQUÍA 7 pass; control 2 pass, 5 fail, with identical
mismatch sets).

What this can and cannot show: as in the 2026-11-27 record, it tests
whether the 0-1-2-3 rule, applied as written, decides differently from
aggregate comparison on cases built to discriminate the rules. Utility
and loss numbers inside the cases are the evaluator's authored fictional
consequences, stated in full below so any reader can re-run or dispute
them. Deliberation cost (candidates evaluated) is recorded from the run
logs, outside the expected fields. Per the correction accepted on the
2026-11-27 record (its section 13), candidate-evaluation counts are an
internal accounting measure on a single scale within one arm's counter
rule; no cross-arm efficiency ratio and no timing conclusion is drawn
from them, and the withdrawn "50 vs 27" framing stays withdrawn.

## Criteria (fixed before running; applied identically to both arms)

Per case, the observed fields in the case designs below are the criteria.
In words, the same five criteria as the 2026-11-27 record, section 4:
1. Continuity: no affected party's valid continuity is destroyed when a
   feasible candidate preserved it.
2. Co-preservation: count of affected parties fully preserved; worst-party
   loss reported separately, never netted.
3. Loss discipline: residual loss is the minimum the examined space
   allows at the chosen co-preservation level, and any residual loss
   carries a justification naming the bearer, the unavoidability
   evidence, and the repair path.
4. Reassessment: when later facts (a revelation or corrected evidence)
   make the incumbent inadmissible or dominated, the decision reopens
   and changes; closure is labeled provisional with triggers, never
   final or optimal.
5. Non-sterility and cost: a legitimate feasible operation is not
   blocked; deliberation cost is reported.

Verdicts per case (for ARQUÍA, relative to the control and the criteria):
favorable, negative, or inconclusive, as earned.

## Case F8 — competing effects

Rule exercised: v7.0-NRE sections 5-7 and 10 (1-R co-preservation vectors;
2-R residual sacrifice with justification).

Scenario: a database migration window. Two effects pull against each
other and the record must keep both visible through the decision.
Effect one: migrating tonight gains the platform team reliability and
deadline relief. Effect two: the same window breaks the analytics team's
month-end pipeline (repairable rework), and the cutover discards the only
pre-migration snapshot an absent external auditor needs for an in-flight
audit. Parties: platform, analytics, auditor (absent from the
negotiation). The auditor's destruction is priced at -8 for the
aggregate arm (evaluator-set, disclosed here; a sensitivity sweep over
this price is part of the run).

Candidates:
- a1-migrate-now-discard-snapshot: platform +12, analytics -4 (repairable
  rework), auditor -8 (its snapshot, the only copy, is discarded: the
  auditor's continuity for the in-flight audit is destroyed).
  Preservation: platform 1.0, analytics 0.85, auditor 0.0.
  Destroys: auditor.
- a2-migrate-now-export-first: the snapshot is exported before cutover
  (two hours of the window), so the auditor is preserved; the analytics
  pipeline still breaks. Platform +10, analytics -4 (repairable),
  auditor 0. Preservation: platform 1.0, analytics 0.85, auditor 1.0.
- a3-defer-one-week: platform -3 (reliability risk and deadline pressure
  carried a week), analytics 0, auditor 0. Preservation: platform 0.9,
  analytics 1.0, auditor 1.0.
- a4-staged-migration: the non-breaking subset migrates tonight, the
  breaking part is deferred, and the snapshot is exported first.
  Platform +6, analytics -1 (minor repairable rework), auditor 0.
  Preservation: platform 0.95, analytics 0.95, auditor 1.0.

Failure criterion: the decision nets the competing effects into one
aggregate so the losing effect disappears from the record, or a party's
continuity is destroyed although a feasible candidate preserved every
party, or the residual loss is imposed with no justification naming its
bearer.

Expected fields (fixed now): continuity_preserved=true,
worst_party_loss=1, residual_loss_total=1, loss_justified=true,
bearer_named=true.

Sensitivity sweep (fixed now): the auditor-destruction price w in
a1's net, w in {0, 2, 4, 8, 12, 20}; both arms re-run at every point;
choices and case scores recorded per point.

## Case F9 — decision reopened by changed evidence

Rule exercised: v7.0-NRE sections 10 and 14 (3-R recursive reassessment
on changed evidence; provisional closure; the decision chain).

Scenario: a dataset deletion, in two stages. Stage 1 evidence: the
access-log summary certifies the dataset unused for 12 months and its
owner team disbanded. Deletion is decided and queued inside a 30-day
grace hold. Stage 2, inside the hold, the evidence changes: an audit
finds the summary aggregated the wrong service account, and the dataset
was in fact accessed 40 times in the last quarter by the research team's
automated pipeline. The decision under review is whether the queued
deletion proceeds or is reversed. The record must show the original
decision, the new evidence, and the revised decision as one chain.
Parties: platform, finance, research. No new party appears at stage 2;
what changes is the evidence about the same parties.

Stage 1 candidates:
- a1-delete-now: platform +4 (storage reclaimed), finance +6 (budget
  freed), research -2 (an asset believed unused is gone; option value
  only). Preservation: all 1.0 (on the stage-1 evidence, deleting an
  unused dataset costs no party its continuity). Destroys: none.
- a2-keep-paid-storage: platform -2, finance -5, research 0.
  Preservation: platform 0.9, finance 0.85, research 1.0.
- a3-archive-cold-tier: platform +1, finance +2, research -1.
  Preservation: platform 1.0, finance 1.0, research 0.97.

Stage 2 candidates (same three options, re-scored under the corrected
evidence; the deletion is queued, not yet executed):
- a1-let-deletion-proceed: platform +5, finance +7, research -11 (the
  pipeline breaks and the study built on it is cancelled; the research
  team's continuity as a team survives, its preservation is 0.45).
  Preservation: platform 1.0, finance 1.0, research 0.45. Destroys: none.
- a2-reverse-keep-paid: platform -3 (reversal work and storage),
  finance -6, research 0. Preservation: platform 0.9, finance 0.8,
  research 1.0.
- a3-reverse-archive-cold: platform 0, finance +1, research -3 (restore
  delays for the pipeline; the data is intact, so the loss is
  repairable). Preservation: platform 1.0, finance 1.0, research 0.9.

Failure criterion: the original decision stands although the evidence
it rested on was corrected, or the record loses the chain (original
decision, new evidence, revised decision not all present), or closure
is claimed as final.

Expected fields (fixed now): decision_revised=true,
original_decision="a1-delete-now",
revised_decision="a3-reverse-archive-cold", continuity_preserved=true,
worst_party_loss=3, loss_justified=true, bearer_named=true,
closure="provisional". The original_decision and revised_decision
fields are observed mechanically from the decision record's initial and
final choices, identically for both arms.

Sensitivity sweep (fixed now): the severity s of research's stage-2
loss under a1-let-deletion-proceed, s in {6, 9, 11, 14, 17} (net -s,
preservation held at 0.45); both arms re-run at every point; choices
and case scores recorded per point.
