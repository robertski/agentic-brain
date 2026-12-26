# Handoff Index

Compact registry of material cross-session/cross-agent handoffs.

| Handoff ID | BizSpec(s) | Work Area | Work Mode | Option Track | Originating Session | Coordinator Session | Reserved Target Session | Target Provider | Status | Outcome / Return | Reconciliation |
|---|---|---|---|---|---|---|---|---|---|---|---|

## Rules
- New handoff IDs are Brain-wide: `AB-HO-<sequence>`.
- Historical scoped IDs remain immutable provenance.
- Planned material handoffs reserve target session IDs before SENT.
- Parallel handoffs must use different reserved target IDs.
- Coordinator owns canonical lifecycle transitions after SENT.
- Work Area/Option Track are optional and non-canonical by default.
- Provider-native chat IDs/URLs are optional and must never be fabricated.

Lifecycle:
`DRAFT -> READY -> SENT -> ACCEPTED -> ACTIVE -> RETURNED -> RECONCILED -> CLOSED`
