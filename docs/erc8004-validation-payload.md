# AER-1 receipts as ERC-8004 validation and feedback payloads

Author: Brennan Zambo, creator of AER-1 and Zambo.
Standard: AER-1, IETF Internet-Draft draft-zambo-aer1-26.
Corpus: https://zambo.dev/aer1/corpus.json (143 vectors, 146 checks, kit v1.6.1).

## Status, stated plainly

ERC-8004 defines three registries: Identity, Reputation, and Validation.
The Validation Registry is specified but not officially deployed as of
December 1, 2026. Identity and Reputation are live; Validation is not.

So this document is a payload specification ready for the slot. It is not
a live integration claim. Nothing here says AER-1 is registered in, accepted
by, or read by a deployed ERC-8004 Validation Registry, because no such
deployed registry exists to integrate with yet.

One part of this payload is usable today: ERC-8004 reputation feedback
already accepts off-chain files and hashes. An AER-1 receipt fits that
existing feedback shape now, with no registry change needed. The validation
use below waits for the Validation Registry to deploy, and is written so it
can be submitted unchanged when it does.

## What an AER-1 record is, in one paragraph

An AER-1 record is the record of one AI agent tool call: what ran, what it
returned, and when, kept as exact saved bytes with a SHA-256 digest anyone
can recompute. A verifiable receipt proves the saved result was not changed
since it was saved. It does not prove the answer was right, and this payload
never upgrades that claim.

## The payload

A submitter attaching AER-1 evidence to an ERC-8004 agent carries these
fields. Field names below are the payload shape; a registry that adopts a
different envelope carries the same values under its own names.

| Field | Value | Source |
| --- | --- | --- |
| `payload_type` | `aer1-validation/1` | This document |
| `record_ref` | URI of the AER-1 record, for example a `https://zambo.dev/run/<id>` page, or the record bytes attached as an off-chain file | The record itself |
| `record_digest` | SHA-256 over the canonical bytes of the record, written as `sha256:<lowercase hex>` | Recomputed from the record bytes, never taken on trust |
| `output_hash` | The record's own `output_hash` field: the SHA-256 commitment over the canonical result bytes the record saved | Carried inside the record |
| `evaluated_set_digest` | Where a conformance or corpus evaluation is being reported, the digest of the evaluated set that was run. For the current published corpus: `sha256:4ea44dc07125a6f9b7fa472450a30fb56265771cfe87b1772a02b03d1fc166f2` (143 vectors, 146 checks, kit v1.6.1) | https://zambo.dev/aer1/corpus.json |
| `verdict` | One value from the verdict vocabulary in the next section | The check that was actually run |
| `checker` | Who or what ran the check: a name or URI for the verifier, plus its version where it has one | The checker |
| `checked_at` | Timestamp of the check, in the record's timestamp format | The checker |

Example shape, with placeholder values where a real submission would carry
the record's own:

```json
{
  "payload_type": "aer1-validation/1",
  "record_ref": "https://zambo.dev/run/<record-id>",
  "record_digest": "sha256:<sha-256 of the canonical record bytes>",
  "output_hash": "sha256:<the record's output_hash>",
  "evaluated_set_digest": "sha256:4ea44dc07125a6f9b7fa472450a30fb56265771cfe87b1772a02b03d1fc166f2",
  "verdict": "verified",
  "checker": "<verifier name and version>",
  "checked_at": "<timestamp of the check>"
}
```

For reputation feedback today, the same values ride the feedback's existing
off-chain slots: the record file itself (or its URI) as the feedback file,
and `record_digest` as the feedback hash. A reader who opens the feedback
gets the record, not just a score.

## Verdict vocabulary

The verdict is exactly one of the five outcomes defined in Section 6 of
draft-zambo-aer1-26. No other values are valid in this payload, and no
verdict may be upgraded: a check that was not run is reported as not
checked, never as verified.

| AER-1 Section 6 outcome | Meaning in this payload | ERC-8004 reading |
| --- | --- | --- |
| `verified` | The check ran against the actual record and the record recomputed: the saved bytes produce the stored digest and the binding fields hold | Positive validation, or positive receipt-backed feedback |
| `verification failed` | The check ran and the record did not hold: the digest does not recompute, a binding field does not match, or the shape is wrong | Negative validation: a real evaluation with a bad answer |
| `rejected: unresolvable record` | The record's anchor could not be resolved, so the record was rejected for that named cause. The content of the record was never evaluated | Rejected submission, cause named; it may resolve later and be rechecked |
| `not checked` | Nobody ran the check, or it could not be run. This is a statement about the report, not about the record | No validation weight. A registry must not count it for or against the agent |
| `absent` | The check ran and the thing it looks for is not there: the record, a field, or an anchor is absent | No record to validate. Absent is not a softer word for failed, and must not be scored as a failure |

The hard rule from Section 6 carries over unchanged: an unevaluated check
must never be reported with an evaluated outcome, and an overall verdict
never upgrades a component. If any component is not checked, the payload
verdict for that component is not checked.

## How a registry reader recomputes the digest

A reader, whether a Validation Registry contract's off-chain reader, a
reputation client, or any stranger, verifies this payload without trusting
the submitter:

1. Fetch the record bytes from `record_ref`, or open the attached off-chain
   record file. Use the exact bytes served or attached, with no
   reformatting, no re-encoding, and no re-canonicalization on the reader
   side.
2. Run SHA-256 over those canonical bytes.
3. Compare the result with `record_digest` in the payload. A mismatch means
   the payload does not describe the record that was fetched: report
   verification failed for the digest check.
4. Read the record's own `output_hash` and compare it with the payload's
   `output_hash` field. A mismatch means the payload misquotes the record.
5. Where the payload reports a corpus or conformance result, fetch the
   evaluated set named by `evaluated_set_digest` (the published corpus is
   served at https://zambo.dev/aer1/corpus.json), recompute the set digest
   from the served bytes using the method the corpus itself states, and
   confirm it matches before crediting any score the payload reports.
6. Report each check with its own Section 6 outcome. Do not collapse absent
   into failed, and do not collapse not checked into verified.

Every step uses public inputs and a hash function. No account, no key, and
no trust in the submitter or in Zambo is required at any step.

## What this payload does not claim

- It does not claim the underlying work was good, correct, or worth paying
  for. It claims the record of the work recomputes and was not changed
  after it was saved.
- It does not claim a live Validation Registry integration. See the status
  section above: the registry is specified but not deployed as of
  December 1, 2026.
- It does not add a signature or an attestation layer to AER-1. AER-1
  records stand on recomputation, and this payload inherits that property.

## References

- AER-1 draft-26: https://datatracker.ietf.org/doc/draft-zambo-aer1/26/
- AER-1 conformance corpus: https://zambo.dev/aer1/corpus.json
- The Section 6 outcome vocabulary, in plain words:
  [Four outcomes, never two](./four-outcomes.md)
- Checked implementer rows: [Implementer rows](./implementer-rows.md)
- ERC-8004 (Trustless Agents): Identity, Reputation, and Validation
  registries for AI agents. Validation Registry deployment status as
  reported November 21, 2026 by the Agentic Rails Atlas and checked again
  for this document on December 1, 2026: specified, not officially
  deployed.
