# Agentic Brain Handoff Contract

- Handoff ID: AB-HO-<sequence>
- BizSpec(s):
- Originating Brain Session ID:
- Coordinator Brain Session ID:
- Target provider / surface:
- Reserved Target Brain Session ID:
- Created:
- Status:

## Coordination
- Work Mode:
- Work Area: optional
- Option Track: optional
- Option Output Destination: optional

## Objective
## Requested Outcome

## Verified Current State
- Reconciliation/freshness:
- Context pins: revision_id + modified_time where available

## Context Pointers
- BRAIN:
- CURRENT:
- BIZSPEC INDEX:
- Relevant BizSpecs / sections:
- Decisions / evidence / outputs:

## Capability and Authority
- Target Capabilities:
- Write Authority: none / proposed-diff / scoped-write / explicit custom grant

### Target MAY
### Target MUST NOT
### Approval-Bound Changes
### Escalation Conditions

## Exact Task Packet
### Task / Question
### Inputs
### Constraints / Dependencies
### Expected Output
### Acceptance Evidence
### Stopping Conditions

## Required Return Contract
- submission_id
- originating_handoff_id
- target_session_id
- work_mode / work_area / option_track
- status
- context_loaded
- revisions_observed
- target_capabilities
- write_authority
- completed work
- artifacts/evidence
- proposed vs approved decisions
- proposed_write_back
- unresolved issues
- reconciliation status
- recommended next action

Coordinator owns canonical lifecycle transitions and stores the return before closure.


## Return register

- Frozen header line (handoff ID, target session ID, work mode and original scope):
- Header fingerprint and algorithm:
- Selected return ID and submission ID:
- Link or path and revision:
- Supersedes (if applicable):
- Lifecycle log (UTC, session, event, evidence):

Store returns separately by default. A small, single REVIEW may stay inline. See [storage and recovery](../../docs/brain-protocol.md#storage-and-recovery).
