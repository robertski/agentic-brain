# Return Work from a Handoff

Return a structured contract to the coordinating session with:
- originating Handoff ID;
- stable submission ID, reused for identical retries;
- target Brain Session ID;
- BizSpec scope;
- Work Mode / optional Work Area / Option Track;
- status;
- context_loaded;
- revisions_observed;
- target_capabilities;
- write_authority;
- completed work;
- artifacts/evidence;
- proposed vs approved decisions;
- proposed_write_back;
- option_output_destination / linked option artifact when applicable;
- unresolved issues;
- reconciliation status;
- recommended next action.

The target reports state; the coordinator owns canonical lifecycle transitions after SENT. If canonical writes were not authorized, provide exact proposed write-back and do not claim the Brain changed.


The coordinator links the return by default and records the header fingerprint and lifecycle log. A single small REVIEW may stay inline. Read back the saved content before confirming. See [storage and recovery](../docs/brain-protocol.md#storage-and-recovery).
