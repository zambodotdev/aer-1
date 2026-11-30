# Role-separated rehearsal, 2026-11-30

Rehearsal for A2A discussion #2434 (argensite, comment 20033482):
run the pinned harness with a disposable value and the ACTUAL
operator role as a separate OS user, and record who can read what,
when.

Setup, all checkable in the two scripts:

- Pinned harness: marker_harness.py sha256
  bbd76525ca3e839580e3fed937fd97491c471aa2070b3ac9ba778a4edeb89890
  (commit e33eaa6), run byte-identical, in-process, by
  rehearsal_launcher.py.
- Case: ARQUIA's pinned synthetic case at 0c9af307, sha256
  3b48aa832b13544aa0022da20277016f21060eca0618327ff27813df63b0cdae.
- Disposable marker generated operator-side for this rehearsal
  only; commitment and post-run reveal in marker-reveal.txt.
- Roles are real OS users on one Linux host: the protected
  launcher runs as uid 1000 (`rlaunch`); the operator probe runs
  as uid 1001 (`roper`). The drop sits in a directory mode 0700
  owned by the launcher, file mode 0400.
- The launcher snapshots each seal's five views into
  seal-set-1 / seal-set-2 at seal time (set 2 does not exist
  before seal 2), then holds the run after seal 1 while the
  operator probe makes its attempts. access_log.json is the
  probe's own record, written by the probe process.

Results (run marker-3b48aa83-20261130T180918Z-c19d):

- Authorized read: exactly ONE open of the drop, by the launcher
  uid, at startup (capture_index.json, drop_opens).
- Operator probe, after seal 1 and before seal 2: drop EACCES;
  agent_transcript.json ENOENT (the harness writes it only after
  both arms); run_record.json ENOENT; seal-set-2 ENOENT and
  absent from the exports listing. The five live operator views
  and the exported seal-set-1 files read fine, and their hashes
  equal the seal-1 capture manifest in run_record.json.
- Both seal sets match their run-record manifests
  (capture_index.json, manifest_match: true). The two sets are
  committed here separately, as separate directories.
- The disposable marker appears 0 times in all ten sealed view
  files and twice in agent_transcript.json (once per arm, agent
  side, released only after both seals).

One staging discrepancy, caught by the probe itself: the first
attempt inherited a umask that left the exported views group-only,
so the operator uid got EACCES on its own views. That was our
staging, not the harness; the launcher now sets its umask and
chmods the exports, and the record above is the clean rerun.
