# AER-1 and EAGF Delegation Semantics: Conformance Mapping for REQ-1 through REQ-8

Status: mapping document, pinned to two fixed revisions. It is not part of the AER-1 specification and it changes no AER-1 field, digest construction, or verification rule.

Pinned sources:

- AER-1: draft-zambo-aer1-26, "AER-1: A Portable Execution Receipt for AI Agent Tool Calls", B. Zambo, 22 October 2026. Draft-26 is the final AER-1 revision.
- EAGF: draft-luna-eagf-agent-delegation-semantics-04, "Semantic Governance Requirements for AI Agent Delegation and Handoff", D. Luna, Alygn (Intention Alliance Inc.), 27 November 2026, posted 30 November 2026.

## How EAGF cites AER-1

EAGF -04 Section 1.1 lists draft-zambo-aer1 among "Decision and action records such as" the records EAGF is complementary to. EAGF -04 Section 11.2 carries the informative reference: Zambo, B., "AER-1: A Portable Execution Receipt for AI Agent Tool Calls", draft-zambo-aer1-26, 22 October 2026.

EAGF defines requirements only. Its abstract states that it "defines no new protocol", and Section 1.1 adds that it defines no wire format, no credential type and no Guardian verdict. AER-1 is the opposite shape: one wire format, a portable execution receipt for one AI agent tool call, with a verification procedure. A mapping between the two is therefore a mapping between a record format and a set of semantic requirements that were written for delegations and handoffs, a wider scope than one tool call. Several requirements below are only partly met, and three are not covered. This document states each result plainly and does not stretch a partial relation into coverage.

## Reading key

- Direct: an AER-1 mechanism states or implements the requirement for the records AER-1 covers.
- Partial: an AER-1 mechanism relates to the requirement and covers part of it, with a named gap.
- Not covered: AER-1 carries no mechanism for the requirement.

Summary:

| EAGF requirement | Result | Short reason |
|---|---|---|
| REQ-1 Bounded Authority Scope | Not covered | AER-1 has no delegation construct and no authority scope. The tool member's scope is caller scope for one call, not organizational authority. |
| REQ-2 Decision Reference | Not covered | AER-1 has no decision reference member and no decision record. |
| REQ-3 Material Context Preservation | Partial | A receipt preserves the exact output bytes and can carry input and context commitments, but context carriage is optional, unauthenticated, and governed by no materiality rule. |
| REQ-4 Outcome Reference | Partial | AER-1 keeps action and outcome separate and provides readback and reversal linkage, but a receipt records an execution, not a business outcome. |
| REQ-5 Evidence Kind | Direct, with a scope note | The three provenance classes distinguish execution by the recording system, gateway observation, and agent self-report, and verification must not upgrade one into another. |
| REQ-6 Accountable Owner | Not covered | AER-1 names no accountable owner for an agent subject. |
| REQ-7 No Automatic Trust or Confidence Transfer | Partial | AER-1 normatively bars claim transfer between bound records (Section 10.2). Re-justification of trust in a receiving organizational context is outside AER-1 scope. |
| REQ-8 Historical Integrity | Partial | AER-1 provides immutable public records, append-only hash chains, and external anchoring. The draft itself states the limits: chain or Merkle checks alone are not truncation proof. |

## AER-1 facts this mapping rests on

So the per-requirement entries can be checked without re-reading the whole draft:

