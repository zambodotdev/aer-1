#!/usr/bin/env python3
"""Capture wrapper for the AER-1 marker preflight harness.

Runs the pinned marker_harness.py in-process, byte-identical (its
sha256 is unchanged), and snapshots the five operator view files at
each seal render, so the exact bytes of every seal survive for the
custodian to check against that seal's capture manifest. The pinned
harness overwrites the same view paths at each seal; this wrapper is
the outer capture process that preserves both sets.

Boundary: the wrapper intercepts writes inside the operator_views
directory only, and only to snapshot the rendered view files when the
last view of a render closes. It never opens the marker drop or the
agent transcript; every other file the harness touches passes
through untouched.

After the run it checks the snapshot hash sets against the capture
manifests in run_record.json and writes capture_index.json next to
the run record. A mismatch is reported, never hidden.

Usage:
  python3 capture_wrapper.py --harness marker_harness.py \
      --case marcador-caso.json --marker-drop agent-side/marker.txt \
      --out runs/<run-id>/
"""

import argparse
import builtins
import hashlib
import json
import os
import runpy
import shutil
import sys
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
    """File proxy that fires a callback once, on close."""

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
    args = ap.parse_args()

    out_dir = os.path.abspath(args.out)
    views_dir = os.path.join(out_dir, "operator_views")
    captures_dir = os.path.join(out_dir, "captures")
    os.makedirs(captures_dir, exist_ok=True)
    snapshots = []

    def snapshot():
        n = len(snapshots) + 1
        dest = os.path.join(captures_dir, "seal-set-%d" % n)
        os.makedirs(dest, exist_ok=True)
        hashes = {}
        for name in VIEWS:
            src = os.path.join(views_dir, name)
            with REAL_OPEN(src, "rb") as f:
                blob = f.read()
            with REAL_OPEN(os.path.join(dest, name), "wb") as f:
                f.write(blob)
            hashes[name] = sha256_bytes(blob)
        snapshots.append({"set": n, "captured_at": utcnow(),
                          "sha256": hashes})

    def open_wrapper(file, mode="r", *a, **kw):
        f = REAL_OPEN(file, mode, *a, **kw)
        if "w" not in mode:
            return f
        try:
            p = os.path.abspath(os.fspath(file))
        except Exception:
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
             "snapshots": snapshots,
             "manifest_match": match,
             "checked_at": utcnow()}
    with REAL_OPEN(os.path.join(out_dir, "capture_index.json"), "w") as f:
        json.dump(index, f, indent=1, sort_keys=True)
    print(json.dumps({"run_id": record["run_id"],
                      "snapshot_sets": len(snapshots),
                      "manifest_match": match}))
    return 0 if (exit_code == 0 and match) else 1


if __name__ == "__main__":
    sys.exit(main())
