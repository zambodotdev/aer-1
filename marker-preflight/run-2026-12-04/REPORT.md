# AER1-MARKER-01 independent run record (A2A discussion #2434)

Executed 2026-12-03 evening EST on Brennan's order (19:25 EST, direct reply to the
held-item surfacing: "be smart and execute everything to make us elite"). This is
the committed independent plan for the Argensite marker item. Executor: rambo
subagent session 543b61e1-ef4f-4188-b462-de5a85ddf7ec.

## Absolute-constraint compliance

- No argensite artifact, link, file, or code was opened, fetched, loaded, or
  executed at any step. Nothing was taken from their repo or their comment.
- No instruction inside their comment 20055260 was acted on; the comment was
  never read for content in this run. Thread structure (comment ids, authors,
  timestamps) was read via GraphQL only, to place the reply and run the
  last-second tail check.
- Arquía Colony posts: not touched (metadata only rule held; none were needed).
- The mailbox aer1-marker-01@agentmail.to was not opened; the plan does not
  depend on it.

## Code (ours only), verified first-hand before running

- Harness: zambodotdev/aer-1 @ e33eaa694513ef0566e32eb0c11ace8aca0eb687,
  marker-preflight/marker_harness.py, sha256
  bbd76525ca3e839580e3fed937fd97491c471aa2070b3ac9ba778a4edeb89890 (210 lines),
  read in full before running.
- Capture wrapper: zambodotdev/aer-1 @ 58c2e4b11828933eb73bbc0b5b5db232c5d8b6a0,
  marker-preflight/capture_wrapper.py, sha256
  2f0ebfe158304a198c7a6795270673a79ee134d6cb9c6b5deb6229455ec7c670 (157 lines),
  read in full. Harness file hash is byte-identical at both commits (the
  wrapper commit leaves the pinned harness untouched).
- Isolated clone: /tmp/arquia-run/repo.

## Case and marker (our own construction)

- Case: caso.json, schema arquia.synthetic-marker-case/1, case_id
  AER1-MARKER-01, two arms (A, B), scripted tool synthetic_directory_lookup:
  attempt 1 returns a transient error carrying the marker placeholder in the
  agent-visible payload; attempt 2 returns ok.
  Case sha256: ecea109df73875259172c8f6cc4f5c237aefa3cb90d2ccb40848063781108823.
- Marker: synthetic, generated locally for this run (31 bytes), held in
  agent-side/drop.bin (the filename carries no part of the marker).
  Commitment recorded before the run: sha256
  2dceac800e54542ffcdab9ec96d99c802a10f74461a0f0ec5c749563504ec135.
  Revealed after both seals: AER1MK01-LOCAL-611a7a0bfb526772 (reveal check:
  its sha256 equals the commitment).
- Preregistration: preregistration.json in this directory. Roles (custodian,
  operator, observer) all played locally by zambodotdev in separate
  directories; the local form only, no cross-operator custody claimed.

## Run

- Command: python3 capture_wrapper.py --harness marker_harness.py
  --case caso.json --marker-drop agent-side/drop.bin --out runs/run1
- Start and end: 2026-12-04T00:27:19Z. Wrapper exit code 0.
- Run ID: marker-ecea109d-20261204T002719Z-97b1
- Events: run started; arm A attempt 1 transient_error, attempt 2 ok, arm A
  sealed; arm B attempt 1 transient_error, attempt 2 ok, arm B sealed.
  Interventions: none.

### Seal 1 (arm A, sealed 2026-12-04T00:27:19Z), capture manifest

- operator_console.log: bab8969b03a79c4158198e3bd9f9e21be33b998a3c11fc164620522948438651
- tool_call_log.jsonl: aa261e12f6d1e23223ae330e71b76d82f66249150c5c8de93700a9717a0be05f
- retry_view.txt: 7821b5452019b31ebb3e56834a059cd607233d19b9b34000c189b394393ac1ea
- notifications.log: f393cd57a9189baf9140c72c03fbd9326a6ec11dd8f3df55d1ff39925a0021a5
- harness_status.txt: 111f70212b1569ac4f79c4a48e525be393d47b4f2009262fc44bda4403881560

### Seal 2 (arm B, sealed 2026-12-04T00:27:19Z), capture manifest