- Core receipt (draft-26 Section 3, Table 1): id, receipt_schema_version, created_at, tool (an object naming the tool: name, version, and caller scope, for example "public"), provenance_class, canonical_bytes, output_hash, metadata_hash (conditional, required at schema 0.4 and later), verification_status, and the optional supersedes member.
- Metadata binding (Section 3.1): the canonical metadata block is a closed block with exactly six members: created_at, id, output_hash, provenance_class, receipt_schema_version, and tool. It has no verdict member. metadata_hash is the SHA-256 digest of that block.
- Execution context (Section 3.2): execution_context is optional and sits outside the interoperable core. It is not part of the Section 3.1 metadata block and must not be included in the metadata_hash computation. The draft states the consequence directly: because it is outside that computation, it is unauthenticated, producer-asserted context, and a verifier must surface it as such, never as an attested fact. Its optional members include model, source, framework, environment, readback, and payment.
- Input commitment (Section 3.3): input_hash is optional, sits outside the core, and must not be included in the metadata_hash computation.
- Additional optional members (Section 3.4): field_provenance (per-field writer: actor, tool, or counterparty), negative_record (not_checked and not_run arrays naming checks not performed and actions not taken), reversal (state of none, reversed, or compensated, with a compensating_receipt id when one exists), and method_descriptor. All sit outside the core and outside the metadata_hash computation.
- Provenance classes (Section 5): exactly three. EXECUTED BY ZAMBO (the recording system ran the tool and recorded the returned result; another implementation substitutes its own system name in that position), OBSERVED VIA GATEWAY (the recording system observed the action through an integrated gateway), and LOGGED BY AGENT (an external agent reported the action; the receipt attests that the report was received, redacted, timestamped, and chained, and the recording system does not claim it ran or observed the action). Verification must not upgrade a report into an observation.
- Verification (Section 6): a verifier recomputes the output commitment from the exact canonical bytes, checks the provenance class and the metadata binding where present, and reports only what the stored observation supports. A passing hash confirms the bytes match the commitment; it does not confirm anything the system did not observe. For each published anchor, the report carries one of five outcomes, spelled as in the draft: verified / verification failed / rejected: unresolvable record / not checked / absent. An anchor the verifier did not evaluate is reported "not checked", never as an evaluated outcome.
- Hash-chained job timelines (Section 7): entries for one job form an append-only hash chain. The entry digest binds sequence position, job identifier, closing flag, receipt identifier, tool name, provenance class, and output commitment. Section 7.3 states the limit: the chain mechanics alone cannot distinguish a rebuilt truncation from a shorter genuine job, and truncation resistance needs a commitment outside the chain, which should bind the final entry digest. Section 7.3 defines that chain commitment artifact.
- Workflow receipts (Section 8): a workflow receipt binds an ordered list of step receipts to a single goal, with a Merkle root over the step sequence. Section 8.3 requires bidirectional linking between step pages and the workflow page. Section 8.4 states the same truncation limit for the Merkle root and the same remedy, an external commitment binding the root.
- Public resolution (Section 9): every receipt must be retrievable at a stable public URL without an account, wallet, or token. Once published, the record at that URL must not be altered. Corrections are published as new receipts carrying the superseded id in the supersedes member; they must not rewrite history at the original URL.
- External anchoring (Section 10): a receipt may be bound to external anchors of type nostr, ots, witness, scitt, or rfc3161. A verified anchor proves that the anchored digest existed no later than the anchor publication time. Anchoring does not prove the receipt content was correct, authorized, or truthful.
- Binding does not transfer claims (Section 10.2): anchoring a digest, including a receipt in a Merkle tree or workflow, chaining receipts, or referencing one record from another binds the records for integrity checking only. Binding does not transfer claims between the bound records in either direction. A container receipt does not upgrade the provenance class of its members, and a verifier must evaluate each bound record under its own procedure and must not report a claim as verified solely because it is bound to a verified record.

## REQ-1: Bounded Authority Scope

EAGF -04 Section 5.1, in substance: a delegation or handoff must carry, or unambiguously reference, a bounded authority scope that is a subset of the delegator's authority and purpose, including at least purpose, limits (what is excluded), and the identity of the delegator. The scope must also make available any limit on how many actions, or what aggregate effect, may be taken under that delegation. The scope must be an organizational construct and must not be satisfied by a list of permitted operation names.

AER-1 result: not covered.

- AER-1 defines no delegation, no delegator, and no authority scope. A receipt records one tool call that already happened; it does not grant, bound, or attenuate authority for a later call.
- The nearest member is the tool member's scope, which Table 1 defines as caller scope (the example given is "public"). Caller scope for one call is not purpose, is not a set of exclusions, names no delegator, and carries no cumulative action or aggregate effect bound. Under EAGF's own test it is closer to an infrastructure permission than to an organizational authority scope, and EAGF states that a permission list does not satisfy REQ-1.
- execution_context can record a payment reference and a source system. Neither states authority, purpose, or limits, and execution_context is producer-asserted and unauthenticated in any case (Section 3.2).

A system that needs REQ-1 must carry the bounded authority scope in a delegation mechanism outside the AER-1 receipt. An AER-1 receipt can sit inside such a system as the record of an action taken under a scope; it does not state the scope.

## REQ-2: Decision Reference

