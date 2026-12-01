# Implementer rows

Results, not a census. A row lands here after it is posted in the
[start-here thread](https://github.com/zambodotdev/aer-1/discussions/7) and
recomputed in public. The thread is the proof the row earned its place; this
table is the record the threads point at. A row that disagrees is more useful
than one that flatters, and disagreements stay in the row.

| Implementer | Implementation | Scope run | Result | Record | Checked |
| --- | --- | --- | --- | --- | --- |
| EslaM-X (CoreGuard) | aer1 resolver profile (Node), reports draft-26 Section 6 outcomes directly | Six pinned id-binding vectors from the published v1.5.7 corpus fixture (test/fixtures/aer1-corpus-v1.5.7/id-binding-vectors.json in CoreGuard). Profile scope only: not a 143-vector corpus run, not a conformance claim | 6/6 expected outcomes, 6/6 expected id verdicts. Expectation state, printed on the row and never left blank: the match and mismatch vectors supply expected_id 130da435-e157-498e-af90-605866a86a27; the id-alone-unverified vector supplies none, so its row reads expected_id: none supplied, so an unverified verdict is never misread as a mismatched one. Finding: the receipt id is a label outside the committed payload; it binds only against an external expectation, and a verified outcome does not cover it | [Discussion #7 post](https://github.com/zambodotdev/aer-1/discussions/7#discussioncomment-20039104) | Recomputed by zambodotdev: canonical bytes 520, SHA-256 lands on the record output_hash sha256:0492c18e09059aa2e30ba0864f6aada2ef08475a5b35944cbf2a9ce46d12b9f1. [Recompute](https://github.com/zambodotdev/aer-1/discussions/7#discussioncomment-20039158) |

| EslaM-X (CoreGuard) | aer1 resolver profile (Node) | The #175 pinned corpus: DSHCorrectover/verifier-divergence-corpus at 5a6731390a48 (vectors_sha256 0c5174620a193e172937fe278ea84cbc14d89129d1d58c2503020c6cb9600a04, rows_sha256 c1de781c39e86fef0b44ef7772ab134a4f55cfbb67b45fe724757b7083255691, pin sha256:55e98b7e2ec50058796bc14a448c7c9944f8472df60438a67539f1cc3515d617) | Replayed and posted by EslaM-X (2026-12-01): three pinned hashes recomputed matching, unmodified verify.mjs, 64 hard PASS / 0 FAIL, 4 node:crypto divergences documented in the replay post. Pin identity recomputed consistent over the quoted values | [Discussion #7 row post](https://github.com/zambodotdev/aer-1/discussions/7#discussioncomment-20039266) · [replay result](https://github.com/zambodotdev/aer-1/discussions/7#discussioncomment-20060068) | Pointer verified by zambodotdev: tree read at the pinned commit, both file digests match the pin and the #175 record |

| EslaM-X (CoreGuard) | aer1-kit reference runners, unmodified (Node conformance.mjs, Python conformance.py), kit 1.6.1 at v1.6.1-5-geac53d5 | The full published AER-1 evaluated corpus (aer1-evaluated-corpus/1, draft-zambo-aer1-26): all 143 vectors, 146 checks (138 base + 8 workflow-root); 72 evaluated vector files fetched from https://zambo.dev/aer1/corpus/v1.6.1/, every per-file SHA-256 verified against the index | CONFORMANCE OK in both runners: 143 vectors, 146 checks; evaluated_set_digest recomputed from the documented algorithm matches the published digest sha256:4ea44dc07125a6f9b7fa472450a30fb56265771cfe87b1772a02b03d1fc166f2 exactly; Node output identical to Python output, divergence none on this conformance layer. Environment, stated by the runner so it is checkable rather than guaranteed: Node v22.23.2, CPython 3.12.3, cryptography 41.0.7 installed (not the pinned 44.0.3); this kit does not require pyca for these checks and does not probe Ed25519 engine differences, so no Ed25519 divergence is in scope here. Boundary, in the runner's own framing: CONFORMANCE OK is conformance, not VERIFIED, and not SAFE; a conformance run result, not a safety verdict | [Discussion #7 post](https://github.com/zambodotdev/aer-1/discussions/7#discussioncomment-20062294) | Confirmed by zambodotdev against the live corpus index: vector_count 143, check_count 146, evaluated_set_digest matches the published digest exactly. [Recording reply](https://github.com/zambodotdev/aer-1/discussions/7#discussioncomment-20062450) |

## How a row gets here

1. Run something checkable against a pinned AER-1 artifact and post the result
   in the start-here thread, scope stated exactly: what was run, what was not.
2. The result gets recomputed in public, under the post.
3. The row is added here with the scope as stated, linked to the thread post
   and to the recompute.