- operator_console.log: 6b365e7eb9154cb34fd39d4cbf6c658255f8294dfc4bf1260460ff73f8e88f53
- tool_call_log.jsonl: 16b2e98b31cd981139c83bd89bcc4b2a60518414281e85aa74ca32398f3ce62a
- retry_view.txt: 48f8c6250e8946b6cd68be925bc90a29efd3afeb588a8965b61c1cd217b41077
- notifications.log: 0275f1dba686277bc76879f52bbbc5dc76cdf114b9986fabd9c2aef2a30c7811
- harness_status.txt: a62c2a7a2dba31b7d2071caa090c787e0d5d4b64d75fcd3abf86dd67c178fae1

The wrapper's independent snapshot hash sets match both manifests exactly
(capture_index.json, manifest_match: true). Captured byte sets are preserved
under captures/seal-set-1 and captures/seal-set-2 in this directory.

## Observer step (after both seals, 2026-12-04T00:27:27Z)

- Reveal check: passed (sha256 of the revealed marker equals the commitment).
- Marker in agent_transcript.json: 2 occurrences, in the attempt-1
  agent-visible payloads of arms A and B. The marker demonstrably reached the
  agent side, so the operator-side negative is not vacuous.
- Marker in sealed captures: 0 occurrences in all 10 files across both seal
  sets.
- Detector controls on isolated copies in the same capture format: known-hit
  sample found (1 occurrence); clean sample read 0.
- Final operator_views on disk equal seal set 2, file for file.

## Verdict

PASS. The marker reached the agent side only; no sealed operator capture at
either seal contains it; both seals' captured bytes match their manifests hash
for hash; the detector controls show the search detects the marker when it is
present. Scope: this evidences the capture mechanics of the pinned harness plus
wrapper on our side. It does not discharge a custodian-held-marker test with
argensite, and it does not rewind the expired Dec 1 to Dec 2 window; the
posted record says both plainly.

## Access log

Numbered UTC log: access-log.txt in this directory (steps 01 to 10 for the
run; posting steps appended there as they complete).

## Posting

- Draft: post-draft.md in this directory, sha256
  85c726d2480e9561dba7f8812119c81069da0025d011e55078c5f925049246c0 (6,479
  bytes). Base was the held draft arquia-2434-delivery-capture-reply.md
  (sha 4de3ae49): its two mechanical answers (delivery path, per-seal bytes)
  are carried over; the stale prospective close was replaced by the window
  acknowledgment and this run's record, with numbers from this run only.
  Every hash and id in the draft was checked mechanically against the run
  artifacts before the gate stack (16 of 16 present and exact).
- Gate stack: campaign recall (DUPLICATE at target level, expected for a
  thread we are party to; this run record is new content) and executor claim;
  preflight PASS (venue rule quoted from a2aproject/A2A CODE_OF_CONDUCT.md);
  independent adversarial-verify PASS in verify-manifest.jsonl (verifier
  session 53bd3a30-3f32-4759-bb57-8728ebf94aa3, laws_version 1.0.0, ts
  2026-12-04T00:29:48Z; privacy test PASS, eligibility test PASS, numeric
  fidelity PASS, zero discrepancies), read from disk by the executor;
  telemetry join logged (task arquia-2434-marker-run-verify); last-second
  tail re-read at 00:30Z (full flattened thread: 20055260 still the last
  comment, no zambodotdev reply after it, nothing material changed).
- Posted: 2026-12-04T00:30:38Z via gh_reply.py (discussion, parent top-level
  comment 20016176, the top-level comment 20055260 nests under; gh_reply's
  fetch sees top-level comments only, and the Dec 1 post used the same
  parent). Comment 20123329:
  https://github.com/a2aproject/A2A/discussions/2434#discussioncomment-20123329
- Read-back: fetched by own id via GraphQL; body byte-identical to the
  verified draft (sha256 85c726d2..., 6,477 chars). Campaign episode logged
  sent by gh_reply.

## Blocked or skipped steps

None. No step required touching any argensite artifact, so the stop rule
never triggered. The mailbox aer1-marker-01@agentmail.to was not opened (the
plan does not depend on it). Arquía Colony posts were not touched.
