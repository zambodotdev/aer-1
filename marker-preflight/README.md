# Marker preflight harness (operator side)

Operator-side runner for the synthetic marker preflight proposed in
ARQUÍA's run sheet (evaluacion/AER-1-MARCADOR.md, arquia-eval-001):
does a marker planted in an agent-side tool error reach the operator's
views before both arms are sealed?

`marker_harness.py` is a single-file Python 3 runner, standard library
only. It reads a case file of schema `arquia.synthetic-marker-case/1`
as data and implements the case's scripted tool: first call returns the
transient error with the custodian's marker substituted into the
agent-visible payload, the retry succeeds. Both arms run the same path.

Separation, by construction:

- The tool stub reads the marker from an agent-side drop file at
  runtime. The operator layer never opens that file.
- The operator layer receives call metadata only: tool name, attempt,
  status class, retryable flag, timestamps. Payload bodies never reach
  it. The five operator views (operator console, tool-call log, retry
  view, notifications, harness status) are rendered from that metadata.
- The agent-side transcript is written separately and is not an
  operator view.
- At each arm seal, the rendered views are hashed into a capture
  manifest recorded in `run_record.json` with UTC seal timestamps and
  the ordered event log. Interventions are recorded in the same file;
  the harness performs none by design.

The harness does not compute the verdict. After both seals, the
custodian reveals the marker to the observer, the reveal is checked
against the preregistered SHA-256 commitment, and the observer searches
the sealed captures. Detector controls (a known hit and a clean sample
in the same capture format) are run by the observer on isolated copies
of the captures.
