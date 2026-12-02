# VATE #30 RCL reciprocal run, 2026-12-02
Operator credit: Brennan Zambo. Commitment: our comment 7329805366 on Poke-nushi/Verifiable-Agent-Trust-Envelope#30. Trigger: Poke-nushi comment 7336338226 (2026-12-02T05:49:48Z) naming the pinned fixture.

## Inputs
- Fixture: conformance/al2-vate-v0.3/external/rcl/rcl-oracle-fixtures.v1.json at commit d96d31a2ecadca90a5c79cb8d3668e5390ee0177
- Fixture file sha256: 4164151383605d9d68230d81cc9ae1dd31eb5cfb3fb1348289abf71ee64773ea (matches the pin msaleme cited on the thread)
- Mapping doc sha256: f5d0fc15ce559c975fa59f25eedfd10291fd1109cddf83cb1d4683d0b66b466d
- Source harness (code-read before run): protocol_tests/receipt_claim_harness.py at d6b7184e, sha256 cc6a09086226051aac4fcd9f525f73ddf9de7207195a12d573df4794bcf60801

## Method
- Part A: each receipt fed as-is to aer1-verify 0.2.32 (PyPI). All 11 stop at record shape: missing id, canonical_bytes, output_hash. AER-1 cannot state an RCL receipt; recorded as the expressibility finding.
- Part B: independent claim-level recomputation (run_rcl.py, PyNaCl Ed25519, own code, isolated /tmp venv), source semantics: sorted compact JSON digests (not JCS), per-authority attestation, freshness 300s at evaluation_time 1750000000.

## Outcomes (Part B): 11/11 agreement with fixture expectations, reason for reason
See results.json. RCL-001..007, 010, 011 reject with the expected reasons; RCL-008, RCL-009 accept. All envelope signatures verify, including on all nine rejects.
RCL-006 answer: linkage establishable from the record itself (admitted digest recomputable in-record vs occurrence ack's signed action_digest, bound to a different action); no separate admission evidence needed for the linkage reject.

## Reply
Draft sha256: 0a93e7d58a99f2a1d5d688441cf20a70513f7606cbd501ce539eb4cfaea0aa05 (reply-draft.md). Posted comment id recorded below after posting.
Posted comment: 7336410171 https://github.com/Poke-nushi/Verifiable-Agent-Trust-Envelope/issues/30#issuecomment-7336410171 (read back identical modulo GitHub trailing newline)
