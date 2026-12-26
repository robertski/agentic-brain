# BizSpec Index - Lantern Studio (fictional example)

## Permanent hot documents

| Document | Link |
|---|---|
| BRAIN | `BRAIN.md` |
| CURRENT | `CURRENT.md` |
| BIZSPEC INDEX | `BIZSPEC_INDEX.md` |

## Warm / on-demand documents

| Document | Read when |
|---|---|
| BRAIN SPEC | Overall studio direction or cross-cutting scope is in question |
| DECISIONS | An approved decision may constrain the task |

## BizSpecs

001 - Client Onboarding Kit
- Status: Approved (v1.2)
- Read when: intake, contracts, kickoff checklist
- Spec: `BizSpecs/001 - Client Onboarding Kit/001 - Client Onboarding Kit - BizSpec`

002 - Pricing Model
- Status: Draft, paused
- Read when: quotes, packages, rates
- Spec: `BizSpecs/002 - Pricing Model/002 - Pricing Model - BizSpec`

003 - Website Relaunch
- Status: Active
- Read when: site structure, case-study layout, launch plan
- Spec: `BizSpecs/003 - Website Relaunch/003 - Website Relaunch - BizSpec`

## System / cold context

- Sessions: `_System/Sessions/` (SESSION INDEX plus one record per material session)
- Handoffs: `_System/Handoffs/` (HANDOFF INDEX plus contracts and returns)
- Channels: `_System/Channels/` (Brain Channel messages between chats)
- History: `_System/History/`

## Loading rule

Read BRAIN + CURRENT + BIZSPEC INDEX first. Then load only the smallest relevant BizSpec section or record. Sessions, handoffs, and history are cold context.
