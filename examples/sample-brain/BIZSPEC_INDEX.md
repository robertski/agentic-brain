# BizSpec Index - Community Garden (fictional example)

## Permanent hot documents

| Document | Link |
|---|---|
| BRAIN | `BRAIN.md` |
| CURRENT | `CURRENT.md` |
| BIZSPEC INDEX | `BIZSPEC_INDEX.md` |

## Warm / on-demand documents

| Document | Read when |
|---|---|
| BRAIN SPEC | Overall garden direction or cross-cutting scope is in question |
| DECISIONS | An approved decision may constrain the task |

## BizSpecs

001 - Plant Sale
- Status: Approved (v1.2)
- Read when: prices, growers, drop-off, sale day
- Spec: `BizSpecs/001 - Plant Sale/001 - Plant Sale - BizSpec`

002 - Membership Fees
- Status: Draft, paused
- Read when: fees, plots, waiting list
- Spec: `BizSpecs/002 - Membership Fees/002 - Membership Fees - BizSpec`

003 - Garden Website
- Status: Active
- Read when: site structure, sale page, launch plan
- Spec: `BizSpecs/003 - Garden Website/003 - Garden Website - BizSpec`

## System / cold context

- Sessions: `_System/Sessions/` (SESSION INDEX plus one record per material session)
- Handoffs: `_System/Handoffs/` (HANDOFF INDEX plus contracts and returns)
- Channels: `_System/Channels/` (Brain Channel messages between chats)
- History: `_System/History/`

## Loading rule

Read BRAIN + CURRENT + BIZSPEC INDEX first. Then load only the smallest relevant BizSpec section or record. Sessions, handoffs, and history are cold context.
