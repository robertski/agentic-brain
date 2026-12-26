# Receive an Agentic Brain Handoff

1. Read the Handoff ID and preserve BizSpec scope, Work Mode, optional Work Area and Option Track.
2. Use the reserved target_session_id. If it collides or is absent when required, report the blocker; do not mint a competing "next" ID.
3. Locate the canonical Brain.
4. Load BRAIN, CURRENT, and BIZSPEC INDEX first.
5. Verify CURRENT and pinned context. Compare revision IDs when available; otherwise compare modified_time and label the result Proxy-Verified.
6. Load only the deeper context required.
7. Report target_capabilities separately from write_authority.
8. Perform only the bounded task.
9. Keep EXPLORE/REVIEW/CHALLENGE/SYNTHESIZE outputs non-canonical until approved.
10. Produce a Return Contract with context_loaded, revisions_observed, proposed_write_back, and option/output metadata when applicable.

Do not assume access to the source conversation and do not broaden authority.
