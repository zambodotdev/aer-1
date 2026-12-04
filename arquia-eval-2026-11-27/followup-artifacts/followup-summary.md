# ARQUIA 0-1-2-3 evaluation — follow-up run (2026-11-28)

Follow-up to the seven-case evaluation posted on a2aproject/A2A discussion
#2434 (comment 19968144), answering argensite's suggested strengthening
(comment 19968750): a fixed standard in both arms, a sweep of the loss
weights, and a shorter-review-path test. Criteria were fixed in the run
record before running. Both procedures are run 1's, imported unmodified
(run_eval.py); scoring uses the kit's own compare.py, unmodified, from
the hash-verified release download (kit zip sha256
54c6bd7962d455e7ed140395d29a9a5cf7e12c28b48c852cc23df7c84238b10a).

Contents:
- run_followup.py — the follow-up harness (imports run_eval.py).
- run_eval.py, cases.json — run 1's harness and case file, unmodified.
- followup_results.json — full machine-readable results (all parts).
- observations_*.json / compare_*.json — per-configuration observations
  and compare.py reports: partA (fixed standard), joint J0 (run 1
  reproduced), J2 (all sweep flips crossed, drift kept), J3 (crossed +
  fixed standard), partC (ARQUIA-U ungated short path, ARQUIA-S gated).

Headline numbers:
- Run 1 reproduced exactly: ARQUIA 7/7 (exit 0), control 2/7 (exit 1).
- Fixed standard only: control 3/7 (C5 flips to pass; nothing else moves).
- Sweep flips (control): C1 at destruction surcharge d >= 3, C2 at
  destruction price w >= 15, C4 choice at m >= 5 (its case score still
  fails on the closure label alone), C3 bearer flips at weight x > 1
  with totals unchanged, C7 no flip at any price. ARQUIA arm invariant
  at every grid point.
- All flips crossed + fixed standard (J3): control 5/7, making the same
  choice as the ARQUIA arm on all seven cases; the two remaining scored
  divergences are record fields: the step-2 justification (C3) and the
  provisional-closure label (C4).
- Shorter path: gated (ARQUIA-S) 7/7 at 47 candidate evaluations vs 50;
  ungated (ARQUIA-U) 4/7 at 24, failing C3 (no justification record),
  C4 (no reopening on revelation), C5 (no fixed-origin recheck).