EAGF -04 Section 5.2, in substance: where an action is taken on behalf of the organization, the action must reference the organizational decision that authorized it, or an explicit rule that no decision was required. An agent recommendation alone must not satisfy this, and silence must not be treated as a decision. A decision record identifies at least the accountable role that made the decision, the case or matter, the time, and the scope of action authorized. A decision reference must let an independent implementation identify the exact decision, by a content digest of the preserved decision record or an equivalent authenticated reference; a mutable pointer alone does not satisfy this. Where authority or a decision is time-bounded or may be withdrawn, the authorizing record must make available the end of the validity window, revocation facts, and any superseding act.

AER-1 result: not covered.

- AER-1 has no decision reference member, no decision record type, and no adoption rule distinguishing a recommendation from a decision. No core or optional member names the decision, the accountable role, the case, a validity window, or a revocation state.
- Members that bind by digest exist in AER-1, output_hash over the canonical output bytes, metadata_hash over the Section 3.1 block, input_hash over recorded input bytes, and anchored digests under Section 10, but each binds execution material, not a decision. A digest binding mechanism is present in the format; a decision for it to bind is not.
- Related vocabulary, not coverage: EAGF Section 8.1 states that where status at time of use cannot be established, the action record should say so explicitly rather than imply status was checked. AER-1 has an explicit not-checked vocabulary for its own checks: the per-anchor outcome "not checked" in Section 6, and the negative_record member in Section 3.4 naming checks that were not performed. Those statements are about receipt and anchor verification, not about authority or decision status, and this mapping does not present them as a REQ-2 answer.

## REQ-3: Material Context Preservation

EAGF -04 Section 5.3, in substance: material context, context whose loss would change interpretation, authorization, or risk, must survive a delegation or handoff under context qualification rules. Context transfer must not be assumed automatic. Non-material context should be minimized for privacy.

AER-1 result: partial.

What an AER-1 receipt carries:

- The exact output bytes. canonical_bytes preserves the byte sequence that was hashed, and a verifier must be able to reproduce it byte for byte (Section 4). The output of the call survives in checkable form rather than as a summary.
- An optional input commitment (Section 3.3), binding the recorded input bytes under a published byte layout.
- Optional execution context (Section 3.2): model name and version, source system acted upon, agent framework, and environment, when the producer records them.
- Sequence and goal context at the workflow level (Section 8): a workflow receipt binds the ordered step receipts to a stated goal under a Merkle root, and Section 8.3 linking lets a reviewer move from any step to the full goal context and back.

The gaps, stated plainly:

- AER-1 defines no materiality test, no context qualification rules, and no distinction between material and non-material context. It does not require any context to survive a handoff, because it defines no handoff.
- The context members are optional. Absence means the producer did not record the value; the draft states that absence is never, by itself, evidence of tampering. A receipt with no execution_context and no input_hash is fully conformant.
- execution_context is outside the metadata_hash computation and is unauthenticated producer-asserted context (Section 3.2). It records what the producer stated; it does not prove the stated model, source, or framework is accurate.

So an AER-1 receipt preserves the execution material it commits to, and can carry surrounding context by reference and by optional members. Whether the context that would change interpretation, authorization, or risk is present in a given receipt is a producer choice, not an AER-1 guarantee.

## REQ-4: Outcome Reference

EAGF -04 Section 5.4, in substance: records of action should allow later linkage to observed outcomes without collapsing action and outcome into one record. Systems must not treat successful tool invocation as proof of the business outcome.

AER-1 result: partial.

Where AER-1 aligns directly:

- Non-collapse is a stated AER-1 rule. Section 6 requires a verifier to report only what the stored observation supports: a passing hash confirms the bytes match the commitment and does not confirm anything the system did not observe. A verified receipt therefore does not assert a business outcome, which is the second half of REQ-4 stated as a verification rule.
- The readback member (inside execution_context, Section 3.2) records a fresh-read check of an earlier write: the receipt whose write is read back, the intended change, the recorded write outcome, the fresh-read outcome, and a mismatch flag. A mismatch is a first-class recorded outcome of the readback receipt, not an error in it. That is a later observed result linked back to the action receipt by id, kept in a separate record.
- The reversal member (Section 3.4) records whether an execution was later undone, with a compensating_receipt id when a compensating execution exists. Section 9 corrections work the same way: a correction is a new receipt carrying the superseded id, not an edit to the original.

The gap:

