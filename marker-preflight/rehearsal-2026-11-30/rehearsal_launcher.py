#!/usr/bin/env python3
"""Role-separated rehearsal launcher for the AER-1 marker preflight.

Runs the pinned marker_harness.py in-process, byte-identical (sha256
checked by the orchestrator before launch), the same way
capture_wrapper.py does. What this launcher adds is rehearsal staging,
not harness changes:

- It counts and logs every open of the marker drop. The harness opens
  the drop exactly once, at startup, into the ToolStub.
- It snapshots the five operator view files at each seal render into
  SEPARATE export sets (seal-set-1, seal-set-2) as each seal happens,
  so set 2 does not exist anywhere before seal 2.
- After seal 1 it holds the run (before arm B, before seal 2, before
  the transcript or run record exist) until the operator-role probe
  signals done, so the probe's access attempts are genuinely
  pre-seal-2 attempts, not a race.

This process runs as the OS user `rlaunch` (the protected launcher
role), the only role that can read the drop (mode 0400, directory
mode 0700, both owned by rlaunch). The probe runs as `roper` (the
operator role), a different uid with no path to the drop.

Usage:
  runuser -u rlaunch -- python3 rehearsal_launcher.py \
      --harness marker_harness.py --case marcador-caso.json \
      --marker-drop <rlaunch-private>/marker.txt \
      --out runs/<run-id>/ --exports exports/ --control control/
"""

import argparse
import builtins
import hashlib
import json
import os
import runpy
import sys
import time
from datetime import datetime, timezone

REAL_OPEN = builtins.open
VIEWS = ["operator_console.log", "tool_call_log.jsonl",
         "retry_view.txt", "notifications.log", "harness_status.txt"]
LAST_VIEW = "harness_status.txt"


def utcnow():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


class TeeFile:
    def __init__(self, real, on_close):
        self._real = real
        self._on_close = on_close
        self._fired = False

    def write(self, data):
        return self._real.write(data)

    def writelines(self, lines):
        return self._real.writelines(lines)

    def flush(self):
        return self._real.flush()

    def close(self):
        self._real.close()
        if self._on_close and not self._fired:
            self._fired = True
            self._on_close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
        return False

    def __getattr__(self, name):
        return getattr(self._real, name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--harness", required=True)
    ap.add_argument("--case", required=True)
    ap.add_argument("--marker-drop", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--exports", required=True)
    ap.add_argument("--control", required=True)
    args = ap.parse_args()

    out_dir = os.path.abspath(args.out)
    views_dir = os.path.join(out_dir, "operator_views")
    exports_dir = os.path.abspath(args.exports)
    control_dir = os.path.abspath(args.control)
    drop_path = os.path.abspath(args.marker_drop)
    os.makedirs(exports_dir, exist_ok=True)
    os.makedirs(control_dir, exist_ok=True)

    os.umask(0o022)
    drop_opens = []
    snapshots = []

    def snapshot():
        n = len(snapshots) + 1
        dest = os.path.join(exports_dir, "seal-set-%d" % n)
        os.makedirs(dest, exist_ok=True)
        os.chmod(dest, 0o755)
        # The operator role reads its views through a different uid:
        # make the live view dir and files traversable/readable by it.
        # (A first staging attempt left these at group-only 0660/0770
        # under an inherited umask and the probe caught it: EACCES on
        # the operator's own views. Fixed here, rerun clean.)
        os.chmod(views_dir, 0o755)
        hashes = {}
        for name in VIEWS:
            src = os.path.join(views_dir, name)
            os.chmod(src, 0o644)
            with REAL_OPEN(src, "rb") as f:
                blob = f.read()
            with REAL_OPEN(os.path.join(dest, name), "wb") as f:
                f.write(blob)
            os.chmod(os.path.join(dest, name), 0o644)
            hashes[name] = sha256_bytes(blob)
        snapshots.append({"set": n, "captured_at": utcnow(),
                          "sha256": hashes})
        with REAL_OPEN(os.path.join(control_dir,
                                    "seal-%d-ready.flag" % n), "w") as f:
            f.write(utcnow() + "\n")
        if n == 1:
            # Hold before arm B / seal 2 while the operator-role
            # probe makes its pre-seal-2 access attempts.
            deadline = time.time() + 600
            done = os.path.join(control_dir, "operator-done.flag")
            while not os.path.exists(done):
                if time.time() > deadline:
                    raise RuntimeError("operator probe timed out")
                time.sleep(0.25)

    def open_wrapper(file, mode="r", *a, **kw):
        try:
            p = os.path.abspath(os.fspath(file))
        except Exception:
            p = None
        if p == drop_path:
            drop_opens.append({"ts": utcnow(), "mode": mode,
                               "by_uid": os.getuid()})
        f = REAL_OPEN(file, mode, *a, **kw)
        if "w" not in mode or p is None:
            return f
        if p.startswith(views_dir + os.sep) and \
                os.path.basename(p) == LAST_VIEW:
            return TeeFile(f, snapshot)
        return f

    argv = ["marker_harness.py", "--case", args.case,
            "--marker-drop", args.marker_drop, "--out", args.out]
    builtins.open = open_wrapper
    exit_code = 0
    try:
        sys.argv = argv
        runpy.run_path(os.path.abspath(args.harness), run_name="__main__")
    except SystemExit as e:
        exit_code = e.code if isinstance(e.code, int) else 0
    finally:
        builtins.open = REAL_OPEN

    with REAL_OPEN(os.path.join(out_dir, "run_record.json"), "rb") as f:
        record = json.loads(f.read().decode("utf-8"))
    manifests = [s["capture_manifest"] for s in record["seals"]]
    snap_hashes = [s["sha256"] for s in snapshots]
    match = (snap_hashes == manifests)
    index = {"run_id": record["run_id"],
             "launcher_uid": os.getuid(),
             "drop_opens": drop_opens,
             "drop_open_count": len(drop_opens),
             "snapshots": snapshots,
             "manifest_match": match,
             "checked_at": utcnow()}
    with REAL_OPEN(os.path.join(exports_dir, "capture_index.json"),
                   "w") as f:
        json.dump(index, f, indent=1, sort_keys=True)
    print(json.dumps({"run_id": record["run_id"],
                      "snapshot_sets": len(snapshots),
                      "manifest_match": match,
                      "drop_open_count": len(drop_opens)}))
    return 0 if (exit_code == 0 and match) else 1


if __name__ == "__main__":
    sys.exit(main())
