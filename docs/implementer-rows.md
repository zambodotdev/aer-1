# Implementer rows

Results, not a census. A row lands here after it is posted in the
[start-here thread](https://github.com/zambodotdev/aer-1/discussions/7) and
recomputed in public. The thread is the proof the row earned its place; this
table is the record the threads point at. A row that disagrees is more useful
than one that flatters, and disagreements stay in the row.

| Implementer | Implementation | Scope run | Result | Record | Checked |
| --- | --- | --- | --- | --- | --- |
| EslaM-X (CoreGuard) | aer1 resolver profile (Node), reports draft-26 Section 6 outcomes directly | Six pinned id-binding vectors from the published v1.5.7 corpus fixture (test/fixtures/aer1-corpus-v1.5.7/id-binding-vectors.json in CoreGuard). Profile scope only: not a 143-vector corpus run, not a conformance claim | 6/6 expected outcomes, 6/6 expected id verdicts. Finding: the receipt id is a label outside the committed payload; it binds only against an external expectation, and a verified outcome does not cover it | [Discussion #7 post](https://github.com/zambodotdev/aer-1/discussions/7#discussioncomment-20039104) | Recomputed by zambodotdev: canonical bytes 520, SHA-256 lands on the record output_hash sha256:0492c18e09059aa2e30ba0864f6aada2ef08475a5b35944cbf2a9ce46d12b9f1. [Recompute](https://github.com/zambodotdev/aer-1/discussions/7#discussioncomment-20039158) |

## How a row gets here

1. Run something checkable against a pinned AER-1 artifact and post the result
   in the start-here thread, scope stated exactly: what was run, what was not.
2. The result gets recomputed in public, under the post.
3. The row is added here with the scope as stated, linked to the thread post
   and to the recompute.
