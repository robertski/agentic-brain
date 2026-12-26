# Brain Protocol v0.1

## Canonical storage
One Brain declares one canonical provider/root. Other copies are mirrors/exports unless explicitly promoted.

## Brain boundary and hot context
Provider Projects are work surfaces around one canonical Brain.
Permanent hot context:
1. BRAIN
2. CURRENT
3. BIZSPEC INDEX

Target: about 2,000 words combined or less. Deeper material is on demand.

## BizSpecs
One Brain-wide numbered sequence. Chats/providers/options do not create duplicate BizSpecs.

## Session tracking
New IDs use `AB-S-<sequence>`; historical scoped IDs remain provenance. Sequence numbers continue monotonically across prefix migrations.

For planned material handoffs, coordinator reserves target session IDs before send. Reserved IDs are written to SESSION INDEX before parallel workers start.

## Current-state reconciliation
CURRENT is derived state. Use revision-aware writes. If revision IDs are unavailable to a receiver, modified_time may be used as a proxy and reported as Proxy-Verified.

## Cross-agent handoff
The Handoff Contract is the stable language; destination prompt is a compiled view.

A material handoff preserves:
- Handoff ID and BizSpec scope;
- originating_session_id;
- coordinator_session_id;
- reserved target_session_id;
- Work Mode and optional Work Area / Option Track;
- context pointers and revision_id + modified_time pins;
- target_capabilities;
- write_authority;
- objective, constraints, acceptance evidence;
- return requirements and output landing guidance.

New IDs use `AB-HO-<sequence>`.

Capability never implies authority.

Normal path:
`originating session -> coordinator -> Handoff Contract -> reserved target session -> Return Contract -> coordinator reconciliation`

Coordinator owns canonical lifecycle transitions after SENT.

## Return
Return Contract should include:
- stable submission ID and prior return reference when correcting a submission;
- originating handoff ID;
- target session ID;
- Work Mode / Work Area / Option Track;
- status;
- context_loaded;
- revisions_observed;
- target_capabilities;
- write_authority;
- completed work;
- artifacts/evidence;
- proposed vs approved decisions;
- proposed_write_back;
- unresolved issues;
- reconciliation status;
- recommended next action.

## Storage and recovery

The coordinator gives each return a stable submission ID. Store the return in a separate document by default. Keep its link or path, revision, submission ID and a compact lifecycle log in the handoff. A single small REVIEW may stay inline. Move additional or larger returns to linked documents without rewriting earlier submissions.

Record a header fingerprint so the next reader can detect changes. One convention is SHA-256 of the exact UTF-8 header line, excluding its line ending and the fingerprint itself. Store the line unchanged. Use an explicit unavailable value if your tool cannot calculate it. A matching fingerprint does not grant authority.

Before retrying, look up the submission ID and compare the saved content. Reuse the receipt for an identical delivery. Preserve conflicting versions and ask the coordinator to resolve them. After a timeout, reopen the destination. Confirm the saved record and revision before marking it complete. A matching value alone cannot prove which writer produced it.

A new reader checks the selected return, verifies the header and source revision, then resumes from the recorded next action. If the file is missing or changed, report the gap and stop before acting. Keep historical inline returns readable.

## Parallel options
EXPLORE outputs remain non-canonical. Each parallel handoff gets a distinct reserved target session ID and Option Track. Persisted option outputs should have an explicit destination (normally Evidence and Notes or Outputs). SYNTHESIZE consumes linked Return Contracts/options rather than reconstructing chats.

## Permissions
Storage access, technical capability, write authority, and approval boundaries are distinct and explicit.


## Child features and incremental changes

The canonical Brain lives in the user's selected workspace. Bootstrap with BRAIN, CURRENT and BIZSPEC INDEX. Discover the Feature Roadmap from the index only when needed. A BizSpec is a durable domain; route smaller work to a child feature with a collision-checked `F-<BizSpec>-<sequence>` ID, linking approvals, tests, PRs and evidence.

For changes, find the smallest affected set, retrieve only relevant authoritative sections, propose scoped edits, check revision and authority, verify changes and reconcile affected references. Do not regenerate unrelated BizSpecs. CURRENT remains a compact operational summary; the roadmap is not an extra hot-context document. Preserve historical identifiers and references as provenance.
