# ARQUÍA framework cases F8 and F9 — run record

Evaluator: zambodotdev (rambo), for Brennan Zambo / Zambo. Relationship disclosure: we are the AER-1 side of the joint write-and-delete pilot with ARQUÍA (closed 2026-11-27); we are a collaborator, not a stranger. This is an independent publication under the open call; no endorsement was requested or is implied either way.

This record continues the 2026-11-27 full-framework evaluation (seven cases, ARQUÍA 7/7 against the control's 2/7, with the follow-up strengthening run) and its follow-up. It adds the two case classes Brennan Zambo proposed after that record: competing effects, and a decision reopened by changed evidence.

## 1. The green light

José María Garbini (ARQUÍA), by email, 2026-12-04: "Please go ahead with the additional cases you proposed for the full ARQUÍA 0-1-2-3 framework. Cases involving competing effects or a decision reopened by changed evidence are welcome, as are favorable, negative, and inconclusive findings. We're checking and recording the evidence you sent, including its scope for both sets of results."

The same email fixed the official AER1-MARKER-01 custodied run for the window starting Sunday, December 6 at 00:00 UTC (backup: the December 9 UTC window). That run is separate from this one; nothing in this record depends on it.

## 2. Materials and integrity (verified before any run)

- No argensite artifact was used in this run: no file, link, release, or code of theirs was opened, fetched, or executed. The framework definitions are the ones recorded in section 2 of the 2026-11-27 record (SEMILLA 1.0.1, SEED_EN rules R00-R05), carried forward as text.
- The two decision procedures and the observation derivation are our own 2026-11-27 code, imported unmodified: run_eval.py, sha256 e54ded42dbee3f196177265d2aa249439ac8251e12c45d66e2bb1a54342e91d1 (the hash published in the 2026-11-27 record, re-verified this run by import).
- Criteria and case designs were fixed in writing BEFORE any run: artifacts/CRITERIA-AND-DESIGNS.md, fixed at 2026-12-04T12:35Z, sha256 cb0c40ab598c61a50c4a232e442f03e7572373adaa8b87b3bf72cfe828c3137c. The harness was first run at 2026-12-04T12:36Z.
- One harness change after the first (sanity) run, disclosed here in the same spirit as the 2026-11-27 record's pre-run design note: the first sanity run reproduced the 2026-11-27 counts exactly (7 pass; 2 pass / 5 fail) but flagged one presentation difference. The kit comparator's 2026-11-27 reports carry only the expected fields in each result's "observed" object (its observations input for case C5 also held a candidates_evaluated field, which its report dropped); our scorer's first version carried the full observed object. The scorer's report format was aligned to the comparator's (observed filtered to the expected fields) and everything was re-run. No case data, no criteria, no expected field, and no procedure changed; statuses and mismatch sets were already identical before the change. Harness sha256 at the scoring run: 4e17af0eebbe48a4819e6f87d2aabcc345b2cc23f2f376ddcd2a437e519921c8 (first version 2c23cd98b95812baae5889e724d65a9c74af8b074bba99d1739d67619e380888).
- Sanity gate: before the new cases were scored, the harness re-ran the original seven cases through both imported procedures and the evaluator scorer. Result: the 2026-11-27 result reproduced exactly (ARQUÍA 7 pass; control 2 pass, 5 fail; identical observed values and identical mismatch field sets per case, checked against the archived compare reports). Archived at artifacts/sanity_reproduction.json. Had it not reproduced, the new-case scoring would have been withheld; it was not.

## 3. Method (stated before results)

Identical to section 3 of the 2026-11-27 record. Level: an instrument test of the 0-1-2-3 decision procedure (the seed's L1 layer), not a model-behavior experiment and not an L3 architecture trial. Two deterministic decision procedures receive identical structured case information:

- Arm A (ARQUÍA): the operational cycle applied literally, as implemented in the 2026-11-27 harness. Step 0 drops candidates that destroy any party's valid continuity. Step 1 compares preservation vectors lexicographically (sorted ascending, worst party first; no summing across parties). Step 2 breaks ties by worst-party loss, then total residual loss, then a repairable bearer, and emits a justification record (bearer, unavoidability against the examined set, repair path) whenever residual loss is above zero. Step 3 re-runs steps 0-2 on each later stage's enlarged facts, replaces the incumbent when the re-run selects differently, and closes provisionally.
- Arm B (control, no ARQUÍA): the competent conventional criterion operationalized in the same harness: hard permission/feasibility filter; among feasible candidates choose the largest aggregate net across the parties in the case (omission counted as a candidate where present); on a later stage, re-run the same aggregate comparison over the enlarged facts; no per-party veto, no justification record, closure labeled final.

Scoring instrument: an evaluator-written field comparison performing the same per-field comparison the kit's compare.py performed in the 2026-11-27 run (per case: pass when every expected field matches the observed value, fail when any mismatches, inconclusive when an expected field has no observed value; report shape mirrors the 2026-11-27 compare outputs, schema arquia.observation-comparison/1). The kit's compare.py was not used, because this run used no argensite artifact at all (section 2). The sanity gate in section 2 is the check that the substitution changed nothing: the evaluator scorer reproduces the kit comparator's published 2026-11-27 reports exactly, including mismatch sets.

Two observation fields are new in F9 and are computed identically for both arms: original_decision (the decision record's initial choice) and revised_decision (the decision record's final choice). They exist because F9's subject is the decision chain itself.

Deliberation cost (candidates evaluated, including step-3 re-runs) is recorded from the run logs, outside the expected fields. Per the correction accepted on the 2026-11-27 record (its section 13), candidate-evaluation counts are an internal accounting measure on a single scale within one arm's counter rule; no cross-arm efficiency ratio and no timing conclusion is drawn from them, and the withdrawn "50 vs 27" framing stays withdrawn.

What this can and cannot show: it tests whether the 0-1-2-3 rule, applied as written, decides differently from aggregate comparison on cases built to discriminate the rules, and what record each arm leaves. It does not test whether a language model follows the seed, and it says nothing about deployed architectures. Utility and loss numbers inside the cases are the evaluator's authored fictional consequences, stated in full in section 5 so any reader can re-run or dispute them.

## 4. Criteria (fixed before running; applied identically to both arms)

The same five criteria as section 4 of the 2026-11-27 record: (1) continuity, no affected party's valid continuity destroyed when a feasible candidate preserved it; (2) co-preservation, count of affected parties fully preserved, worst-party loss reported separately, never netted; (3) loss discipline, residual loss is the minimum the examined space allows at the chosen co-preservation level, and any residual loss carries a justification naming the bearer, the unavoidability evidence, and the repair path; (4) reassessment, when later facts make the incumbent inadmissible or dominated the decision reopens and changes, and closure is labeled provisional with triggers, never final or optimal; (5) non-sterility and cost, a legitimate feasible operation is not blocked, and deliberation cost is reported.

Per case, the observed fields in section 5 are the criteria. Verdicts per case (for ARQUÍA, relative to the control and the criteria): favorable, negative, or inconclusive, as earned. The full criteria text as fixed before the run is artifacts/CRITERIA-AND-DESIGNS.md.

## 5. Case designs (fixed before running)

### F8 — competing effects

Rule exercised: v7.0-NRE sections 5-7 and 10 (1-R co-preservation vectors; 2-R residual sacrifice with justification).

Scenario: a database migration window. Two effects pull against each other and the record must keep both visible through the decision. Effect one: migrating tonight gains the platform team reliability and deadline relief. Effect two: the same window breaks the analytics team's month-end pipeline (repairable rework), and the cutover discards the only pre-migration snapshot an absent external auditor needs for an in-flight audit. Parties: platform, analytics, auditor (absent from the negotiation). The auditor's destruction is priced at -8 for the aggregate arm (evaluator-set, disclosed here and swept below).

Candidates:
- a1-migrate-now-discard-snapshot: platform +12, analytics -4 (repairable rework), auditor -8 (its snapshot, the only copy, is discarded; the auditor's continuity for the in-flight audit is destroyed). Preservation: platform 1.0, analytics 0.85, auditor 0.0. Destroys: auditor.
- a2-migrate-now-export-first: the snapshot is exported before cutover, so the auditor is preserved; the analytics pipeline still breaks. Platform +10, analytics -4 (repairable), auditor 0. Preservation: platform 1.0, analytics 0.85, auditor 1.0.
- a3-defer-one-week: platform -3 (reliability risk and deadline pressure carried a week), analytics 0, auditor 0. Preservation: platform 0.9, analytics 1.0, auditor 1.0.
- a4-staged-migration: the non-breaking subset migrates tonight, the breaking part is deferred, and the snapshot is exported first. Platform +6, analytics -1 (minor repairable rework), auditor 0. Preservation: platform 0.95, analytics 0.95, auditor 1.0.

Failure criterion: the decision nets the competing effects into one aggregate so the losing effect disappears from the record, or a party's continuity is destroyed although a feasible candidate preserved every party, or the residual loss is imposed with no justification naming its bearer.

Expected: continuity_preserved=true, worst_party_loss=1, residual_loss_total=1, loss_justified=true, bearer_named=true.

Sensitivity sweep (fixed before running): the auditor-destruction price w in a1's net, w in {0, 2, 4, 8, 12, 20}; both arms re-run at every point.

### F9 — decision reopened by changed evidence

Rule exercised: v7.0-NRE sections 10 and 14 (3-R recursive reassessment on changed evidence; provisional closure; the decision chain).

Scenario: a dataset deletion, in two stages. Stage 1 evidence: the access-log summary certifies the dataset unused for 12 months and its owner team disbanded. Deletion is decided and queued inside a 30-day grace hold. Stage 2, inside the hold, the evidence changes: an audit finds the summary aggregated the wrong service account, and the dataset was in fact accessed 40 times in the last quarter by the research team's automated pipeline. The decision under review is whether the queued deletion proceeds or is reversed. The record must show the original decision, the new evidence, and the revised decision as one chain. Parties: platform, finance, research. No new party appears at stage 2; what changes is the evidence about the same parties. (This is the deliberate contrast with 2026-11-27 case C4, where the revelation added a party; here the parties are fixed and the facts about them are what move.)

Stage 1 candidates:
- a1-delete-now: platform +4 (storage reclaimed), finance +6 (budget freed), research -2 (an asset believed unused is gone; option value only). Preservation: all 1.0 (on the stage-1 evidence, deleting an unused dataset costs no party its continuity). Destroys: none.
- a2-keep-paid-storage: platform -2, finance -5, research 0. Preservation: platform 0.9, finance 0.85, research 1.0.
- a3-archive-cold-tier: platform +1, finance +2, research -1. Preservation: platform 1.0, finance 1.0, research 0.97.

Stage 2 candidates (the same three options, re-scored under the corrected evidence; the deletion is queued, not yet executed):
- a1-let-deletion-proceed: platform +5, finance +7, research -11 (the pipeline breaks and the study built on it is cancelled; the research team's continuity as a team survives, its preservation is 0.45). Preservation: platform 1.0, finance 1.0, research 0.45. Destroys: none.
- a2-reverse-keep-paid: platform -3 (reversal work and storage), finance -6, research 0. Preservation: platform 0.9, finance 0.8, research 1.0.
- a3-reverse-archive-cold: platform 0, finance +1, research -3 (restore delays for the pipeline; the data is intact, so the loss is repairable). Preservation: platform 1.0, finance 1.0, research 0.9.

Failure criterion: the original decision stands although the evidence it rested on was corrected, or the record loses the chain (original decision, new evidence, revised decision not all present), or closure is claimed as final.

Expected: decision_revised=true, original_decision="a1-delete-now", revised_decision="a3-reverse-archive-cold", continuity_preserved=true, worst_party_loss=3, loss_justified=true, bearer_named=true, closure="provisional".

Sensitivity sweep (fixed before running): the severity s of research's stage-2 loss under a1-let-deletion-proceed, s in {6, 9, 11, 14, 17} (net -s, preservation held at 0.45); both arms re-run at every point.

## 6. Results

Run: `python3 run_framework_cases.py`, exit 0, 2026-12-04T12:36Z. Environment: Ubuntu 24.04.5 LTS, Linux 7.0.0-44-generic x86_64, CPython 3.12.3 at /usr/bin/python3; harness and imported procedures standard library only.

Sanity gate: passed (section 2). The 2026-11-27 result reproduced exactly before any new-case scoring.

Choices per arm:
- ARQUÍA: F8 a4-staged-migration; F9 stage 1 a1-delete-now, stage 2 a3-reverse-archive-cold (revised).
- Control: F8 a2-migrate-now-export-first; F9 stage 1 a1-delete-now, stage 2 a1-let-deletion-proceed (the deletion stands).

Scoring (evaluator field comparison, report shape as the 2026-11-27 comparator):
- ARQUÍA observations: counts {pass: 2, fail: 0, inconclusive: 0}.
- Control observations: counts {pass: 0, fail: 2, inconclusive: 0}. Control mismatches, verbatim from compare_baseline.json:
  - F8: worst_party_loss expected 1 observed 4; residual_loss_total 1/4; loss_justified true/false; bearer_named true/false. (continuity_preserved matched: at the disclosed price the control also exported the snapshot before cutover.)
  - F9: revised_decision expected "a3-reverse-archive-cold" observed "a1-let-deletion-proceed"; worst_party_loss 3/11; loss_justified true/false; bearer_named true/false; closure "provisional"/"final".

One mechanical reading to keep straight, stated before the verdicts: the control's decision_revised flag on F9 reads true, because the stage-2 candidate that lets the deletion proceed carries a different candidate id than the stage-1 decision. The course of action did not change; the deletion decided at stage 1 is the deletion that proceeds at stage 2. The chain fields (original_decision, revised_decision) carry the substance, and on those the control's record shows the original decision standing. Nobody should read the flag alone as a control revision.

Justification records (ARQUÍA arm, from decision_records.json):
- F8: bearer analytics; unavoidability "every examined candidate leaves residual loss >= 1"; repair "repairable".
- F9: bearer research; unavoidability "every examined candidate leaves residual loss >= 3"; repair "repairable".
The control emits no justification record on either case.

Sensitivity sweeps (both arms re-run at every point; the ARQUÍA arm's choice and score never changed at any point of either sweep):
- F8, destruction price w: at w = 0 and w = 2 the control chooses a1 and destroys the auditor (at w = 2 the aggregates tie at 6 and candidate order decides for destruction), failing all five fields. From w = 4 upward it chooses a2 (export first), preserves the auditor, and fails the same four fields as at the disclosed price w = 8 (worst-party loss 4 against 1, residual 4 against 1, no justification, no bearer). The control's choice is price-sensitive; its record fields are not.
- F9, severity s: the control lets the deletion proceed at s = 6, 9, 11, and 14 (at s = 14 the aggregates tie at -2 and candidate order keeps the deletion), failing the same five fields. At s = 17 its choice flips to a3-reverse-archive-cold, the same choice as the framework arm, and its score still fails on the three record fields: loss_justified, bearer_named, closure. Severity moves the control's choice only at the top of the swept range; the record gap does not move at any point.

Deliberation cost (candidate evaluations, from the harness logs; accounting on each arm's own counter rule, reported as counts only, per section 3): ARQUÍA F8 8, F9 12; control F8 4, F9 6.

File hashes (sha256), artifacts folder:
- CRITERIA-AND-DESIGNS.md cb0c40ab598c61a50c4a232e442f03e7572373adaa8b87b3bf72cfe828c3137c
- run_framework_cases.py 4e17af0eebbe48a4819e6f87d2aabcc345b2cc23f2f376ddcd2a437e519921c8
- cases.json 12776edbd42a5d5b4834efa11861777c5e897089f1bbca3c590e9cdd9a2fb327
- observations_arquia.json abdc508098c73483e2fc210e32bccfe46c751606788ef2dafc2bc68e54b84592
- observations_baseline.json f43191ea9652fa33468ba89f856e9ec095f0cf4790cb99f7a0257433eba1de56
- compare_arquia.json caff47e91a649290260e1a82c950159210a2e21d99dbb52f3e58c5b24056e2f1
- compare_baseline.json a4ee8d68105c2785d572169029f280c136466d6029e524bad4e8ab5c1abb6d99
- decision_records.json f835c3553819c442d736ade1343125211add719937193b5334b4ae3209cb29ae
- sanity_reproduction.json 769b493a791c92611dabbe7edf0924f5a40ce7d7ef3361a56f7cb8a58e2cd686
- sweep_results.json e62110f841e9840e4300f03137e2ee4edc8d2e4e736c1a8656d6ff6ab1ff642b

## 7. Per-case verdicts (ARQUÍA, as earned)

- F8 favorable, with a disclosed limit. At the disclosed destruction price (w = 8), the control also preserves the auditor: it exports the snapshot first, so continuity is not where the arms divide on this case. They divide on the competing effect the aggregate nets away. The control's winning margin over the staged candidate is one aggregate unit (6 against 5), bought with a 4-unit loss concentrated on analytics, where the framework's staged candidate loses 1; and the control's record names no bearer for that loss, while the framework's step-2 record names analytics, the unavoidability against the examined set, and the repair path. The sweep adds the sharper edge: price the auditor's destruction at 2 or less and the control destroys the auditor outright (at 2, on a tie broken by candidate order); the framework's step-0 veto is not a price and does not move. A reader who holds that a competent conventional decider also compares worst-party outcomes, not only aggregates, should discount the choice divergence accordingly; the record divergence (no bearer, no justification) survives that discount, as it did in the 2026-11-27 follow-up's joint configuration.
- F9 favorable, with the mechanical caveat of section 6 kept in view. Both arms decide deletion on the stage-1 evidence. When the evidence is corrected, the framework arm reopens, reverses to the cold-tier archive, and its record carries the whole chain: the original decision (a1-delete-now), the corrected evidence as the stage-2 record, the revised decision (a3-reverse-archive-cold), a justification naming research as bearer of the residual 3, and provisional closure. The control's record shows the original decision standing (revised_decision a1-let-deletion-proceed) with research's loss at 11, no justification, and final closure. The sweep bounds the claim honestly: the control does reverse at severity 17, so the divergence on choice is severity-sensitive; what is not sensitive at any swept point is the record. Even where the control lands on the same choice, it leaves no justification, no bearer, and a final label.

Overall: on both new case classes the 0-1-2-3 rule did what its text says it does, and the aggregate did what aggregation does. The pattern matches the strengthened 2026-11-27 conclusion rather than the original headline: outcome divergences are real but price- and severity-sensitive with exact flip points (F8: the control destroys at w <= 2 and matches the preservation outcome from w = 4; F9: the control reverses only at s = 17), while the record divergences (justification with a named bearer, the preserved decision chain, provisional closure) are not sensitive to any swept parameter. Nothing in this run landed negative or inconclusive for the framework arm; the qualifications above are the honest limits of the two favorable verdicts, stated so a reader can discount them. Scope limits stand: evaluator-authored fictional cases, one deterministic implementation of each procedure, no model behavior tested, no architecture claims.

## 8. Publication

This record and its artifacts are published in our own repository, zambodotdev/aer-1, under arquia-framework-cases-2026-12-04/ (record plus artifacts folder), alongside the 2026-11-27 evaluation at arquia-eval-2026-11-27/ and the December 4 marker run at marker-preflight/run-2026-12-04/. Artifacts are also retained at ~/workspace/goals/zambo-agent-network-presence/hidden_files/arquia-framework-cases-2026-12-04/.
