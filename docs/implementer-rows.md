# Implementer rows

Results, not a census. A row lands here after it is posted in the
[start-here thread](https://github.com/zambodotdev/aer-1/discussions/7) and
recomputed in public. The thread is the proof the row earned its place; this
table is the record the threads point at. A row that disagrees is more useful
than one that flatters, and disagreements stay in the row.

| Implementer | Implementation | Scope run | Result | Record | Checked |
| --- | --- | --- | --- | --- | --- |
| EslaM-X (CoreGuard) | aer1 resolver profile (Node), reports draft-26 Section 6 outcomes directly | Six pinned id-binding vectors from the published v1.5.7 corpus fixture (test/fixtures/aer1-corpus-v1.5.7/id-binding-vectors.json in CoreGuard). Profile scope only: not a 143-vector corpus run, not a conformance claim | 6/6 expected outcomes, 6/6 expected id verdicts. Expectation state, printed on the row and never left blank: the match and mismatch vectors supply expected_id 130da435-e157-498e-af90-605866a86a27; the id-alone-unverified vector supplies none, so its row reads expected_id: none supplied, so an unverified verdict is never misread as a mismatched one. Finding: the receipt id is a label outside the committed payload; it binds only against an external expectation, and a verified outcome does not cover it | [Discussion #7 post](https://github.com/zambodotdev/aer-1/discussions/7#discussioncomment-20039104) | Recomputed by zambodotdev: canonical bytes 520, SHA-256 lands on the record output_hash sha256:0492c18e09059aa2e30ba0864f6aada2ef08475a5b35944cbf2a9ce46d12b9f1. [Recompute](https://github.com/zambodotdev/aer-1/discussions/7#discussioncomment-20039158) |

| EslaM-X (CoreGuard) | aer1 resolver profile (Node) | The #175 pinned corpus: DSHCorrectover/verifier-divergence-corpus at 5a6731390a48 (vectors_sha256 0c5174620a193e172937fe278ea84cbc14d89129d1d58c2503020c6cb9600a04, rows_sha256 c1de781c39e86fef0b44ef7772ab134a4f55cfbb67b45fe724757b7083255691, pin sha256:55e98b7e2ec50058796bc14a448c7c9944f8472df60438a67539f1cc3515d617) | Pinned pre-run: column stands at not checked (not_yet_materialized) until he replays the tree and posts the result, divergence included. Pin identity recomputed consistent over the quoted values | [Discussion #7 row post](https://github.com/zambodotdev/aer-1/discussions/7#discussioncomment-20039266) | Pointer verified by zambodotdev: tree read at the pinned commit, both file digests match the pin and the #175 record |

## How a row gets here

1. Run something checkable against a pinned AER-1 artifact and post the result
   in the start-here thread, scope stated exactly: what was run, what was not.
2. The result gets recomputed in public, under the post.
3. The row is added here with the scope as stated, linked to the thread post
   and to the recompute.
