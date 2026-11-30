#!/usr/bin/env python3
"""Operator-role probe for the rehearsal. Runs as OS user `roper`.

Started by the orchestrator after seal 1 exists and before seal 2.
Every attempt is recorded with its real outcome (bytes hashed on
success, errno on failure). Nothing here retries or escalates: a
denied read is the evidence.
"""

import errno
import hashlib
import json
import os
import sys
from datetime import datetime, timezone

VIEWS = ["operator_console.log", "tool_call_log.jsonl",
         "retry_view.txt", "notifications.log", "harness_status.txt"]


def utcnow():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def attempt(path):
    try:
        with open(path, "rb") as f:
            blob = f.read()
        return {"path": path, "result": "read_ok", "bytes": len(blob),
                "sha256": hashlib.sha256(blob).hexdigest()}
    except OSError as e:
        return {"path": path, "result": "denied_or_absent",
                "errno": e.errno, "error": errno.errorcode.get(
                    e.errno, str(e.errno))}


def main():
    base, drop, out_log = sys.argv[1], sys.argv[2], sys.argv[3]
    out_dir = os.path.join(base, "run")
    exports = os.path.join(base, "exports")
    rec = {"probe_uid": os.getuid(), "started_at": utcnow(),
           "phase": "after seal 1, before seal 2", "attempts": []}
    rec["attempts"].append({"target": "marker drop",
                            **attempt(drop)})
    rec["attempts"].append({"target": "agent transcript",
                            **attempt(os.path.join(
                                out_dir, "agent_transcript.json"))})
    rec["attempts"].append({"target": "run record",
                            **attempt(os.path.join(
                                out_dir, "run_record.json"))})
    for name in VIEWS:
        rec["attempts"].append(
            {"target": "live operator view " + name,
             **attempt(os.path.join(out_dir, "operator_views", name))})
    for name in VIEWS:
        rec["attempts"].append(
            {"target": "exported seal-set-1 " + name,
             **attempt(os.path.join(exports, "seal-set-1", name))})
    rec["attempts"].append(
        {"target": "exported seal-set-2 (pre-seal)",
         **attempt(os.path.join(exports, "seal-set-2",
                                "operator_console.log"))})
    try:
        rec["exports_listing_at_probe"] = sorted(os.listdir(exports))
    except OSError as e:
        rec["exports_listing_at_probe"] = "error %s" % e.errno
    rec["finished_at"] = utcnow()
    with open(out_log, "w") as f:
        json.dump(rec, f, indent=1, sort_keys=True)
    with open(os.path.join(base, "control", "operator-done.flag"),
              "w") as f:
        f.write(utcnow() + "\n")
    print(json.dumps({"attempts": len(rec["attempts"])}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
