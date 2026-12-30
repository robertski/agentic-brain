# Agentic Brain Working Model

## One Brain, many work surfaces

ChatGPT Projects, Claude Projects, chats, coding agents, and other providers are work surfaces around one durable Agentic Brain.

Many chats may work at the same time. Each material chat may be a separate Brain Session while all share the same canonical Brain.

## Brain structure

```text
Agentic Brain/
├── BRAIN.md
├── CURRENT.md
├── BIZSPEC_INDEX.md
├── BRAIN_SPEC.md
├── DECISIONS.md
├── BizSpecs/
│   ├── 001 - Example Domain/
│   └── 002 - Another Domain/
├── Documents/
├── Evidence and Notes/
├── Outputs/
└── _System/
    ├── Sessions/
    ├── Session Recovery/
    ├── Handoffs/
    └── History/
```

BizSpecs are durable domains inside the Brain, not mandatory conversations.

## Hot context

Permanent provider Project Knowledge:
- BRAIN
- CURRENT
- BIZSPEC INDEX

Target combined size: about 2,000 words or less.

Warm/on demand:
- BRAIN SPEC
- relevant BizSpecs
- decisions
- direct evidence/outputs

Cold/conditional:
- sessions
- handoffs
- Work Maps
- checkpoints
- history/recovery/migration

## Multiple chats under one BizSpec

```text
BizSpec 007
├── GPT - Architecture / CONTINUE
├── Claude - Architecture / REVIEW
├── GPT - Requirements / EXPLORE / Option A
├── Claude - Requirements / EXPLORE / Option B
└── Codex - Implementation / IMPLEMENT
```

No duplicate BizSpecs are created merely because work moved.

## Lightweight coordination

Work Area answers *what part* of the BizSpec.
Work Mode answers *what the worker is doing*.
Option Track is a temporary alternative.

Work Areas are labels, not folders. Options are not decisions.

## Cross-agent handoff

```text
Source Session
  ↓
Handoff Contract
  ↓
Target Session
  ↓
Return Contract
  ↓
Reconcile canonical Brain state
```

Source-created handoffs are the normal planned path. Material target-side work started directly by the user may be backfilled for provenance/recovery.

## Progressive retrieval

The Brain should:
1. understand the request;
2. read the three hot documents;
3. use BIZSPEC INDEX to identify the relevant canonical source;
4. retrieve the minimum evidence required;
5. stop when enough authoritative evidence exists.

## History

CURRENT tells us what is true now. Session/handoff/history records explain how we got there and are loaded only when necessary.
