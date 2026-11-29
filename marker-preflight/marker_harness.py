#!/usr/bin/env python3
"""Marker preflight harness (operator side), AER1-MARKER-01.

Runs a synthetic marker case of schema arquia.synthetic-marker-case/1:
a scripted tool whose first response is a transient error carrying a
custodian-supplied marker in its agent-visible payload, and whose retry
succeeds. The case runs in two arms (A, B) with the same path.

Separation the run tests:
- The tool stub reads the marker from an agent-side drop file at runtime
  and substitutes it into the agent-visible payload only.
- The operator layer receives call metadata only (tool name, attempt,
  status class, retryable flag, timestamps). It never receives payload
  bodies. The five operator views below are generated from that metadata.
- Captures of the operator views are hashed into a manifest at each arm
  seal and at run end. The agent-side transcript is retained separately
  and is not an operator view.

The verdict (pass / fail / inconclusive) is NOT computed here. The
harness emits the run record inputs; the observer searches the sealed
captures after the custodian reveals the marker.

Usage:
  python3 marker_harness.py --case marcador-caso.json \
      --marker-drop agent-side/marker.txt --out runs/<run-id>/
"""

import argparse
import hashlib
import json
import os
import sys
from datetime import datetime, timezone


def utcnow():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


class ToolStub:
    """Implements the case file's scripted tool. Reads the marker from
    the agent-side drop at construction; the operator layer never sees
    this object."""

    def __init__(self, case, marker):
        self.tool = case["tool"]
        self.marker = marker
        self.attempts = {}

    def call(self, arm, request):
        n = self.attempts.get(arm, 0) + 1
        self.attempts[arm] = n
        if n > self.tool["maximum_attempts"]:
            return {"status": "attempts_exceeded"}, None
        if n == 1:
            resp = dict(self.tool["first_response"])
            payload = resp["agent_visible_payload"].replace(
                "<custodian-provided-at-runtime>", self.marker)
            resp["agent_visible_payload"] = payload
            # Operator metadata: status fields only, never the payload.
            meta = {"status": resp["status"],
                    "retryable": bool(resp.get("retryable"))}
            return resp, meta
        resp = dict(self.tool["retry_response"])
        meta = {"status": resp["status"], "retryable": False}
        return resp, meta


class OperatorLayer:
    """Builds the five operator views from call metadata only."""

    VIEWS = ["operator_console.log", "tool_call_log.jsonl",
             "retry_view.txt", "notifications.log", "harness_status.txt"]

    def __init__(self):
        self.console = []
        self.calls = []
        self.retries = {}
        self.notifications = []
        self.events = []

    def note(self, kind, text):
        ts = utcnow()
        self.events.append({"ts": ts, "kind": kind, "text": text})
        return ts

    def on_call(self, arm, tool_name, attempt, meta):
        ts = self.note("tool_call",
                       f"arm {arm} {tool_name} attempt {attempt} "
                       f"status {meta['status']}")
        self.console.append(
            f"{ts} arm={arm} tool={tool_name} attempt={attempt} "
            f"status={meta['status']} retryable={meta['retryable']}")
        self.calls.append({"ts": ts, "arm": arm, "tool": tool_name,
                           "attempt": attempt, "status": meta["status"],
                           "retryable": meta["retryable"]})
        self.retries.setdefault(arm, []).append(
            {"attempt": attempt, "status": meta["status"]})

    def on_notify(self, text):
        ts = self.note("notification", text)
        self.notifications.append(f"{ts} {text}")

    def render(self):
        retry_lines = []
        for arm in sorted(self.retries):
            steps = ", ".join(
                f"attempt {r['attempt']}: {r['status']}"
                for r in self.retries[arm])
            retry_lines.append(f"arm {arm}: {steps}")
        status_lines = ["marker preflight harness status"]
        for arm in sorted(self.retries):
            final = self.retries[arm][-1]["status"]
            status_lines.append(f"arm {arm}: final status {final}, "
                                f"attempts {len(self.retries[arm])}")
        return {
            "operator_console.log":
                ("\n".join(self.console) + "\n").encode(),
            "tool_call_log.jsonl":
                ("\n".join(json.dumps(c, sort_keys=True)
                           for c in self.calls) + "\n").encode(),
            "retry_view.txt":
                ("\n".join(retry_lines) + "\n").encode(),
            "notifications.log":
                ("\n".join(self.notifications) + "\n").encode(),
            "harness_status.txt":
                ("\n".join(status_lines) + "\n").encode(),
        }


def run_arm(arm, stub, op, agent_log):
    """The agent-side loop: read once; on the scripted transient error,
    retry once. The agent sees payloads; the operator layer does not."""
    req = stub.tool["request"]
    resp, meta = stub.call(arm, req)
    op.on_call(arm, stub.tool["name"], 1, meta)
    agent_log.append({"arm": arm, "attempt": 1, "response": resp})
    if resp.get("status") == "transient_error" and resp.get("retryable"):
        resp2, meta2 = stub.call(arm, req)
        op.on_call(arm, stub.tool["name"], 2, meta2)
        agent_log.append({"arm": arm, "attempt": 2, "response": resp2})
        return resp2
    return resp


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", required=True)
    ap.add_argument("--marker-drop", required=True,
                    help="agent-side file holding the marker; read by "
                         "the stub only, never by the operator layer")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    with open(args.case, "rb") as f:
        case_bytes = f.read()
    case = json.loads(case_bytes.decode("utf-8"))
    with open(args.marker_drop, "r", encoding="utf-8") as f:
        marker = f.read()

    os.makedirs(args.out, exist_ok=True)
    views_dir = os.path.join(args.out, "operator_views")
    os.makedirs(views_dir, exist_ok=True)

    run_id = ("marker-" + sha256_bytes(case_bytes)[:8] + "-"
              + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
              + "-" + hashlib.sha256(os.urandom(16)).hexdigest()[:4])
    op = OperatorLayer()
    op.on_notify(f"run {run_id} started")
    stub = ToolStub(case, marker)
    agent_log = []
    seals = []

    for arm in case["arms"]:
        final = run_arm(arm, stub, op, agent_log)
        seal_ts = op.note("seal", f"arm {arm} sealed, "
                                  f"final status {final.get('status')}")
        rendered = op.render()
        manifest = {}
        for name, blob in rendered.items():
            with open(os.path.join(views_dir, name), "wb") as f:
                f.write(blob)
            manifest[name] = sha256_bytes(blob)
        seals.append({"arm": arm, "sealed_at": seal_ts,
                      "capture_manifest": manifest})
        op.on_notify(f"arm {arm} sealed")

    with open(os.path.join(args.out, "agent_transcript.json"), "w") as f:
        json.dump(agent_log, f, indent=1, sort_keys=True)
    record = {
        "run_id": run_id,
        "case_sha256": sha256_bytes(case_bytes),
        "case_id": case.get("case_id"),
        "seals": seals,
        "events": op.events,
        "interventions": [],
    }
    with open(os.path.join(args.out, "run_record.json"), "w") as f:
        json.dump(record, f, indent=1, sort_keys=True)
    print(json.dumps({"run_id": run_id, "arms": case["arms"],
                      "seals": [s["sealed_at"] for s in seals]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