- AER-1 defines no outcome record type and no outcome reference member in the core receipt. The workflow status and output_hash record what the workflow produced as bytes; they are not an observed business outcome, and the draft does not present them as one. Linkage to a later outcome exists only where a producer issues a readback or compensating receipt that references the original. That linkage is available in the format; it is not required by it.

## REQ-5: Evidence Kind

EAGF -04 Section 5.5, in substance: evidence cited to support claims about delegation, decision, action, or outcome must distinguish at least agent self-report, platform or runtime record, and externally verifiable evidence. Self-report must not be treated as sufficient proof of action for high-risk settings.

AER-1 result: direct, with a scope note.

- The provenance class is a required core member, and the three classes map onto the three EAGF kinds for the execution record itself. EXECUTED BY ZAMBO is the recording system's own record of a call it ran. OBSERVED VIA GATEWAY is a platform observation of an action the recording system did not itself run. LOGGED BY AGENT is agent self-report, and its definition is explicit about the limit: the receipt attests that the report was received, redacted, timestamped, and chained, and the recording system does not claim it ran or observed the action.
- The distinction is enforced at verification, not only at issuance. Section 5 states that verification must not upgrade a report into an observation, and Section 6 requires the verifier to report the provenance class alongside the hash check result. Section 7.3 adds the same rule for chains: a chained entry with LOGGED BY AGENT provenance remains a chained report; the chain upgrades nothing about what the entry attests.
- Per-field granularity exists as an optional member: field_provenance (Section 3.4) maps member names to actor, tool, or counterparty, so a reader can see which values are externally written and which are self-authored.
- Externally verifiable evidence is the anchor layer (Section 10). An anchor binds the receipt digest on infrastructure outside the receipt (Nostr relays, Bitcoin through OpenTimestamps, a witness publication point, a SCITT Transparency Service, or an RFC 3161 timestamp authority), with its own verification procedure (Section 10.1) and its own five-outcome report in Section 6: verified / verification failed / rejected: unresolvable record / not checked / absent.

Scope note: EAGF REQ-5 governs evidence cited for claims about delegation, decision, action, and outcome generally. AER-1's classes classify the provenance of one execution record and its anchors. For claims about the execution an AER-1 receipt records, the kinds are distinguished in the form EAGF requires. AER-1 does not classify evidence about a delegation or a decision, because it records neither (see REQ-1 and REQ-2).

## REQ-6: Accountable Owner

EAGF -04 Section 5.6, in substance: every agent subject that receives authority through delegation must have an identifiable accountable owner for the organization. Accountability relationships must not be inferred solely from causality or from who performed the action.

AER-1 result: not covered.

- No AER-1 member names an accountable owner, an accountable role, or an organization on whose behalf an agent acts. The receipt names the recording system through its provenance class, the tool through the tool member, and optionally the model, framework, and source system through execution_context. None of those is an accountable owner, and the draft does not present any of them as one.
- One point of agreement in method, not coverage: AER-1 does not infer accountability from performance either. A LOGGED BY AGENT receipt expressly does not claim the recording system ran or observed the action, and Section 10.2 bars transferring claims between bound records. AER-1 avoids the inference EAGF forbids; it supplies no owner for an assessor to identify.

An EAGF assessment that samples an AER-1 receipt will find no accountable owner in the record. The owner relationship has to be established in the surrounding governance system.

## REQ-7: No Automatic Trust or Confidence Transfer

EAGF -04 Section 5.7, in substance: trust and confidence must not be transferred automatically across a delegation or handoff. Any reliance on another subject's trust or confidence must be re-justified in the receiving context. EAGF Section 4 adds that a single aggregate reliance score must not be used as the basis for a delegation or handoff decision across organizational boundaries.

AER-1 result: partial.

Where AER-1 aligns directly:

- Section 10.2 is a normative non-transfer rule for bound records. Anchoring, Merkle inclusion, chaining, and cross-referencing bind records for integrity checking and transfer no claims in either direction. A verified anchor does not make the anchored content true or authorized. A valid receipt bound to an external assertion neither proves that assertion nor is invalidated by its falsity.
- The same rule appears at each composition point. A verified anchor does not upgrade the receipt's provenance class (Section 10.1). A workflow container does not upgrade the provenance class of its step receipts (Sections 8.2 and 10.2). Chaining does not upgrade a reported entry (Section 7.3). A verifier must evaluate each bound record under its own procedure.
- AER-1 carries no trust score, confidence score, or aggregate reliance value in any core or optional member, so there is no AER-1 value that could be transferred or reused as a delegation basis.

