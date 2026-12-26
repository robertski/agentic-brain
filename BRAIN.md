# Agentic Brain

Reusable root Brain template.

## Core rule
Workspace owns knowledge. Brain maintains knowledge. Models use knowledge. BizSpecs structure material work.

## Canonical storage
Declare one canonical provider/root. Other copies are mirrors/exports unless explicitly promoted.

## Brain boundary
A configured ChatGPT Project or Claude Project maps to the whole Agentic Brain. Provider Projects are work surfaces; the canonical Brain is the durable boundary.

## Hot context
Permanent provider Project sources:
1. `BRAIN.md`
2. `CURRENT.md`
3. `BIZSPEC_INDEX.md`

Target combined size: about 2,000 words or less. BRAIN SPEC, decisions, BizSpecs, evidence, outputs, sessions, handoffs, history, recovery, and migration records are on demand.

## BizSpecs
BizSpecs use one Brain-wide sequence:
`BizSpecs / NNN - Name / canonical BizSpec document`

A new chat, model, provider, Work Area, review, or Option Track does not create another BizSpec.

## Sessions and handoffs
Historical scoped IDs remain valid provenance and are not rewritten.
New IDs are Brain-wide:
- sessions: `AB-S-<sequence>`
- handoffs: `AB-HO-<sequence>`

Sequence numbers continue monotonically across prefix migrations.

For planned material handoffs, the coordinator reserves the target Brain Session ID before send. Parallel workers must not independently guess the same next ID.

A handoff may distinguish:
- originating_session_id - the work context being transferred;
- coordinator_session_id - the session that persists the handoff and owns lifecycle reconciliation;
- target_session_id - reserved before send.

## Authority
Capability is not permission. A target may technically have write tools while write_authority is none.

CURRENT is derived state, not independent authority. Reviews/options are proposals until approved. Never claim a canonical write unless it actually succeeded.
