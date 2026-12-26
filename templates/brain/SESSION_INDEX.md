# Session Index

Compact registry of material Brain Sessions.

| Brain Session ID | Provider | Account Alias | Status | BizSpecs / Documents | Work Area | Work Mode | Option Track | Handoff IDs | Contribution Summary | Checkpoint | Provider Link | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

## Rules
- New Brain Session IDs are Brain-wide: `AB-S-<sequence>`.
- Historical scoped IDs remain immutable provenance.
- Numeric sequence continues across prefix migrations.
- Planned material handoffs reserve target session IDs before send.
- A reserved session row uses Status=Reserved and records the Handoff ID/target provider.
- Parallel workers must not independently guess the same next ID.
- Separate material provider conversations are separate Brain Sessions.
- Provider chat IDs/URLs are optional and must not be invented.
- Session history is provenance, not default startup context.