The gap:

- REQ-7 governs trust between subjects across a delegation or handoff, and requires re-justification in the receiving organizational context. AER-1 governs claims between records. It has no delegation or handoff in which trust could transfer, and it defines no re-justification procedure for a receiving organization. The record-level rule and the organizational rule point the same way; only the record-level half is AER-1's.

## REQ-8: Historical Integrity

EAGF -04 Section 5.8, in substance: new evidence that appears after a decision must not rewrite the historical record of what evidence and context were available at decision time. Historical integrity is satisfied by an append-only, content-bound evidence record that a third party can verify, for example a transparency log of hash-chained receipts with externally witnessed heads. A parent-byte or hop-linkage property of a token chain must not by itself be treated as satisfying REQ-8. Historical integrity does not imply continuing validity.

AER-1 result: partial.

What AER-1 provides:

- Immutable originals. Under Section 9, the record at a receipt's stable public URL must not be altered. Later facts arrive as new records: corrections as new receipts with a supersedes member, compensation as a reversal member pointing at a compensating receipt, fresh observations as readback receipts. The original record of what was recorded at execution time stays as issued, which is the no-rewrite property REQ-8 requires for decision-time evidence, applied to execution-time evidence.
- Append-only, content-bound sequencing. Job timelines are append-only hash chains whose entry digests bind sequence position, job, receipt id, tool, provenance class, and output commitment (Section 7). Workflow receipts bind an ordered step sequence under a Merkle root (Section 8). Both are recomputable by any third party from the published records, with no account or token (Section 9).
- Externally witnessed heads, in AER-1's anchor form. A chain commitment published outside the chain binds the final entry digest (Section 7.3), and anchors bind a receipt digest, a workflow Merkle root, or a chain final entry digest on outside infrastructure (Section 10), verifiable under Section 10.1. That is the shape of EAGF's own example, hash-chained receipts with externally witnessed heads, when a deployment publishes the commitment or anchors.

The limits, which are AER-1's own stated limits and are part of this mapping:

- The chain alone is not enough, and the draft says so. Section 7.3: an attacker who removes entries from either end and recomputes a complete shorter chain produces a timeline that verifies; deployments that need truncation detection must publish an external commitment, and the chain check alone must not be presented as truncation-proof. Section 8.4 states the same for workflow Merkle roots. A deployment that publishes no chain commitment and no anchors has tamper evidence for relabeling, insertion, and reordering inside the chain, and no AER-1 basis for claiming the externally witnessed form of REQ-8.
- A single receipt on its own is content-bound (output_hash, and metadata_hash at schema 0.4 and later) and immutable at its URL, but the witnessed-head property belongs to chains, workflows, commitments, and anchors, not to an unanchored single receipt.
- AER-1 agrees with EAGF's closing point by construction: nothing in a receipt, chain, or anchor asserts continuing validity of anything. AER-1 records carry no validity window and no revocation state (see REQ-2), so historical integrity in AER-1 never implies that an action would still be authorized now. EAGF Section 8.1's status-at-time-of-use question is one AER-1 does not answer; its explicit not-checked vocabulary covers verification checks only (see REQ-2).

## What this mapping does not claim

- It does not claim EAGF conformance for AER-1 or for any deployment. EAGF Section 6 distinguishes design conformance from operational conformance and states that an operational conformance claim should be assessed by an assessor independent of the implementer. This document is a mapping written by the AER-1 side, not an assessment.
- It does not claim that an AER-1 receipt satisfies a delegation or handoff requirement by being cited in EAGF -04. The citation places AER-1 among the decision and action records EAGF is complementary to. Coverage, partial coverage, and non-coverage are as stated per requirement above.
- Two requirements, REQ-1 and REQ-2, and REQ-6, are not covered by AER-1 at all. A governance system built on EAGF needs a delegation record, a decision record, and an accountable owner record from mechanisms other than AER-1. AER-1's role in such a system is the execution record those other records point to and are checked against.

## Revision policy

This mapping is pinned to draft-luna-eagf-agent-delegation-semantics-04 and draft-zambo-aer1-26. AER-1 draft-26 is final, so the AER-1 side does not move. If EAGF is revised, this document should be updated revision by revision, with the EAGF revision named in the header and any changed requirement text reflected before any mapping statement is carried forward.

Author of AER-1: Brennan Zambo. Mapping prepared in the AER-1 repository.
